---
parent: four-bright-rubin-kbo-decam-recoveries
id: md350-six-years
title: Five earlier dates could extend the record of 2025 MD350 from 78 days to 6.27 years
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Five DECam positions from 2019, 2021 and 2024 predict 31 Rubin positions to 0.148″ radial RMS. The earliest point falls 0.21″ from a forecast made before measuring that detector. It is the only accepted date in 2019.
evidence:
- label: Candidate positions
  value: Five of 26 DECam images across 14 nights
- label: Testing June 2019
  value: Four of 432 displaced positions pass with at least the observed score
- label: Without 2019
  value: The remaining four DECam positions miss Rubin by 3.67″ RMS
images:
  cutout: findings/followups/four-bright-rubin-kbo-decam-recoveries/assets/md350-six-years/first.webp
  cutout_label: The ring marks the prediction for 2 June 2019. A DECam g exposure alternates with an earlier Pan-STARRS g stack of the same 13.4″ field. Stretches differ. North is up and east is left.
  crosshair: false
  figure: findings/followups/four-bright-rubin-kbo-decam-recoveries/assets/md350-six-years/second.webp
  figure_caption: Five DECam fields at the predicted positions. The bars show each position error after refitting the orbit without that date, on a common scale from 0 to 0.25″.
reproduce:
  command: python3 -B findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/replay.py
  data_inputs: Run the offline fit with Python, NumPy, pandas, SciPy and C++17. The README describes how to retrieve the public images and Gaia calibration data.
  files:
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/2025MD350-jpl.json
    label: 2025MD350-jpl.json
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/2025MD350-open.json
    label: 2025MD350-open.json
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/2025MD350-zenodo.json
    label: 2025MD350-zenodo.json
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/2025MD350.mpc
    label: 2025MD350.mpc
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/DE440.csv
    label: DE440.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/README.md
    label: README.md
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/archive.py
    label: archive.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/check_pixels.py
    label: check_pixels.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/complete.csv
    label: complete.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/coverage.csv
    label: coverage.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/diff.csv
    label: diff.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/diff.py
    label: diff.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/dynamics.py
    label: dynamics.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/engine.cpp
    label: engine.cpp
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/excluded_initial.csv
    label: excluded_initial.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/fits.csv
    label: fits.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/freeze_update.txt
    label: freeze_update.txt
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/frozen.csv
    label: frozen.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/geom.py
    label: geom.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/june2019_null.csv
    label: june2019_null.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/june_ps1.csv
    label: june_ps1.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/knots0.csv
    label: knots0.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/knots1.csv
    label: knots1.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/knots2.csv
    label: knots2.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/mpc.csv
    label: mpc.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/null.py
    label: null.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/obscodes.txt
    label: obscodes.txt
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/p2.csv
    label: p2.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/panstarrs.csv
    label: panstarrs.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/pixels.py
    label: pixels.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/plan.txt
    label: plan.txt
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/ps2019.csv
    label: ps2019.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/psband.csv
    label: psband.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/pscheck.py
    label: pscheck.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/psf.py
    label: psf.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/psfinal.csv
    label: psfinal.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/replay.py
    label: replay.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/rubin.csv
    label: rubin.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/scans.csv
    label: scans.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/seed.py
    label: seed.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/seeds_test.py
    label: seeds_test.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/stamps.csv
    label: stamps.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/starts.csv
    label: starts.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/training.csv
    label: training.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/translated.csv
    label: translated.csv
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/uncertainty.py
    label: uncertainty.py
  - path: findings/followups/four-bright-rubin-kbo-decam-recoveries/code/md350-six-years/visual.py
    label: visual.py
---

## Revisiting a target left out of the survey

Nikhil Vinay Sharma listed **2025 MD350** among seven targets without a convincing earlier orbit. The similarly named 2025 MB350 was one of the original four successes. MD350 already has a designation and 31 Rubin measurements. Its size remains unknown.

I searched public [DECam images](https://astroarchive.noirlab.edu/) around positions compatible with the Rubin record. A 2022 source also appears in earlier Pan-STARRS images, so I rejected that path. Another solution linked two nights in August 2024 and two in July 2021. Those points were selected during exploration.

## Testing the forecast

I fixed a prediction from those four positions and the Rubin data before receiving the detector for 2 June 2019. A point in the 90-second exposure lies 0.21″ away. Sixteen of 432 nearby locations had at least as high a brightness score. Four of those also passed the position and shape tests. These comparisons share pixels and exclude the earlier search trials.

With the June 2019 position, fitting just the five DECam dates predicts the Rubin measurements to 0.148″ radial RMS. Without it, the four remaining DECam positions miss by 3.67″ RMS. Rubin guided the search, so this is a consistency check after selection.

## What remains uncertain

The earlier Pan-STARRS images show no comparable source in three bands at the June 2019 location. One August 2024 position may contain background light. No direct measurement passed the cuts in 2014 or 2017. A second 2019 night would be particularly valuable before treating the full 6.27 years as secure.

The [Minor Planet Center](https://data.minorplanetcenter.net/api/get-obs), Rubin, CTIO, NSF NOIRLab, Gaia, Pan-STARRS and JPL provided the public records and calibrations. Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
