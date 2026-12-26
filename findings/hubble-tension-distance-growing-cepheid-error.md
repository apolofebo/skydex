---
id: hubble-tension-distance-growing-cepheid-error
name: "Distance-growing Cepheid error and the Hubble tension"
short_description: "A Cepheid error that grows with distance is unlikely to explain the whole Hubble tension"
claim: "Adding one distance-dependent Cepheid error term to the public SH0ES system, with its full covariance matrix, shows that supernovae and anchors alone exclude growth as d^2 as the whole Hubble tension (P = 0.004) but allow exponents of about 0.1 to 1.9. TRGB distances to 19 hosts exclude a uniform step and every law tried except growth near d^0.5 (P = 0.012); adding JAGB distances excludes that too (P = 0.002), an exclusion that fails without SN 2007af."
claim_type: null-result
kind: hubble-constant-systematics-test
uat:
  - "Hubble constant"
  - "Cepheid distance"
  - "Distance measure"
  - "Red giant tip"
moving: false
hunt: resolve-hubble-tension
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-22"
viewer: data-plot
identifiers:
  - "SH0ES R22 data release (Riess et al. 2022)"
  - "SN 2007af / NGC 5584"
  - "Research note, doi:10.5281/zenodo.25539860"
summary_rows:
  - label: Offset to explain
    value: "0.175 mag"
    dim: "73.04 against 67.4 km/s/Mpc"
  - label: Growth as d^2
    value: "P = 0.004"
    dim: "supernovae and anchors alone"
  - label: Growth as d^0.5
    value: "P = 0.012"
    dim: "with TRGB; 0.002 with JAGB"
  - label: H0, error as d left free
    value: "71.8 +/- 1.4"
    dim: "with TRGB; 70.0 +/- 1.9 without"
viewer_data:
  plot:
    mode: scatter
    x_label: "Growth exponent (0 means log d on every rung)"
    y_label: "log10 of P, error supplies the whole tension"
    y_ref: -2.301
    series:
      - label: "supernovae and anchors"
        color: "#2563eb"
        style: points
        points: [[0, -2.603], [0.5, -0.697], [1, -0.777], [2, -2.37]]
      - label: "with TRGB, 19 hosts"
        color: "#ea580c"
        style: points
        points: [[0, -3.166], [0.5, -1.904], [1, -2.522], [2, -4.045]]
      - label: "with TRGB and JAGB"
        color: "#00856b"
        style: points
        points: [[0, -3.532], [0.5, -2.809], [1, -3.556], [2, -4.756]]
      - label: "exclusion line, P = 0.005"
        color: "#6b7280"
        style: line
        points: [[0, -2.301], [2, -2.301]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/hubble-tension-distance-growing-cepheid-error/growth_laws.csv'))); [print(x['data'], '|', x['error_grows_as'], x['s'], x['H0'], x['P']) for x in r]\""
  files:
    - path: findings/code/hubble-tension-distance-growing-cepheid-error/growth_laws.csv
      label: "Fraction of the tension supplied, H0 and P for each growth law and data set"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "SH0ES data release (PantheonPlusSH0ES/DataRelease on GitHub): linear system, covariance matrix and host distance table. Scripts are in the Zenodo record."
credit:
  observed_by: "SH0ES (HST, JWST); CCHP (HST, JWST)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "SH0ES R22 with TRGB and JAGB host distances"
  release: "Public SH0ES data release"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (macrogrants/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "The 13 Skydex entries of the hunt resolve-hubble-tension"
    - "Riess et al. 2024 (two papers) and 2025; Freedman et al. 2025; arXiv:2612.25044"
  result: "Riess et al. (2024) already reject a distance-dependent Cepheid bias of the needed size at about 7 sigma, by a different comparison. New here is the test of a family of growth laws one at a time, including supernovae and anchors. None of the 13 Skydex hunt entries tests an error that grows with distance; the closest, snia-host-models-hubble-tension-audit, concerns supernova hosts. A December 2026 Zenodo preprint (doi:10.5281/zenodo.25246955) proposes a Cepheid bias that depends on the host's environment, a different idea."
reported_to: "Zenodo doi:10.5281/zenodo.25539860 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Measurements of the universe's expansion based on pulsating stars and supernovae come out faster than the early universe predicts. We asked whether an error that slowly grows with distance could be to blame, and public data disfavour that for nearly every form of growth we tried.

## Introduction
The gap between 73.04 (Riess et al. 2022) and 67.4 km/s/Mpc (Planck) equals 0.175 mag in distance modulus. If Cepheid distances cause it, the average error is fixed, and any stated growth with distance also fixes how supernova luminosity must drift and how far the geometric anchors must disagree.

## Methods
We added one term, growing as a chosen power of distance, to the public SH0ES linear system and refitted it with the full covariance matrix. We then added distances from the tip of the red giant branch (TRGB, 19 hosts) and carbon-rich giants (JAGB, 11 hosts). A law is excluded as the whole cause if P < 0.005; simulated data with and without the error returned the input to within 0.02 of the full effect.

## Results
Supernovae and anchors alone leave exponents of about 0.1 to 1.9 open. With an error growing as distance left free, H0 is 70.0 +/- 1.9 from those data and 71.8 +/- 1.4 with TRGB. TRGB distances exclude a uniform step (P = 0.0008) and every tabulated law except d^0.5, and JAGB distances exclude that as well.

## Discussion
Several exclusions rest on one supernova: without SN 2007af, five of them fail, including the last (P = 0.008), although the step stays excluded. With distances from the CCHP group alone, moderate growth survives (P = 0.005 to 0.04). An error in the supernova rung, an error shared by Cepheids and giant stars, or a mixture of small errors would escape the test. The note has not been peer reviewed and no expert in the field has checked it. More TRGB and JAGB distances to supernova hosts would test the slow-growth laws directly.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
