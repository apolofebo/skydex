---
parent: gaia-dr4-508036189508423296
id: sizes-and-mismatched-ages
title: "Second eclipse found: the big cool star is 3 times larger than its hot partner, and the pair does not fit two normal stars of one age"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "ZTF, Gaia and three unused TESS sectors show the second eclipse, about 6% deep. It fixes the sizes: the cool star is 3.0 times larger. The hot star gives 66% of the red light, too much for two undisturbed stars of one age. Mass may have moved between them."
reproduce:
  command: cd findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages && python3 get.py b 508036189508423296 30.56648946 60.69071063 && python3 orbit.py && python3 fold.py && python3 cross.py && python3 tess.py && python3 stars.py 3.1 && python3 stars.py 3.5 && python3 coeval.py && LOOSE=1 python3 coeval.py
  files:
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/get.py
      label: "ZTF and Gaia light curves"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/getall.py
      label: "Finds the public Gaia file for a star"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/orbit.py
      label: "Fit of both eclipses in six bands"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/fold.py
      label: "Makes the plotted points"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/cross.py
      label: "Second eclipse: depth check and control phases"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/tess.py
      label: "TESS at the three predicted times, with controls"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/stars.py
      label: "Temperatures, dust, distance"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/stars_lib.py
      label: "Shared spectra and filter code"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/coeval.py
      label: "Test against model stars of one age"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/b_ztf.csv
      label: "ZTF light curves"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/b_gaia.csv
      label: "Gaia DR4 light curve"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/tess.csv
      label: "TESS brightness"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/folded.csv
      label: "Plotted points"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/orbit.json
      label: "Orbit numbers"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/cross.json
      label: "Second-eclipse numbers"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/tess.json
      label: "TESS numbers"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/stars_rv3.1.json
      label: "Temperatures, normal dust"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/stars_rv3.5.json
      label: "Temperatures, greyer dust"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/coeval.json
      label: "Age test"
    - path: findings/followups/gaia-dr4-508036189508423296/code/sizes-and-mismatched-ages/coeval_loose.json
      label: "Age test with much larger errors"
  data_inputs: "ZTF light curves (IRSA); Gaia DR4 epoch photometry; TESScut full-frame images of sectors 18, 58 and 85; Pan-STARRS and 2MASS magnitudes; Castelli-Kurucz spectra (STScI); filter curves (SVO); MIST v1.2 isochrones"
plot:
  mode: scatter
  x_label: "Days from the middle of the eclipse"
  y_label: "Brightness (1 = no eclipse)"
  series:
    - label: "Total eclipse, ZTF r"
      color: "#b91c1c"
      style: points
      points:
        - [-1.75, 1.011]
        - [-1.65, 1.01]
        - [-1.55, 1.012]
        - [-1.45, 0.985]
        - [-1.35, 1.005]
        - [-1.25, 0.967]
        - [-1.15, 0.998]
        - [-1.05, 0.99]
        - [-0.95, 0.989]
        - [-0.75, 0.969]
        - [-0.65, 0.893]
        - [-0.55, 0.598]
        - [-0.45, 0.456]
        - [-0.35, 0.335]
        - [-0.25, 0.357]
        - [-0.05, 0.338]
        - [0.05, 0.327]
        - [0.15, 0.367]
        - [0.25, 0.329]
        - [0.35, 0.344]
        - [0.45, 0.397]
        - [0.55, 0.624]
        - [0.65, 0.86]
        - [0.75, 0.992]
        - [0.85, 0.999]
        - [0.95, 1.002]
        - [1.05, 0.984]
        - [1.15, 0.983]
        - [1.25, 1.003]
        - [1.45, 0.985]
        - [1.55, 0.987]
        - [1.65, 0.988]
        - [1.75, 1.007]
    - label: "Total eclipse, ZTF g"
      color: "#0f766e"
      style: points
      points:
        - [-1.65, 0.895]
        - [-1.55, 1.021]
        - [-1.45, 0.94]
        - [-1.25, 0.996]
        - [-1.15, 0.976]
        - [-1.05, 1.024]
        - [-0.95, 1.07]
        - [-0.85, 1.01]
        - [-0.75, 0.976]
        - [-0.65, 0.721]
        - [-0.55, 0.508]
        - [-0.45, 0.327]
        - [-0.25, 0.146]
        - [-0.15, 0.202]
        - [0.05, 0.282]
        - [0.15, 0.185]
        - [0.25, 0.166]
        - [0.45, 0.321]
        - [0.65, 0.797]
        - [0.85, 0.917]
        - [0.95, 0.989]
        - [1.05, 0.994]
        - [1.15, 1.087]
        - [1.25, 1.018]
        - [1.35, 1.009]
        - [1.55, 1.013]
        - [1.65, 1.215]
        - [1.75, 0.977]
    - label: "Second eclipse, Gaia G"
      color: "#1d4ed8"
      style: points
      points:
        - [-1.75, 1.008]
        - [-1.55, 1.011]
        - [-1.35, 1.005]
        - [-1.25, 1.006]
        - [-1.05, 1.007]
        - [-0.85, 1.006]
        - [-0.75, 1.008]
        - [-0.55, 0.996]
        - [-0.35, 0.966]
        - [-0.25, 0.958]
        - [-0.05, 0.955]
        - [0.15, 0.94]
        - [0.25, 0.957]
        - [0.35, 0.952]
        - [0.45, 0.953]
        - [0.75, 1.003]
        - [1.65, 0.997]
    - label: "Second eclipse, ZTF r"
      color: "#d97706"
      style: points
      points:
        - [-1.65, 1.01]
        - [-1.55, 1.026]
        - [-1.45, 1.004]
        - [-1.35, 1.006]
        - [-1.25, 0.987]
        - [-1.05, 0.995]
        - [-0.95, 0.981]
        - [-0.85, 1.03]
        - [-0.75, 0.985]
        - [-0.65, 1.003]
        - [-0.55, 0.991]
        - [-0.45, 0.957]
        - [-0.35, 0.958]
        - [-0.25, 0.966]
        - [-0.15, 0.946]
        - [-0.05, 0.952]
        - [0.05, 0.949]
        - [0.15, 0.952]
        - [0.35, 0.965]
        - [0.45, 0.984]
        - [0.75, 0.991]
        - [0.85, 1.0]
        - [1.05, 1.018]
        - [1.15, 1.008]
        - [1.25, 1.02]
        - [1.35, 0.993]
        - [1.45, 1.018]
        - [1.55, 1.001]
        - [1.65, 1.006]
        - [1.75, 1.003]
evidence:
  - label: "Second eclipse"
    value: "6.1% +/- 0.2% in Gaia G and 5.2% +/- 0.6% in ZTF r, centred at phase 0.502"
  - label: "TESS check"
    value: "a dip at all three predicted times: 8%, 5% and 6% of the light"
  - label: "Period"
    value: "33.08113 +/- 0.00006 d, total eclipse at HJD 2459581.9917 +/- 0.0023"
  - label: "Sizes"
    value: "cool star 0.113 +/- 0.003 of the orbit, hot star 0.037 +/- 0.001; ratio 3.03 +/- 0.07"
  - label: "Orbit"
    value: "tilt 88.2 +/- 0.3 degrees; eccentricity below 0.075"
  - label: "Two normal stars of one age"
    value: "rejected: misfit at least 1,285, against about 8 if the ages may differ"
---

The entry found total eclipses every 33.08 days: a hot star goes fully behind a larger, cooler one. It put a limit of about 0.05 mag on the second eclipse, when the hot star crosses the front of the cool one. It gave no sizes and did not use TESS. All of that can be done with public data. The total eclipse itself, its period and the entry's reading of it are confirmed.

## Findings

**The second eclipse is real.** It is centred at phase 0.502. I measured the same dip at up to 75 control phases.

| Band | Depth | Highest control |
|---|---|---|
| Gaia G | 6.1% +/- 0.2% | 0.7% |
| Gaia RP | 6.0% +/- 0.8% | 2.6% |
| ZTF i | 8.9% +/- 0.8% | 3.7% |
| ZTF r | 5.2% +/- 0.6% | 1.0% |
| ZTF g | 4.0% +/- 1.8% | 3.4% |

**TESS agrees.** Three second eclipses fall in the unused sectors. Only the depth and a sloping baseline were fitted.

| Sector | Predicted centre (BTJD) | Depth | Controls as deep |
|---|---|---|---|
| 18 | 1804.66 | 8% | 0 of 65 |
| 58 | 2896.34 | 5% | 3 of 89 |
| 85 | 3624.13 | 6% | 0 of 58 |

The orbit model predicts about 6%. TESS did not cover any total eclipse.

**Sizes.** I fitted both eclipses in six bands together.

| Quantity | Value |
|---|---|
| Cool star radius / orbit size | 0.113 +/- 0.003 |
| Hot star radius / orbit size | 0.037 +/- 0.001 |
| Tilt | 88.2 +/- 0.3 degrees |
| Eccentricity | below 0.075 (97.5%) |
| Hot star's share of the light | 82% in g, 66% in r, 61% in G, 55% in RP |

For a total mass of 4 suns the radii are about 7.8 and 2.6 solar radii. They grow only as the cube root of the mass.

There is a built-in check. The timing of the total eclipse alone gives a size ratio, and so predicts the depth of the second eclipse. The measured depth is 0.80 +/- 0.11 of that prediction, which is 1.8 sigma from an exact match.

**Two normal stars of one age do not fit.** Two stars born together must lie on one age line. The heavier one swells first, so a normal giant is heavier than its partner, and it should be bright. Here the hot star has only about a tenth of the giant's area, yet it gives 66% of the red light. I compared the binary with all pairs in the MIST star models, from ages of 70 million to 14 billion years and four metal contents. Dust amount, dust type and distance were free.

| Model pairs | Best misfit | Hot star's share in r |
|---|---|---|
| Same age | 1,285 to 2,378 | 44% to 50% |
| Same age, errors made much larger | 77 to 140 | 44% to 50% |
| Any two ages | 8 to 9 | 66% (as observed) |

When the ages may differ, the models want a hot star of about 3 to 4 suns and a lighter giant of about 1 to 2. A giant lighter than its unevolved partner is the known sign that mass has moved from one star to the other. That is my reading, not a measurement.

## Limits

- **No velocities exist, so no mass is measured.** The masses above come from models of undisturbed stars. If mass did move, those models do not strictly apply to this pair.
- The temperatures depend on the kind of dust, which dims this star heavily. With normal dust (Rv = 3.1) I get 4,430 K and 9,750 K. With greyer dust (Rv = 3.5), which fits better, I get 4,810 K and 12,500 K. The age test allowed for this.
- An unseen third star that is red would add to the cool light. That would make the giant even fainter and the mismatch worse.
- The giant is now far smaller than the space it could fill before losing mass. So if it lost mass, it has since shrunk, or the history was more complicated. I cannot explain this part.
- For a total mass of 4 suns the brightness gives a distance of 4.7 to 4.9 kpc, or a parallax of about 0.21 mas. Gaia's is 0.28 +/- 0.07, or about 0.31 after the usual correction. That is about 1.5 sigma apart.
- The ZTF i depth rests on 25 points and is deeper than the 5.4% the model gives.
- TESS is noisy here. The star is faint, and an equally bright one lies 14 arcsec away. Scattered light affects sectors 58 and 85. ZTF and Gaia separate the two stars and carry the result.

## Next steps

Spectra would decide it. The giant can be seen alone for about 0.8 days in each total eclipse. For a total mass of 4 suns the two stars move at about 105 km/s relative to each other. If mass has moved, the giant should take the larger part of that. Best nights are 8 days before or after an eclipse. Dates in UTC, good to about 0.1 hours for the total eclipse:

| Total eclipse | Second eclipse |
|---|---|
| 2026-12-26 22:53 | 2027-01-12 13:36 |
| 2027-01-29 00:50 | 2027-02-14 15:33 |
| 2027-03-03 02:47 | 2027-03-19 17:30 |
| 2027-04-05 04:44 | 2027-04-21 19:27 |
