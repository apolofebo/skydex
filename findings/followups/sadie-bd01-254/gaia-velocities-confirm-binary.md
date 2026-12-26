---
parent: sadie-bd01-254
id: gaia-velocities-confirm-binary
title: "Confirmed: 29 Gaia velocities follow the eclipse clock, and the companion is a cool star of about 0.7 solar masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "The entry asked whether the velocity of BD+01 254 follows its eclipses. Gaia DR4 has the data: 29 velocities swing by 65.2 km/s each way at 3.23693 d, crossing zero within 3 +/- 7 minutes of the predicted eclipse. The companion is a star of 0.72 +/- 0.03 solar masses."
reproduce:
  command: cd findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary && bash get.sh && python3 get.py && python3 orbit.py && python3 eclipses.py && python3 waves.py && python3 extra.py
  files:
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/get.py
      label: "Gaia velocities and star data"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/get.sh
      label: "K2 and TESS light curves"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/orbit.py
      label: "Period search, orbit fit and shuffled controls"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/eclipses.py
      label: "Joint fit of both eclipses with the orbit"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/waves.py
      label: "Tidal wave, with control periods"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/extra.py
      label: "Temperature, eccentricity, expected tide"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/getall.py
      label: "Reader for the public Gaia velocity files"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/rv_phase.csv
      label: "Velocities with phase and residuals (plotted)"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/timings.csv
      label: "The entry's eclipse times"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/eclipse_fold.csv
      label: "Folded eclipses and model"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/orbit.json
      label: "Orbit numbers"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/eclipses.json
      label: "Eclipse fit numbers"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/waves.json
      label: "Wave numbers"
    - path: findings/followups/sadie-bd01-254/code/gaia-velocities-confirm-binary/extra.json
      label: "Temperature, eccentricity and tide numbers"
  data_inputs: "Gaia DR4 visit velocities (public files); Gaia DR3 source and astrophysical parameters; K2 campaign 8 and TESS QLP light curves (sectors 42, 43, 70) from MAST"
plot:
  mode: scatter
  x_label: "Orbital phase from the eclipse clock (deeper eclipse at zero)"
  y_label: "Velocity (km/s)"
  series:
    - label: "Gaia DR4 velocities"
      color: "#b91c1c"
      style: points
      points:
        - [-0.4829, 3.34]
        - [-0.4787, 6.76]
        - [-0.435, 23.43]
        - [-0.2344, 58.98]
        - [-0.1545, 52.03]
        - [-0.128, 45.17]
        - [-0.0815, 27.11]
        - [-0.0736, 25.3]
        - [-0.0507, 17.5]
        - [0.0037, -4.77]
        - [0.0087, -6.64]
        - [0.15, -55.23]
        - [0.1628, -59.54]
        - [0.163, -56.41]
        - [0.1856, -63.96]
        - [0.1859, -62.06]
        - [0.2085, -62.88]
        - [0.2403, -66.8]
        - [0.2631, -69.28]
        - [0.2859, -67.27]
        - [0.2915, -69.8]
        - [0.3536, -52.88]
        - [0.3816, -48.48]
        - [0.401, -39.31]
        - [0.4038, -38.99]
        - [0.4054, -41.39]
        - [0.4266, -29.45]
        - [0.4282, -27.62]
        - [0.4667, -16.24]
    - label: "Circular orbit, 65.2 km/s"
      color: "#1d4ed8"
      style: line
      points:
        - [-0.5, -2.7]
        - [-0.48, 5.47]
        - [-0.46, 13.51]
        - [-0.44, 21.3]
        - [-0.42, 28.71]
        - [-0.4, 35.62]
        - [-0.38, 41.93]
        - [-0.36, 47.54]
        - [-0.34, 52.35]
        - [-0.32, 56.29]
        - [-0.3, 59.31]
        - [-0.28, 61.35]
        - [-0.26, 62.37]
        - [-0.24, 62.37]
        - [-0.22, 61.35]
        - [-0.2, 59.31]
        - [-0.18, 56.29]
        - [-0.16, 52.35]
        - [-0.14, 47.54]
        - [-0.12, 41.93]
        - [-0.1, 35.62]
        - [-0.08, 28.71]
        - [-0.06, 21.3]
        - [-0.04, 13.51]
        - [-0.02, 5.47]
        - [0.0, -2.7]
        - [0.02, -10.87]
        - [0.04, -18.91]
        - [0.06, -26.7]
        - [0.08, -34.11]
        - [0.1, -41.02]
        - [0.12, -47.33]
        - [0.14, -52.94]
        - [0.16, -57.75]
        - [0.18, -61.69]
        - [0.2, -64.71]
        - [0.22, -66.75]
        - [0.24, -67.77]
        - [0.26, -67.77]
        - [0.28, -66.75]
        - [0.3, -64.71]
        - [0.32, -61.69]
        - [0.34, -57.75]
        - [0.36, -52.94]
        - [0.38, -47.33]
        - [0.4, -41.02]
        - [0.42, -34.11]
        - [0.44, -26.7]
        - [0.46, -18.91]
        - [0.48, -10.87]
        - [0.5, -2.7]
evidence:
  - label: "New data"
    value: "29 Gaia DR4 visit velocities (2014-2020), all marked valid; not used in the entry"
  - label: "Period from velocities alone"
    value: "3.236932 +/- 0.000026 d (eclipses: 3.236933 d)"
  - label: "Speed of the bright star along its orbit"
    value: "65.2 +/- 0.6 km/s"
  - label: "Eclipse time predicted by the velocities"
    value: "3 +/- 7 minutes early"
  - label: "Companion"
    value: "0.72 +/- 0.03 solar masses, about 4100 K; radius 0.5-1.0 solar radii (95%)"
  - label: "Tilt of the orbit"
    value: "79.8 +/- 0.8 degrees; both eclipses are grazing"
---

The entry found two eclipses every 3.24 days and could not exclude a blend with another star. It said that velocities taken through the orbit would test this. Gaia DR4, released this month, has them.

## Findings

**The bright star itself moves with the eclipses.**

| Quantity | From the velocities | From the eclipses (entry) |
|---|---|---|
| Period | 3.236932 +/- 0.000026 d | 3.236933 d |
| Moment the companion is in front | 3 +/- 7 minutes before the clock's zero | zero by definition |

I searched periods from 0.5 to 50 days using only the velocities. The best is 3.2368 d, with a chi-square of 29 for 29 points. The next best period has 2,360. With the velocities shuffled 20 times, the best value at any period was never below 4,100.

The deeper eclipse falls when the companion passes in front of the bright star, as it should for a cooler companion. A blended background pair would not make the bright star move by 65 km/s in step, so the eclipses belong to BD+01 254.

**The orbit is circular.** The velocities give an eccentricity of about 0.00 +/- 0.01. The entry's own times agree: the shallow eclipses come 0.8 +/- 0.5 minutes from the halfway point.

**The companion is a star of about 0.7 solar masses.** I fitted both eclipses in K2 and TESS together with the orbit. The bright star's mass is taken as 1.19 +/- 0.08 (Gaia DR3 model value, with a wider error).

| Quantity | Value |
|---|---|
| Companion mass | 0.72 +/- 0.03 solar masses (95%: 0.67-0.77) |
| Tilt of the orbit | 79.8 +/- 0.8 degrees |
| Companion radius | 0.68 solar radii (95%: 0.45-0.99) |
| Radius of the bright star | 1.74 +/- 0.04 solar radii |
| Companion's share of the light in TESS | about 3.5% (1.6-8%) |

Without the light curves, the velocities alone still require at least 0.63 to 0.76 solar masses, for a bright star of 1.0 to 1.4.

**Why the eclipses look shallow.** A normal star of 0.7 solar masses crossing the full disc would block more than 10% of the light. The dip is under 3% because both eclipses are grazing: the stars only clip each other's edges. That is also why the companion's radius is poorly known.

**The companion is cool.** The shallow eclipse is deeper in TESS (0.7%) than in K2 (0.4-0.5%). The entry reports this difference without explaining it. TESS sees redder light, where a cool star is relatively brighter. Per unit area the companion gives 24% of the bright star's light in TESS and 15% in K2. Simple black-body spectra turn this into about 4,150 K and 4,000 K. An ordinary star of this mass is a few hundred degrees hotter, but black bodies are a rough guide for cool stars.

**A tidal wave is probably present.** K2 shows a wave at half the period of 1.9 parts per thousand, with minima at the eclipses. The same fit at 24 other periods scatters by 0.09. A tide should give 2.1 to 3.1. The three TESS sectors give 0.8 to 2.7 with larger errors. The star also has slow changes, probably spots, so I use this only as a rough check.

## Limits

- **Corrected on 25 December 2026.** The first version of this report worked out the hidden light too coarsely. An exact version moves the companion radius from 0.77 to 0.68, the tilt from 79.4 to 79.8 degrees and the light share from 5% to 3.5%. The mass and the other results did not change.
- The main uncertainty is the bright star's mass, which comes from Gaia's models. They treat it as a single star.
- My fit prefers a radius of 1.74 solar radii for the bright star. Gaia's value is 1.87. The light of the companion explains only part of this.
- K2 may be saturated on this star, so its eclipse depths could be slightly off. The K2 and TESS fits agree in shape.
- The velocities scatter slightly more than Gaia's quoted errors (chi-square 47 for 25 degrees of freedom). I added 1.2 km/s to the errors in the orbit fit, and 1.5 km/s in the period search, to allow for this.
- I kept the orbital speed fixed in the eclipse fit. Its error adds about 1% to the mass.
- The light curves are the same as in the entry, except that I used less processed TESS brightness. Only the velocities are new data.
- I found no orbit for this star in Gaia DR4's table of two-body orbits. I did not repeat the entry's literature search.

## Next steps

The companion gives a few percent of the light. High-resolution spectra should show its lines, best in the infrared, and would give both masses without models. Good multi-colour eclipse photometry would narrow its temperature.

I suggest changing the entry from candidate to confirmed eclipsing binary.
