---
id: cneos-22-two-glm-pulses
name: The apparent drift of light from fireball CNEOS-22 depends on how the data are weighted
short_description: Both GOES cameras show a northward drift with equal weights and a southward drift when brighter pulses count more.
claim: For CNEOS-22, equal weights give northward latitude trends in both GOES lightning mappers. Weighting by recorded energy reverses both trends. None of 18 comparison events shows this two-camera reversal.
claim_type: catalog audit
kind: catalog audit
uat: ["Bolides", "Meteors"]
moving: false
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
viewer: figure
viewer_data: {}
images:
  cutout: findings/assets/cneos-22-two-glm-pulses/pixels.webp
  cutout_label: GOES-16 and GOES-17 · GLM event centers · 28 July 2022
  scale_label: 0.10° grid · separate fields
  crosshair: false
  figure: findings/assets/cneos-22-two-glm-pulses/tracks.webp
  figure_caption: Each point is a group of lit pixels. The shaded strip marks a time when both cameras saw light in two places.
reproduce:
  command: cd findings/code/cneos-22-two-glm-pulses && python3 -B check.py && python3 -B rates.py && python3 -B orbits.py && python3 -B projected.py && python3 -B plot.py
  files:
  - path: findings/code/cneos-22-two-glm-pulses/README.md
    label: README.md
  - path: findings/code/cneos-22-two-glm-pulses/attachments.csv
    label: attachments.csv
  - path: findings/code/cneos-22-two-glm-pulses/catalogue.py
    label: catalogue.py
  - path: findings/code/cneos-22-two-glm-pulses/check.py
    label: check.py
  - path: findings/code/cneos-22-two-glm-pulses/control_plan.md
    label: control_plan.md
  - path: findings/code/cneos-22-two-glm-pulses/controls.csv
    label: controls.csv
  - path: findings/code/cneos-22-two-glm-pulses/coverage.csv
    label: coverage.csv
  - path: findings/code/cneos-22-two-glm-pulses/detail.py
    label: detail.py
  - path: findings/code/cneos-22-two-glm-pulses/endpoint_plan.md
    label: endpoint_plan.md
  - path: findings/code/cneos-22-two-glm-pulses/extract.py
    label: extract.py
  - path: findings/code/cneos-22-two-glm-pulses/manifest.csv
    label: manifest.csv
  - path: findings/code/cneos-22-two-glm-pulses/moments.csv
    label: moments.csv
  - path: findings/code/cneos-22-two-glm-pulses/orbits.py
    label: orbits.py
  - path: findings/code/cneos-22-two-glm-pulses/pairs.json
    label: pairs.json
  - path: findings/code/cneos-22-two-glm-pulses/pixels.csv
    label: pixels.csv
  - path: findings/code/cneos-22-two-glm-pulses/plan.md
    label: plan.md
  - path: findings/code/cneos-22-two-glm-pulses/plot.py
    label: plot.py
  - path: findings/code/cneos-22-two-glm-pulses/projected.py
    label: projected.py
  - path: findings/code/cneos-22-two-glm-pulses/rates.csv
    label: rates.csv
  - path: findings/code/cneos-22-two-glm-pulses/rates.py
    label: rates.py
  - path: findings/code/cneos-22-two-glm-pulses/reader.py
    label: reader.py
  - path: findings/code/cneos-22-two-glm-pulses/requirements.txt
    label: requirements.txt
  - path: findings/code/cneos-22-two-glm-pulses/states.csv
    label: states.csv
  - path: findings/code/cneos-22-two-glm-pulses/target.csv
    label: target.csv
  - path: findings/code/cneos-22-two-glm-pulses/trim.csv
    label: trim.csv
  repo: null
  data_inputs: NOAA GOES GLM Level 2 events and groups, NASA Ames GLM bolide archive and NASA JPL CNEOS fireball API. URLs and hashes in manifest.csv, attachments.csv and README.md.
credit:
  observed_by: NOAA GOES-16 and GOES-17 and US Government sensors. Control data also from GOES-18 and GOES-19.
  measured_by: NOAA GOES-R program, NASA Ames GLM bolide team and NASA JPL CNEOS. Reanalysis by Wentao Li.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: NOAA GOES Geostationary Lightning Mapper and NASA JPL CNEOS
  release: GLM L2 LCFA and public fireball data accessed 25 December 2026
  usage_rules: Public NOAA GOES and NASA data. Derived measurements, plots and source links included.
known_check:
  date: '2026-12-25'
  sources:
    - NASA Ames GLM event 62f03736f0bb2870769b3011 and NASA JPL CNEOS 2022-07-28 01:36:07 UTC
    - Cloete and Loeb 2602.08956, Duran and Loeb 2609.06745, Smith et al. 2106.09189 and Ozerov et al. 2311.02776
    - Skydex index, arXiv, OpenAlex, Crossref and Zenodo
  result: The fireball, both GLM records and the interstellar hypothesis were public. I found no earlier report of this pair of slope reversals in the sources checked. Priority is uncertain.
reported_to: not yet
---

## Plain-language summary

Which way did the fireball move? Two satellites saw a bright patch of light drift south and a much fainter patch persist to its north. Giving each recorded group of lit pixels an equal vote makes the light appear to move north. Giving brighter groups more weight makes it appear to move south. Both cameras give this result.

## Introduction

The fireball appeared over the Pacific on 28 July 2022. [Cloete and Loeb](https://arxiv.org/abs/2602.08956) proposed that it came from outside the Solar System. [Duran and Loeb](https://arxiv.org/abs/2609.06745) examined the reliability of fireball velocities. I wanted to know what the two Geostationary Lightning Mappers could independently tell us about the direction of motion.

## Methods

I matched 360 complete [JPL fireball states](https://ssd-api.jpl.nasa.gov/fireball.api?vel-comp=true) against 11,611 entries in the [NASA GLM archive](https://neo-bolide.ndc.nasa.gov/). Twenty events had two views lasting at least 0.30 seconds each. One lacked an accessible NOAA file.

I recovered all 1,204 CNEOS-22 groups in the NASA event files from NOAA Level 2 data. For each satellite I fitted latitude against time twice, using equal weights and then weighting by group energy. I chose this comparison after seeing the split.

## Results

| Camera | Equal weights | Energy weights | Energy north of 5.75° S |
| --- | ---: | ---: | ---: |
| GOES-16 | +0.143°/s | −0.071°/s | 0.526% |
| GOES-17 | +0.168°/s | −0.060°/s | 1.055% |

The signs held when I dropped flagged groups and when I omitted each 50, 100 or 200 millisecond block in turn. No other event in the 19 complete pairs reversed in both views. The sample is small and selected.

Both cameras recorded separated groups near 01:36:08.423 UTC. A similar split occurred in one comparison event. Time shifts also produced some apparent coincidences.

## Discussion

Only the energy-weighted fits agree in direction with the southward latitude change expected from the JPL velocity vector. The detectors place light on an assumed lightning surface. A few detector rows, scattering, nearby lightning or instrument effects could explain the pattern.

The animation maps measured pixel centers. It opens with the full event and then steps through 80 millisecond intervals. These data cannot establish a second body, a speed or an interstellar origin.

## Corrections

2026-12-26 — Specified which weighting choice reverses the apparent motion of the light.
