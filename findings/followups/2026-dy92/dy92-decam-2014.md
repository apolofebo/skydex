---
parent: 2026-dy92
id: dy92-decam-2014
title: Stacked DECam images support a possible 2014 precovery of trans-Neptunian object 2026 DY92
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Three DECam positions plus the 2026 observations predict both earlier Subaru tracks within 0.45″ RMS. A combined signal in 17 images from 2014 could extend the observation arc to 12.14 years.
evidence:
  - label: Withholding the old Subaru positions
    value: 0.44″ RMS in 2016 and 0.19″ in 2019
  - label: Change of position in March 2024
    value: 81″ in 23 hours and 50 minutes
  - label: March 2014
    value: Positive signal in all 17 usable images
images:
  cutout: findings/followups/2026-dy92/assets/dy92-decam-2014/blink.webp
  cutout_label: Two fixed 16″ patches of sky, 81″ apart, in DECam images from March 18 and 19. The lower panels show what brightened and faded after matching the stellar profiles. Both panels use the same two exposures.
  crosshair: false
  figure: findings/followups/2026-dy92/assets/dy92-decam-2014/stack.webp
  figure_caption: A combined map of light near the predicted path on March 1–5, 2014. Each square spans 5.1″. The marks show the prediction from Subaru. Odd and even exposures have peaks in nearly the same place.
reproduce:
  command: python3 -B findings/followups/2026-dy92/code/dy92-decam-2014/replay.py
  data_inputs: Included scores, registered cutouts, observer positions and orbit code. Requires NumPy, pandas and a C++17 compiler. The README explains how to repeat the measurements on archived images.
  files:
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/README.md
      label: README.md
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/collect.py
      label: collect.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/controls_2014.csv
      label: controls_2014.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/coverage.csv
      label: coverage.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/diags_2017.csv
      label: diags_2017.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/diags_2024.csv
      label: diags_2024.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/difference.py
      label: difference.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/DE440.csv
      label: extend/DE440.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/check.py
      label: extend/check.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/combined.py
      label: extend/combined.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/elements.csv
      label: extend/elements.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/engine.cpp
      label: extend/engine.cpp
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/fits.csv
      label: extend/fits.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/geometry.py
      label: extend/geometry.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/obscodes.txt
      label: extend/obscodes.txt
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/observations.csv
      label: extend/observations.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/orbit.py
      label: extend/orbit.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/planets0.csv
      label: extend/planets0.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/planets1.csv
      label: extend/planets1.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/residuals.csv
      label: extend/residuals.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/seed.py
      label: extend/seed.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/extend/states.json
      label: extend/states.json
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/frames.py
      label: frames.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/geom.py
      label: geom.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/images.csv
      label: images.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/maps_2014.csv
      label: maps_2014.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/measured.csv
      label: measured.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/observations.csv
      label: observations.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/offsets.csv
      label: offsets.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/plan.md
      label: plan.md
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/poster.py
      label: poster.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/propagate.py
      label: propagate.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/psf.py
      label: psf.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/rates.csv
      label: rates.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/reduce.py
      label: reduce.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_140301.tsv
      label: refs/c4d_140301.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_140302.tsv
      label: refs/c4d_140302.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_140303.tsv
      label: refs/c4d_140303.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_140304.tsv
      label: refs/c4d_140304.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_140305.tsv
      label: refs/c4d_140305.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_170323.tsv
      label: refs/c4d_170323.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_170324.tsv
      label: refs/c4d_170324.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_240318.tsv
      label: refs/c4d_240318.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/refs/c4d_240319.tsv
      label: refs/c4d_240319.tsv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/replay.py
      label: replay.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/robust.csv
      label: robust.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/robustness.py
      label: robustness.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/selected.csv
      label: selected.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/speed.py
      label: speed.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/stack.py
      label: stack.py
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/stamps_2017.csv
      label: stamps_2017.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/stamps_2024.csv
      label: stamps_2024.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/static_2017.csv
      label: static_2017.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/static_2024.csv
      label: static_2024.csv
    - path: findings/followups/2026-dy92/code/dy92-decam-2014/survey.py
      label: survey.py
---

The original proposal used only Subaru observations. A camera in Chile now gives a second view of the same path. In March 2024 the predicted point appears close to a stationary source. A day later the stationary source remains and the moving point appears 81 arcseconds away.

## Can the Chilean images predict the old Subaru tracks?

The proposed Subaru orbit led to 62 usable exposures from the Dark Energy Camera on the Blanco 4 m. Four passed the individual signal and shape tests, and one of those four coincided with a fixed source. I then left out both earlier Subaru groups and fitted three DECam measurements together with the 17 published 2026 positions.

| Measurements added to the 2026 orbit | Error on March 2016 | Error on February 2019 |
| --- | ---: | ---: |
| Two positions in 2017 | 0.65″ | 0.64″ |
| One position in 2024 | 13.39″ | 5.67″ |
| All three positions | 0.44″ | 0.19″ |

The errors are root mean square distances. I kept one isolated source on each of March 23 and 24, 2017, and March 19, 2024. I excluded the blended 2017 position. Subtracting the background field gives a separate check on the same five images, including the two less reliable positions. That fit misses the two Subaru tracks by 0.33″ and 0.35″. The measurements come from a different telescope, although the Subaru predictions guided where I looked.

## Five earlier nights

The proposed path crosses 333 arcseconds in five nights in March 2014. At each of the 17 usable exposures, I measured the signal at the predicted position using the shape of nearby stars. All 17 measurements were above their local medians.

Of 1,894 displaced paths with complete coverage, none matched the median signal or the average after limiting extreme values. For the untrimmed average, 39 paths did as well or better. The orbit fitted without either earlier Subaru group gives a similar result. None of 2,047 changes to its speed and direction matched its median signal.

The controls overlap. I chose some tests and the March 2024 comparison after inspecting the data. A streak also affects part of a 2017 comparison field. The 2014 signal would extend the evidence to 12.14 years, but I have kept it out of the orbit fit. The catalog still lists 60 days and already flags an earlier opposition. Priority remains uncertain.

DECam programs 2014A-0608, 2017A-0367 and 2024A-463033 via NOIRLab, Gaia DR3 via VizieR, and Subaru positions via the Minor Planet Center. Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Identified the 2014 evidence as a combined signal and the 12.14 years as a possible observation arc.
