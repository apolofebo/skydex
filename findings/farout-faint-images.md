---
id: farout-faint-images
name: Two faint signals fall short of a secure recovery of Farout (2018 VG18)
short_description: Neither DECam image passes the original detection tests for this trans-Neptunian object.
claim: Of 12,394 shifted paths, two match the signals at both predicted positions of 2018 VG18, but 321 match their mean. Neither frame passes the original image tests. This exploratory audit supplies no new astrometry.
claim_type: catalog audit
kind: trans-neptunian imaging audit
uat: [Trans-Neptunian objects, Astrometry, Orbit determination]
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
viewer: figure
coords: {ra_deg: 72.75150065, dec_deg: 18.54755212, epoch_mjd: 60338.103913}
identifiers: ['2018 VG18', 'K18V18G', Farout]
summary_rows:
- label: DECam observations
  value: February 2019 and January 2024
  dim: Two separate fields
- label: Shifted paths matching both nights
  value: 2 of 12,394
  dim: Compared at fixed positions
- label: Shifted paths matching the mean
  value: 321 of 12,394
  dim: A single bright source can raise the mean
images:
  cutout: findings/assets/farout-faint-images/fields.webp
  cutout_label: DECam above and prior Pan-STARRS fields below. The circles mark predicted positions. The two columns show different parts of the sky.
  crosshair: false
  fov_arcsec: 16.043
  figure: findings/assets/farout-faint-images/ranks.webp
  figure_caption: The gold point marks the pair of target scores. The green line marks equal means. Axes are clipped for display.
credit:
  observed_by: Original DECam observers in programs 2015A-0397, 2016B-0301, 2018B-0122 and 2019A-0305, Pan-STARRS and MPC contributors
  measured_by: Wentao Li with AI assistance for the measurement comparison
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Blanco DECam, Pan-STARRS, Gaia and MPC
  release: NOIRLab InstCal, Pan-STARRS DR1 and DR2, Gaia DR3, MPC OBS80
  usage_rules: Public archive data and derived cutouts. Original observations credited in the source tables.
known_check:
  date: '2026-12-25'
  sources: [MPC, JPL SBDB, SkyBoT, JPL Horizons, Gaia, Pan-STARRS, Skydex, arXiv, OpenAlex, Zenodo]
  result: Sheppard, Tholen and Trujillo discovered Farout. The MPC and JPL list 34 observations through January 2020. The 2019 image is between recorded dates. Both SkyBoT queries identify Farout. The comparison is exploratory with no claim to priority.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/farout-faint-images/replay.py
  data_inputs: Six score tables per fit, astrometry, observer geometry and sky patches. Requires NumPy, SciPy, pandas and a C++17 compiler.
  files:
    - path: findings/code/farout-faint-images/README.md
      label: README.md
    - path: findings/code/farout-faint-images/c4d_150311_005752-holdout.csv
      label: c4d_150311_005752-holdout.csv
    - path: findings/code/farout-faint-images/c4d_150311_005752-stamp.csv
      label: c4d_150311_005752-stamp.csv
    - path: findings/code/farout-faint-images/c4d_150311_005752.csv
      label: c4d_150311_005752.csv
    - path: findings/code/farout-faint-images/c4d_150311_010049-holdout.csv
      label: c4d_150311_010049-holdout.csv
    - path: findings/code/farout-faint-images/c4d_150311_010049-stamp.csv
      label: c4d_150311_010049-stamp.csv
    - path: findings/code/farout-faint-images/c4d_150311_010049.csv
      label: c4d_150311_010049.csv
    - path: findings/code/farout-faint-images/c4d_170116_044030-holdout.csv
      label: c4d_170116_044030-holdout.csv
    - path: findings/code/farout-faint-images/c4d_170116_044030-stamp.csv
      label: c4d_170116_044030-stamp.csv
    - path: findings/code/farout-faint-images/c4d_170116_044030.csv
      label: c4d_170116_044030.csv
    - path: findings/code/farout-faint-images/c4d_170116_044325-holdout.csv
      label: c4d_170116_044325-holdout.csv
    - path: findings/code/farout-faint-images/c4d_170116_044325-stamp.csv
      label: c4d_170116_044325-stamp.csv
    - path: findings/code/farout-faint-images/c4d_170116_044325.csv
      label: c4d_170116_044325.csv
    - path: findings/code/farout-faint-images/c4d_190202_022318-holdout.csv
      label: c4d_190202_022318-holdout.csv
    - path: findings/code/farout-faint-images/c4d_190202_022318-ps1.csv
      label: c4d_190202_022318-ps1.csv
    - path: findings/code/farout-faint-images/c4d_190202_022318-skybot.txt
      label: c4d_190202_022318-skybot.txt
    - path: findings/code/farout-faint-images/c4d_190202_022318-stamp.csv
      label: c4d_190202_022318-stamp.csv
    - path: findings/code/farout-faint-images/c4d_190202_022318.csv
      label: c4d_190202_022318.csv
    - path: findings/code/farout-faint-images/c4d_240129_022853-holdout.csv
      label: c4d_240129_022853-holdout.csv
    - path: findings/code/farout-faint-images/c4d_240129_022853-ps1.csv
      label: c4d_240129_022853-ps1.csv
    - path: findings/code/farout-faint-images/c4d_240129_022853-skybot.txt
      label: c4d_240129_022853-skybot.txt
    - path: findings/code/farout-faint-images/c4d_240129_022853-stamp.csv
      label: c4d_240129_022853-stamp.csv
    - path: findings/code/farout-faint-images/c4d_240129_022853.csv
      label: c4d_240129_022853.csv
    - path: findings/code/farout-faint-images/diagnostic.py
      label: diagnostic.py
    - path: findings/code/farout-faint-images/engine.cpp
      label: engine.cpp
    - path: findings/code/farout-faint-images/frames.py
      label: frames.py
    - path: findings/code/farout-faint-images/inputs.csv
      label: inputs.csv
    - path: findings/code/farout-faint-images/obs80.txt
      label: obs80.txt
    - path: findings/code/farout-faint-images/observations.csv
      label: observations.csv
    - path: findings/code/farout-faint-images/orbit.py
      label: orbit.py
    - path: findings/code/farout-faint-images/plan.md
      label: plan.md
    - path: findings/code/farout-faint-images/planets0.csv
      label: planets0.csv
    - path: findings/code/farout-faint-images/planets1.csv
      label: planets1.csv
    - path: findings/code/farout-faint-images/ps1.py
      label: ps1.py
    - path: findings/code/farout-faint-images/psf.py
      label: psf.py
    - path: findings/code/farout-faint-images/refs/c4d_150311.tsv
      label: c4d_150311.tsv
    - path: findings/code/farout-faint-images/refs/c4d_170116.tsv
      label: c4d_170116.tsv
    - path: findings/code/farout-faint-images/refs/c4d_190202.tsv
      label: c4d_190202.tsv
    - path: findings/code/farout-faint-images/refs/c4d_240129.tsv
      label: c4d_240129.tsv
    - path: findings/code/farout-faint-images/replay.py
      label: replay.py
    - path: findings/code/farout-faint-images/sbdb.json
      label: sbdb.json
    - path: findings/code/farout-faint-images/states.json
      label: states.json
    - path: findings/code/farout-faint-images/visual.py
      label: visual.py
---

## Plain-language summary

A telescope can record a little extra light where a distant body should be. Two such hints look unusual together. How unusual depends on whether one bright night can compensate for a faint one.

## Introduction

The known object 2018 VG18, nicknamed Farout, was nearly 124 times farther from the Sun than Earth during both observations. We tested an image taken on February 2, 2019 and another on January 29, 2024. Only the second falls beyond the published orbit record.

## Methods

We fit an orbit to the 34 MPC measurements. In each image we used nearby stars to measure how much light had the expected shape at the predicted position. We repeated the measurement after shifting the path in the same direction and by the same angle in both images.

## Results

![The two fields and earlier Pan-STARRS images of the same positions.](findings/assets/farout-faint-images/fields.webp)

The signals were 2.69 and 2.75 times the local scatter above the median. Hundreds of displaced positions scored higher on each individual night. Few did well on both.

| Prediction | Paths tested | Match both scores | Match the mean |
|---|---:|---:|---:|
| All earlier observations | 12,394 | 2 | 321 |
| Exclude earlier DECam observations | 12,411 | 2 | 297 |

The 2024 prediction moves 0.49″ when we exclude the older DECam data. In that test four paths reach the lower of the two scores on both nights. Two reach each night’s own threshold.

![Scores for the same displaced paths on the two nights.](findings/assets/farout-faint-images/ranks.webp)

## Discussion

We compared these rules after inspecting the images. The paths overlap, so the counts cannot establish a discovery probability. The initial criteria also rejected four images already represented in the orbit record. Earlier Pan-STARRS images show no clear bright source at either prediction but cannot rule out faint background objects. Deeper imaging on an independent night is needed before using a 2024 position.

## Corrections

2026-12-26 — Added the designation and made the inconclusive recovery explicit.
