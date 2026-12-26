---
parent: elg-13-j013147
id: true-period-51-days
title: "The period is 51.0155 days, not 30.609: six eclipses predicted by the entry are missing, and the orbit is strongly oval"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "TESS has nine sectors on this pair and the entry used three. In the others, six eclipses predicted by the 30.609-day period are not there, and four fall at other times. A period of 51.0155 days fits all ten measured eclipses to 0.3 minutes. The orbit is strongly oval (0.338)."
reproduce:
  command: cd findings/followups/elg-13-j013147/code/true-period-51-days && python3 tess.py && python3 times.py && python3 shape.py && python3 weigh.py && python3 final.py
  files:
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/tess.py
      label: "Light curves from the full-frame images of all nine sectors"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/times.py
      label: "Eclipse times, both clocks tested, search over all periods"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/shape.py
      label: "Fit of both eclipse shapes"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/weigh.py
      label: "Velocity test"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/final.py
      label: "Control clocks, sizes, dates, plotted points"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/getsb2.py
      label: "Check of the Gaia two-line velocity table (no entry)"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/getall.py
      label: "Reader for the public Gaia velocity files"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/folded.csv
      label: "Plotted points"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/times.json
      label: "Eclipse times and tests"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/shape.json
      label: "Shape fit numbers"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/weigh.json
      label: "Velocity test numbers"
    - path: findings/followups/elg-13-j013147/code/true-period-51-days/final.json
      label: "Control, size and date numbers"
  data_inputs: "TESScut full-frame images of sectors 2, 3, 29, 30, 69, 104, 105, 106 and 107; Gaia DR4 visit velocities (public files); Gaia DR3 positions"
plot:
  mode: scatter
  x_label: "Hours from the predicted time"
  y_label: "Brightness (%)"
  series:
    - label: "First eclipse, 51.0155 d"
      color: "#1d4ed8"
      style: line
      points:
        - [-5.0, 99.98]
        - [-4.8, 100.13]
        - [-4.6, 100.11]
        - [-4.4, 100.07]
        - [-4.2, 100.1]
        - [-4.0, 100.26]
        - [-3.8, 99.92]
        - [-3.6, 100.02]
        - [-3.4, 100.03]
        - [-3.2, 100.08]
        - [-3.0, 99.28]
        - [-2.8, 97.61]
        - [-2.6, 96.02]
        - [-2.4, 93.52]
        - [-2.2, 90.78]
        - [-2.0, 87.79]
        - [-1.8, 85.05]
        - [-1.6, 81.6]
        - [-1.4, 78.16]
        - [-1.2, 74.74]
        - [-1.0, 70.86]
        - [-0.8, 67.64]
        - [-0.6, 64.78]
        - [-0.4, 61.78]
        - [-0.2, 59.6]
        - [0.0, 58.8]
        - [0.2, 59.49]
        - [0.4, 61.54]
        - [0.6, 64.58]
        - [0.8, 67.6]
        - [1.0, 71.21]
        - [1.2, 74.51]
        - [1.4, 77.93]
        - [1.6, 81.41]
        - [1.8, 84.78]
        - [2.0, 88.36]
        - [2.2, 90.78]
        - [2.4, 93.38]
        - [2.6, 95.51]
        - [2.8, 97.65]
        - [3.0, 99.17]
        - [3.2, 99.97]
        - [3.4, 100.15]
        - [3.6, 100.19]
        - [3.8, 100.1]
        - [4.0, 100.08]
        - [4.2, 100.34]
        - [4.4, 100.19]
        - [4.6, 100.11]
        - [4.8, 100.24]
        - [5.0, 100.15]
    - label: "Second eclipse, 51.0155 d"
      color: "#0f766e"
      style: line
      points:
        - [-5.0, 99.96]
        - [-4.8, 99.94]
        - [-4.6, 99.96]
        - [-4.4, 100.0]
        - [-4.2, 100.05]
        - [-4.0, 99.75]
        - [-3.8, 98.97]
        - [-3.6, 97.67]
        - [-3.4, 96.25]
        - [-3.2, 94.36]
        - [-3.0, 92.52]
        - [-2.8, 90.22]
        - [-2.6, 87.55]
        - [-2.4, 84.58]
        - [-2.2, 82.14]
        - [-2.0, 79.32]
        - [-1.8, 76.4]
        - [-1.6, 73.14]
        - [-1.4, 70.22]
        - [-1.2, 67.54]
        - [-1.0, 64.81]
        - [-0.8, 61.9]
        - [-0.6, 59.57]
        - [-0.4, 57.16]
        - [-0.2, 56.07]
        - [0.0, 55.57]
        - [0.2, 56.24]
        - [0.4, 57.18]
        - [0.6, 59.61]
        - [0.8, 61.77]
        - [1.0, 64.58]
        - [1.2, 67.01]
        - [1.4, 70.6]
        - [1.6, 73.49]
        - [1.8, 76.18]
        - [2.0, 79.39]
        - [2.2, 81.76]
        - [2.4, 84.97]
        - [2.6, 87.59]
        - [2.8, 89.96]
        - [3.0, 91.95]
        - [3.2, 94.12]
        - [3.4, 96.08]
        - [3.6, 97.78]
        - [3.8, 98.79]
        - [4.0, 99.77]
        - [4.2, 100.04]
        - [4.4, 99.88]
        - [4.6, 99.89]
        - [4.8, 99.92]
        - [5.0, 99.91]
    - label: "Six times where 30.609 d predicts an eclipse"
      color: "#b91c1c"
      style: points
      points:
        - [-5.04, 99.99]
        - [-5.02, 100.01]
        - [-5.01, 100.24]
        - [-5.0, 100.13]
        - [-4.89, 99.98]
        - [-4.68, 99.99]
        - [-4.65, 99.86]
        - [-4.64, 99.98]
        - [-4.63, 99.97]
        - [-4.61, 100.35]
        - [-4.56, 100.17]
        - [-4.34, 100.16]
        - [-4.26, 100.09]
        - [-4.24, 99.7]
        - [-4.23, 100.1]
        - [-4.22, 100.1]
        - [-4.01, 99.96]
        - [-3.89, 99.97]
        - [-3.87, 99.59]
        - [-3.85, 99.52]
        - [-3.83, 100.05]
        - [-3.68, 100.23]
        - [-3.64, 100.11]
        - [-3.56, 99.9]
        - [-3.48, 99.97]
        - [-3.46, 100.03]
        - [-3.44, 99.91]
        - [-3.34, 100.04]
        - [-3.23, 100.15]
        - [-3.14, 99.97]
        - [-3.09, 99.39]
        - [-3.07, 99.89]
        - [-3.05, 100.92]
        - [-3.01, 100.09]
        - [-2.89, 100.09]
        - [-2.7, 100.02]
        - [-2.68, 100.06]
        - [-2.68, 100.17]
        - [-2.67, 99.6]
        - [-2.64, 99.85]
        - [-2.56, 99.85]
        - [-2.34, 100.21]
        - [-2.31, 99.72]
        - [-2.29, 99.88]
        - [-2.28, 100.26]
        - [-2.23, 100.27]
        - [-2.14, 100.0]
        - [-2.01, 100.41]
        - [-1.92, 99.6]
        - [-1.9, 100.34]
        - [-1.89, 99.86]
        - [-1.89, 100.24]
        - [-1.68, 100.27]
        - [-1.64, 100.05]
        - [-1.56, 99.91]
        - [-1.54, 100.08]
        - [-1.52, 99.64]
        - [-1.5, 99.58]
        - [-1.34, 100.19]
        - [-1.23, 99.99]
        - [-1.15, 99.77]
        - [-1.14, 100.03]
        - [-1.13, 100.21]
        - [-1.11, 99.78]
        - [-1.01, 100.25]
        - [-0.89, 100.39]
        - [-0.76, 100.16]
        - [-0.74, 99.77]
        - [-0.72, 100.05]
        - [-0.68, 100.26]
        - [-0.64, 100.05]
        - [-0.56, 99.76]
        - [-0.37, 99.99]
        - [-0.35, 99.9]
        - [-0.34, 100.31]
        - [-0.33, 99.24]
        - [-0.23, 99.94]
        - [-0.14, 99.92]
        - [-0.01, 100.0]
        - [0.02, 99.87]
        - [0.04, 99.9]
        - [0.06, 99.98]
        - [0.11, 99.84]
        - [0.32, 100.11]
        - [0.36, 100.05]
        - [0.41, 100.11]
        - [0.43, 99.88]
        - [0.44, 100.33]
        - [0.45, 100.12]
        - [0.66, 100.2]
        - [0.77, 100.27]
        - [0.8, 100.24]
        - [0.82, 99.95]
        - [0.84, 100.13]
        - [0.86, 100.0]
        - [0.99, 99.84]
        - [1.11, 100.05]
        - [1.19, 99.63]
        - [1.21, 100.16]
        - [1.22, 100.44]
        - [1.32, 100.14]
        - [1.36, 100.06]
        - [1.44, 100.14]
        - [1.58, 100.46]
        - [1.6, 99.59]
        - [1.61, 99.86]
        - [1.66, 100.67]
        - [1.77, 99.95]
        - [1.86, 100.01]
        - [1.97, 99.89]
        - [1.98, 100.1]
        - [1.99, 99.91]
        - [2.0, 100.62]
        - [2.11, 100.23]
        - [2.32, 100.09]
        - [2.35, 100.06]
        - [2.36, 99.88]
        - [2.37, 99.79]
        - [2.39, 100.05]
        - [2.44, 100.14]
        - [2.66, 99.91]
        - [2.74, 99.63]
        - [2.76, 99.76]
        - [2.77, 100.23]
        - [2.78, 100.2]
        - [2.86, 99.94]
        - [2.99, 99.98]
        - [3.11, 100.04]
        - [3.13, 100.3]
        - [3.15, 100.38]
        - [3.17, 100.0]
        - [3.32, 100.02]
        - [3.36, 99.92]
        - [3.44, 100.16]
        - [3.52, 99.58]
        - [3.54, 99.71]
        - [3.56, 99.83]
        - [3.66, 99.55]
        - [3.77, 100.14]
        - [3.86, 99.94]
        - [3.91, 99.77]
        - [3.93, 100.26]
        - [3.95, 99.94]
        - [3.99, 99.86]
        - [4.11, 100.16]
        - [4.3, 99.91]
        - [4.32, 99.87]
        - [4.32, 100.17]
        - [4.34, 99.69]
        - [4.36, 100.05]
        - [4.44, 99.83]
        - [4.66, 99.78]
        - [4.69, 100.14]
        - [4.71, 99.99]
        - [4.72, 99.97]
        - [4.77, 99.81]
        - [4.86, 99.87]
        - [4.99, 99.61]
evidence:
  - label: "New data"
    value: "six more TESS sectors (3, 29, 30, 104, 105, 106) and 78 single Gaia velocities"
  - label: "Period"
    value: "51.01553 +/- 0.00003 d; ten eclipses fit to 0.3 minutes (rms)"
  - label: "Entry's 30.609 d"
    value: "fails: no eclipse (under 0.3%) at six predicted times, where 35-39% is expected"
  - label: "Eccentricity"
    value: "0.338; second eclipse at 0.3014 of the cycle"
  - label: "Gaia velocities"
    value: "follow the new clock (gain 20.2; best of 800 control clocks 8.1; entry clock 0.0)"
  - label: "Stars"
    value: "nearly equal, size ratio 1.02; about 0.65 and 0.67 solar radii for 0.73 solar masses each"
---

The entry built its period from TESS sectors 2, 69 and 107. TESS also observed the star in sectors 3, 29, 30, 104, 105 and 106. I measured all nine in the same way.

## Findings

**The 30.609-day period fails.** It predicts six eclipses in the added sectors that did not happen. The light stayed level to 0.3% or better, where a drop of more than a third was due.

| Predicted by 30.609 d (BTJD) | Sector | Drop seen |
|---|---|---|
| 1392.00 | 3 | none |
| 2096.01 | 29 | none |
| 2111.39 | 29 | none |
| 4208.05 | 105 | none |
| 4223.43 | 105 | none |
| 4238.66 | 106 | none |

Deep eclipses did happen at 2090.98, 4182.61 and 4218.25, where it predicts nothing. Only the two in sector 30 fit both clocks. Sector 106 also starts in the middle of one, at 4233.5.

**A period of 51.0155 days fits everything.**

| Eclipse | Times seen (BTJD) |
|---|---|
| First (40% deep, 3.0 h wide at half depth) | 1361.3844, 2126.6171, 3197.9429, 4218.2537, 4269.2689 |
| Second (43% deep, 3.9 h wide) | 1376.7576, 2090.9752, 2141.9905, 4182.6121, 4284.6427 |

The ten times fit a straight clock with a scatter of 0.3 minutes, and the partial one in sector 106 fits too. No eclipse is missing. I also tried every period from 3 to 120 days, allowing two eclipses per orbit at any spacing. Only 51.015 days explains all the eclipses without predicting some that are missing. The next best, 25.508 days, predicts eight that are missing.

**How the wrong period arose.** The first and second eclipses are 15.37 days apart. That is close to half of 30.6 days, so the pair looked like two halves of a 30.6-day circular orbit. The real gaps are 15.37 and 35.64 days. The three sectors used are 36 and 57 true cycles after the start. That is almost exactly 60 and 95 cycles of the wrong period, because 51.0155 x 3 = 30.609 x 5.

**The orbit is strongly oval.** The uneven gaps and the different widths fix its shape.

| Quantity | Entry | This work |
|---|---|---|
| Eccentricity | at least 0.0036 | 0.338 |
| e cos(omega) | +0.0036 | -0.315 |
| Second eclipse at | 0.5023 of the cycle | 0.3014 |
| Tilt | - | 89.84 degrees |

**Gaia's velocities agree.** Gaia fitted 78 single visits as if this were one star, so each velocity belongs to one star, the other, or a mixture. They range from -17 to +66 km/s. I tested whether the extremes come when each clock says the stars move fastest.

| Clock | Gain over no motion |
|---|---|
| 51.0155 d, orbit shape from the eclipses | 20.2 |
| 30.609 d (entry) | 0.0 |
| 400 clocks with the right period, started at a wrong moment | at most 8.1 |
| 400 clocks with periods from 35 to 48 d | at most 6.6 |

In a wider set of 200 periods from 31 to 87 days the highest was 17.9, still below the true clock.

**The stars.** They are nearly equal: the second is 2% larger and gives 1.16 times the light. Split between two stars, Gaia's brightness suits stars of about K4 or K5, each about 0.73 solar masses, and not K1. With that mass their radii are 0.65 and 0.67 solar radii.

## Limits

- **I could not weigh the stars.** The velocity test prefers about 22 km/s for each star. Normal stars of this brightness need about 35. Gaia blends the two sets of lines, which pulls the speeds down. So the velocities support the clock, but they give no masses, and the radii above rest on an assumed mass.
- The star is not in Gaia's table of two-line velocities or in its table of orbits.
- The errors of the shape fit are formal. I assumed the same edge darkening for both stars and almost no light from a third star.
- The period and the missing eclipses do not depend on any of these choices.

## Next steps

A few spectra that separate the two sets of lines would give both masses. The best time is 4 to 10 days after a first eclipse, when the stars move fastest. Coming eclipses (UTC, good to a few minutes):

| First eclipse | Second eclipse |
|---|---|
| 2027-01-16 19:34 | 2027-02-01 04:32 |
| 2027-03-08 19:56 | 2027-03-24 04:55 |
| 2027-04-28 20:19 | 2027-05-14 05:17 |
| 2027-06-18 20:41 | 2027-07-04 05:39 |

I suggest correcting the period, the eccentricity, the phase of the second eclipse and the spectral types in the entry. The pair itself is real.
