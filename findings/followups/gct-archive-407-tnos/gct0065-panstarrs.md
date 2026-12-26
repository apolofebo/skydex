---
parent: gct-archive-407-tnos
id: gct0065-panstarrs
title: Stacked Pan-STARRS images test the 2010–2014 path of trans-Neptunian candidate GCT0065
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: In 21 of 24 earlier Pan-STARRS nights, the signal is positive at the position predicted from DECam and Rubin. After masking bright backgrounds, no shifted path scores as highly in either interval. Individual positions remain unconfirmed.
evidence:
  - label: Earlier images
    value: 46 usable Pan-STARRS exposures from 10 February 2010 to 13 March 2014
  - label: Median nightly signal
    value: 1.43 local scatter units compared with at most 0.58 on 297 translated paths
  - label: Independent orbit check
    value: 35 published DECam positions predict ten Rubin measurements to 0.149″ RMS
  - label: After masking bright backgrounds
    value: 18 of 21 nights positive, with the combined peak centered on the forecast
images:
  cutout: findings/followups/gct-archive-407-tnos/assets/gct0065-panstarrs/moving.webp
  cutout_label: DECam on 6 June 2021. Gold arcs track the prediction over three hours in a fixed 25.5″ × 19.2″ field. These published exposures illustrate the motion. The second panel tests the earlier Pan-STARRS images.
  crosshair: false
  figure: findings/followups/gct-archive-407-tnos/assets/gct0065-panstarrs/checks.webp
  figure_caption: Pan-STARRS images aligned on the forecast and combined by night after a background cut. Ticks mark the predicted location in each 10.25″ square. North is up and east is left. The bars show all nights in date order at equal spacing. Gold marks dates removed from the stacks.
reproduce:
  command: python3 -B findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/replay.py
  data_inputs: Cerati v6 DECam positions, MPC ITF reports, PS1 warps, DR10 backgrounds and DE440s geometry. Offline replay uses Python, NumPy, SciPy, pandas and C++17. The README gives full pixel reconstruction instructions.
  files:
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/DE440.csv
      label: DE440.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/README.md
      label: README.md
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/archive.py
      label: archive.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/background.csv
      label: background.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/control.csv
      label: control.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/downps.py
      label: downps.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/dynamics.py
      label: dynamics.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/engine.cpp
      label: engine.cpp
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/fixed.py
      label: fixed.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/geom.py
      label: geom.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/initial.csv
      label: initial.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/knots0.csv
      label: knots0.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/knots1.csv
      label: knots1.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/knots2.csv
      label: knots2.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/knots3.csv
      label: knots3.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/obscodes.txt
      label: obscodes.txt
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/observations.csv
      label: observations.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/pair.csv
      label: pair.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/pair.py
      label: pair.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/pan.csv
      label: pan.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/photometry.csv
      label: photometry.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/pixels.py
      label: pixels.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/plates.py
      label: plates.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/psf.py
      label: psf.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/rebuild.py
      label: rebuild.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/replay.py
      label: replay.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/sampleps.py
      label: sampleps.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/seed.py
      label: seed.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/sky0.csv
      label: sky0.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/sky1.csv
      label: sky1.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/static.py
      label: static.py
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/summary.csv
      label: summary.csv
    - path: findings/followups/gct-archive-407-tnos/code/gct0065-panstarrs/tests.py
      label: tests.py
---

## Did Pan-STARRS see GCT0065 before DECam?

Gioele Cerati’s [published positions](https://arxiv.org/abs/2611.14330v6) for GCT0065 begin in April 2014. I used measurements from Chile to predict where the object should have appeared in earlier images taken from Hawaii. A faint point appears near the prediction when those images are aligned and combined.

## An orbit without the test images

I fitted 35 DECam positions and ten Rubin reports labeled RL00jqx. DECam alone predicts the Rubin reports to 0.149″ radial RMS. Cerati’s first paper already used isolated tracklets for this object, and an [earlier screen](https://github.com/macrogrants/skydex/blob/main/findings/code/four-older-tno-tracks/eligible.csv) lists seven Rubin reports under Federico Giorgi’s name NSC0521.

Neither orbit used Pan-STARRS. Of 103 archival exposures, 46 had usable pixels at the forecast position. I measured their brightness without moving the prediction to a local peak.

## Evidence and limits

The median nightly score was 1.43 local scatter units. Using only the DECam orbit gave 1.41. No eligible translated path or randomized set of 24 nightly shifts in 20,000 trials reached 1.43. These comparisons share pixels and do not account for choosing the target.

I excluded bright optical backgrounds using Legacy Surveys images at each path position. The two time intervals still show a signal.

| Pan-STARRS dates | Nights retained | Median score | Shifted paths as high |
|---|---:|---:|---:|
| 2010–11 | 9 | 1.57 | 0 of 345 |
| 2012–14 | 12 | 1.12 | 0 of 302 |

The y band alone is inconclusive. Faint stars could still affect the stacks. This supports earlier visibility across multiple seasons but does not establish a first detection date, a revised official orbit or a new object.

Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

**26 December 2026.** The animation now uses a tighter crop of the same DECam pair with the exposure times overlaid. The measurements and conclusions are unchanged.

**26 December 2026.** Distinguished the stacked signal from individual astrometric measurements.
