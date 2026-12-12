# Pre-analysis plan

**Study:** Transit gaps and expansion in the Tijuana metropolitan area
(Tijuana, Playas de Rosarito, Tecate), Baja California, Mexico.
**Registered:** December 11, 2026, before H3–H8 were run and before any
candidate project was generated or evaluated.
**Disclosure:** H1 and H2 were formulated and tested before this document was
written, during data exploration. They are reported as exploratory-then-confirmed
findings, not as pre-registered tests. All tests below are two-sided at
α = 0.05 unless stated. Across the eight-hypothesis family, p-values are also
reported with a Holm–Bonferroni adjustment.

## Units, data and scenarios

- **Zones:** 2020 urban census tracts (AGEBs) with population above zero.
- **Supply bounds:** every accessibility-based test is run under scenario
  **L** (documented routes only) and scenario **U** (L plus imputed service on
  all named arterials). A finding counts as *robust* only if its sign and
  significance agree under both L and U.
- **Spatial dependence:** for AGEB-level regressions we report Moran's I of
  OLS residuals (queen contiguity, 999 permutations). If it is significant, the
  spatial error model (ML) is the reference estimate.

## Hypotheses

**H1 — Hidden staff transport (exploratory, confirmed).** Census code 07
("school transport") among adult workers measures employer staff buses in
maquiladora economies. Tests: concentration ratio of manufacturing among
code-07 users; municipal correlation with manufacturing share (Spearman,
weighted Pearson with 5,000 permutations, WLS, and state fixed effects).

**H2 — Documentation gap (exploratory, confirmed).** The best available open
route geometry under-represents the official network. Tests: route-count and
route-km completeness versus IMOS 2025, and 200 m population coverage versus
IMPLAN 2025.

**H3 — Equity of access.** Transit job accessibility (jobs within 60 minutes)
is lower in more marginalized AGEBs. Test: Spearman ρ between CONAPO
marginalization and log accessibility, plus a spatial error model controlling
for distance to the city center. Expected sign: negative.

**H4 — Car–transit accessibility gap.** The ratio of car to transit
accessibility is larger in more marginalized AGEBs. Test: same as H3, with
log(car/transit) as the outcome. Expected sign: positive.

**H5 — Terrain penalty.** Euclidean buffers overstate access in steep areas.
Test: among blocks inside a 400 m Euclidean buffer of a route, the share whose
terrain-aware walking time exceeds 5 minutes rises with local slope (logistic
regression, block-level, clustered by AGEB). Expected sign: positive.

**H6 — Model validity (validation, not a causal claim).** (a) The calibrated
demand model reproduces the census commute-time distribution for transit
users (χ² goodness of fit on the four bins; we accept fit if the total
variation distance is below 0.10). (b) The model's daily boardings on the
Corredor Agua Caliente fall within a factor of 2 of the observed 70,000–73,000
per day. (c) The model predicts a lower boardings-per-route-km for the SITT
trunk route than for Agua Caliente (direction of the observed contrast).

**H7 — Fare integration versus infrastructure.** A free or discounted
transfer (fare integration) produces more equity-weighted accessibility gain
per peso of 30-year cost than the median infrastructure candidate. Test:
Monte Carlo probability P(CE_fare > CE_median_infra) over 10,000 draws.
Supported if P > 0.8.

**H8 — Spatial concentration of robust gaps.** Population in robust coverage
gaps (more than 10 minutes' terrain-aware walk to any route under U) is
concentrated in the eastern and southern periphery. Test: comparison of the
gap population's mean distance to Centro with the overall population's mean,
by permutation (10,000).

## Decision rules for candidate projects

Candidates are generated **only** by the algorithms in `study/analysis/s08_candidates.py`.
No hand-drawn alignments are allowed. Each candidate is evaluated with the same
network model, demand model and Monte Carlo cost model. The recommended
portfolio is the integer-programming optimum of equity-weighted benefit subject
to a budget, followed by a joint re-evaluation to measure interaction effects.
Budgets and equity weights are fixed here:

- Budgets (30-year present value, 2026 MXN): 1, 3 and 6 billion.
- Equity weight for AGEB *i*: w_i = 1 + marg_i / mean(marg), where marg is the
  CONAPO 2020 urban marginalization score, rescaled so that higher means more
  marginalized.
