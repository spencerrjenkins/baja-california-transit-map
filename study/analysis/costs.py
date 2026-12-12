"""Probabilistic life-cycle cost model (2026 MXN, excluding VAT).

Every unit cost is drawn from the distribution recorded in
study/research/cost_parameters.json (low/central/high with a suggested
family). For a lognormal we fit mu, sigma so that the median equals the
central value and the high value is the 95th percentile. Triangular and
uniform use (low, mode, high) directly. Draws are shared across candidates
within a replicate (common random numbers), so comparisons between candidates
are not contaminated by independent noise.

Cost components per candidate type (see paper, Section "Cost model"):
  capital   = infrastructure (per km, per station, per terminal)
            + fleet x vehicle price (+ chargers for e-buses)
            + fare/ITS equipment
            all multiplied by (1 + optimism bias for the reference class)
  renewals  = vehicle replacement at end of useful life within the horizon
  operating = annual vehicle-km x cost per vehicle-km (+ fixed O&M for cable/rail)
  PV        = capital + sum_t (operating + renewals_t) / (1 + r)^t
Fleet size = ceil(cycle time / headway) x (1 + spare ratio), where cycle time
= 2 x length / commercial speed + 2 x layover.
"""
from __future__ import annotations

import json
import math

import numpy as np

from config import RESEARCH, load_assumptions

_P = {p["id"]: p for p in json.loads((RESEARCH / "cost_parameters.json").read_text())["parameters"]}


def draw(pid: str, n: int, rng: np.random.Generator, fixed: bool = False) -> np.ndarray:
    p = _P[pid]
    lo, c, hi = float(p["low"]), float(p["central"]), float(p["high"])
    if fixed:
        return np.full(n, c)
    fam = p.get("distribution_suggestion", "triangular")
    if fam == "lognormal" and c > 0 and hi > c:
        mu = math.log(c)
        sigma = (math.log(hi) - mu) / 1.645
        x = rng.lognormal(mu, sigma, n)
        return np.clip(x, lo * 0.5, hi * 2.0)
    if fam == "uniform":
        return rng.uniform(lo, hi, n)
    if hi <= lo:
        return np.full(n, c)
    return rng.triangular(lo, min(max(c, lo), hi), hi, n)


def central(pid: str) -> float:
    return float(_P[pid]["central"])


class CostSampler:
    """Holds one shared set of Monte Carlo parameter draws."""

    def __init__(self, n: int, seed: int, fixed: bool = False):
        self.n = n
        rng = np.random.default_rng(seed)
        A = load_assumptions()["cost_model"]
        self.A = A
        ids = list(_P)
        self.d = {pid: draw(pid, n, rng, fixed) for pid in ids}
        for k, spec in A["extra_parameters"].items():
            lo, c, hi = spec["low"], spec["central"], spec["high"]
            self.d[k] = np.full(n, c) if fixed else rng.triangular(lo, c, hi, n)

    # ------------------------------------------------------------------ helpers
    def pv_factor(self, years_from: int = 1) -> np.ndarray:
        r = self.d["discount_rate"]
        H = np.round(self.d["horizon_years"]).astype(int)
        out = np.zeros(self.n)
        for i in range(self.n):
            t = np.arange(years_from, H[i] + 1)
            out[i] = np.sum(1.0 / (1 + r[i]) ** t)
        return out

    def renewal_pv(self, unit_capex: np.ndarray, life: np.ndarray) -> np.ndarray:
        r = self.d["discount_rate"]
        H = np.round(self.d["horizon_years"]).astype(int)
        out = np.zeros(self.n)
        for i in range(self.n):
            L = max(int(round(life[i])), 1)
            years = np.arange(L, H[i], L)
            out[i] = unit_capex[i] * np.sum(1.0 / (1 + r[i]) ** years)
        return out

    def fleet(self, length_km: float, headway_min: float, speed_kmh: np.ndarray) -> np.ndarray:
        lay = self.A["layover_min"]
        cycle = 2 * length_km / speed_kmh * 60 + 2 * lay
        return np.ceil(cycle / headway_min) * (1 + self.A["spare_ratio"])

    def annual_vkm(self, length_km: float, headway_min: float) -> float:
        # Weighted service profile: hours/day at peak and off-peak headways,
        # weekday-equivalent days per year.
        A = self.A
        trips_day = sum(h * 60 / (headway_min * m) for h, m in A["service_profile"]) * 2
        return trips_day * length_km * A["annual_equiv_days"]

    # ------------------------------------------------------------------ types
    def candidate_pv(self, kind: str, length_km: float, n_stations: int = 0, headway_min: float = 10.0,
                     extra: dict | None = None) -> dict:
        """Return PV of capital, operating and total cost (arrays, MXN)."""
        d = self.d
        M = 1e6
        pvf = self.pv_factor()
        extra = extra or {}
        if kind == "bus_service":  # concession restructuring / new microbus service, mixed traffic
            sp = d["speed_bus_mixed"]
            fleet = self.fleet(length_km, headway_min, sp)
            veh = d["minibus_price"] * M
            cap = fleet * veh + n_stations * d["shelter_unit_cost"] * M
            cap = cap * (1 + d["optimism_bias_bus"])
            ren = self.renewal_pv(fleet * veh, d["life_minibus_years"])
            op = self.annual_vkm(length_km, headway_min) * d["minibus_opex_per_vkm"] * pvf
        elif kind == "bus_lane":  # Agua Caliente-type corridor: paint/separators, shelters, 12 m buses, enforcement
            sp = d["speed_bus_lane"]
            fleet = self.fleet(length_km, headway_min, sp)
            veh = d["bus12m_price"] * M
            infra = length_km * d["bus_lane_paint_per_km"] * M + n_stations * d["shelter_unit_cost"] * M * 4
            cap = (infra + fleet * veh + fleet * d["fare_its_capex_per_vehicle"] * M) * (1 + d["optimism_bias_bus"])
            ren = self.renewal_pv(fleet * veh, d["life_bus_diesel_years"])
            enf = d["bus_lane_enforcement_per_year"] * M * min(length_km / 20.0, 1.0)
            op = (self.annual_vkm(length_km, headway_min) * d["bus_opex_per_vkm"] + enf) * pvf
        elif kind == "brt":
            sp = d["speed_brt"]
            fleet = self.fleet(length_km, headway_min, sp)
            veh = d["bus18m_price"] * M
            infra = length_km * d["brt_capex_per_km"] * M + 2 * d["terminal_capex"] * M
            cap = (infra + fleet * veh + fleet * d["fare_its_capex_per_vehicle"] * M) * (1 + d["optimism_bias_bus"])
            ren = self.renewal_pv(fleet * veh, d["life_bus_diesel_years"])
            op = self.annual_vkm(length_km, headway_min) * d["bus18m_opex_per_vkm"] * pvf
        elif kind == "cable":
            infra = length_km * d["cable_capex_per_km"] * M + n_stations * d["cable_capex_per_station"] * M
            cap = infra * (1 + d["optimism_bias_cable"])
            ren = np.zeros(self.n)
            op = length_km * d["cable_opex_per_km_year"] * M * pvf
        elif kind == "rail":
            sp = d["speed_rail_tt"]
            fleet = self.fleet(length_km, headway_min, sp)
            infra = length_km * d["rail_upgrade_capex_per_km"] * M + n_stations * d["rail_station_cost"] * M
            veh = d["dmu_price"] * M
            cap = (infra + fleet * veh) * (1 + d["optimism_bias_rail"])
            ren = np.zeros(self.n)
            op = self.annual_vkm(length_km, headway_min) * d["rail_opex_per_train_km"] * pvf
        elif kind == "fare_integration":
            fleet_total = extra["fleet_total"]
            cap = fleet_total * d["validator_cost_per_vehicle"] * M * (1 + d["optimism_bias_bus"])
            ren = self.renewal_pv(fleet_total * d["validator_cost_per_vehicle"] * M, np.full(self.n, 7.0))
            op = d["fare_system_admin_per_year"] * M * pvf
            # Fiscal transfer (revenue forgone, compensated to operators). It is
            # a transfer, not a resource cost, in the economic appraisal; it is
            # reported separately as the public budget requirement.
            fiscal = extra["transfer_boardings_per_year"] * extra["discount_mxn"] * pvf
            return {"capital": cap, "operating": op + ren, "total": cap + op + ren, "fiscal_transfer": fiscal,
                    "total_fiscal": cap + op + ren + fiscal}
        else:
            raise ValueError(kind)
        return {"capital": cap, "operating": op + ren, "total": cap + op + ren, "fleet": fleet if kind not in ("cable",) else np.zeros(self.n)}
