---
parent: decam-four-bright-tnos
id: ht28-gap
title: Ten nights in Chile predict both ends of a possible 12-year arc for 2026 HT28
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Three additional DECam nights fill the gap between 2014 and 2022. An orbit fitted to ten nights from 2019 through 2024 predicts the 2014 positions to 0.167″ radial RMS and the published 2026 positions to 0.095″.
evidence:
  - label: June 2019
    value: 229.4″ between the two candidate positions in six days
  - label: Three additional nights
    value: 0.081″ RMS from the previous orbit
  - label: Testing the 2014 night
    value: Adding the three nights cuts the prediction error from 0.539″ to 0.103″ RMS
images:
  cutout: findings/followups/decam-four-bright-tnos/assets/ht28-gap/june.webp
  cutout_label: The gold ring switches between the predicted positions in two DECam g exposures six days apart. The two fixed fields each span 9.2″ × 13.75″, with 229.4″ between centers. The gap is omitted. North is up and east is left. The colors show smoothed brightness.
  crosshair: false
  figure: findings/followups/decam-four-bright-tnos/assets/ht28-gap/test.webp
  figure_caption: Only the teal dates enter this fit. Gold circles show predicted minus measured positions in 2014 and 2026. East is right and north is up. Dates and residuals close together overlap.
reproduce:
  command: python3 -B findings/followups/decam-four-bright-tnos/code/ht28-gap/replay.py
  data_inputs: Bundled measurements and observing geometry. Python with NumPy, pandas, SciPy and a C++17 compiler. README.md covers the full reduction from NOIRLab and Pan-STARRS images.
  files:
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/DE440.csv
      label: DE440.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/README.md
      label: README.md
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/blinks.csv
      label: blinks.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/claims.py
      label: claims.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/contaminants.py
      label: contaminants.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/display.py
      label: display.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/dynamics.py
      label: dynamics.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/engine.cpp
      label: engine.cpp
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_D190603.csv
      label: field_D190603.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_D190609.csv
      label: field_D190609.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_D191010.csv
      label: field_D191010.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_D210716.csv
      label: field_D210716.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_P55407.csv
      label: field_P55407.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_P56088.csv
      label: field_P56088.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/field_P56092.csv
      label: field_P56092.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/fits.csv
      label: fits.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/footprints.csv
      label: footprints.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_55407.txt
      label: gaia_55407.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_56088.txt
      label: gaia_56088.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_56092.txt
      label: gaia_56092.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_c4d_190603.txt
      label: gaia_c4d_190603.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_c4d_190609.txt
      label: gaia_c4d_190609.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_c4d_191010.txt
      label: gaia_c4d_191010.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/gaia_c4d_210716.txt
      label: gaia_c4d_210716.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/geom.py
      label: geom.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/geomgen.py
      label: geomgen.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/hashes.txt
      label: hashes.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/jitter.csv
      label: jitter.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/knots0.csv
      label: knots0.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/knots1.csv
      label: knots1.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/knots2.csv
      label: knots2.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/manifest.csv
      label: manifest.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/measure.py
      label: measure.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/motion.csv
      label: motion.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/nearest.csv
      label: nearest.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/obscodes.txt
      label: obscodes.txt
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/observers.csv
      label: observers.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/orbittest.py
      label: orbittest.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/parent.csv
      label: parent.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/photometry.csv
      label: photometry.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/pixels.py
      label: pixels.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/predictions.csv
      label: predictions.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/ps1_forecasts.csv
      label: ps1_forecasts.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/ps1_grid.csv
      label: ps1_grid.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/ps1_screen.csv
      label: ps1_screen.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/psf.py
      label: psf.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/render.py
      label: render.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/replay.py
      label: replay.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/response.py
      label: response.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/screen.py
      label: screen.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/search.py
      label: search.py
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/seed.csv
      label: seed.csv
    - path: findings/followups/decam-four-bright-tnos/code/ht28-gap/translations.csv
      label: translations.csv
---

## A point switches fields in six days

On 3 June 2019, a faint point appears in the eastern field. Six days later it has vanished from that spot. A similar point appears 229.4 arcseconds away in the western field. Each exposure covers both positions, so each provides a check on the other.

Those two images and a third from 16 July 2021 fill part of the eight-year gap in the original study. The earlier orbit predicts the three positions with a radial root mean square (RMS) error of 0.081″. A separate fit using only observations from 2022 onward predicts them to 0.162″ RMS. I excluded a weaker October 2019 source that lay 0.51″ from the prediction.

## Can the middle years predict both ends?

I fitted an orbit using only ten nights of Dark Energy Camera observations from 2019 through 2024. For this test I left out the entire April 2014 night and all 18 published Rubin measurements from 2026. Five starting distances from 38 to 65 astronomical units gave the same results to 0.001″.

| Measurements held out | Positions | Radial RMS error |
| --- | ---: | ---: |
| DECam on 20 April 2014 | 9 | 0.167″ |
| Rubin from April to July 2026 | 18 | 0.095″ |

The earlier orbit guided the image search, so this tests the orbit after selection. The nine 2014 measurements share one night. Dropping one of the ten intermediate nights at a time gives errors of 0.102–0.664″ in 2014 and 0.091–0.194″ in 2026. Adding simulated errors of 0.13″ per coordinate to the ten positions in 256 refits gives median errors of 0.712″ and 0.286″. The small errors in the table describe this fit and could understate the uncertainty.

Putting Rubin back into the fit while still withholding 2014 lets us compare directly with the original result. Adding the three nights reduces the 2014 error from 0.539″ to 0.103″. In the image checks, none of 1,024 common shifts of the predicted track matched the contrast against the fixed sky on all three nights. Four shifts matched or exceeded the mean contrast. These comparisons share pixels, and I chose the cuts after inspecting the images.

## Earlier hints in Hawaii

Eight Pan-STARRS exposures from 10 and 14 June 2012 show weaker signals along the projected path. The two predicted locations are about 180″ apart. On each night the signal was stronger along the predicted path than for a fixed position or reversed motion. Two of 894 shifted tracks matched or exceeded the contrast on both nights. That count does not account for searching multiple dates. A brighter apparent match in July 2010 was also present at the same position on a different night.

I left all Pan-STARRS measurements out of the orbit. The earliest date I would retain as a candidate is still **20 April 2014**. The [JPL catalog](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20HT28) and [Minor Planet Center](https://minorplanetcenter.net/) still showed the 18 published observations over 75 days on 26 December 2026. This is a proposed extension for a known object.

Based on the original Skydex study by Wentao Li, Samir Mohammad and Mithil Salunkhe, and public DECam, Pan-STARRS1, Gaia and Rubin observations. Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

**26 December 2026.** The animation now enlarges the two fixed sky patches and marks the prediction for each date. The measurements and conclusions are unchanged.
