---
id: neptune-16-1
name: Five DECam images suggest a 2024 recovery of trans-Neptunian object 2003 SS422
short_description: Three nights of candidate positions could extend the observation arc by 1,451 days.
claim: Five candidate positions on three nights in 2024 have a radial RMS of 0.17 arcsec from the old predictions. Including them reduces the estimated uncertainty of the barycentric semimajor axis by 17% at 0.20 arcsec per axis per night.
claim_type: recovery
kind: trans-neptunian-dynamics
uat: [Trans-Neptunian objects, Orbital resonances, Celestial mechanics]
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
viewer: solar-orbit
coords: {ra_deg: 34.72680722, dec_deg: -1.38583187, epoch_mjd: 61200.0}
identifiers: ['2003 SS422', 'K03Sg2S']
summary_rows:
- label: After the last catalog point
  value: 1,451 days
  dim: 18 November 2020 to 8 November 2024
- label: Apparent motion
  value: 598 arcsec in nine days
  dim: Both locations visible on the same detector
- label: Orbital size uncertainty
  value: 0.177 to 0.146 au
  dim: Conditional on the stated nightly errors
viewer_data:
  el: {a: 192.8903925, e: 0.7944866, i: 16.80490, node: 151.12621, peri: 207.03086, M0: 2.48499, n: 0.00036791, epoch: 2461200.5}
  obs_jd: 2461200.5
images:
  cutout: findings/assets/neptune-16-1/moving.webp
  cutout_label: Two fixed patches of sky in three DECam exposures. The marks show the predicted positions on 30 October and 8 November. Signal is the response in local noise units.
  crosshair: false
  figure: findings/assets/neptune-16-1/precision.webp
  figure_caption: Five r-band images centered on the old predictions. The numbers below each show the offset from the measured position. The two-night estimate leaves out 3 October.
credit:
  observed_by: DECam program 2024B-388081 at the Blanco 4 m and observers contributing to MPC and JPL
  measured_by: Wentao Li, detector measurements and orbit tests
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: CTIO DECam, Gaia DR3, Minor Planet Center and JPL Solar System Dynamics
  release: NOIRLab InstCal 2024, JPL solution 9, DE440s, MPCORB and OBS80 retrieved in December 2026
  usage_rules: Public archival observations, reference positions and derived data. Credits in recovery/README.md.
known_check:
  date: '2026-12-25'
  sources: [MPC OBS80, JPL SBDB, Skydex, GitHub PRs, OpenAlex, arXiv]
  result: The 50 catalog observations end in 2020. Volk and Malhotra already studied the resonance in 2022 and 2024. Independent recovery priority is unknown.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/neptune-16-1/recovery/replay.py
  data_inputs: Tables and scripts included. Python, NumPy, pandas, REBOUND 4.5.0 and a C++17 compiler. Separate archive rebuild instructions in recovery/README.md.
  files:
    - path: findings/code/neptune-16-1/recovery/DE440.csv
      label: Recovery / DE440.csv
    - path: findings/code/neptune-16-1/recovery/README.md
      label: Recovery / README.md
    - path: findings/code/neptune-16-1/recovery/broad.csv
      label: Recovery / broad.csv
    - path: findings/code/neptune-16-1/recovery/catalog_-0.5_2000000.csv
      label: Recovery / catalog_-0.5_2000000.csv
    - path: findings/code/neptune-16-1/recovery/catalog_0.5_2000000.csv
      label: Recovery / catalog_0.5_2000000.csv
    - path: findings/code/neptune-16-1/recovery/collect.py
      label: Recovery / collect.py
    - path: findings/code/neptune-16-1/recovery/coverage.csv
      label: Recovery / coverage.csv
    - path: findings/code/neptune-16-1/recovery/cutouts.csv
      label: Recovery / cutouts.csv
    - path: findings/code/neptune-16-1/recovery/dynamics.py
      label: Recovery / dynamics.py
    - path: findings/code/neptune-16-1/recovery/elements.csv
      label: Recovery / elements.csv
    - path: findings/code/neptune-16-1/recovery/engine.cpp
      label: Recovery / engine.cpp
    - path: findings/code/neptune-16-1/recovery/extract.py
      label: Recovery / extract.py
    - path: findings/code/neptune-16-1/recovery/fields.csv
      label: Recovery / fields.csv
    - path: findings/code/neptune-16-1/recovery/fixed.csv
      label: Recovery / fixed.csv
    - path: findings/code/neptune-16-1/recovery/frames.py
      label: Recovery / frames.py
    - path: findings/code/neptune-16-1/recovery/geometry.py
      label: Recovery / geometry.py
    - path: findings/code/neptune-16-1/recovery/images.csv
      label: Recovery / images.csv
    - path: findings/code/neptune-16-1/recovery/injection.py
      label: Recovery / injection.py
    - path: findings/code/neptune-16-1/recovery/injections.csv
      label: Recovery / injections.csv
    - path: findings/code/neptune-16-1/recovery/measured.csv
      label: Recovery / measured.csv
    - path: findings/code/neptune-16-1/recovery/mpc.json
      label: Recovery / mpc.json
    - path: findings/code/neptune-16-1/recovery/obscodes.txt
      label: Recovery / obscodes.txt
    - path: findings/code/neptune-16-1/recovery/observations.csv
      label: Recovery / observations.csv
    - path: findings/code/neptune-16-1/recovery/orbit.py
      label: Recovery / orbit.py
    - path: findings/code/neptune-16-1/recovery/plan.md
      label: Recovery / plan.md
    - path: findings/code/neptune-16-1/recovery/planets0.csv
      label: Recovery / planets0.csv
    - path: findings/code/neptune-16-1/recovery/planets1.csv
      label: Recovery / planets1.csv
    - path: findings/code/neptune-16-1/recovery/plates.py
      label: Recovery / plates.py
    - path: findings/code/neptune-16-1/recovery/pointings.csv
      label: Recovery / pointings.csv
    - path: findings/code/neptune-16-1/recovery/propagate.py
      label: Recovery / propagate.py
    - path: findings/code/neptune-16-1/recovery/psf.py
      label: Recovery / psf.py
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240813.tsv
      label: Recovery / refs/c4d_240813.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240822.tsv
      label: Recovery / refs/c4d_240822.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240903.tsv
      label: Recovery / refs/c4d_240903.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240909.tsv
      label: Recovery / refs/c4d_240909.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240912.tsv
      label: Recovery / refs/c4d_240912.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240921.tsv
      label: Recovery / refs/c4d_240921.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240924.tsv
      label: Recovery / refs/c4d_240924.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_240927.tsv
      label: Recovery / refs/c4d_240927.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_241003.tsv
      label: Recovery / refs/c4d_241003.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_241021.tsv
      label: Recovery / refs/c4d_241021.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_241022.tsv
      label: Recovery / refs/c4d_241022.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_241030.tsv
      label: Recovery / refs/c4d_241030.tsv
    - path: findings/code/neptune-16-1/recovery/refs/c4d_241108.tsv
      label: Recovery / refs/c4d_241108.tsv
    - path: findings/code/neptune-16-1/recovery/replay.py
      label: Recovery / replay.py
    - path: findings/code/neptune-16-1/recovery/sbdb.json
      label: Recovery / sbdb.json
    - path: findings/code/neptune-16-1/recovery/scores.csv
      label: Recovery / scores.csv
    - path: findings/code/neptune-16-1/recovery/state_derivatives.csv
      label: Recovery / state_derivatives.csv
    - path: findings/code/neptune-16-1/recovery/states.json
      label: Recovery / states.json
    - path: findings/code/neptune-16-1/recovery/strict.csv
      label: Recovery / strict.csv
    - path: findings/code/neptune-16-1/recovery/strict_-0.5_2000000.csv
      label: Recovery / strict_-0.5_2000000.csv
    - path: findings/code/neptune-16-1/recovery/strict_0.5_2000000.csv
      label: Recovery / strict_0.5_2000000.csv
    - path: findings/code/neptune-16-1/recovery/test_orbits.py
      label: Recovery / test_orbits.py
    - path: findings/code/neptune-16-1/recovery/update.py
      label: Recovery / update.py
    - path: findings/code/neptune-16-1/DE440.csv
      label: DE440.csv
    - path: findings/code/neptune-16-1/README.md
      label: README.md
    - path: findings/code/neptune-16-1/angle.csv
      label: angle.csv
    - path: findings/code/neptune-16-1/elements.csv
      label: elements.csv
    - path: findings/code/neptune-16-1/export_tables.py
      label: export_tables.py
    - path: findings/code/neptune-16-1/figures.py
      label: figures.py
    - path: findings/code/neptune-16-1/grid_0.5.csv
      label: grid_0.5.csv
    - path: findings/code/neptune-16-1/nominal_0.25.csv
      label: nominal_0.25.csv
    - path: findings/code/neptune-16-1/nominal_0.5.csv
      label: nominal_0.5.csv
    - path: findings/code/neptune-16-1/pointings.csv
      label: pointings.csv
    - path: findings/code/neptune-16-1/replay.py
      label: replay.py
    - path: findings/code/neptune-16-1/run_all.sh
      label: run_all.sh
    - path: findings/code/neptune-16-1/sample.py
      label: sample.py
    - path: findings/code/neptune-16-1/screen.csv
      label: screen.csv
    - path: findings/code/neptune-16-1/test_orbits.py
      label: test_orbits.py
---

## Plain-language summary

In October 2024 a faint point appeared where an old orbit put 2003 SS422. Nine days later, the point had disappeared and another appeared nearly ten arcminutes away, right where the orbit predicted.

## Introduction

Neptune circles the Sun about sixteen times for each orbit of 2003 SS422. [Volk and Malhotra](https://arxiv.org/abs/2405.05185) already tested this timing relationship, and our original comparison found that the angle describing it stayed bounded in two catalog simulations over ten million years.

## Methods

I tested 21 images from 44 DECam pointings using positions predicted before inspecting the images. I compared the signal with 2,047 displaced paths, checked both fixed locations on 30 October and 8 November, and added artificial stars to measure position errors. I selected the final shape and signal thresholds after inspecting the data.

## Results

Five measurements on 3 October, 30 October and 8 November lie within 0.31 arcsecond of the predictions. Of 2,047 displaced paths, 17 matched or exceeded the average nightly signal in the red filter and three did so in the longer-wavelength filter. The table shows how the estimated orbit precision changes when each night contributes one position with 0.20 arcsecond error per coordinate.

| Data used | Estimated uncertainty in orbital size |
| --- | ---: |
| JPL catalog orbit | 0.177 au |
| Adding the last two nights | 0.159 au |
| Adding all three nights | 0.146 au |

## Discussion

Before and after adding the three nights, 54 of 64 simulated orbits kept the angle within one turn in each two-million-year direction. Six draws changed classification each way, so the better precision leaves the overall resonance evidence essentially unchanged. Nineteen archive requests failed, four predictions fell off the useful detectors and 3 October lacks a second visit to the same spot here. Another independent position would help check the estimated improvement.

## Corrections

**25 December 2026.** My original literature check missed [Volk and Malhotra (2022)](https://arxiv.org/abs/2208.02248) and [their 2024 chapter, Figure 7.7](https://arxiv.org/abs/2405.05185). They classified 91 of 100 orbits drawn from the same JPL solution as resonant using a different method. This revision credits that work and adds the DECam measurements and uncertainty test.

**26 December 2026.** Specified the candidate recovery dates and the change in observation span.
