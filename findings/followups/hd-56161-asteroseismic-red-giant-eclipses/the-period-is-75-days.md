---
parent: hd-56161-asteroseismic-red-giant-eclipses
id: the-period-is-75-days
title: "HD 56161: the period is 74.7 days, and two older eclipses, from 1991 and 2019, were in the archives"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry allows only 149 or 299 days. 52 Gaia velocities of the giant show an orbit of 74.66 days. The entry ruled this out with a TESS sector in which the star lies off the detector. Hipparcos (1991) and Gaia (2019) each caught one more eclipse on time."
reproduce:
  command: cd findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days && python3 orb.py && python3 final.py && python3 scan.py && python3 clock.py && python3 shape.py && python3 plot.py
  files:
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/orb.py
      label: "Orbit model and first period search"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/final.py
      label: "Orbit with errors, geometry, masses and Hipparcos check"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/final.json
      label: "Orbit"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/scan.py
      label: "Best orbit at ten fixed periods"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/scan_periods.txt
      label: "Output of the period test"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/clock.py
      label: "Clock through five eclipses and next dates"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/tess.py
      label: "TESS light curves from cutouts"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/shape.py
      label: "Shape of the eclipses, Gaia eclipse, second line"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/shape.json
      label: "Shape of the TESS eclipses"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/pos.py
      label: "Gaia positions: straight or curved path"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/data.py
      label: "Reader of the Gaia positions"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/dbl.py
      label: "Download of the Gaia double-line velocities"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/orb2.py
      label: "Velocity of the fitted orbit"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/plot.py
      label: "Plot data and check of every second and fourth orbit"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/plot.json
      label: "Plot data"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/RvsEpochParametersDouble.csv
      label: "Gaia velocities of both lines"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/hip.csv
      label: "Hipparcos brightness data"
    - path: findings/followups/hd-56161-asteroseismic-red-giant-eclipses/code/the-period-is-75-days/ast.csv
      label: "Gaia positions"
  data_inputs: "Gaia DR4 (epoch velocities of double-line stars, epoch photometry, epoch astrometry); Hipparcos epoch photometry of HIP 35017; TESS full-frame images (TESScut); eclipse times of the parent entry"
plot:
  mode: scatter
  x_label: "Phase of the 74.66-day orbit (0 = eclipse)"
  y_label: "Velocity of the giant (km/s)"
  series:
    - label: "Orbits 1, 5, 9 ..."
      color: "#2563eb"
      style: points
      points:
        - [-0.3276, -4.25]
        - [-0.2507, -13.72]
        - [-0.4134, 5.75]
        - [-0.4458, 10.05]
        - [-0.2459, -9.51]
        - [-0.1728, -9.45]
    - label: "Orbits 2, 6, 10 ..."
      color: "#f97316"
      style: points
      points:
        - [-0.384, 2.0]
        - [-0.2397, -11.9]
        - [-0.4226, 4.15]
        - [-0.4216, 3.75]
        - [-0.167, -14.47]
        - [-0.1646, -13.99]
        - [-0.3347, -3.89]
        - [-0.4101, 5.24]
        - [-0.1757, -10.01]
        - [-0.1747, -10.03]
        - [0.3228, 41.03]
        - [-0.1151, -4.26]
        - [0.2278, 51.51]
        - [0.2302, 51.79]
    - label: "Orbits 3, 7, 11 ..."
      color: "#16a34a"
      style: points
      points:
        - [-0.0953, -0.75]
        - [0.3776, 36.47]
        - [-0.3769, 1.49]
        - [-0.3759, 1.85]
        - [0.2027, 51.03]
        - [-0.3105, -5.25]
        - [-0.0952, -1.97]
        - [-0.1563, -10.57]
        - [0.2095, 48.68]
        - [-0.3314, -7.92]
        - [-0.3304, -7.76]
        - [-0.0668, 0.64]
        - [-0.0658, 1.02]
        - [-0.2521, -9.8]
        - [-0.2511, -9.28]
        - [0.0904, 40.72]
        - [0.0485, 35.26]
    - label: "Orbits 4, 8, 12 ..."
      color: "#9333ea"
      style: points
      points:
        - [-0.3153, -6.57]
        - [0.3409, 39.91]
        - [-0.4903, 17.21]
        - [-0.4893, 17.26]
        - [-0.0518, 6.48]
        - [-0.3124, -6.03]
        - [0.2418, 48.62]
        - [-0.2396, -10.58]
        - [-0.0761, 1.02]
        - [-0.2578, -12.16]
        - [-0.2568, -12.38]
        - [-0.4975, 18.86]
        - [-0.2225, -10.08]
        - [0.3339, 43.01]
        - [0.3348, 42.42]
    - label: "Best orbit"
      color: "#dc2626"
      style: line
      points:
        - [-0.5, 18.22]
        - [-0.4917, 16.97]
        - [-0.4833, 15.73]
        - [-0.475, 14.49]
        - [-0.4667, 13.26]
        - [-0.4583, 12.04]
        - [-0.45, 10.83]
        - [-0.4417, 9.63]
        - [-0.4333, 8.44]
        - [-0.425, 7.27]
        - [-0.4167, 6.11]
        - [-0.4083, 4.97]
        - [-0.4, 3.85]
        - [-0.3917, 2.74]
        - [-0.3833, 1.66]
        - [-0.375, 0.61]
        - [-0.3667, -0.43]
        - [-0.3583, -1.43]
        - [-0.35, -2.4]
        - [-0.3417, -3.35]
        - [-0.3333, -4.26]
        - [-0.325, -5.13]
        - [-0.3167, -5.96]
        - [-0.3083, -6.75]
        - [-0.3, -7.5]
        - [-0.2917, -8.2]
        - [-0.2833, -8.84]
        - [-0.275, -9.44]
        - [-0.2667, -9.98]
        - [-0.2583, -10.45]
        - [-0.25, -10.87]
        - [-0.2417, -11.21]
        - [-0.2333, -11.49]
        - [-0.225, -11.69]
        - [-0.2167, -11.81]
        - [-0.2083, -11.84]
        - [-0.2, -11.79]
        - [-0.1917, -11.65]
        - [-0.1833, -11.41]
        - [-0.175, -11.08]
        - [-0.1667, -10.64]
        - [-0.1583, -10.1]
        - [-0.15, -9.45]
        - [-0.1417, -8.69]
        - [-0.1333, -7.82]
        - [-0.125, -6.83]
        - [-0.1167, -5.73]
        - [-0.1083, -4.52]
        - [-0.1, -3.19]
        - [-0.0917, -1.76]
        - [-0.0833, -0.21]
        - [-0.075, 1.44]
        - [-0.0667, 3.19]
        - [-0.0583, 5.03]
        - [-0.05, 6.95]
        - [-0.0417, 8.95]
        - [-0.0333, 11.02]
        - [-0.025, 13.13]
        - [-0.0167, 15.29]
        - [-0.0083, 17.48]
        - [0.0, 19.69]
        - [0.0083, 21.9]
        - [0.0167, 24.1]
        - [0.025, 26.28]
        - [0.0333, 28.41]
        - [0.0417, 30.5]
        - [0.05, 32.52]
        - [0.0583, 34.48]
        - [0.0667, 36.34]
        - [0.075, 38.12]
        - [0.0833, 39.79]
        - [0.0917, 41.36]
        - [0.1, 42.81]
        - [0.1083, 44.14]
        - [0.1167, 45.36]
        - [0.125, 46.46]
        - [0.1333, 47.43]
        - [0.1417, 48.28]
        - [0.15, 49.01]
        - [0.1583, 49.62]
        - [0.1667, 50.12]
        - [0.175, 50.5]
        - [0.1833, 50.77]
        - [0.1917, 50.93]
        - [0.2, 51.0]
        - [0.2083, 50.96]
        - [0.2167, 50.84]
        - [0.225, 50.62]
        - [0.2333, 50.33]
        - [0.2417, 49.95]
        - [0.25, 49.5]
        - [0.2583, 48.98]
        - [0.2667, 48.39]
        - [0.275, 47.74]
        - [0.2833, 47.04]
        - [0.2917, 46.28]
        - [0.3, 45.47]
        - [0.3083, 44.61]
        - [0.3167, 43.71]
        - [0.325, 42.78]
        - [0.3333, 41.8]
        - [0.3417, 40.79]
        - [0.35, 39.75]
        - [0.3583, 38.69]
        - [0.3667, 37.59]
        - [0.375, 36.48]
        - [0.3833, 35.34]
        - [0.3917, 34.18]
        - [0.4, 33.01]
        - [0.4083, 31.82]
        - [0.4167, 30.62]
        - [0.425, 29.4]
        - [0.4333, 28.18]
        - [0.4417, 26.95]
        - [0.45, 25.71]
        - [0.4583, 24.47]
        - [0.4667, 23.22]
        - [0.475, 21.97]
        - [0.4833, 20.72]
        - [0.4917, 19.47]
        - [0.5, 18.22]
evidence:
  - label: "Period from the velocities"
    value: "74.660 +- 0.024 days; eccentricity 0.14, amplitude 31.4 km/s"
  - label: "Scatter at 74.66 days"
    value: "1.6 km/s; at 149.3 days 16 km/s; at 298.6 days 18 km/s"
  - label: "Mean period from eclipses, 1991 to 2026"
    value: "74.680 days"
  - label: "Eclipse found in Hipparcos data"
    value: "1991 July 16, three measurements, 0.06 mag deep"
  - label: "Eclipse found in Gaia data"
    value: "2019 May 7, two measurements, 0.043 and 0.028 mag deep"
  - label: "Star in front"
    value: "The giant; it hides its companion"
  - label: "Next eclipses"
    value: "2027 February 11 and 2027 April 27"
---

The entry found three eclipses of the bright red giant HD 56161 with TESS, in 2020, 2025 and 2026. It allows two periods only: 298.72 or 149.36 days. It asks for a fourth eclipse or for velocities to decide. Both already exist, and they give a different answer.

## Findings

**The giant's orbit takes 74.66 days.** Gaia DR4 has 52 velocities of this star, with two sets of lines. The narrow lines belong to the giant. I fitted an orbit at ten fixed periods, each from 96 starting points:

| Period (days) | Scatter around the best orbit (km/s) |
|---|---|
| 37.33 | 18.8 |
| 49.77 | 19.0 |
| **74.66** | **1.6** |
| 111.99 | 19.8 |
| 149.32 | 16.2 |
| 223.98 | 18.5 |
| 298.64 | 18.5 |

The free fit gives 74.660 +- 0.024 days, an eccentricity of 0.142 +- 0.016 and an amplitude of 31.4 +- 0.6 km/s.

**The velocities predict the eclipses.** The fit uses no eclipse. It puts the companion straight behind the giant at BTJD 2207.84 +- 0.7. The entry's first eclipse was at 2207.93. So the giant is in front, and the companion's light is what goes missing.

**Why the entry missed this period.** A period of 74.68 days needs an eclipse at about BTJD 4373.76, in Sector 111. The entry used that sector as a flat control, although it lists a "max drop" of 99.04% there. In the images of Sector 111, the star lies on blank columns at the edge of the detector. The sector says nothing about eclipses. No other flat sector covers a predicted eclipse.

**Two more eclipses.** Both were already in public archives:

| Eclipse | Orbit number | Middle (BTJD) | Off a steady clock of 74.680 days (hours) |
|---|---|---|---|
| Hipparcos, 1991 July | -144 | -8545.70 +- 0.06 | +3.8 |
| Gaia, 2019 May | -8 | 1610.52 +- 0.02 | -1.1 |
| TESS, 2020 December | 0 | 2207.926 | -1.9 |
| TESS, 2025 January | 20 | 3701.641 | +1.1 |
| TESS, 2026 September | 28 | 4299.082 | +1.2 |

Hipparcos has three measurements within 2.1 hours that are 0.058 to 0.060 mag faint. Gaia has two, 1.8 hours apart, on the way out of an eclipse. The TESS shape fits both.

**The clock wanders by a few hours.** This confirms the entry's timing shift, but its size depends on the period and on the clock chosen. A third body is the likely cause. Gaia's positions support one: a straight path leaves 3.1 mas of scatter, a curved path 1.1 mas. The bend is about 3.8 mas per year squared, so the outer orbit takes many years.

**Why there is one eclipse per orbit.** The orbit is not round. At the eclipse the stars are about 92 solar radii apart (for a giant of 1.7 suns). Half an orbit later they are about 122 apart. With a slight tilt, the companion then passes above or below the giant. TESS covered that time in Sectors 34 and 109, and the light stayed flat.

**Mass of the companion.** For a giant of 1.7 to 2.5 suns, the companion has at least 1.3 to 1.6 suns. The tilt is small, so the true value is close to that.

## Controls

- **Every second and fourth orbit.** With a true period of 149 or 299 days, the velocities would differ from one 74.66-day orbit to the next. I split them into four groups by orbit number. The mean offsets are +0.1, -0.7, -0.2 and 0.0 km/s, against swings of 63 km/s.
- **Mixed-up velocities.** I shuffled the velocities 40 times and fitted each set at 74.66 days. The best scatter was 17.3 km/s. The real data give 1.6.
- **Count of orbits since 1991.** 143 or 145 orbits would need a period of 75.20 or 74.16 days. Both are more than 20 standard errors away from the velocity period.
- **Chance match.** The TESS clock, run back to 1991, is good to about half a day. A dip at a random time would fit it in about 2 of 100 cases.
- **My TESS light curves.** I made them from the images, not from the entry's files. The middles of the three eclipses agree with the entry to within 1 minute. The lengths are 20.1 to 20.4 hours.

## Limits

- **All five eclipses fall on orbit numbers that divide by four.** The chance of that is 1 in 256. I found no data that cover any other eclipse, so no brightness data exclude 149 or 299 days. The velocities alone do. An eclipse on another orbit would close the case.
- One Hipparcos point (1990, orbit -152) is 0.028 mag faint, with an error of 0.011. An eclipse was due then, and it should have been twice as deep. I did not use it.
- Gaia has four more moments with faint measurements of 0.07 to 0.14 mag. Their errors are 12 to 35 times larger than normal, and they are not near an eclipse. I treat them as bad data.
- The velocities scatter by 1.6 km/s, more than their errors. Part of the rest may come from the third body. I could not find a clear period in it.
- **The second set of lines is not explained.** They are broad (41 km/s). If they came from the hidden companion, they should move against the giant, by more than its 31 km/s. Instead they move slightly with it (0.23 +- 0.08 of its speed). They may be a blend, or belong to the third star.
- The masses use an assumed mass for the giant.

## Next steps

- Watch the eclipse of 2027 February 11, with its middle at about 22 UT (+- 1 hour or so). It is orbit 30. A period of 299 days has no eclipse then.
- Watch the eclipse of 2027 April 27, with its middle at about 15 UT. It is orbit 31. Neither 299 nor 149 days has an eclipse then. The eclipses last 20 hours, so observers at several longitudes can share the work. The dip is 5%, which is easy for a small telescope with a good comparison star.
- Take high-resolution spectra near the largest speeds, to find the lines of the companion and to weigh both stars.
- Fit the velocities, positions and eclipse times together with a third body, once Gaia's full data are out.
