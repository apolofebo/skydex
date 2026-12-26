---
parent: wdj0357-3322
id: ztf-pixel-check
title: "The brightening is on the white dwarf itself, and about equal in g and r in 2023-24"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "New photometry from ZTF images puts the 2022-23 rise within about 0.2 arcsec of the star, at 0.22-0.32 mag in g and 0.28-0.31 in r. None of 10 comparison stars changes as much. I do not see a larger gain in red than in blue, but my errors allow one."
reproduce:
  command: cd findings/followups/wdj0357-3322/code/ztf-pixel-check && python3 run.py && python3 audit.py && python3 colour.py && python3 late.py
  files:
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/ztfpix.py
      label: "Image selection and forced photometry of all Gaia stars"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/run.py
      label: "Step 1: download and fit"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/audit.py
      label: "Step 2: change, controls, position"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/colour.py
      label: "Step 3: colour tests; writes lightcurves.csv"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/results.json
      label: "Results of step 2"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/colour.json
      label: "Results of step 3"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/lightcurves.csv
      label: "Plotted half-year medians"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/late.py
      label: "Step 4: fuller sample after the rise, with controls by season"
    - path: findings/followups/wdj0357-3322/code/ztf-pixel-check/late.json
      label: "Results of step 4"
  data_inputs: "ZTF science images (IRSA), Gaia DR3"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Change in magnitude (negative = brighter)"
  series:
    - label: "g"
      color: "#15803d"
      style: points
      points:
        - [2018.717, 0.003]
        - [2018.929, 0.002]
        - [2019.696, 0.009]
        - [2019.894, -0.013]
        - [2020.673, 0.081]
        - [2022.566, -0.011]
        - [2023.783, -0.296]
        - [2023.861, -0.255]
    - label: "r"
      color: "#b91c1c"
      style: points
      points:
        - [2018.71, -0.059]
        - [2018.903, -0.026]
        - [2019.719, -0.005]
        - [2019.861, 0.021]
        - [2022.636, -0.012]
        - [2023.533, -0.293]
        - [2024.62, -0.311]
        - [2025.567, -0.276]
        - [2026.572, -0.438]
evidence:
  - label: "Data checked"
    value: "216 ZTF science images in g and r, 2018-2026, plus a fuller set after the rise"
  - label: "Rise, main sample"
    value: "0.216 +/- 0.047 mag (g) and 0.307 +/- 0.018 mag (r)"
  - label: "Controls"
    value: "0 of 10 stars within 1 mag change as much; the largest change is 0.12 mag"
  - label: "Place of the extra light"
    value: "0.07 +/- 0.06 arcsec from the star in r; 0.19 +/- 0.20 in g"
  - label: "Colour, 2023-24"
    value: "0.32 +/- 0.05 (g) and 0.28 +/- 0.08 mag (r); the finding gives 0.27 and 0.40"
  - label: "Late 2026"
    value: "0.43 +/- 0.08 mag brighter in r (16 images on 10 nights)"
---

## Findings

The parent entry used catalogue magnitudes. I measured the star from the ZTF science images, fitting every Gaia star near it at the same time.

**The rise is confirmed.** In the main sample the star is 0.216 +/- 0.047 mag brighter in g (66 images before, 17 after) and 0.307 +/- 0.018 mag in r (69 before, 64 after). Every image after the rise is brighter than the median before it. None of the 10 stars within 1 mag of the target changes as much.

**The extra light comes from this star.** Comparing images before and after puts it 0.07 +/- 0.06 arcsec from the white dwarf in r. The nearest Gaia star is 17 arcsec away and stays constant to 0.01 mag. A flare-up of a neighbour is excluded.

**I do not see a redder rise.** The parent finds that the red band gained more than the blue one in 2023-24 (0.40 mag in r, 0.27 in g). I made a fuller sample after the rise to test this:

| Season | g | r |
|---|---|---|
| 2023-24 | 0.32 +/- 0.05 (11 nights) | 0.28 +/- 0.08 (7 nights) |
| 2024-25 | too few images | 0.33 +/- 0.03 (9 nights) |
| 2025-26 | too few images | 0.28 +/- 0.04 (15 nights) |
| Late 2026 | too few images | 0.43 +/- 0.08 (10 nights) |

The errors include the scatter of the comparison stars in the same season. The 2024-25 error does not, because one comparison star changed by 0.57 mag that season. In 2023-24 the two bands agree. My r value is 0.12 mag below the parent's, about 1.6 times my error, and the parent has many more nights. So the colour of the rise is open, and I do not claim that the parent is wrong.

**It may be brightening again.** The late 2026 value is the highest in r. The step from the season before is about 2 sigma. The parent's ATLAS data show the same direction, from about 0.19 to 0.34 mag in orange. The ZTF images from that period are not in the parent entry.

## What remains weak

- ZTF is the same survey that the parent used until 2025. The measurement is separate, but most of the photons are the same.
- The images after the rise come from three detector areas, and there are few comparison stars. That is the main source of error.
- A companion within about 0.2 arcsec cannot be separated from the white dwarf.
- I did not check the 2010 bright spell.

**Next step.** g and r images on the same nights in early 2027 would settle the colour and show whether the star is still rising.
