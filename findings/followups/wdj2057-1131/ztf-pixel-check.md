---
parent: wdj2057-1131
id: ztf-pixel-check
title: "The 2022 fade is on the white dwarf, equal in g, r and i, and too grey for ordinary dust"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "New photometry from 414 ZTF images confirms the fade: 0.36 (g), 0.34 (r) and, newly, 0.36 mag (i). The lost light comes from within about 0.2 arcsec of the star, and none of 32 comparison stars changes as much. Ordinary interstellar dust does not fit."
reproduce:
  command: cd findings/followups/wdj2057-1131/code/ztf-pixel-check && python3 run.py && python3 audit.py && python3 colour.py
  files:
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/ztfpix.py
      label: "Image selection and forced photometry of all Gaia stars"
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/run.py
      label: "Step 1: download and fit"
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/audit.py
      label: "Step 2: change, controls, position"
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/colour.py
      label: "Step 3: colour tests; writes lightcurves.csv"
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/results.json
      label: "Results of step 2"
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/colour.json
      label: "Results of step 3"
    - path: findings/followups/wdj2057-1131/code/ztf-pixel-check/lightcurves.csv
      label: "Plotted half-year medians"
  data_inputs: "ZTF science images (IRSA), Gaia DR3"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Change in magnitude (positive = fainter)"
  series:
    - label: "g"
      color: "#15803d"
      style: points
      points:
        - [2018.518, 0.017]
        - [2019.478, 0.003]
        - [2020.572, -0.031]
        - [2020.852, 0.054]
        - [2021.588, 0.026]
        - [2021.847, -0.012]
        - [2022.642, 0.315]
        - [2023.538, 0.42]
        - [2024.566, 0.383]
        - [2025.542, 0.282]
    - label: "r"
      color: "#b91c1c"
      style: points
      points:
        - [2018.554, -0.058]
        - [2019.536, 0.015]
        - [2019.82, -0.064]
        - [2020.652, -0.005]
        - [2020.932, 0.019]
        - [2021.503, 0.004]
        - [2022.588, 0.324]
        - [2023.608, 0.395]
        - [2024.578, 0.325]
        - [2025.62, 0.329]
    - label: "i"
      color: "#7c3aed"
      style: points
      points:
        - [2018.636, 0.052]
        - [2019.604, 0.017]
        - [2020.575, -0.023]
        - [2021.594, -0.008]
        - [2021.854, -0.037]
        - [2022.616, 0.374]
        - [2022.93, 0.246]
        - [2023.648, 0.378]
        - [2024.587, 0.392]
        - [2024.877, 0.259]
evidence:
  - label: "Data checked"
    value: "414 ZTF science images in g, r and i, 2018-2025, measured from pixels"
  - label: "Fade"
    value: "0.364 +/- 0.032 (g), 0.335 +/- 0.012 (r), 0.358 +/- 0.034 mag (i)"
  - label: "Controls"
    value: "0 of 32 stars within 1 mag change as much in any band; the largest change is 0.17 mag"
  - label: "Place of the lost light"
    value: "0.06 +/- 0.08, 0.08 +/- 0.09 and 0.09 +/- 0.14 arcsec from the star (g, r, i)"
  - label: "Same size in all bands"
    value: "chi-square 0.5 for 2 degrees of freedom; one value of 0.344 +/- 0.018 mag"
  - label: "Ordinary dust (R_V = 3.1)"
    value: "chi-square 14.4 for 2 degrees of freedom: disfavoured"
---

## Findings

The parent entry used catalogue magnitudes from ZTF and forced photometry from ATLAS. I went back to the ZTF science images. In each one I fitted every Gaia star near the target at the same time, so that light from neighbours is not counted as light from the white dwarf.

**The fade is confirmed.**

| Band | Images before / after | Fade (mag) | Scatter of comparison stars |
|---|---|---|---|
| g | 70 / 68 | 0.364 +/- 0.032 | 0.035 |
| r | 70 / 70 | 0.335 +/- 0.012 | 0.018 |
| i | 69 / 67 | 0.358 +/- 0.034 | 0.015 |

The parent gives 0.36 mag in g and r. The i band is new. Every image after the fade is fainter than the median before it. None of the 32 stars within 1 mag of the target changes as much.

**It is this star that faded.** The field is crowded, with a star of G = 20.2 at 9.3 arcsec. I located the lost light from the images before and after. It lies within 0.1 +/- 0.1 arcsec of the white dwarf in g and r, and slightly less well fixed in i. The neighbour at 9.3 arcsec changes by 0.03 mag or less.

**The fade is grey.** One value, 0.344 +/- 0.018 mag, fits all three bands. I compared this with two simple causes:

| Explanation | Chi-square (2 degrees of freedom) |
|---|---|
| Same fade in all bands | 0.5 |
| Cooler surface of the same size (blackbody, 13,000 to 11,300 K) | 3.9 |
| Dust, R_V = 5.0 | 8.4 |
| Dust, R_V = 3.1 (ordinary interstellar) | 14.4 |

Ordinary dust should dim i only about half as much as g. A grey fade is what large grains, or a solid or opaque body covering about 27% of the star, would give. A cooler surface is not excluded by these colours.

**No clear recovery through 2025.** The yearly medians are 0.32, 0.42, 0.35 and 0.31 mag in g for 2022-2025, and 0.33, 0.38, 0.32 and 0.32 in r. The changes from year to year are about the size of the errors.

## What remains weak

- ZTF is the same survey that the parent used in g and r. The measurement is separate, but the photons in those bands are largely the same.
- A companion or background star within about 0.2 arcsec cannot be separated from the white dwarf.
- The dust test uses smooth extinction laws and one blackbody. A real white dwarf spectrum has strong hydrogen lines in g, which I did not model.
- I did not date the fade more closely than the parent.

**Next step.** Infrared photometry would test for warm dust, and a u-band measurement would separate grey blocking from a cooler surface.
