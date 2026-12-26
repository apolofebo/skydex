---
parent: gaia-dr4-1842873159934811136
id: fade-colour-changed
title: "The colour of the fades has changed: at equal red brightness the star was much redder in 2021-22 than in 2024-25"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "When the star is at 75% of its normal red light, it had 48% of its green light in 2021-22 but 59% in 2024-25. Comparison stars stay steady to 1%. Almost all the light fades, which argues against a fading blue component beside a steady star."
reproduce:
  command: cd findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed && python3 audit.py && python3 checks.py && python3 colour.py && python3 cross.py ../../../../gaia-dr4-1842873159934811136.md
  files:
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/audit.py
      label: "Calibration, controls, position, dust and fading-component curves"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/checks.py
      label: "Zero-level, scale and light-share checks; dust laws"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/colour.py
      label: "Early against late colour at equal depth; yearly level of the comparison stars"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/cross.py
      label: "Same comparison on the parent points and inside one ZTF field"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/ztfpix.py
      label: "Forced photometry on ZTF image cutouts"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/run.py
      label: "Downloads the images and measures them"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/slim.py
      label: "Writes and reads the measured fluxes"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/images.txt
      label: "ZTF images used"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/flux_zg.csv
      label: "Measured fluxes, g"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/flux_zr.csv
      label: "Measured fluxes, r"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/flux_zi.csv
      label: "Measured fluxes, i"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/results.json
      label: "Main numbers"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/checks.json
      label: "Check numbers"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/colour.json
      label: "Colour-change numbers"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/cross.json
      label: "Numbers from the parent points"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/nights.csv
      label: "Light curves"
    - path: findings/followups/gaia-dr4-1842873159934811136/code/fade-colour-changed/pairs.csv
      label: "Same-night green and red light (plotted points)"
  data_inputs: "ZTF public science images (IRSA) and Gaia DR3 positions; the measured fluxes are included"
plot:
  mode: scatter
  x_label: "Red light left (ZTF r, % of 2018-2020 level)"
  y_label: "Green light left (ZTF g, % of 2018-2020 level)"
  series:
    - label: "2021-22"
      color: "#b91c1c"
      style: points
      points:
        - [95.7, 77.5]
        - [78.8, 52.5]
        - [75.4, 51.4]
        - [93.6, 74.1]
        - [100.5, 80.8]
        - [89.9, 72.8]
        - [74.3, 46.7]
        - [69.0, 42.7]
        - [87.0, 64.3]
        - [59.9, 34.3]
        - [71.0, 44.5]
        - [76.8, 51.0]
        - [90.1, 79.9]
        - [45.3, 20.6]
        - [66.6, 43.1]
        - [58.5, 36.9]
        - [81.7, 53.5]
        - [77.5, 50.1]
        - [63.2, 34.2]
        - [88.7, 79.8]
        - [83.4, 66.6]
        - [69.6, 44.6]
        - [91.0, 56.5]
        - [81.4, 67.8]
        - [81.5, 61.4]
        - [50.7, 24.2]
        - [49.4, 18.3]
        - [59.4, 28.8]
        - [76.4, 46.9]
        - [83.7, 57.7]
        - [74.7, 49.3]
        - [72.8, 48.4]
        - [85.4, 57.3]
        - [82.0, 62.3]
        - [44.0, 11.7]
        - [80.9, 66.7]
        - [74.4, 55.0]
        - [80.6, 52.3]
        - [51.4, 18.8]
        - [49.6, 37.0]
        - [71.0, 39.9]
        - [68.3, 37.9]
        - [37.8, 8.2]
        - [42.9, 19.8]
        - [64.1, 40.0]
        - [44.9, 16.3]
        - [70.4, 47.6]
        - [62.3, 41.8]
        - [42.5, 20.2]
        - [62.3, 28.3]
        - [65.0, 34.0]
        - [79.9, 48.2]
        - [76.2, 51.5]
        - [59.7, 30.0]
        - [76.6, 52.8]
        - [70.2, 47.9]
        - [78.4, 47.5]
        - [70.4, 46.3]
        - [54.1, 37.1]
        - [68.3, 36.1]
        - [44.4, 21.5]
        - [19.2, 10.1]
        - [70.0, 43.0]
        - [53.5, 30.2]
        - [64.6, 40.6]
        - [69.2, 35.9]
        - [69.6, 40.7]
        - [53.0, 31.7]
        - [55.5, 31.1]
        - [60.9, 32.4]
        - [62.3, 35.2]
        - [58.2, 33.5]
        - [69.3, 38.6]
        - [74.1, 51.0]
        - [74.2, 46.3]
        - [74.1, 47.8]
        - [78.5, 52.4]
        - [59.0, 34.4]
        - [70.4, 45.9]
    - label: "2023"
      color: "#9ca3af"
      style: points
      points:
        - [43.2, 23.1]
        - [57.2, 27.4]
        - [25.8, 12.7]
        - [32.0, 9.9]
        - [41.6, 15.4]
        - [47.3, 28.6]
        - [35.4, 13.9]
        - [40.7, 19.7]
        - [13.9, 10.8]
        - [69.4, 36.1]
        - [59.8, 35.1]
        - [44.5, 17.9]
        - [55.4, 25.0]
        - [64.2, 37.2]
        - [73.5, 52.2]
        - [70.9, 62.9]
        - [20.8, 9.4]
        - [37.2, 14.8]
        - [46.6, 26.8]
        - [60.6, 28.7]
        - [47.1, 29.9]
        - [62.1, 30.9]
        - [64.3, 30.3]
        - [54.7, 24.6]
        - [60.4, 21.7]
        - [21.3, 4.1]
        - [7.7, 6.9]
        - [14.3, 7.6]
        - [58.5, 49.6]
        - [58.8, 35.9]
        - [57.8, 33.8]
        - [41.2, 19.5]
        - [10.9, 7.6]
        - [15.6, 8.8]
        - [26.3, 9.8]
        - [43.9, 16.6]
        - [39.2, 7.4]
        - [63.2, 43.9]
        - [31.5, 14.4]
        - [38.4, 16.3]
        - [32.4, 12.6]
        - [55.5, 34.8]
        - [19.8, 13.6]
        - [33.4, 6.8]
        - [25.2, 13.2]
        - [41.3, 16.1]
    - label: "2024-25"
      color: "#1d4ed8"
      style: points
      points:
        - [27.6, 6.9]
        - [76.7, 67.8]
        - [35.4, 18.4]
        - [66.3, 46.4]
        - [63.8, 55.3]
        - [61.2, 32.1]
        - [5.1, 0.6]
        - [16.7, 3.1]
        - [31.1, 17.7]
        - [26.1, 8.8]
        - [23.7, 11.6]
        - [35.3, 14.2]
        - [33.2, 9.4]
        - [43.1, 25.3]
        - [41.8, 18.3]
        - [8.3, -1.8]
        - [0.7, -0.1]
        - [26.9, 9.6]
        - [39.9, 14.5]
        - [46.5, 19.8]
        - [35.9, 19.7]
        - [55.5, 36.9]
        - [49.6, 25.5]
        - [30.6, 18.2]
        - [42.4, 23.5]
        - [28.0, 10.2]
        - [48.9, 30.2]
        - [41.0, 14.1]
        - [22.7, 11.0]
        - [29.8, 15.3]
        - [8.4, -1.7]
        - [85.3, 66.5]
        - [65.9, 53.9]
        - [77.6, 70.0]
        - [67.4, 49.2]
        - [23.1, 10.1]
        - [12.7, 4.1]
        - [31.9, 5.7]
        - [46.6, 29.2]
        - [61.2, 40.5]
        - [75.3, 59.6]
        - [71.2, 51.7]
        - [70.2, 52.0]
        - [76.9, 58.6]
        - [72.3, 53.5]
        - [71.1, 57.9]
        - [71.9, 62.3]
        - [80.2, 70.6]
        - [78.2, 63.8]
        - [85.1, 72.2]
        - [83.2, 73.9]
        - [79.0, 73.6]
        - [80.7, 68.6]
        - [75.8, 67.9]
        - [79.0, 71.3]
        - [89.1, 71.0]
        - [93.2, 68.5]
        - [80.6, 58.1]
        - [69.0, 53.8]
        - [72.7, 56.8]
        - [80.4, 57.3]
        - [70.5, 48.2]
        - [78.1, 62.8]
        - [85.5, 63.7]
        - [78.2, 61.7]
        - [70.6, 66.2]
        - [70.2, 55.3]
        - [62.1, 42.1]
        - [39.7, 12.8]
        - [44.7, 24.6]
        - [68.7, 54.2]
        - [60.7, 47.2]
    - label: "Ordinary interstellar dust"
      color: "#15803d"
      style: line
      points:
        - [4, 1.1]
        - [8, 2.9]
        - [12, 5.1]
        - [16, 7.7]
        - [20, 10.5]
        - [24, 13.6]
        - [28, 16.8]
        - [32, 20.3]
        - [36, 23.9]
        - [40, 27.7]
        - [44, 31.7]
        - [48, 35.8]
        - [52, 40.0]
        - [56, 44.4]
        - [60, 48.9]
        - [64, 53.5]
        - [68, 58.3]
        - [72, 63.1]
        - [76, 68.1]
        - [80, 73.2]
        - [84, 78.3]
        - [88, 83.6]
        - [92, 89.0]
        - [96, 94.4]
        - [100, 100.0]
evidence:
  - label: "Data checked"
    value: "ZTF images from 2018 to 2025, measured again: 243 nights in g, 242 in r, 41 in i"
  - label: "Green light left at 75% red light"
    value: "48% in 2021-22 (40 nights), 59% in 2024-25 (29 nights)"
  - label: "Chance of this from shuffled 30-day blocks"
    value: "0 of 4,000"
  - label: "Same test on the parent catalogue points"
    value: "48% and 61% (58 and 44 nights)"
  - label: "Comparison stars"
    value: "55 stars; the typical level each year is within 1% in g and r"
  - label: "Lowest 3% of nights"
    value: "4% of the green light left, 12% of the red light"
---

## Findings

**The question.** The parent entry leaves two explanations open: dust passing in front of the star, or a blue component that fades. It also reports that the ratio of green to red fading falls from about 2.6 in shallow fades to 1.7 in the deepest. I measured the ZTF images again and compared green and red light on the same nights.

**The fades are confirmed on the star itself.** I fitted all the Gaia stars in each image cutout together, at their Gaia positions. The baseline scatter is 3.6% in g and 4.9% in r. The missing light comes from within 0.11" of the star in all three bands. The nearest Gaia neighbour is 12.8" away. On the lowest 3% of nights only 4% of the green light and 12% of the red light is left.

**The colour of the fades has changed with time.** The table compares nights with the same amount of red light left. The ratio is the green fade divided by the red fade, in magnitudes.

| Red light left | Years | Nights | Green light left | Ratio |
|---|---|---|---|---|
| 65-85% | 2021-22 | 40 | 48% | 2.43 |
| 65-85% | 2024-25 | 29 | 59% | 1.76 |
| 45-65% | 2021-22 | 23 | 34% | 2.06 |
| 45-65% | 2024-25 | 10 | 34% | 1.75 |

In the shallower group, none of 4,000 random shuffles of 30-day blocks between the two periods gave a difference this large. In the deeper group 3% did, so the change is only suggested there. The change therefore explains part of the parent's trend with depth, because the shallow nights from 2021-22 are the ones with the highest ratios.

**Checks on the change.**

- *Comparison stars:* the typical level of the 55 stars within 1 mag stays within 1% of the 2018-2020 level in every year, in both bands. The change in the target's green light is about 20%.
- *Another measurement:* the nightly catalogue points printed in the parent entry give the same result. For 65-85% red light, the green light left is 48% in 2021-22 (58 nights) and 61% in 2024-25 (44 nights).
- *One detector:* 195 of the 197 night pairs come from a single ZTF field and detector quadrant, and using only those gives the same numbers.

**What it says about the two explanations.** Dust gives a curved relation between green and red light. A fading component of fixed colour beside a steady star gives a straight line.

| Model, 197 nights | Chi-squared |
|---|---|
| Dust, one free ratio (2.05) | 213 |
| Dust, one ratio per period | 162 |
| Fading component of fixed colour | 696 |
| Fading component, one colour per period | 493 |
| Ordinary interstellar dust (ratio 1.40) | 905 |

- **A fading blue component beside a steady star is disfavoured.** The straight line fits badly, even with a separate colour for each period. The steady star would also have to supply no more than about 4% of the normal green light and 12% of the red, since that is all that remains at the bottom. Whatever fades is nearly all of the light.
- **Dust fits the shape, but not ordinary dust.** The best single ratio is 2.30 +/- 0.05 for 2021-22, 2.00 +/- 0.06 for 2023 and 1.80 +/- 0.03 for 2024-25. The standard extinction curve gives 1.42 for normal dust and 1.62 for its steepest usual form (R_V = 2). High ratios point to small grains. A falling ratio would then mean larger grains in front of the star later on, or a changing share of scattered light. These data cannot tell which.

## Limits

- The two brightness groups and the two periods were chosen after I saw the data, so the shuffle test overstates the significance somewhat. The parent's points come from the same telescope and largely the same images, so they check the measurement and not the sky.
- Few nights in 2021-22 fall below 45% red light, so the change cannot be tested in the deepest fades.
- The single ratios depend on the zero level: an error of 3% of the normal light in one band moves them by about 0.2. The comparison stars show no drift of that size.
- A source that changes colour as it fades, such as an accreting system in which the whole light varies, is not ruled out by the curve. A spectrum would settle that.
- In i there are only six nights after the onset with a matching r image. They give an i-to-r ratio of 0.66 +/- 0.13; ordinary dust gives 0.73.
- The images used end in 2025, so nothing here covers 2026.

## Next steps

Take a spectrum now and another in a deep fade. Dust would leave the star's absorption lines unchanged, and an accreting source would show emission lines. Near-infrared images during a fade would measure the grain size directly.
