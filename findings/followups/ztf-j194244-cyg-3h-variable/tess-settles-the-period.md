---
parent: ztf-j194244-cyg-3h-variable
id: tess-settles-the-period
title: "TESS settles the period: 3.389 hours, not 3.949, and the wave keeps time with ZTF"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "The entry left two periods open because ZTF observes from one site, once a night. TESS watches without daily gaps. In seven TESS sectors the strongest signal between 1.5 and 8 hours is at 3.3894 h, in phase with ZTF, and there is nothing at 3.949 h."
reproduce:
  command: cd findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period && python3 ztf.py && python3 gaiaphot.py && python3 audit.py && python3 tess2.py && python3 colour.py
  files:
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/ztf.py
      label: "Download of the ZTF light curves"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/tess.py
      label: "Download of the TESS images"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/tess2.py
      label: "Period test in TESS and ZTF, with controls"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/audit.py
      label: "Periodogram tools and first look at all surveys"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/colour.py
      label: "Wave in each colour; test of a doubled period"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/gaiaphot.py
      label: "Gaia DR4 visit brightness"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/getall.py
      label: "Reader for the public Gaia files"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/ztf.csv
      label: "ZTF measurements used"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/gaia_epoch.csv
      label: "Gaia DR4 visits of the target and neighbours"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/tess2.json
      label: "Period test numbers"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/colour.json
      label: "Colour numbers"
    - path: findings/followups/ztf-j194244-cyg-3h-variable/code/tess-settles-the-period/tess_power_binned.csv
      label: "TESS periodogram (plotted points)"
  data_inputs: "TESScut full-frame images of sectors 14, 41, 54, 55, 74, 75 and 81; ZTF light curves in g, r and i (IRSA); Gaia DR4 epoch photometry (public files)"
plot:
  mode: scatter
  x_label: "Cycles per day"
  y_label: "Strength in TESS (chi-square gain)"
  series:
    - label: "TESS, seven sectors"
      color: "#1d4ed8"
      style: line
      points:
        - [4.5, 7.99]
        - [4.52, 6.91]
        - [4.54, 15.57]
        - [4.56, 9.61]
        - [4.58, 6.57]
        - [4.6, 6.12]
        - [4.62, 6.78]
        - [4.64, 4.14]
        - [4.66, 7.56]
        - [4.68, 5.74]
        - [4.7, 7.5]
        - [4.72, 9.31]
        - [4.74, 12.38]
        - [4.76, 5.95]
        - [4.78, 8.97]
        - [4.8, 8.89]
        - [4.82, 11.88]
        - [4.84, 4.77]
        - [4.86, 7.3]
        - [4.88, 3.43]
        - [4.9, 4.89]
        - [4.92, 7.6]
        - [4.94, 6.76]
        - [4.96, 7.87]
        - [4.98, 17.63]
        - [5.0, 13.79]
        - [5.02, 7.33]
        - [5.04, 14.87]
        - [5.06, 13.3]
        - [5.08, 8.83]
        - [5.1, 9.58]
        - [5.12, 9.88]
        - [5.14, 7.82]
        - [5.16, 8.67]
        - [5.18, 11.22]
        - [5.2, 5.85]
        - [5.22, 4.94]
        - [5.24, 7.67]
        - [5.26, 11.64]
        - [5.28, 8.69]
        - [5.3, 7.09]
        - [5.32, 10.94]
        - [5.34, 6.3]
        - [5.36, 8.65]
        - [5.38, 4.89]
        - [5.4, 6.0]
        - [5.42, 6.18]
        - [5.44, 5.71]
        - [5.46, 5.0]
        - [5.48, 6.88]
        - [5.5, 4.83]
        - [5.52, 7.5]
        - [5.54, 5.49]
        - [5.56, 8.77]
        - [5.58, 9.89]
        - [5.6, 6.52]
        - [5.62, 7.26]
        - [5.64, 5.07]
        - [5.66, 6.05]
        - [5.68, 7.77]
        - [5.7, 15.43]
        - [5.72, 11.92]
        - [5.74, 8.55]
        - [5.76, 12.23]
        - [5.78, 17.3]
        - [5.8, 16.43]
        - [5.82, 4.91]
        - [5.84, 10.71]
        - [5.86, 12.37]
        - [5.88, 11.04]
        - [5.9, 7.99]
        - [5.92, 7.19]
        - [5.94, 7.24]
        - [5.96, 12.47]
        - [5.98, 20.2]
        - [6.0, 13.02]
        - [6.02, 10.97]
        - [6.04, 26.05]
        - [6.06, 23.77]
        - [6.08, 8.73]
        - [6.1, 9.24]
        - [6.12, 8.94]
        - [6.14, 9.61]
        - [6.16, 18.4]
        - [6.18, 17.22]
        - [6.2, 7.56]
        - [6.22, 11.2]
        - [6.24, 14.72]
        - [6.26, 22.21]
        - [6.28, 22.45]
        - [6.3, 18.41]
        - [6.32, 9.39]
        - [6.34, 12.42]
        - [6.36, 15.67]
        - [6.38, 9.5]
        - [6.4, 17.12]
        - [6.42, 12.26]
        - [6.44, 11.69]
        - [6.46, 6.54]
        - [6.48, 15.3]
        - [6.5, 10.27]
        - [6.52, 7.9]
        - [6.54, 8.3]
        - [6.56, 15.5]
        - [6.58, 8.29]
        - [6.6, 6.71]
        - [6.62, 15.59]
        - [6.64, 14.84]
        - [6.66, 5.28]
        - [6.68, 10.57]
        - [6.7, 9.7]
        - [6.72, 9.62]
        - [6.74, 10.2]
        - [6.76, 18.91]
        - [6.78, 14.54]
        - [6.8, 8.39]
        - [6.82, 9.12]
        - [6.84, 13.48]
        - [6.86, 28.46]
        - [6.88, 14.39]
        - [6.9, 14.52]
        - [6.92, 11.2]
        - [6.94, 29.2]
        - [6.96, 24.82]
        - [6.98, 13.12]
        - [7.0, 25.47]
        - [7.02, 47.17]
        - [7.04, 19.7]
        - [7.06, 28.77]
        - [7.08, 50.48]
        - [7.1, 63.49]
        - [7.12, 17.09]
        - [7.14, 11.07]
        - [7.16, 22.73]
        - [7.18, 9.93]
        - [7.2, 7.89]
        - [7.22, 8.94]
        - [7.24, 6.86]
        - [7.26, 7.49]
        - [7.28, 3.95]
        - [7.3, 9.8]
        - [7.32, 6.82]
        - [7.34, 10.06]
        - [7.36, 9.66]
        - [7.38, 11.87]
        - [7.4, 7.77]
        - [7.42, 5.17]
        - [7.44, 5.91]
        - [7.46, 13.42]
        - [7.48, 11.1]
        - [7.5, 5.72]
        - [7.52, 6.65]
        - [7.54, 11.31]
        - [7.56, 17.81]
        - [7.58, 8.19]
        - [7.6, 15.6]
        - [7.62, 5.59]
        - [7.64, 11.14]
        - [7.66, 10.56]
        - [7.68, 22.93]
        - [7.7, 19.5]
        - [7.72, 8.87]
        - [7.74, 16.61]
        - [7.76, 20.8]
        - [7.78, 16.51]
        - [7.8, 18.27]
        - [7.82, 16.09]
        - [7.84, 9.9]
        - [7.86, 15.95]
        - [7.88, 10.76]
        - [7.9, 6.24]
        - [7.92, 10.92]
        - [7.94, 9.59]
        - [7.96, 12.12]
        - [7.98, 5.81]
        - [8.0, 13.6]
        - [8.02, 15.08]
        - [8.04, 13.31]
        - [8.06, 8.53]
        - [8.08, 14.67]
        - [8.1, 18.85]
        - [8.12, 12.08]
        - [8.14, 16.77]
        - [8.16, 18.72]
        - [8.18, 11.31]
        - [8.2, 10.19]
        - [8.22, 10.63]
        - [8.24, 12.29]
        - [8.26, 7.47]
        - [8.28, 4.78]
        - [8.3, 6.87]
        - [8.32, 8.16]
        - [8.34, 6.54]
        - [8.36, 11.19]
        - [8.38, 16.44]
        - [8.4, 5.64]
        - [8.42, 6.07]
        - [8.44, 5.03]
        - [8.46, 2.28]
        - [8.48, 5.49]
        - [8.5, 5.21]
        - [8.52, 9.25]
        - [8.54, 7.37]
        - [8.56, 4.81]
        - [8.58, 5.24]
        - [8.6, 7.86]
        - [8.62, 9.85]
        - [8.64, 8.17]
        - [8.66, 5.83]
        - [8.68, 22.09]
        - [8.7, 23.69]
        - [8.72, 9.38]
        - [8.74, 9.16]
        - [8.76, 21.18]
        - [8.78, 21.41]
        - [8.8, 10.33]
        - [8.82, 7.32]
        - [8.84, 22.88]
        - [8.86, 20.51]
        - [8.88, 10.28]
        - [8.9, 12.48]
        - [8.92, 11.35]
        - [8.94, 12.35]
        - [8.96, 8.02]
        - [8.98, 15.56]
        - [9.0, 12.35]
        - [9.02, 10.63]
        - [9.04, 9.9]
        - [9.06, 6.38]
        - [9.08, 8.79]
        - [9.1, 11.7]
        - [9.12, 8.71]
        - [9.14, 5.47]
        - [9.16, 11.8]
        - [9.18, 9.75]
        - [9.2, 5.24]
        - [9.22, 11.71]
        - [9.24, 10.04]
        - [9.26, 9.81]
        - [9.28, 8.93]
        - [9.3, 6.58]
        - [9.32, 8.72]
        - [9.34, 14.39]
        - [9.36, 12.4]
        - [9.38, 10.16]
        - [9.4, 8.91]
        - [9.42, 3.52]
        - [9.44, 9.36]
        - [9.46, 10.74]
        - [9.48, 11.92]
        - [9.5, 6.86]
    - label: "3.389 h (7.081 per day)"
      color: "#b91c1c"
      style: line
      points:
        - [7.081, 0]
        - [7.081, 70]
    - label: "3.949 h (6.078 per day)"
      color: "#6b7280"
      style: line
      points:
        - [6.0783, 0]
        - [6.0783, 70]
evidence:
  - label: "New data"
    value: "seven TESS sectors, 2019-2024, not used in the entry"
  - label: "Strength in TESS"
    value: "64 at 3.389 h and 7 at 3.949 h (chi-square gain)"
  - label: "Timing"
    value: "TESS and ZTF agree to -3 +/- 7 degrees of a cycle"
  - label: "Refined period"
    value: "0.1412228 +/- 0.0000002 d, from ZTF r"
  - label: "ZTF alone"
    value: "in 200 artificial data sets made with 3.949 h, none favours 3.389 h; the real data do"
---

## Findings

**The question.** The entry finds a steady wave in ZTF data but cannot choose between 3.389 and 3.949 hours. The two differ by almost exactly one cycle per day. ZTF sees the star from one place, once a night at most, so it easily confuses such periods. TESS records it for weeks without a break in the day.

**TESS shows 3.389 hours.** The star is faint for TESS (G = 19.3) and its pixels hold many brighter neighbours. A wave can still be found by adding many weeks. I removed slow trends and the signals shared by distant pixels, and added up the light within 1.5 pixels of the star.

| Period | Strength in TESS |
|---|---|
| 3.389 h | 64 |
| 3.949 h | 7 |
| The seven other daily look-alikes from 2.2 to 7.8 h | 4 to 19 |
| Strongest at any other period, 1.5-8 h | 47 (3.423 h) |

I did not tell the search where to look. The strongest signal of all lies at 3.3894 h.

**It is the same wave.** I took the clock from ZTF alone and carried it to TESS. The peaks arrive together, to -3 +/- 7 degrees of a cycle. The 3.389 h signal is present in each of the seven sectors at a strength of 6 to 24.

**Controls.**

- *Other positions:* at 24 places 2.5 to 6 pixels away, the strength at 3.389 h is 2 to 18, against 64 on the star.
- *The other period put in:* I removed the 3.389 h wave from the images and added one of equal height at 3.949 h, 40 times. It was always recovered at 3.949 h, with a mean strength of 85. If that period were real, TESS would have shown it.
- *Method:* the result does not depend on how many shared signals are removed (2, 4 or 8) for radii of 1.1 and 1.5 pixels. It gets clearer with the smaller radius (118 to 138). With none removed, or with a radius of 2 pixels, other signals near 6 and 8 hours are stronger, and at 6 hours at least they look instrumental. In every version 3.389 h is stronger than 3.949 h.

**ZTF agrees, when all of it is used.** The current public release has 748 good r measurements. They favour 3.389 h by 85. I made 200 artificial data sets with each period. Those made with 3.949 h favour it every time, by 25 to 146. Those made with 3.389 h favour that by 37 to 181, as the real data do. The entry's hint for 3.949 h came from only 40 measurements.

**The refined clock.** The period is 0.1412228 +/- 0.0000002 d. One time of maximum light in r is HJD 2458978.4046, good to about 2 minutes.

**What kind of star is it?** Still open.

| Band | Half-height of the wave (mag) |
|---|---|
| g | 0.079 +/- 0.010 |
| r | 0.067 +/- 0.004 |
| i | 0.060 +/- 0.012 |

The g wave is 1.17 +/- 0.17 times the r wave. That does not separate a pulsating star from a close pair or a spotted star. My full height in g is 0.16 mag, below the entry's 0.29. The entry fitted six harmonics to faint data, which tends to add noise to the height.

There is a weak sign of a wave at twice the period (6.78 h) in r, at a level that 1% of random periods reach. It is not seen in g. If it is real, the star would be a close pair with two unequal waves per orbit. I do not claim it.

## Limits

- TESS pixels are 21 arcsec wide. The TESS signal is placed on the star only to within about 2 pixels. The link to this star comes from the matching period and phase.
- Sector 40 was left out because its central pixel is almost always empty.
- The 24 control positions overlap one another.
- Gaia DR4 visits did not help. They have no daily pattern, but Gaia splits this source into two that are 0.2 arcsec apart. Their brightness scatters by 0.2 mag and shows neither period clearly.
- I did not test which of those two sources varies.

## Next steps

One night of continuous images covering 7 hours would show whether alternate waves differ. That would tell a close pair from a pulsating star.
