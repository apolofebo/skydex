---
parent: tic-134813099-gaia-dr4-6151196331055251712-triple
id: third-star-gives-half-the-light
title: "TIC 134813099: the triple is real, but the third star gives about half of the light, not 19%"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The equation in the entry has two solutions, and it took the wrong one. In Gaia's velocities the main lines move opposite to the eclipsing pair, so they belong to the third star. Gaia's positions during eclipses also favour the second solution: 50% of the light."
reproduce:
  command: cd findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light && curl -fL --compressed -o v3.csv "https://asassn-v3.ifa.hawaii.edu/v3/stars/150220404/lc?format=csv" && python3 rv1.py && python3 ground.py && python3 pos.py && python3 pos2.py && python3 masses.py && python3 plot.py
  files:
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/masses.py
      label: "Velocities, masses, light and in-eclipse shift"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/ground.py
      label: "Eclipse clock from ASAS-SN, ASAS-3 and Gaia"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/pos.py
      label: "Matches Gaia positions and brightness"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/pos2.py
      label: "Shift of the light centre in eclipse"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/data.py
      label: "Reader of the Gaia positions"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/rv1.py
      label: "Period search in the velocities"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/orb.py
      label: "Orbit model"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/nights.py
      label: "Reader of the ASAS-SN data"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/results.txt
      label: "Output of the scripts"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/ast.csv
      label: "Gaia positions"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/asas.txt
      label: "ASAS-3 data"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/ground.json
      label: "Clock results"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/recount_summary.json
      label: "Table of the parent entry"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/fetch.py
      label: "Download of Gaia positions and velocities"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/plot.py
      label: "Plot data"
    - path: findings/followups/tic-134813099-gaia-dr4-6151196331055251712-triple/code/third-star-gives-half-the-light/plot.json
      label: "Plot data"
  data_inputs: "Gaia DR4 epoch velocities, epoch photometry, epoch astrometry and nss_two_body_orbit; ASAS-SN Sky Patrol V3, star 150220404 (https://asassn-v3.ifa.hawaii.edu/v3/stars/150220404/lc?format=csv, saved as v3.csv, too large to attach); ASAS-3, 121319-3824.5; tables of the parent entry"
plot:
  mode: scatter
  x_label: "Time (BTJD, days)"
  y_label: "Velocity in the outer orbit (km/s)"
  series:
    - label: "Gaia velocities, 2.93-day part removed"
      color: "#2563eb"
      style: points
      points:
        - [-106.0, 4.15]
        - [-106.0, -3.94]
        - [-23.4, -22.23]
        - [-23.3, -15.61]
        - [-20.5, -14.98]
        - [-20.4, -16.61]
        - [-20.3, -13.62]
        - [21.8, -22.54]
        - [74.3, -19.23]
        - [348.8, -13.54]
        - [360.3, -14.76]
        - [431.3, 5.41]
        - [521.3, 8.01]
        - [521.5, -3.26]
        - [521.6, 7.19]
        - [531.3, 4.39]
        - [531.5, -8.02]
        - [610.3, 2.65]
        - [815.1, 6.84]
        - [815.2, 11.07]
        - [821.2, 7.17]
        - [821.4, 17.45]
        - [821.6, 26.47]
        - [821.7, 14.72]
        - [821.8, 24.33]
        - [915.2, 17.04]
        - [950.3, 22.51]
        - [950.4, 19.93]
        - [990.3, 15.57]
        - [990.4, 26.22]
        - [1001.4, 12.43]
        - [1118.5, 10.48]
        - [1296.4, -1.88]
        - [1326.6, -2.17]
        - [1472.7, -10.47]
        - [1524.9, -11.51]
        - [1676.8, -14.65]
        - [1682.0, -4.58]
        - [1710.5, -28.9]
        - [1710.6, -24.23]
        - [1832.0, -21.67]
    - label: "Best outer orbit of the lines"
      color: "#dc2626"
      style: line
      points:
        - [-300.0, 6.1]
        - [-275.0, 4.42]
        - [-250.0, 2.69]
        - [-225.0, 0.93]
        - [-200.0, -0.84]
        - [-175.0, -2.61]
        - [-150.0, -4.38]
        - [-125.0, -6.11]
        - [-100.0, -7.8]
        - [-75.0, -9.43]
        - [-50.0, -10.98]
        - [-25.0, -12.45]
        - [0.0, -13.8]
        - [25.0, -15.03]
        - [50.0, -16.13]
        - [75.0, -17.07]
        - [100.0, -17.84]
        - [125.0, -18.43]
        - [150.0, -18.83]
        - [175.0, -19.02]
        - [200.0, -19.0]
        - [225.0, -18.77]
        - [250.0, -18.32]
        - [275.0, -17.65]
        - [300.0, -16.77]
        - [325.0, -15.68]
        - [350.0, -14.4]
        - [375.0, -12.93]
        - [400.0, -11.3]
        - [425.0, -9.53]
        - [450.0, -7.64]
        - [475.0, -5.65]
        - [500.0, -3.61]
        - [525.0, -1.52]
        - [550.0, 0.58]
        - [575.0, 2.65]
        - [600.0, 4.68]
        - [625.0, 6.64]
        - [650.0, 8.49]
        - [675.0, 10.23]
        - [700.0, 11.84]
        - [725.0, 13.29]
        - [750.0, 14.57]
        - [775.0, 15.68]
        - [800.0, 16.6]
        - [825.0, 17.34]
        - [850.0, 17.88]
        - [875.0, 18.23]
        - [900.0, 18.39]
        - [925.0, 18.36]
        - [950.0, 18.15]
        - [975.0, 17.76]
        - [1000.0, 17.2]
        - [1025.0, 16.48]
        - [1050.0, 15.62]
        - [1075.0, 14.61]
        - [1100.0, 13.46]
        - [1125.0, 12.2]
        - [1150.0, 10.83]
        - [1175.0, 9.37]
        - [1200.0, 7.82]
        - [1225.0, 6.2]
        - [1250.0, 4.52]
        - [1275.0, 2.8]
        - [1300.0, 1.04]
        - [1325.0, -0.73]
        - [1350.0, -2.51]
        - [1375.0, -4.27]
        - [1400.0, -6.0]
        - [1425.0, -7.7]
        - [1450.0, -9.33]
        - [1475.0, -10.89]
        - [1500.0, -12.36]
        - [1525.0, -13.72]
        - [1550.0, -14.96]
        - [1575.0, -16.06]
        - [1600.0, -17.01]
        - [1625.0, -17.8]
        - [1650.0, -18.4]
        - [1675.0, -18.81]
        - [1700.0, -19.01]
        - [1725.0, -19.01]
        - [1750.0, -18.79]
        - [1775.0, -18.36]
        - [1800.0, -17.7]
        - [1825.0, -16.83]
    - label: "Motion of the pair, from the eclipse clock"
      color: "#64748b"
      style: line
      points:
        - [-300.0, -3.24]
        - [-275.0, -2.35]
        - [-250.0, -1.43]
        - [-225.0, -0.5]
        - [-200.0, 0.45]
        - [-175.0, 1.39]
        - [-150.0, 2.33]
        - [-125.0, 3.25]
        - [-100.0, 4.15]
        - [-75.0, 5.02]
        - [-50.0, 5.84]
        - [-25.0, 6.62]
        - [0.0, 7.34]
        - [25.0, 8.0]
        - [50.0, 8.58]
        - [75.0, 9.08]
        - [100.0, 9.49]
        - [125.0, 9.81]
        - [150.0, 10.02]
        - [175.0, 10.12]
        - [200.0, 10.11]
        - [225.0, 9.99]
        - [250.0, 9.75]
        - [275.0, 9.39]
        - [300.0, 8.92]
        - [325.0, 8.34]
        - [350.0, 7.66]
        - [375.0, 6.88]
        - [400.0, 6.01]
        - [425.0, 5.07]
        - [450.0, 4.06]
        - [475.0, 3.01]
        - [500.0, 1.92]
        - [525.0, 0.81]
        - [550.0, -0.31]
        - [575.0, -1.41]
        - [600.0, -2.49]
        - [625.0, -3.53]
        - [650.0, -4.52]
        - [675.0, -5.45]
        - [700.0, -6.3]
        - [725.0, -7.07]
        - [750.0, -7.75]
        - [775.0, -8.34]
        - [800.0, -8.83]
        - [825.0, -9.23]
        - [850.0, -9.51]
        - [875.0, -9.7]
        - [900.0, -9.78]
        - [925.0, -9.77]
        - [950.0, -9.66]
        - [975.0, -9.45]
        - [1000.0, -9.15]
        - [1025.0, -8.77]
        - [1050.0, -8.31]
        - [1075.0, -7.77]
        - [1100.0, -7.16]
        - [1125.0, -6.49]
        - [1150.0, -5.76]
        - [1175.0, -4.99]
        - [1200.0, -4.16]
        - [1225.0, -3.3]
        - [1250.0, -2.41]
        - [1275.0, -1.49]
        - [1300.0, -0.55]
        - [1325.0, 0.39]
        - [1350.0, 1.33]
        - [1375.0, 2.27]
        - [1400.0, 3.19]
        - [1425.0, 4.09]
        - [1450.0, 4.96]
        - [1475.0, 5.79]
        - [1500.0, 6.58]
        - [1525.0, 7.3]
        - [1550.0, 7.96]
        - [1575.0, 8.55]
        - [1600.0, 9.05]
        - [1625.0, 9.47]
        - [1650.0, 9.79]
        - [1675.0, 10.01]
        - [1700.0, 10.12]
        - [1725.0, 10.12]
        - [1750.0, 10.0]
        - [1775.0, 9.77]
        - [1800.0, 9.42]
        - [1825.0, 8.96]
evidence:
  - label: "Light of the third star"
    value: "50% (47 to 53%); entry: 18.6%"
  - label: "Speed of the lines in the outer orbit"
    value: "18.7 km/s (16.9 to 20.3), opposite to the pair"
  - label: "Speed of the pair, from the eclipse clock"
    value: "10.0 +- 0.2 km/s"
  - label: "Masses"
    value: "Third star 1.5 +- 0.2 suns, pair 2.8 +- 0.6 suns together"
  - label: "Shift of the light during eclipses"
    value: "+4.4, against +3.3 for 50% and -1.3 for 19%; 1 of 5,000 shuffles is as high"
  - label: "Eclipse clock without TESS"
    value: "Amplitude 732 +- 60 s, period about 1,523 days (entry: 697 s, 1,527 days)"
  - label: "Inner period"
    value: "2.9294 days confirmed by velocities"
---

The entry shows that the 2.93-day eclipsing pair TIC 134813099 circles a third star in about 1,527 days. The eclipses come up to 697 seconds early or late. I checked this with data that the entry did not use. The orbit holds. The share of light of the third star does not.

## Findings

**The main lines belong to the third star.** Gaia DR4 has 41 good velocities. They show two motions at once: one with 2.93 days and one with the outer period. In the outer orbit the lines move by 18.7 km/s to each side. The eclipse clock says that the pair moves by 10.0 km/s. And the two are opposite: when the pair comes toward us, the lines move away. So Gaia mostly sees the lines of the third star.

| Outer motion | Speed (km/s) | Source |
|---|---|---|
| Pair | -10.0 +- 0.2 | eclipse times of the entry |
| Lines in the spectrum | +18.7 (+16.9 to +20.3) | Gaia velocities |

**This gives masses without assumptions on the stars.** The two speeds and the tilt from Gaia (107 degrees) give 1.5 +- 0.2 suns for the third star and 2.8 +- 0.6 for the pair together. The entry assumed 3.28 for the pair and found 1.63 for the third star. Both agree with mine.

**The third star gives half of the light.** Gaia sees one point of light for all three stars. The size of its orbit depends on the masses and on the light. But the equation has two solutions, because the point may lie on either side of the centre of mass:

| | Third star's share of the light | Point of light lies on the side of |
|---|---|---|
| Solution 1 | 50% (47 to 53%) | the third star |
| Solution 2 | 19% (18 to 21%) | the pair |

The entry gives only the second one, 18.6%. It does not mention the first.

**The eclipses tell which one is right.** In an eclipse the pair gets fainter, so the point of light must move toward the third star. In solution 1 it moves further out from the centre of mass. In solution 2 it moves back in. I fitted this shift to the Gaia positions. Six of the 78 good ones fall in an eclipse.

| | Size of the shift (in units of the eclipse depth and the orbit) |
|---|---|
| Expected for 50% | +3.3 |
| Expected for 19% | -1.3 |
| Measured | +4.4 +- 1.7 |

The measured value is 0.6 standard errors from the first solution and 3.3 from the second.

The result also fits normal stars. A star of 1.5 suns should be about as bright as two stars of 1.4 suns together, or a little fainter. It should not give only a fifth of the light. And strong lines of the third star are expected if it gives half of the light.

**What this changes.** The third star is not dark, as the entry says. The true eclipses of the pair are twice as deep as they look, about 15% and 10% instead of 7% and 5%. Any sizes of the two stars that ignore this are wrong. This includes the values in Gaia's own table of eclipsing binaries.

**The clock holds without TESS.** I measured the eclipses in data from ASAS-SN (2014 to 2026), Gaia and ASAS-3 (from 2000), without any TESS data. With the shape of Gaia's outer orbit, the amplitude is 732 +- 60 seconds. With a free round orbit, the best period is 1,523 days, and the amplitude is 758 seconds.

## Controls

- **Inner period.** The velocities fit 2.9294 days (chi-square 47 for 41 points). Half of that, as listed in VSX, gives 149. The two kinds of eclipse also differ in the ASAS-SN data, 0.079 and 0.052 mag. Gaia DR4 lists 2.92935 days as well.
- **Sign of the outer motion.** I drew the velocity groups at random 3,000 times. The outer motion never changed its sign.
- **Time of the outer motion.** If I let the outer orbit of the lines slide in time, the best shift is 30 +- 20 days out of 1,527.
- **Shuffled eclipses.** I gave the eclipse depths to random positions 5,000 times. The spread is 0.9, and one case was as high as the real one.
- **One point left out.** Without any one of the six positions, the shift stays between +3.4 and +5.2.

## Limits

- **The light share of 50% rests on two arguments, and each has a weak side.** The shift uses only six positions. The lines tell which star dominates the spectrum, but not by how much.
- The lines of all three stars are blended in Gaia's spectra. The 2.93-day part (14 km/s) shows that the pair pulls on the measured value. So the 18.7 km/s may be too low, and the masses too.
- The velocities scatter by about 6 km/s around the fit, twice their errors. I added 5.5 km/s to every error.
- Gaia covers the outer orbit only about 1.3 times. I used the orbit shape from Gaia as it is.

## Next steps

- Take a few spectra with high resolution when the pair is between eclipses. Three sets of lines should show: a sharp or slow one from the third star, and two that move with 2.93 days. That gives all three masses and the light of each star.
- Fit the TESS eclipses again with half of the light from the third star, to get the sizes of the two stars.
- Correct the light share in the entry.
