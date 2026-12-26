---
parent: fw-vul-fading-eclipses
id: velocities-back-the-third-star
title: "Gaia velocities back the third star of FW Vul, and eclipse times pick the same direction of its orbit"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry asks for velocities to test the third star. Gaia DR4 already has 34. They show the swing that the 589-day orbit predicts, at about 1% chance. Velocities and eclipse times choose the same direction of the orbit. Its tilt can explain the fading."
reproduce:
  command: cd findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star && python3 fetch.py && python3 vel.py && python3 ctrl.py && python3 tess.py && python3 times.py && python3 trip.py
  files:
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/fetch.py
      label: "Downloads the Gaia data"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/getall.py
      label: "Helper for the Gaia files"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/rv.csv
      label: "Gaia DR4 velocities"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/g.py
      label: "Gaia orbit"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/gq.py
      label: "Gaia archive query"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/gaiadr4_nss_two_body_orbit.csv
      label: "Gaia DR4 orbits"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/vel.py
      label: "Fit of the velocities"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/vel.json
      label: "Results for this"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/ctrl.py
      label: "Made-up data, shifted orbit, resampling"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/ctrl.json
      label: "Results for these"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/tess.py
      label: "Downloads and measures the TESS cutouts"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/times.py
      label: "Eclipse times"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/times.json
      label: "Results for these"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/ltt.py
      label: "Light travel time"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/trip.py
      label: "Three stars under gravity"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/trip.json
      label: "Results for this"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/trip2.py
      label: "Other masses and wrong dates"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/trip2.json
      label: "Results for these"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/plot.py
      label: "Plot data"
    - path: findings/followups/fw-vul-fading-eclipses/code/velocities-back-the-third-star/plot.json
      label: "Plot data"
  data_inputs: "Gaia DR4 epoch velocities and nss_two_body_orbit; TESS full-frame cutouts (TESScut), sectors 14, 41 and 54"
plot:
  mode: scatter
  x_label: "Phase of the 589-day orbit"
  y_label: "Average velocity of the pair (km/s, mean removed)"
  series:
    - label: "Gaia visits, motion of the measured star removed"
      color: "#2563eb"
      style: points
      points:
        - [0.341, -20.5]
        - [0.619, 2.7]
        - [0.619, 44.2]
        - [0.98, -18.8]
        - [0.35, 9.8]
        - [0.447, 31.9]
        - [0.516, -5.9]
        - [0.516, 3.9]
        - [0.907, -22.6]
        - [0.907, -11.9]
        - [0.907, -9.9]
        - [0.28, -1.0]
        - [0.397, -3.9]
        - [0.53, 17.8]
        - [0.53, -4.2]
        - [0.531, -10.3]
        - [0.557, 5.4]
        - [0.558, -1.0]
        - [0.63, 13.1]
        - [0.845, -9.7]
        - [0.845, -1.0]
        - [0.875, 9.8]
        - [0.875, 0.6]
        - [0.948, -14.3]
    - label: "Predicted by the orbit in Gaia's positions"
      color: "#dc2626"
      style: line
      points:
        - [0.0, -13.16]
        - [0.025, -9.47]
        - [0.05, -5.18]
        - [0.075, -1.83]
        - [0.1, 0.48]
        - [0.125, 2.04]
        - [0.15, 3.09]
        - [0.175, 3.8]
        - [0.2, 4.29]
        - [0.225, 4.62]
        - [0.25, 4.84]
        - [0.275, 4.96]
        - [0.3, 5.02]
        - [0.325, 5.03]
        - [0.35, 4.99]
        - [0.375, 4.91]
        - [0.4, 4.8]
        - [0.425, 4.65]
        - [0.45, 4.48]
        - [0.475, 4.28]
        - [0.5, 4.06]
        - [0.525, 3.8]
        - [0.55, 3.52]
        - [0.575, 3.2]
        - [0.6, 2.85]
        - [0.625, 2.47]
        - [0.65, 2.03]
        - [0.675, 1.55]
        - [0.7, 1.01]
        - [0.725, 0.4]
        - [0.75, -0.3]
        - [0.775, -1.1]
        - [0.8, -2.03]
        - [0.825, -3.12]
        - [0.85, -4.43]
        - [0.875, -6.0]
        - [0.9, -7.9]
        - [0.925, -10.13]
        - [0.95, -12.49]
        - [0.975, -14.06]
        - [1.0, -13.16]
evidence:
  - label: "Velocities"
    value: "34 valid ones in Gaia DR4, each of one of the two stars"
  - label: "Swing of the pair"
    value: "10 km/s (68% range 4 to 14); the 589-day orbit predicts 9.6"
  - label: "Chance"
    value: "1% of made-up data without a third star do as well"
  - label: "Direction of the orbit"
    value: "chosen by the velocities; the other one fails the eclipse times (chi-square 42)"
  - label: "Tilt between the orbits"
    value: "12 to 24 degrees, or 156 to 168, from the eclipse times and the speed of the fading"
  - label: "Pair"
    value: "about 2.0 and 1.3 suns, first estimate from velocities"
  - label: "Third star"
    value: "about 0.8 suns if it is dark"
---

The entry shows that the eclipses of FW Vul fade, probably because the orbit of the pair tips. Gaia DR4 lists a third star with a period of 589 days from positions on the sky. The entry leaves open whether this star is the cause, and asks for velocities over two years. I found such velocities in Gaia DR4 and used them.

## Findings

**Gaia already measured velocities.** There are 34 valid visits from 2015 to 2019. Both stars of the pair are bright, but Gaia gives only one velocity per visit, for one star or the other. The values therefore jump between two curves. I fitted both curves at once and let each visit belong to either star. Visits close to an eclipse, where the lines blend, were left out. That leaves 27.

**The pair swings as predicted.** The orbit in Gaia's positions says that the average velocity of the pair should swing by 9.6 km/s to each side. With the strength left free, the best fit is 10.0 km/s. Resampling the visits gives a 68% range of 4 to 14. The timing of the swing was not fitted. This is not a strong detection, but it is an independent one, and size and timing are right.

**Both tests choose the same direction.** Positions alone do not tell which half of the orbit is nearer to us. The velocities do: they prefer one direction with a log odds of 7.5. The eclipse times test this in another way. I measured 20 eclipses in three TESS sectors. They keep time to better than 1 minute. A three-star calculation then gives:

| Direction | Velocities (ln likelihood against no swing) | Eclipse times, best chi-square |
|---|---|---|
| Chosen by the velocities | +2.7 | 2.3 |
| Opposite | -4.8 | 42 |

In the chosen direction, the travel time of light and the pull of the third star nearly cancel. The entry noted that this could happen. In the opposite direction they add up, and no tilt can save it.

**The third star can cause the fading.** I computed how fast the pair's orbit tips for every angle between the two orbits. The entry's numbers need about 0.08 to 0.15 degrees per year. The eclipse times allow only orbits that are nearly in one plane, or nearly opposite. Both conditions together leave this:

| Angle between the orbits | Tipping speed (degrees per year) |
|---|---|
| 12 to 24 degrees | 0.08 to 0.16 |
| 156 to 168 degrees (third star moves the other way) | 0.08 to 0.16 |

So a modest tilt of 12 to 24 degrees explains the fading and the steady clock together. For a flat system nothing would tip.

**First masses.** The two stars move with about 76 +- 4 and 114 +- 6 km/s. With the tilt of the pair from the entry this gives about 2.0 +- 0.25 and 1.3 +- 0.15 suns. The third star then has about 0.8 suns if it is dark.

## Controls

- **No third star.** I made 300 data sets without a swing, with the same dates, errors and strays. Only 1% favour the predicted swing as much as the real data do.
- **Planted third star.** With the predicted swing put in, the gain is 2.8 in the middle. The real data give 2.7.
- **Shifted orbit.** I moved the outer orbit in time. The gain stays positive for shifts up to 0.3 of a period and falls to -5 at 0.6. So the date agrees only roughly.
- **All visits.** With the visits near eclipses included, the gain is 1.9 instead of 2.7, and the swing 9.4 km/s.
- **Other masses.** Pairs of 2.7 or 3.8 suns give the same result: 2.2 to 2.4 for the chosen direction, 39 to 45 for the other.

## Limits

- The velocity signal has about 2.3 sigma. It counts because its size, timing and direction were predicted.
- Which star each visit measured is not told by Gaia. Three of the 27 visits used are strays by more than 70 km/s. The plot leaves them out, the fit does not.
- **The eclipse times do not prove the third star.** A steady clock fits them too, and so do outer orbits with wrong dates. They only rule out one direction for the orbit that Gaia gives.
- The speed of the fading comes from the entry and depends on its model of two round stars.
- Gaia's orbit assumes that the light comes from the pair alone. A third star that shines would be heavier.
- The masses come from single-line measurements of a double-lined star. Blended lines could make them too small.

## Next steps

Spectra that separate the lines of both stars, with errors of 1 km/s, would settle this in about ten nights over two years. The swing would then stand out at more than 10 sigma. The best nights are near the half-way points between eclipses, when the lines are 190 km/s apart. The star has 12.3 mag, so a 1 to 2 m telescope is enough.
