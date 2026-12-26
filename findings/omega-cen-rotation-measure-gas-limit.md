---
id: omega-cen-rotation-measure-gas-limit
name: "Faraday-rotation limit on gas around Omega Centauri"
short_description: "Radio sources behind omega Cen show no sign of magnetised gas in the cluster's outskirts"
claim: "The rotation measures of 121 background radio sources within 3 degrees of omega Centauri show no excess toward the cluster: the largest deviation in any region fixed beforehand is 0.89 sigma. The one-sided 95% limit on the excess is 13.96 rad/m^2 (20.3 with a different foreground weighting), or n_e B L < 17.2 cm^-3 uG pc along sight lines 27-70 pc from the centre."
claim_type: null-result
kind: intracluster-gas-limit
uat:
  - "Globular star clusters"
  - "Interstellar magnetic fields"
  - "Extragalactic radio sources"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-20"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 1800
  survey: auto
coords:
  ra_deg: 201.697
  dec_deg: -47.479472
identifiers:
  - "NGC 5139"
  - "RMTable v1.2.0 (Van Eck et al. 2023)"
  - "Research note, doi:10.5281/zenodo.25539840"
summary_rows:
  - label: Background sources
    value: "121"
    dim: "within 3 degrees"
  - label: Largest deviation
    value: "0.89 sigma"
    dim: "regions fixed beforehand"
  - label: Excess limit, 95%
    value: "13.96 rad/m^2"
    dim: "20.3 with other weighting"
  - label: Inner sight lines
    value: "27-70 pc"
    dim: "from the centre; not the core"
viewer_data:
  plot:
    mode: scatter
    x_label: "Distance from cluster centre (degrees)"
    y_label: "Rotation measure minus Galactic foreground (rad/m^2)"
    y_ref: 0
    series:
      - label: "inner region, 7 sources within 0.75 degrees"
        color: "#ea580c"
        style: points
        points: [[0.734, -0.4, 6.8], [0.569, -2.2, 11.6], [0.648, -3.3, 13.6], [0.28, 3.4, 20.6], [0.32, -1.1, 20.6], [0.416, -13.6, 23.6], [0.547, 23.1, 31.2]]
      - label: "other background sources"
        color: "#2563eb"
        style: points
        points: [[2.303, 2.6, 10.0], [2.629, -17.1, 19.7], [2.68, -1.7, 21.4], [2.856, 1.2, 21.3], [1.064, 0.2, 2.4], [1.452, 4.3, 16.7], [2.901, 12.2, 5.8], [2.832, -2.8, 5.9], [1.451, -1.3, 5.2], [2.785, -2.1, 5.0], [1.171, -5.4, 5.7], [2.171, -0.2, 13.0], [1.133, -0.4, 5.8], [2.797, 0.9, 5.3], [2.557, -1.9, 8.7], [1.42, -0.6, 9.3], [0.898, 10.3, 14.9], [0.819, -5.5, 11.6], [0.923, -2.4, 5.6], [1.671, 0.6, 14.0], [1.263, 10.5, 13.4], [1.909, -4.1, 16.1], [2.419, 14.1, 19.9], [1.866, 2.1, 17.2], [1.97, -3.2, 14.4], [0.832, 2.3, 11.9], [1.518, 4.1, 11.6], [2.116, -2.9, 16.9], [2.924, -0.4, 13.1], [1.455, 1.5, 10.8], [2.744, -0.1, 7.7], [2.016, 2.6, 20.5], [0.96, -2.0, 9.9], [2.784, -6.4, 18.1], [1.083, 45.1, 15.6], [1.423, 22.4, 14.6], [1.658, 5.5, 14.3], [2.012, -6.1, 13.2], [1.924, 10.0, 17.7], [2.541, -13.4, 23.0], [2.649, -3.7, 14.7], [2.878, 0.4, 21.1], [1.258, -19.8, 16.8], [1.485, -20.8, 14.0], [2.597, 2.3, 21.4], [2.768, 15.7, 20.8], [1.716, 4.3, 16.2], [1.609, -37.9, 14.2], [1.906, -1.9, 17.4], [2.254, 39.5, 19.7], [1.52, 16.5, 16.5], [1.292, -22.3, 13.1], [1.385, -23.1, 18.3], [2.778, -4.4, 19.7], [1.859, -3.1, 24.3], [1.699, 17.6, 18.0], [2.004, 9.6, 22.3], [2.887, -13.0, 27.0], [2.134, 5.4, 22.9], [2.02, -33.1, 21.4], [1.36, -7.4, 15.6], [1.381, -20.6, 18.0], [1.552, 7.7, 19.1], [2.022, 7.5, 24.9], [2.847, -23.5, 17.2], [2.943, -2.0, 18.1], [1.813, 17.3, 20.0], [1.817, -6.2, 19.1], [1.928, 48.6, 20.1], [2.811, 9.9, 23.2], [0.866, -36.4, 16.0], [1.846, -10.3, 18.7], [1.02, 12.9, 11.5], [1.5, -15.8, 24.2], [1.652, 28.3, 19.0], [1.593, -16.8, 21.9], [0.846, -7.8, 19.4], [2.216, -21.7, 24.7], [2.957, -2.2, 19.5], [1.157, 4.8, 15.5], [1.076, -14.5, 20.5], [1.526, -45.5, 19.9], [2.112, -36.3, 25.4], [2.102, 17.2, 22.8], [1.76, 17.1, 23.2], [2.265, -0.5, 21.6], [1.793, -15.4, 24.9], [2.027, -1.1, 20.4], [2.44, -6.2, 24.8], [2.625, -12.0, 21.8], [1.214, -6.6, 24.7], [1.601, 24.1, 19.9], [1.303, -20.8, 24.1], [2.086, 11.1, 27.2], [1.381, 6.5, 25.0], [1.892, -27.4, 19.1], [1.127, 46.7, 32.9], [2.501, -9.4, 25.3], [2.179, -30.7, 26.6], [0.883, 19.6, 13.7], [0.857, -4.9, 25.1], [1.215, -9.2, 23.1], [1.229, -13.6, 30.4], [2.895, -64.0, 22.6], [0.787, -14.5, 16.5], [1.948, -16.8, 25.8], [1.358, -39.7, 23.6], [2.292, 9.8, 24.6], [1.949, 4.6, 24.3], [1.245, 7.7, 19.1], [0.768, -15.0, 18.7], [1.203, 17.0, 25.4], [1.093, 29.0, 21.5], [2.595, 95.7, 22.8]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-rotation-measure-gas-limit/rm_sources_121.csv'))); f=lambda c: sum(float(x['residual'])/float(x['residual_err'])**2 for x in c)/sum(1/float(x['residual_err'])**2 for x in c); a=[x for x in r if float(x['sep_deg'])<=0.75]; b=[x for x in r if 'OFF' in x['regions'].split('|')]; print(len(r), len(a), len(b), round(f(a)-f(b),2), 'rad/m2, inner region minus annulus')\""
  files:
    - path: findings/code/omega-cen-rotation-measure-gas-limit/rm_sources_121.csv
      label: "Rotation measures, foreground values, residuals, regions and impact parameters of the 121 sources"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "RMTable v1.2.0 (Feain et al. 2009 and Schnitzeler et al. 2019 rows); Hutschenreuter et al. (2022) Galactic Faraday sky."
credit:
  observed_by: "ATCA surveys of Feain et al. (2009) and Schnitzeler et al. (2019)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "RMTable v1.2.0"
  release: "Van Eck et al. 2023 compilation"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (macrogrants/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "Abbate et al. 2018, 2020, 2023; Zhang et al. 2025; Dai et al. 2023 (pulsar-based gas and field studies)"
  result: "No Skydex entry or paper found that uses background rotation measures to limit gas in omega Centauri."
reported_to: "Zenodo doi:10.5281/zenodo.25539840 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Gas that is both ionised and magnetised twists the polarisation of radio light passing through it. Light from 121 background radio sources shows no extra twist near the globular cluster Omega Centauri, which limits how much such gas its outskirts can hold.

## Introduction
Stars in a globular cluster should shed gas, but gas between the stars has been measured in only a few clusters, mostly with pulsars inside them. Background radio sources give a second probe, sensitive to the product of electron density, magnetic field and path length.

## Methods
We took 121 sources within 3 degrees from RMTable v1.2.0 and subtracted the Galactic foreground, using a published Faraday-sky map and, separately, a fitted plane. The regions were fixed before any residual was examined: an inner region of 0.75 degrees (7 sources), a secondary one of 1 degree and a wedge behind the cluster's motion. Each was compared with an outer annulus by bootstrap and permutation.

## Results
The inner region differs from the annulus by -0.73 +/- 5.01 rad/m^2 against the map and -1.08 +/- 8.49 against the plane. The 95% limit of 13.96 rad/m^2 gives n_e < 0.034 cm^-3 for an assumed 100 pc path and 5 uG field, and n_e < 1.72 cm^-3 for 10 pc and 1 uG.

## Discussion
Neither the field nor the path length is measured here, so a density limit depends on what is assumed for both. The innermost sight lines pass 27-70 pc from the centre, so the result says nothing about gas near a central black hole. With a different weighting of the fitted plane the limit rises to 20.3 rad/m^2 and the largest deviation to 1.9 sigma, with negative sign. The control for the wake wedge had only one source, which weakens that test. A denser grid of polarised sources from ASKAP or MeerKAT would tighten the limit.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
