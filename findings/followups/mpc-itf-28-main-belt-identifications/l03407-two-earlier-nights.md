---
parent: mpc-itf-28-main-belt-identifications
id: l03407-two-earlier-nights
title: Seven earlier observations may extend L03407 from nine days to 9.78 years
kind: follow-up
author: B. Tossell (@bentossell)
date: '2026-12-24'
summary: Three Pan-STARRS 1 positions from 2017 and four Bok positions from 2021 fit the 16 observations linked by Varun Mathur. The 23-position orbit spans 3,571 days. The proposed longer link awaits MPC assignment.
plot:
  mode: scatter
  x_label: East residual (arcsec)
  y_label: North residual (arcsec)
  series:
  - label: 2017 · Pan-STARRS 1
    color: '#fbbd60'
    style: points
    points:
    - - -0.01888
      - 0.16075
    - - -0.06414
      - 0.09516
    - - 0.11908
      - -0.18077
  - label: 2021 · Bok
    color: '#5bd5cf'
    style: points
    points:
    - - -0.20524
      - -0.09961
    - - 0.12314
      - 0.05511
    - - 0.01376
      - -0.00645
    - - 0.10495
      - -0.0415
  - label: 2026 · Mathur L03407
    color: '#b2a7ff'
    style: points
    points:
    - - -0.09467
      - -0.11662
    - - 0.0677
      - 0.09832
    - - -0.23984
      - 0.07458
    - - -0.0469
      - -0.07894
    - - 0.10153
      - 0.05333
    - - -0.05188
      - -0.03616
    - - -0.09555
      - 0.13643
    - - -0.13071
      - -0.10964
    - - 0.11463
      - 0.03935
    - - 0.16483
      - 0.08374
    - - -0.03147
      - -0.00339
    - - 0.16247
      - 0.15007
    - - -0.00217
      - 0.16742
    - - 0.00581
      - -0.06849
    - - 0.0423
      - -0.28059
    - - -0.02667
      - -0.03297
evidence:
- label: Earlier study
  value: V. Mathur, L03407, October 2026. All 16 original records match.
- label: Added observations
  value: 3 on 2 Jan 2017 and 4 on 29 Oct 2021
- label: Joint orbit
  value: 0.111″ RMS per coordinate across all 23 positions
- label: Date omitted
  value: Maximum error of 0.447″ in 2017 and 0.363″ in 2021
- label: MPC status
  value: Long link submitted on 19 Dec 2026. All 23 were unassigned on 24 Dec.
reproduce:
  command: python3 findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/check.py
  files:
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/summary.csv
    label: Arc lengths, row counts, residuals and assignment status
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/date-omissions.csv
    label: Prediction errors after removing each added UTC date
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/check.py
    label: Verify row counts, residuals and time spans offline
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/positions.csv
    label: Positions and signed residuals, without clipping
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/orbits.json
    label: Fitted states, observatory constants and omission results
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/orbit_check.py
    label: Compute directions and refit with JPL DE440s
  - path: findings/followups/mpc-itf-28-main-belt-identifications/code/l03407-two-earlier-nights/README.md
    label: Sources, assumptions, reproducibility and credits
  data_inputs: MPC Isolated Tracklet File, Mathur Table 1 and machine-readable data, JPL DE440s
---

## Findings

**Two earlier nights may extend L03407 from nine days to 9.78 years.** Three Pan-STARRS 1 observations on 2 January 2017 and four from the Bok telescope on 29 October 2021 fit a single orbit with the 16 October 2026 observations that Varun Mathur linked in [the original study](https://doi.org/10.5281/zenodo.25166572).

I checked all 16 against the [revised deposit](https://doi.org/10.5281/zenodo.25213981). Every original 80-column record matched, and none of the seven older observations occurred in the 385-row source file I checked. The credit for the 2026 grouping belongs to Mathur. My contribution is the proposed link across years. The survey teams made all 23 measurements.

| Positions used | UTC dates | Span |
|---|---:|---:|
| Original October group | 7 | 8.995 days |
| Combined fit | 9 | 3,571.153 days |

The fit uses all 23 positions. The root mean square residual is 0.111 arcsec per coordinate and the largest angular separation is 0.284 arcsec. I then removed the three 2017 observations together and refitted the rest. The largest error on that date was 0.447 arcsec. Reversing the test and removing the four 2021 observations gave a maximum of 0.363 arcsec.

Those tests start near the selected solution, with one of the two earlier dates still present. They test whether the two additions support each other. The October arc alone gives a poor prediction years away, and the search considered multiple possible links. A separate observing season predicted in advance would be the strongest test.

B. Tossell (Parallax) submitted the long link to the Minor Planet Center on 19 December 2026. All 23 observations still showed as unassigned on 24 December. No designation or discovery credit is claimed. Codex assisted with the calculations, checks and preparation of this report.
