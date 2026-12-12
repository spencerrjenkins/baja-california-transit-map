# Model iteration log

This log records every change made to the network or demand model after a validation test (H6) was run. It records what failed, what was changed, the evidence for the change, and what happened. It follows the pre-analysis plan's rule (`PREANALYSIS_PLAN.md` §6): parameters may be corrected only when there is **external evidence** that they are wrong, never to make a validation test pass.

Validation targets (pre-registered):

| Test | Criterion | Source |
|---|---|---|
| H6a | Total-variation distance between the modeled and census commute-time distributions for public transport < 0.10 | Census 2020 long form, Rao–Wu bootstrap |
| H6b | Modeled Corredor Agua Caliente boardings within a factor of 2 of 70,000–73,000/day | IMOS statements, 2025–2026 press |
| H6c | Modeled SITT boardings per km below Agua Caliente's | SITT ridership collapse (164–400/day) |

## Iteration 0: first full run

* Network: every documented general-public pattern. Latent arterials imputed on every named trunk–tertiary arterial in the urbanized area (Scenario U).
* Assignment: all-or-nothing on generalized cost.
* Results: H6a passed (TVD ≈ 0.09); **H6b failed badly (Agua Caliente ≈ 1,600 boardings/day, ratio 0.02)**; H6c passed.
* Diagnosis: the downtown–Agua Caliente corridor still carried the *red-and-black route-taxi* alignment ("El Centro – Pinos"). IMOS bought out or relocated that route when the corridor opened in 2023 (field dossier §3.3). Being faster (20 km/h), it took nearly all corridor riders under all-or-nothing assignment.

## Iteration 1: evidence-based corrections

1. **Retire superseded alignments.** Rule: a route-taxi pattern with ≥ 80% of its length within 150 m of the corridor-bus alignment is reclassified `superseded` (`assumptions.json → superseded_rule`). This affected one pattern, "El Centro – Pinos", which matches the documented removal.
2. **Route-taxi speed 20 → 18 km/h.** The field dossier reports 15–20 km/h at peak for route taxis on shared arterials, and TomTom's 2025 peak mean is 25.5 km/h for *cars*. The old value sat at the top of the range.
3. **Common-lines frequency split** (Chriqui & Robillard 1975). Riders facing several overlapping lines board whichever comes first, so all-or-nothing assignment overstates the fastest line. A mutual-overlap rule was used.

* Results: H6a passed (TVD 0.093); **H6b failed (L 13.5k, U 11.4k; ratio 0.16–0.19)**; H6c passed.

## Iteration 2: specification corrections (not calibration)

1. **One-directional common-lines rule.** Line *j* joins line *i*'s set if ≥ 60% of *i* lies within 150 m of *j*. A short line fully inside a long corridor shares the long line's riders on that section. The mutual rule had excluded exactly that case.
2. **Latent arterial service only where no documented route runs** (midpoint > 150 m from every documented route). Before this change, Scenario U duplicated documented trunk corridors with a fictitious 10-minute service, diverting their riders.
3. **Bug fix:** restricted-eligibility lines (free student buses, Transporte Violeta) are excluded from the routing graph, but the common-lines split was still assigning them a frequency share. They are now ineligible to join common-line sets.

Results (`results/demand_{L,U}.json`):

| Test | Scenario L | Scenario U | Verdict |
|---|---|---|---|
| H6a TVD | 0.093 | 0.093 | **pass** |
| H6b Agua Caliente boardings/day | 19,106 (ratio 0.26) | 19,129 (ratio 0.26) | **fail** |
| H6c SITT vs Agua Caliente boardings/km | SITT lower | SITT lower | **pass** |

Access summary after Iteration 2 (`results/access_summary.json`): jobs within 60 min by transit 216,290 (L) and 216,672 (U); by car 699,608. Share of residents within 5 minutes' walk of a line: 52.7% (L), 75.1% (U).

## Why H6b still fails, and why we stopped iterating

We stopped here because each remaining lever would be calibration without independent evidence:

* **Corridor speed.** The model uses 15 km/h for the Corredor Agua Caliente. The only reported figure is about 16 km/h (field fact TJ154), and a planned express service that "would save up to 20 minutes" confirms the corridor is slow today. A 1 km/h change cannot close a factor-of-four gap. Raising its speed until H6b passes would be curve-fitting.
* **Diagnosed structural causes:**
  1. *Work trips only.* The model assigns home-to-work trips, about half of all transit trips. Agua Caliente runs along the city's main commercial, medical and border-access spine (downtown, Zona Río, hospitals, the Tijuana–San Ysidro crossing), so it disproportionately carries non-work trips that the model does not represent.
  2. *Route-taxi over-assignment.* Modeled boardings go 68% to route taxis, versus about 50% of public trips in the PIMUS 2017 survey (route taxi 12.23% of 24.26% public). The class-level speed and headway parameters cannot capture the corridor's dedicated-lane segments or its card fare discount.
  3. *Boardings per modeled trip = 0.66,* far below the IMOS figure of about 2 per one-way trip. Under all-or-nothing assignment on generalized cost, each additional full fare (MXN 18 ≈ 15 minutes) pushes trips onto long walks or single-seat rides. The real system is more transfer-heavy than the cost model implies, a sign that captive riders tolerate fares the value-of-time conversion treats as prohibitive.

**Consequence for the study:** absolute corridor ridership forecasts are not validated. They are used only to set corridor *type* (bus, bus lane, BRT) and are reported with this caveat. Benefits are computed from changes in generalized cost over the whole OD matrix; H6a shows the matrix matches the census distribution. The forecast-error factor in the appraisal (bus 0.6–1.3, Flyvbjerg 2005) and the L/U mixing absorb part of this uncertainty. This failure is reported in the paper's results and limitations sections.

## Candidate-evaluation corrections (found while inspecting the first evaluation run)

These changes affect the benefit measure used for candidate appraisal, not the validated demand model. They were made after inspecting the first partial run and **before** any appraisal, BCR or portfolio result existed.

1. **Truncation bias.** All-pairs shortest paths stop at a 150-minute cutoff. The first implementation credited a pair that was beyond the cutoff at baseline and within it with the candidate with the full 150 minutes. One corridor (G1-10) received 922,000 minutes/day, mostly from pairs whose real improvement may be a few minutes. The baseline cost of such a pair is only known to be ≥ 150, so the benefit is now the **lower bound** 150 − G₁. For G1-10 under scenario L this moved the benefit from 922k to 626k minutes/day.
2. **First-mile resolution.** Origin–destination costs are computed between tract (AGEB) population-weighted centroids. A feeder that shortens walks from blocks in a coverage gap leaves its tract's centroid unchanged, so the first run scored every G2 feeder at exactly zero. A **block-level first-mile benefit** was added: block residents × their tract's modeled transit trips per resident × walk-time saving to the nearest boarding point. The tract centroid's own saving is subtracted, because it is already inside the OD term, so nothing is counted twice. For G2-01 this gives 7,600 minutes/day.
3. **Common-lines split for candidate boardings.** This is the same frequency-share rule used in the validated base assignment (step 7). It applies only to the ridership used to pick a corridor's type, not to benefits.
