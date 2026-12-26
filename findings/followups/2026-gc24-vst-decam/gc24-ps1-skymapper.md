---
parent: 2026-gc24-vst-decam
id: gc24-ps1-skymapper
title: Pan-STARRS1 and SkyMapper test the proposed 7.28-year observation arc of 2026 GC24
kind: follow-up
author: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)
date: '2026-12-25'
summary: In 21 images, 326 of 65,535 shifted comparisons match or exceed the signal along this trans-Neptunian object’s predicted path. The signal disappears when the orbit fit excludes the original DECam positions. The link remains provisional.
images:
  cutout: findings/followups/2026-gc24-vst-decam/assets/gc24-ps1-skymapper/sky.webp
  cutout_label: The same 21 exposures aligned on each of three paths. The ring marks the prediction.
  fov_arcsec: 8.1
  crosshair: false
  figure: findings/followups/2026-gc24-vst-decam/assets/gc24-ps1-skymapper/paths.webp
  figure_caption: Local rankings on 14 dates. The third orbit uses four 2019 VST positions in place of the DECam positions.
evidence:
- label: Pan-STARRS1 y
  value: 12 frames on eight dates. 1,582 of 65,535 shifted comparisons score as high.
- label: SkyMapper gri
  value: Nine long exposures on six dates. 2,327 of 65,535 score as high.
- label: Removing one date
  value: The joint count ranges from 32 to 1,497. None of the 14 dates alone explains it.
reproduce:
  command: python3 -B findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/replay.py
  data_inputs: Offline reproduction with NumPy, pandas, SciPy and a C++17 compiler. See README.md for archive remeasurement.
  files:
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/README.md
      label: README.md
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/engine.cpp
      label: engine.cpp
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/maps.py
      label: maps.py
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/masks.csv
      label: masks.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/masks.py
      label: masks.py
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/observations.csv
      label: observations.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/orbit.py
      label: orbit.py
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/plan.md
      label: plan.md
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/planets.csv
      label: planets.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/replay.py
      label: replay.py
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/responses.csv
      label: responses.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/results.csv
      label: results.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/reverse.csv
      label: reverse.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/reverse.py
      label: reverse.py
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_00.csv
      label: sky_00.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_01.csv
      label: sky_01.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_02.csv
      label: sky_02.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_03.csv
      label: sky_03.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_04.csv
      label: sky_04.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_05.csv
      label: sky_05.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_06.csv
      label: sky_06.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_07.csv
      label: sky_07.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_08.csv
      label: sky_08.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/sky_09.csv
      label: sky_09.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/skyplan.md
      label: skyplan.md
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/stack.csv
      label: stack.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/states.json
      label: states.json
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/tracks.py
      label: tracks.py
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/visits.csv
      label: visits.csv
    - path: findings/followups/2026-gc24-vst-decam/code/gc24-ps1-skymapper/visuals.py
      label: visuals.py
---

The original study linked seven selected DECam measurements to 48 Rubin positions over 7.28 years. Could telescopes outside that fit pick up the same object? We tested previously unused Pan-STARRS1 y images from 2010–2014 and SkyMapper gri exposures of at least 60 seconds from 2016–2020. The image sets came from different observatories. Both tests used the original orbit without moving the prediction toward a bright pixel.

![The filtered stack changes as the same 21 frames are registered on three alternative paths.](findings/followups/2026-gc24-vst-decam/assets/gc24-ps1-skymapper/sky.webp)

We subtracted a broad estimate of the sky from a seeing-matched image and compared the response at the prediction with nearby measurements. Each trial shifted all frames on a given date together. Six of eight Pan-STARRS1 dates and five of six SkyMapper dates gave positive sums. Pooling the tests gives an exploratory local rank of 326 ties or exceedances in 65,535 draws. Requiring valid pixels throughout the central 4″ square leaves 17 frames and 152 ties or exceedances.

![The comparison weakens when tentative positions are added or the DECam measurements are removed.](findings/followups/2026-gc24-vst-decam/assets/gc24-ps1-skymapper/paths.webp)

The orbit choice matters. On 49 previously examined Pan-STARRS1 griz frames, adding three tentative DECam positions from March 2014 improved the count from 425 to three. We tried that comparison after inspecting the stack. On the new images it worsened the joint count to 1,957. Replacing all DECam points with four 2019 VST positions gave 42,265 using rounded controls.

The extra light favors the published candidate path within this test. Neighboring controls overlap, the earlier search involved many choices and the long extrapolation is sensitive to small orbital differences. The images do not yield secure individual positions. We retain the proposed 7.28-year arc as a candidate and add no earlier endpoint.

## Corrections

2026-12-26 — Named the test surveys and identified the time span as a proposed observation arc.
