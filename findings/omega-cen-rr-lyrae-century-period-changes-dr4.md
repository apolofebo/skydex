---
id: omega-cen-rr-lyrae-century-period-changes-dr4
name: "Period changes of 113 RR Lyrae stars in Omega Centauri"
batch_count: 113
short_description: "A century of timings fails to predict today's pulsation periods for most omega Cen RR Lyrae stars"
claim: "Linear period-change rates measured over about a century for RR Lyrae stars in omega Centauri (Jurcsik et al. 2001) do not predict most Gaia DR4 periods. Of 73 testable stars, 17 agree with the extrapolated rate, 17 with a constant period (two with both) and 41 with neither, at three Gaia period errors; 13 of the 17 that agree also helped to set the reference epoch."
claim_type: measurement
kind: rr-lyrae-period-change-test
uat:
  - "RR Lyrae variable stars"
  - "Stellar pulsations"
  - "Globular star clusters"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 600
  survey: auto
coords:
  ra_deg: 201.697
  dec_deg: -47.479472
identifiers:
  - "NGC 5139"
  - "Jurcsik et al. 2001 (AJ 121, 951)"
  - "Gaia DR4 vari_rrlyrae"
  - "Research note, doi:10.5281/zenodo.25539844"
summary_rows:
  - label: Stars matched
    value: "113 of 125"
    dim: "within 5 arcsec"
  - label: Testable
    value: "73"
    dim: "predicted change above 3 Gaia errors"
  - label: Match neither
    value: "41"
    dim: "rate nor constant period"
  - label: Reference epoch
    value: "1946.1"
    dim: "other estimator gives 1968.8"
viewer_data:
  plot:
    mode: scatter
    x_label: "Predicted period change (1e-5 d)"
    y_label: "Observed change, Gaia DR4 minus century mean (1e-5 d)"
    y_ref: 0
    series:
      - label: "agrees with the published rate (one star, V104, is off the scale)"
        color: "#00856b"
        style: points
        points: [[4.42, 4.48], [0.55, 0.27], [1.2, 1.48], [1.02, 1.26], [1.34, 1.04], [1.25, 1.24], [1.75, 2.15], [-2.84, -2.85], [11.96, 11.85], [0.8, 0.67], [3.53, 2.75], [2.3, 1.09], [-0.08, -0.1], [-2.32, -2.02], [0.29, 0.19], [1.04, 1.34]]
      - label: "agrees with a constant period only"
        color: "#ea580c"
        style: points
        points: [[0.97, 0.34], [8.42, 0.96], [0.66, -0.24], [1.18, -0.19], [0.56, -0.39], [-0.86, -0.07], [-1.32, -0.23], [1.74, -0.37], [-1.82, -0.48], [-0.43, -0.05], [0.51, 0.08], [-0.45, -0.04], [-4.72, -1.58], [1.86, 0.24], [-72.72, -0.44]]
      - label: "agrees with neither"
        color: "#2563eb"
        style: points
        points: [[5.67, 4.26], [1.78, 1.2], [5.32, 2.95], [2.31, 8.49], [-7.91, -8.36], [1.71, 1.16], [-0.3, -0.75], [-1.01, 1.78], [-3.5, -4.35], [6.15, 4.01], [6.32, -2.03], [1.26, 0.85], [-1.37, -2.69], [5.36, 3.05], [1.2, 0.61], [-2.97, -3.66], [0.51, -0.94], [-1.24, 1.61], [17.69, 19.01], [3.83, 1.95], [1.16, 1.64], [4.86, -7.93], [2.04, 1.6], [-1.28, -0.87], [-5.58, 9.39], [-5.58, -17.36], [-0.73, -0.43], [7.73, 31.62], [3.44, -1.06], [12.79, -11.36], [-10.59, -24.29], [9.65, 6.99], [-2.27, -0.98], [-11.98, -7.98], [4.11, -1.44], [9.02, 17.01], [13.31, 3.38], [0.18, 0.3], [-0.59, -0.18], [38.01, 20.27], [-0.92, 0.1]]
      - label: "prediction equals observation"
        color: "#6b7280"
        style: line
        points: [[-25, -25], [32, 32]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-rr-lyrae-century-period-changes-dr4/period_test_113.csv'))); from collections import Counter; print(len(r), Counter(x['agrees_with'] for x in r))\""
  files:
    - path: findings/code/omega-cen-rr-lyrae-century-period-changes-dr4/period_test_113.csv
      label: "Published mean periods and rates (Jurcsik et al. 2001), Gaia DR4 periods, observed and predicted changes and class for the 113 matched stars"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "Jurcsik et al. (2001) Table 6; Clement (2017) catalogue positions; Gaia DR4 vari_rrlyrae in a 0.6 degree cone."
credit:
  observed_by: "ESA Gaia; observatories compiled by Jurcsik et al. (2001)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia DR4"
  release: "Gaia DR4 (2026-12-02)"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (macrogrants/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "Geffert et al. 2023 (1962 Boyden plates of the cluster)"
  result: "No Skydex entry or paper found that tests these rates with Gaia DR4 periods."
reported_to: "Zenodo doi:10.5281/zenodo.25539844 (2026-12-24); no journal submission yet"
---

## Plain-language summary
RR Lyrae stars pulse like clocks, and their periods drift slowly as they age. For most of the stars we could test in the globular cluster Omega Centauri, drift rates measured over the past century do not predict the periods that Gaia measures now.

## Introduction
Jurcsik et al. (2001) published mean periods and linear rates for 125 RR Lyrae stars and described the changes as a mixture of steady and irregular. Gaia DR4 gives independent periods about two decades after that record ends.

## Methods
We matched 113 of the 125 stars to Gaia DR4 RR Lyrae sources within 5 arcsec and compared each Gaia period with the published mean plus rate. The paper gives no reference epoch, so we estimated one from 33 stars with significant rates: 1946.1 +/- 0.65 (formal error). A star is testable if its predicted change exceeds three Gaia period errors.

## Results
Of 73 testable stars, 15 agree with the extrapolated rate only, 15 with a constant period only, two with both and 41 with neither. The star with the largest rate, V104, agrees closely: its period is shorter by 1.44e-3 d, against 1.41e-3 d predicted. Among the 46 testable stars that did not help set the epoch, four agree with extrapolation and 29 with neither.

## Discussion
The result is consistent with the irregular changes that Jurcsik et al. describe, but underestimated Gaia period errors would look similar, and the test does not separate the two. The epoch depends on the estimator (a regression gives 1968.8), and shifting it by 2.2 years leaves 39 to 42 stars in the last class. With a fixed 25-year baseline, 34 of 43 testable stars agree with neither. Timing diagrams for individual stars with stated epochs would remove the common-epoch assumption.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
