---
parent: gaia-dr4-6211778390953898752
id: eclipse-times-show-the-third-star
title: "Eclipse times shift by up to 90 minutes and match the third star seen by Gaia"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "Two more TESS sectors show that the eclipses do not keep a fixed schedule. A third star of about 0.26 suns on the 1256-day Gaia orbit explains all eight times. The orbit of the pair is clearly oval. The tilt between the two orbits stays open."
reproduce:
  command: cd findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star && python3 tess.py && python3 times.py && python3 two.py && python3 tri.py dur 40
  files:
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/tess.py
      label: "Downloads and measures the TESS cutouts"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/look.py
      label: "First look at the eclipses"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/gep.csv
      label: "Gaia DR4 epoch photometry"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/nss.csv
      label: "Gaia DR4 orbit of the third body"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/times.py
      label: "Eclipse times"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/times.json
      label: "Times and errors"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/depth.py
      label: "Eclipse depths by sector"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/depth.json
      label: "Depth results"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/two.py
      label: "Test of a fixed schedule"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/tri.py
      label: "Three stars under gravity, with wrong-date controls"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/tri_free.json
      label: "Fits without the eclipse lengths"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/tri_dur.json
      label: "Fits with the eclipse lengths, and 40 wrong dates"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/fake2.py
      label: "Wrong dates with all choices of the mirror times"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/fake2.json
      label: "Results for these"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/mass.py
      label: "Other masses and mirror times"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/mass.json
      label: "Results for these"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/predict.py
      label: "Future eclipses and plot curve"
    - path: findings/followups/gaia-dr4-6211778390953898752/code/eclipse-times-show-the-third-star/predict.json
      label: "Predictions"
  data_inputs: "TESS full-frame cutouts (TESScut), sectors 11, 38 and 65; Gaia DR4 epoch photometry and nss_two_body_orbit"
plot:
  mode: scatter
  x_label: "Orbits of the pair since May 2019"
  y_label: "Minutes late against a fixed period of 22.19369 days"
  series:
    - label: "Main eclipse, measured"
      color: "#2563eb"
      style: points
      points:
        - [0, 0.0]
        - [34, -22.8]
        - [67, 0.1]
        - [-12, -14.9]
        - [-71, -1.9]
    - label: "Second eclipse, measured"
      color: "#ea580c"
      style: points
      points:
        - [0, 0.0]
        - [66, 90.5]
        - [-11, -0.0]
    - label: "Main eclipse, three-star model"
      color: "#2563eb"
      style: line
      points:
        - [-74, -11.2]
        - [-72, -2.6]
        - [-70, -7.3]
        - [-68, -23.5]
        - [-66, -35.5]
        - [-64, -34.9]
        - [-62, -26.7]
        - [-60, -17.5]
        - [-58, -10.6]
        - [-56, -6.5]
        - [-54, -4.8]
        - [-52, -5.0]
        - [-50, -6.6]
        - [-48, -9.1]
        - [-46, -12.3]
        - [-44, -15.9]
        - [-42, -19.8]
        - [-40, -23.8]
        - [-38, -27.8]
        - [-36, -31.6]
        - [-34, -35.1]
        - [-32, -38.1]
        - [-30, -40.3]
        - [-28, -41.2]
        - [-26, -40.2]
        - [-24, -36.6]
        - [-22, -29.5]
        - [-20, -18.4]
        - [-18, -5.2]
        - [-16, 3.9]
        - [-14, -0.1]
        - [-12, -16.1]
        - [-10, -28.6]
        - [-8, -28.5]
        - [-6, -20.4]
        - [-4, -11.2]
        - [-2, -4.1]
        - [0, 0.2]
        - [2, 2.0]
        - [4, 1.8]
        - [6, 0.3]
        - [8, -2.2]
        - [10, -5.4]
        - [12, -9.0]
        - [14, -12.8]
        - [16, -16.8]
        - [18, -20.8]
        - [20, -24.7]
        - [22, -28.2]
        - [24, -31.2]
        - [26, -33.4]
        - [28, -34.3]
        - [30, -33.4]
        - [32, -29.9]
        - [34, -23.0]
        - [36, -12.1]
        - [38, 1.1]
        - [40, 10.6]
        - [42, 7.3]
        - [44, -8.4]
        - [46, -21.4]
        - [48, -21.8]
        - [50, -13.8]
        - [52, -4.5]
        - [54, 2.7]
        - [56, 7.1]
        - [58, 9.0]
        - [60, 8.9]
        - [62, 7.5]
        - [64, 5.0]
        - [66, 1.8]
        - [68, -1.7]
        - [70, -5.6]
    - label: "Second eclipse, three-star model"
      color: "#ea580c"
      style: line
      points:
        - [-74, -165.9]
        - [-72, -161.2]
        - [-70, -138.4]
        - [-68, -104.6]
        - [-66, -80.3]
        - [-64, -72.6]
        - [-62, -75.1]
        - [-60, -80.7]
        - [-58, -85.9]
        - [-56, -89.8]
        - [-54, -92.2]
        - [-52, -93.3]
        - [-50, -93.4]
        - [-48, -92.6]
        - [-46, -91.2]
        - [-44, -89.3]
        - [-42, -86.9]
        - [-40, -84.1]
        - [-38, -81.0]
        - [-36, -77.7]
        - [-34, -74.3]
        - [-32, -70.8]
        - [-30, -67.4]
        - [-28, -64.6]
        - [-26, -62.8]
        - [-24, -62.7]
        - [-22, -65.1]
        - [-20, -70.0]
        - [-18, -74.7]
        - [-16, -70.9]
        - [-14, -49.0]
        - [-12, -15.4]
        - [-10, 9.8]
        - [-8, 18.4]
        - [-6, 16.2]
        - [-4, 10.7]
        - [-2, 5.4]
        - [0, 1.4]
        - [2, -1.1]
        - [4, -2.3]
        - [6, -2.4]
        - [8, -1.7]
        - [10, -0.4]
        - [12, 1.5]
        - [14, 3.9]
        - [16, 6.6]
        - [18, 9.7]
        - [20, 13.0]
        - [22, 16.5]
        - [24, 20.0]
        - [26, 23.4]
        - [28, 26.3]
        - [30, 28.2]
        - [32, 28.4]
        - [34, 26.2]
        - [36, 21.4]
        - [38, 16.5]
        - [40, 19.5]
        - [42, 40.3]
        - [44, 73.8]
        - [46, 99.9]
        - [48, 109.2]
        - [50, 107.5]
        - [52, 102.0]
        - [54, 96.6]
        - [56, 92.5]
        - [58, 90.0]
        - [60, 88.7]
        - [62, 88.5]
        - [64, 89.1]
        - [66, 90.4]
        - [68, 92.3]
        - [70, 94.6]
evidence:
  - label: "TESS sectors"
    value: "three (11, 38, 65), not one; eclipses in all of them"
  - label: "Fixed schedule"
    value: "ruled out: chi-square 730 for 5 degrees of freedom"
  - label: "Gap from main to second eclipse"
    value: "about 90 minutes longer in 2023 than in 2019"
  - label: "With a third star"
    value: "chi-square 2.4 with the date of closest approach from Gaia"
  - label: "Wrong dates of closest approach"
    value: "40 tried, lowest chi-square 7.6"
  - label: "Third star"
    value: "about 0.26 suns, if the pair has 1.4 suns together"
  - label: "Oval orbit of the pair"
    value: "e about 0.2 to 0.25; the entry calls it slightly eccentric"
---

The entry finds a pair of stars that eclipse each other every 22.19 days. Gaia also sees the pair wobble with a period of 1256 days, so the entry suggests a third body. As a next step it asks for eclipse times. I measured them and tested whether they agree with the Gaia orbit.

## Findings

**There are three TESS sectors, not one.** The entry says only one sector exists. The star is also in sector 38 (2021) and sector 65 (2023). Sector 38 has a main eclipse. Its second eclipse falls into a gap in the data. Sector 65 has both eclipses.

**The eclipses do not keep a fixed schedule.** The table compares eight times with a period of 22.19369 days. That period is set by the main eclipses of 2019 and 2023, so these two are zero by choice.

| Eclipse | Source | Time (BJD - 2457000) | Late by (minutes) |
|---|---|---|---|
| Main, 2015 | Gaia, one point | 26.463 | -2 |
| Main, 2018 | Gaia, one point | 1335.882 | -15 |
| Main, 2019 | TESS 11 | 1602.2163 +- 0.0006 | 0 |
| Main, 2021 | TESS 38 | 2356.7859 +- 0.0007 | -23 |
| Main, 2023 | TESS 65 | 3089.1936 +- 0.0006 | 0 |
| Second, 2018 | Gaia, one point | 1369.971 | 0 |
| Second, 2019 | TESS 11 | 1614.102 +- 0.003 | 0 |
| Second, 2023 | TESS 65 | 3078.948 +- 0.001 | +90 |

The second eclipses are counted from the one in 2019. The main eclipse of 2021 came 23 minutes early. By 2023 the gap from main to second eclipse had grown by about 90 minutes. Two stars alone with a fixed period and a fixed gap give a chi-square of 730 for 5 degrees of freedom. The main eclipses alone also fail, with 266 for 3.

**A third star on the Gaia orbit explains the times.** I computed the motion of three stars under gravity. The period, shape, tilt and date of closest approach of the outer orbit were tied to the Gaia values within their errors. The best fit has a chi-square of 2.4, including these ties. The third star then has about 0.26 suns, if the pair has 1.4 suns together. For a pair of 1.2 or 1.6 suns it has 0.23 or 0.27.

**The orbit of the pair is clearly oval.** The entry calls the orbit slightly eccentric, because the second eclipse is close to the middle. But the main eclipse lasts about 1.7 times longer than the second. If both are nearly central, this gives e of 0.2 to 0.25, with the long axis roughly along our line of sight. Fits that were not given the eclipse lengths preferred the same direction and a similar size.

**The tilt between the two orbits is open.** Good fits exist for a flat system (tilt 1 degree, chi-square 2.9), for tilts of 20 to 30 degrees (1.9 to 2.4), and for a third star that moves the other way round (about 3).

## Controls

- **Wrong dates.** I shifted the Gaia date of closest approach by 15% to 85% of the outer period, 40 times, and fitted again. The lowest chi-square values were 7.6, 7.9 and 8.5. Most were between 15 and 25. The real date gives 2.4. It had 60 starting points and each wrong date had 28, but runs with 28 for the real date, with a lighter and a heavier pair, gave 2.9 and 2.1.
- **Mirror times.** A single Gaia point during an eclipse allows two times, one before and one after the middle. I used the pair of times that fits best for the real date. To be fair, I gave 20 of the wrong dates all four choices too. The lowest value among them was 8.6.
- **Other choice for the real date.** The other time for 2015 gives a chi-square of 44, and the other one for 2018 gives 10.

## Limits

- The model has 12 free numbers. Five are tied to Gaia, so 7 are really free for 8 times, plus weak rules on depth, eclipse length and wobble size. The low chi-square alone proves little. The evidence is that wrong dates do worse, and that the fixed schedule fails.
- Three of the eight times rest on one Gaia point each. They assume that the eclipse shape in Gaia is the same as in TESS.
- The second eclipse in TESS sector 11 lies in frames flagged for stray light. Its depth there is not reliable, and its time is less safe than its error says. The failure of the main eclipses does not depend on it.
- The mass assumes that the third star gives no light. If it shines, it must be heavier. The masses of the pair are assumed.
- TESS times can be off by up to about a minute for a single star. The shifts are much larger.

## Next steps

One good main eclipse would test the model, and two would narrow the tilt. The times are for the centre of the solar system. The line in the plot is the flat system. The range covers all fits with a chi-square below 6.

| Main eclipse (BJD, TDB) | Date | Range (minutes) | Against the fixed period |
|---|---|---|---|
| 2461487.393 | 2027-03-22 21:26 | -10 to +4 | 4 minutes early |
| 2461576.165 | 2027-06-19 15:58 | -14 to +4 | 8 minutes early |
| 2461775.902 | 2028-01-05 09:39 | -12 to +7 | 17 minutes early |
| 2461953.464 | 2028-06-30 23:07 | -18 to +21 | the same |

The star has a brightness of 16.1 mag and fades by 0.9 mag, so a telescope of 0.4 m or more is enough. Velocities from spectra would give the masses.
