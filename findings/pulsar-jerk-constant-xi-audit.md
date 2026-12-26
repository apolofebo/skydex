---
id: pulsar-jerk-constant-xi-audit
name: "A Numerical Constant for Pulsar Jerks in Star Clusters, Corrected"
short_description: "A constant used to weigh star cluster centres with pulsars was printed as 3.04; it should be 3.46"
claim: "The constant xi that sets the noise floor for pulsar jerks from passing stars is printed as 3.04 by Prager et al. (2017) and used by Abbate et al. (2018, 2019) and Corongiu et al. (2024). The integral that defines it equals sqrt(2 pi) [1 + ln(2 + sqrt 3) / (2 sqrt 3)] = 3.4596, so the printed value puts the floor 12.1% too low."
claim_type: audit
kind: literature-correction
uat:
  - "Millisecond pulsars"
  - "Globular star clusters"
  - "Stellar dynamics"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-10-03"
viewer: data-plot
identifiers:
  - "Prager et al. 2017 (ApJ 845, 148; arXiv:1612.04395)"
  - "Abbate et al. 2018 (MNRAS 481, 627)"
  - "Abbate et al. 2019 (MNRAS 487, 769)"
  - "Corongiu et al. 2024 (ApJ 972, 198)"
  - "Research note, doi:10.5281/zenodo.25385943"
summary_rows:
  - label: "Printed value"
    value: "3.04"
    dim: "Prager et al. 2017"
  - label: "Correct value"
    value: "3.4596"
    dim: "closed form and quadrature"
  - label: "First simulation"
    value: "3.489 +/- 0.028"
    dim: "never uses the integral"
  - label: "Second simulation"
    value: "3.440 +/- 0.028"
    dim: "separate code and seed"
  - label: "Earlier run, replaced"
    value: "3.574 +/- 0.040"
    dim: "high by chance; see Results"
viewer_data:
  plot:
    mode: scatter
    x_label: "Check (1 = closed form, 2 = quadrature, 3 and 4 = simulations)"
    y_label: "Constant xi"
    y_ref: 3.04
    series:
      - label: "integral evaluated directly"
        color: "#2563eb"
        style: points
        points: [[1, 3.4596], [2, 3.4596]]
      - label: "simulated star fields"
        color: "#ea580c"
        style: points
        points: [[3, 3.489, 0.028], [4, 3.44, 0.028]]
      - label: "printed value, 3.04"
        color: "#94a3b8"
        style: line
        points: [[0.5, 3.04], [4.5, 3.04]]
reproduce:
  command: "python3 findings/code/pulsar-jerk-constant-xi-audit/check_xi.py"
  files:
    - path: findings/code/pulsar-jerk-constant-xi-audit/check_xi.py
      label: "Closed form, quadrature and a new simulation of the star field (needs numpy)"
  repo: "https://doi.org/10.5281/zenodo.25385943"
  data_inputs: "None beyond the published equations (arXiv:1612.04395v1, eq. B7)."
credit:
  observed_by: "No new observations"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Literature audit"
  release: "Prager et al. (2017) and three papers that use its constant"
  usage_rules: "Derived from published values; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (skydex.org/llms.txt) and GitHub code search of macrogrants/skydex, 2026-12-24"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-24)"
    - "OpenAlex screen of 102 works citing Prager et al. 2017 or Abbate et al. 2019 (2026-10-03)"
  result: "No Skydex entry, erratum or later paper found that corrects the constant."
reported_to: "Zenodo doi:10.5281/zenodo.25385943 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Astronomers weigh the centres of star clusters by watching how pulsars there speed up and slow down, after allowing for jostling by nearby stars. One number in the standard formula for that jostling was printed as 3.04, but it works out to 3.46.

## Introduction
A pulsar's jerk, the rate of change of its acceleration, can reveal mass hidden at a cluster's centre. Passing stars also cause jerks, and the size of that background is proportional to the constant xi.

## Methods
We evaluated the defining integral (eq. B7 of arXiv:1612.04395v1) in closed form and by numerical quadrature. Two separately written simulations then summed the jerks from 40,000 random star fields each, without using the integral.

## Results
The closed form and the quadrature both give 3.4596. The simulations give 3.489 +/- 0.028 and 3.440 +/- 0.028, consistent with that value and more than 14 sigma from 3.04. An earlier run of 20,000 star fields, which the second simulation replaced, gave 3.574 +/- 0.040, 2.9 sigma above the closed form. That excess appears to be chance: the same code with new random seeds gives 3.453 +/- 0.005 from a million star fields and 3.473 +/- 0.011 from 240,000 larger ones.

## Discussion
This corrects a constant; it is not a new sky measurement. A floor set too low makes a jerk look slightly more significant than it is. We have not recomputed the published results that use 3.04, and a 12% change is unlikely to alter their main conclusions. Analyses that use the formula should state which value they adopt.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
