---
parent: tic-12360882-fading-eclipses
id: third-star-weighed-by-eclipse-clock
title: "A third star on the 340-day Gaia orbit explains the fading, and the primary eclipse should last until about 2031"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Sixty-three TESS eclipse times and the fading need a third star. Fitted without any Gaia orbit, they give 340.1 days, against 340.4 from Gaia. The two orbits are tilted by about 44 degrees. The primary eclipse should be about 5% deep in mid-2027 and end near 2031."
reproduce:
  command: cd findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock && python3 tess.py && python3 times.py && python3 tilt.py && python3 refine.py && python3 future.py && python3 control.py && python3 checks.py
  files:
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tess.py
      label: "Light curves from the full-frame images"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/times.py
      label: "Time, depth and width of each TESS eclipse"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tilt.py
      label: "One pair of stars with a changing tilt, fitted to TESS and ZTF"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/nbody.py
      label: "Three-star model"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/refine.py
      label: "Best solutions from many starts"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/future.py
      label: "Uncertainties, future depths and end dates"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/control.py
      label: "No third star, shifted Gaia clock, other periods"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/checks.py
      label: "Fit without Gaia, other masses, timing by sector"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/ztf_g.csv
      label: "ZTF g light curve (from the entry)"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/ztf_r.csv
      label: "ZTF r light curve (from the entry)"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tess.csv
      label: "TESS points near the eclipses"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/events.csv
      label: "The 63 eclipse times"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/nbody_starts.json
      label: "Starting points for refine.py"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/first_solutions.json
      label: "More starting points for refine.py"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/tilt.json
      label: "Tilt per sector and season"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/solutions.json
      label: "Three-star solutions"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/future.json
      label: "Predictions"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/control.json
      label: "Control results"
    - path: findings/followups/tic-12360882-fading-eclipses/code/third-star-weighed-by-eclipse-clock/checks.json
      label: "Check results and plotted curve"
  data_inputs: "TESScut full-frame images of sectors 14, 15, 41, 55, 75, 81 and 82; ZTF light curves (IRSA, as attached to the entry); Gaia DR4 nss_two_body_orbit"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Tilt of the pair (degrees; 90 = edge-on)"
  series:
    - label: "Measured, TESS"
      color: "#1d4ed8"
      style: points
      points:
        - [2019.58, 85.75]
        - [2019.65, 85.77]
        - [2021.6, 84.69]
        - [2022.63, 84.18]
        - [2024.12, 83.32]
        - [2024.57, 83.21]
        - [2024.64, 83.2]
    - label: "Measured, ZTF"
      color: "#d97706"
      style: points
      points:
        - [2018.54, 86.58]
        - [2019.6, 86.02]
        - [2020.6, 85.4]
        - [2021.54, 85.1]
        - [2022.51, 84.32]
        - [2023.64, 83.64]
        - [2024.55, 83.05]
        - [2025.58, 82.15]
    - label: "Three-star model"
      color: "#0f766e"
      style: line
      points:
        - [2017.95, 86.637]
        - [2018.0, 86.619]
        - [2018.06, 86.602]
        - [2018.11, 86.585]
        - [2018.17, 86.569]
        - [2018.22, 86.556]
        - [2018.28, 86.552]
        - [2018.33, 86.548]
        - [2018.38, 86.455]
        - [2018.44, 86.264]
        - [2018.49, 86.212]
        - [2018.55, 86.212]
        - [2018.6, 86.206]
        - [2018.66, 86.194]
        - [2018.71, 86.179]
        - [2018.77, 86.162]
        - [2018.82, 86.145]
        - [2018.88, 86.128]
        - [2018.93, 86.111]
        - [2018.99, 86.093]
        - [2019.04, 86.077]
        - [2019.1, 86.061]
        - [2019.15, 86.048]
        - [2019.21, 86.044]
        - [2019.26, 86.041]
        - [2019.32, 85.958]
        - [2019.37, 85.764]
        - [2019.43, 85.704]
        - [2019.48, 85.704]
        - [2019.53, 85.698]
        - [2019.59, 85.686]
        - [2019.64, 85.67]
        - [2019.7, 85.653]
        - [2019.75, 85.636]
        - [2019.81, 85.619]
        - [2019.86, 85.602]
        - [2019.92, 85.585]
        - [2019.97, 85.568]
        - [2020.03, 85.553]
        - [2020.08, 85.541]
        - [2020.14, 85.536]
        - [2020.19, 85.529]
        - [2020.25, 85.442]
        - [2020.3, 85.257]
        - [2020.36, 85.197]
        - [2020.41, 85.194]
        - [2020.47, 85.187]
        - [2020.52, 85.174]
        - [2020.57, 85.158]
        - [2020.63, 85.141]
        - [2020.68, 85.124]
        - [2020.74, 85.107]
        - [2020.79, 85.09]
        - [2020.85, 85.073]
        - [2020.9, 85.056]
        - [2020.96, 85.041]
        - [2021.01, 85.029]
        - [2021.07, 85.025]
        - [2021.12, 85.022]
        - [2021.18, 84.931]
        - [2021.23, 84.737]
        - [2021.29, 84.685]
        - [2021.34, 84.685]
        - [2021.4, 84.678]
        - [2021.45, 84.665]
        - [2021.51, 84.649]
        - [2021.56, 84.632]
        - [2021.62, 84.614]
        - [2021.67, 84.597]
        - [2021.72, 84.58]
        - [2021.78, 84.563]
        - [2021.83, 84.547]
        - [2021.89, 84.532]
        - [2021.94, 84.52]
        - [2022.0, 84.516]
        - [2022.05, 84.513]
        - [2022.11, 84.431]
        - [2022.16, 84.238]
        - [2022.22, 84.177]
        - [2022.27, 84.175]
        - [2022.33, 84.168]
        - [2022.38, 84.154]
        - [2022.44, 84.138]
        - [2022.49, 84.121]
        - [2022.55, 84.103]
        - [2022.6, 84.086]
        - [2022.66, 84.069]
        - [2022.71, 84.053]
        - [2022.77, 84.037]
        - [2022.82, 84.022]
        - [2022.87, 84.011]
        - [2022.93, 84.006]
        - [2022.98, 83.999]
        - [2023.04, 83.902]
        - [2023.09, 83.719]
        - [2023.15, 83.667]
        - [2023.2, 83.665]
        - [2023.26, 83.657]
        - [2023.31, 83.643]
        - [2023.37, 83.626]
        - [2023.42, 83.609]
        - [2023.48, 83.591]
        - [2023.53, 83.574]
        - [2023.59, 83.557]
        - [2023.64, 83.541]
        - [2023.7, 83.525]
        - [2023.75, 83.51]
        - [2023.81, 83.499]
        - [2023.86, 83.496]
        - [2023.92, 83.492]
        - [2023.97, 83.402]
        - [2024.02, 83.21]
        - [2024.08, 83.156]
        - [2024.13, 83.155]
        - [2024.19, 83.147]
        - [2024.24, 83.133]
        - [2024.3, 83.116]
        - [2024.35, 83.099]
        - [2024.41, 83.082]
        - [2024.46, 83.064]
        - [2024.52, 83.048]
        - [2024.57, 83.031]
        - [2024.63, 83.015]
        - [2024.68, 83.001]
        - [2024.74, 82.99]
        - [2024.79, 82.986]
        - [2024.85, 82.981]
        - [2024.9, 82.898]
        - [2024.96, 82.71]
        - [2025.01, 82.648]
        - [2025.07, 82.645]
        - [2025.12, 82.636]
        - [2025.17, 82.622]
        - [2025.23, 82.605]
        - [2025.28, 82.587]
        - [2025.34, 82.57]
        - [2025.39, 82.553]
        - [2025.45, 82.536]
        - [2025.5, 82.52]
        - [2025.56, 82.504]
        - [2025.61, 82.49]
        - [2025.67, 82.48]
        - [2025.72, 82.477]
        - [2025.78, 82.47]
        - [2025.83, 82.372]
        - [2025.89, 82.185]
        - [2025.94, 82.137]
        - [2026.0, 82.136]
        - [2026.05, 82.127]
        - [2026.11, 82.112]
        - [2026.16, 82.095]
        - [2026.21, 82.077]
        - [2026.27, 82.06]
        - [2026.32, 82.042]
        - [2026.38, 82.026]
        - [2026.43, 82.009]
        - [2026.49, 81.994]
        - [2026.54, 81.98]
        - [2026.6, 81.97]
        - [2026.65, 81.967]
        - [2026.71, 81.962]
        - [2026.76, 81.874]
        - [2026.82, 81.682]
        - [2026.87, 81.628]
        - [2026.93, 81.627]
        - [2026.98, 81.619]
        - [2027.04, 81.604]
        - [2027.09, 81.586]
        - [2027.15, 81.568]
        - [2027.2, 81.551]
        - [2027.26, 81.533]
        - [2027.31, 81.517]
        - [2027.36, 81.501]
        - [2027.42, 81.485]
        - [2027.47, 81.472]
        - [2027.53, 81.462]
        - [2027.58, 81.458]
        - [2027.64, 81.451]
        - [2027.69, 81.363]
        - [2027.75, 81.179]
        - [2027.8, 81.121]
        - [2027.86, 81.117]
        - [2027.91, 81.108]
        - [2027.97, 81.093]
        - [2028.02, 81.075]
        - [2028.08, 81.057]
        - [2028.13, 81.04]
        - [2028.19, 81.023]
        - [2028.24, 81.006]
        - [2028.3, 80.99]
        - [2028.35, 80.975]
        - [2028.41, 80.962]
        - [2028.46, 80.953]
        - [2028.51, 80.95]
        - [2028.57, 80.944]
        - [2028.62, 80.849]
        - [2028.68, 80.658]
        - [2028.73, 80.611]
        - [2028.79, 80.611]
        - [2028.84, 80.601]
        - [2028.9, 80.586]
        - [2028.95, 80.568]
        - [2029.01, 80.549]
        - [2029.06, 80.532]
        - [2029.12, 80.515]
        - [2029.17, 80.498]
        - [2029.23, 80.482]
        - [2029.28, 80.467]
        - [2029.34, 80.454]
        - [2029.39, 80.445]
        - [2029.45, 80.442]
        - [2029.5, 80.438]
        - [2029.56, 80.352]
        - [2029.61, 80.161]
        - [2029.66, 80.105]
        - [2029.72, 80.104]
        - [2029.77, 80.095]
        - [2029.83, 80.079]
        - [2029.88, 80.061]
        - [2029.94, 80.043]
        - [2029.99, 80.025]
        - [2030.05, 80.008]
        - [2030.1, 79.991]
        - [2030.16, 79.976]
        - [2030.21, 79.961]
        - [2030.27, 79.948]
        - [2030.32, 79.939]
        - [2030.38, 79.936]
        - [2030.43, 79.927]
        - [2030.49, 79.833]
        - [2030.54, 79.652]
        - [2030.6, 79.6]
        - [2030.65, 79.597]
        - [2030.7, 79.587]
        - [2030.76, 79.57]
        - [2030.81, 79.552]
        - [2030.87, 79.534]
        - [2030.92, 79.516]
        - [2030.98, 79.499]
        - [2031.03, 79.483]
        - [2031.09, 79.467]
        - [2031.14, 79.453]
        - [2031.2, 79.441]
        - [2031.25, 79.432]
        - [2031.31, 79.43]
        - [2031.36, 79.425]
        - [2031.42, 79.333]
        - [2031.47, 79.143]
        - [2031.53, 79.094]
        - [2031.58, 79.093]
    - label: "Primary eclipse ends"
      color: "#b91c1c"
      style: line
      points:
        - [2018, 79.7]
        - [2031.6, 79.7]
evidence:
  - label: "Fading"
    value: "confirmed with new photometry; the pair tilts by about half a degree per year"
  - label: "Outer period from eclipses alone"
    value: "340.1 d (Gaia astrometry: 340.4 +/- 2.1 d)"
  - label: "Eclipse times"
    value: "misfit 15.6 for 63 times with the third star, 130 with a steady clock"
  - label: "Angle between the two orbits"
    value: "44 +/- 2 degrees"
  - label: "Third star"
    value: "0.16 +/- 0.01 of the mass of the pair"
  - label: "Depths in mid-2027"
    value: "primary 0.054 +/- 0.005, secondary 0.065 +/- 0.003"
  - label: "Last primary eclipse"
    value: "about 2031 (entry: 2027.5 to 2030)"
---

The entry shows that both eclipses of this 5-day pair are fading. It blames a third star on Gaia's 340-day orbit, but only by order of magnitude. I measured the TESS eclipses again and tested the idea with a full three-star model.

## Findings

**The fading is real.** I took new light curves from the raw TESS images of all seven sectors that exist. The entry used a ready-made product for the same sectors.

| Sector (year) | Primary depth | Secondary depth |
|---|---|---|
| 14, 15 (2019) | 0.320, 0.302 | 0.222, 0.208 |
| 41 (2021) | 0.232 | 0.174 |
| 55 (2022) | 0.193 | 0.153 |
| 75 (2024) | 0.137 | 0.121 |
| 81, 82 (2024) | 0.124, 0.125 | 0.112, 0.114 |

These are 1 to 4 points shallower than the entry's numbers, but the trend is the same.

**Only the tilt changes.** One pair of round stars with fixed sizes fits every TESS eclipse and all ZTF eclipse points from 2018 to 2025. The tilt is the only thing in the pair that moves. It goes from 86.6 degrees in 2018 to 83.1 in late 2024, a little over half a degree per year. Each single value is uncertain by 0.2 to 0.4 degrees, mostly because the size ratio of the stars (0.8 +/- 0.1) is poorly known. That error moves all values together, so the trend is much better known. The eclipses also get shorter, as they should.

**The eclipse clock shows the third star.** The 63 TESS eclipses do not follow a steady clock. In sector 75 the primary eclipses come 4.4 minutes early while the secondary ones are on time. A third star pulls the pair about and does exactly this.

| Model | Misfit of the 63 times |
|---|---|
| Steady clock, no third star | 130 |
| Third star | 15.6 |

**The eclipses find Gaia's orbit by themselves.** I fitted the times and tilts with no Gaia orbit in the fit, from 42 starting periods and phases between 240 and 460 days.

| Outer orbit | Eclipses only | Gaia |
|---|---|---|
| Period (days) | 340.1 | 340.4 +/- 2.1 |
| Closest approach | 2 days after Gaia's date | +/- 13 days |
| Eccentricity | 0.40 | 0.44 +/- 0.15 |
| Tilt (degrees) | 78 | 75 +/- 6 |

This solution has a misfit of 33 for 79 data points. The best one found at any clearly different period, here or in the controls below, has 56. So the same third star that Gaia saw is the one that tilts the pair. This turns the entry's inference into a measurement.

**What the third star is like.** With Gaia's orbit included, the best fit has a misfit of 34 for 84 data points.

- The two orbits are tilted by 44 +/- 2 degrees to each other.
- The third star has 0.16 +/- 0.01 of the pair's mass. For an assumed pair of 5 suns that is 0.8 suns.
- It should move the pair's light by 0.13 milliarcseconds. Gaia measured 0.143 +/- 0.013.

**The eclipses last longer than the entry says.**

| Date | Primary depth | Secondary depth |
|---|---|---|
| 2026.5 | 0.077 +/- 0.005 | 0.081 +/- 0.003 |
| 2027.6 (sectors 120-121) | 0.054 +/- 0.005 | 0.065 +/- 0.003 |
| 2028.5 | 0.035 +/- 0.005 | 0.052 +/- 0.003 |
| 2029.5 | 0.019 +/- 0.004 | 0.039 +/- 0.004 |

- The mid-2027 depths agree with the entry's "under about 0.06" and "0.05-0.08". But the primary should not be gone by then.
- The primary should end between 2030.8 and 2031.5, not between 2027.5 and 2030.
- The secondary should end between 2031.6 and 2034.3, close to the entry's 2031 to 2035.
- From about 2026 on, the secondary should be the deeper of the two.

## Controls

- **Gaia's clock moved on purpose.** With Gaia's date of closest approach moved by eighths of an orbit, the misfit rises from 34 to between 42 and 138.
- **Other outer periods.** With the period held near 150, 200, 250, 300, 380, 450, 550 or 700 days, the misfit is 61 to 155. Near 340 days it is 33.
- **Fixed tilt.** A tilt that never changes gives a misfit of 319 for 15 tilt values.
- **A mistake that the controls caught.** I first counted Gaia's date from 2016.0. DR4 counts from 2017.5. The wrong date gave a misfit of 61 and a period of 332 days. The shifted-clock control showed the fault, and I redid everything before publishing.

## Limits

- **Corrected on 25 December 2026.** The first version of this report worked out the hidden light too coarsely. That made the tilt errors several times too small. This version uses an exact calculation and carries the shared tilt errors through the whole fit. The conclusions did not change, and the predicted depths moved by 0.002 or less.
- The mass of the pair is assumed (5 suns). For 3 to 7 suns the angle between the orbits runs from 45 to 42 degrees and the mass ratio does not change. The mass of the third star in suns does scale with it.
- In the fit without Gaia, the period and phase were scanned but the other starting values came from the earlier fit.
- A mirror image of the best solution has the same angle, but Gaia's tilt disfavours it (misfit 48). Other solutions fit less well (misfit 53 and up): angles of 34 to 60 degrees, and backward orbits near 137 degrees. They also end the primary eclipse between 2030.9 and 2032.4.
- The stars are treated as points when they pull on each other. Swelling by tides is left out.
- The error run was short, so the error bars are approximate.
- The depth scale of single TESS sectors varies by up to 10% because of crowding. Compare new TESS depths with that in mind.
- The Gaia velocities are no help. Most of the 40 visits scatter by hundreds of km/s.

## Next steps

I suggest replacing "possibly gone by mid-2027" with about 0.05, and moving the end of the primary eclipse to about 2031. TESS in mid-2027 can test this. If the primary is missing then, this model is wrong. Spectra would give the real masses.
