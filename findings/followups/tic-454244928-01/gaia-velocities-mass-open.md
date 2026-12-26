---
parent: tic-454244928-01
id: gaia-velocities-mass-open
title: "The mass is still open: noisy Gaia velocities hint at a heavy companion, and the 30 Jupiter-mass limit from TESS does not hold up"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "37 Gaia DR4 visits give a speed of 9.7 +/- 3.7 km/s at the transit period, as a brown dwarf of about 57 Jupiter masses would. Only 1% of 402 comparison stars reach that, but this was the highest of 19 candidates tested. My TESS tide limit is weaker than the published one."
reproduce:
  command: cd findings/followups/tic-454244928-01/code/gaia-velocities-mass-open && python3 getall.py && python3 controls.py && python3 vel.py && python3 check454.py && python3 phase.py && python3 combine.py
  files:
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/controls.py
      label: "Comparison stars and their velocities"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/vel.py
      label: "Noise model, orbit speeds and controls"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/getall.py
      label: "Reader for the public Gaia velocity files"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/targets.csv
      label: "The candidates, with published periods and times"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/targets_rv.csv
      label: "Gaia visit velocities of the candidates"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/vel_results.csv
      label: "Orbit speed found for each candidate"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/k_curves.csv
      label: "Chance per orbit speed for each candidate"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/control_K.csv
      label: "Orbit speeds found for the comparison stars"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/cs_12.5.csv
      label: "Comparison stars, brightest group"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/cs_13.1.csv
      label: "Comparison stars, middle group"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/cs_13.5.csv
      label: "Comparison stars, faintest group"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/check454.py
      label: "Robustness of the hint"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/phase.py
      label: "Tide and boosting in TESS, with controls"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/combine.py
      label: "Both tests together"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/phase454.json
      label: "TESS numbers"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/combine454.json
      label: "Combined limits"
    - path: findings/followups/tic-454244928-01/code/gaia-velocities-mass-open/chance454.csv
      label: "Chance per orbit speed from each test"
  data_inputs: "Gaia DR4 visit velocities (public files) and source table, TESScut full-frame images of sectors 12, 37, 39, 64 and 65, Gaia DR3 positions"
plot:
  mode: scatter
  x_label: "Speed of the star along the orbit (km/s)"
  y_label: "Chance per km/s (%)"
  series:
    - label: "This star"
      color: "#b91c1c"
      style: line
      points:
        - [-24.0, 0.0]
        - [-23.0, 0.0]
        - [-22.0, 0.0]
        - [-21.0, 0.0]
        - [-20.0, 0.0]
        - [-19.0, 0.0]
        - [-18.0, 0.0]
        - [-17.0, 0.0]
        - [-16.0, 0.0]
        - [-15.0, 0.0]
        - [-14.0, 0.0]
        - [-13.0, 0.0]
        - [-12.0, 0.0]
        - [-11.0, 0.0]
        - [-10.0, 0.0]
        - [-9.0, 0.0]
        - [-8.0, 0.0]
        - [-7.0, 0.001]
        - [-6.0, 0.001]
        - [-5.0, 0.003]
        - [-4.0, 0.009]
        - [-3.0, 0.023]
        - [-2.0, 0.056]
        - [-1.0, 0.13]
        - [0.0, 0.287]
        - [1.0, 0.594]
        - [2.0, 1.139]
        - [3.0, 2.019]
        - [4.0, 3.294]
        - [5.0, 4.938]
        - [6.0, 6.798]
        - [7.0, 8.602]
        - [8.0, 10.026]
        - [9.0, 10.793]
        - [10.0, 10.767]
        - [11.0, 9.985]
        - [12.0, 8.635]
        - [13.0, 6.979]
        - [14.0, 5.278]
        - [15.0, 3.738]
        - [16.0, 2.48]
        - [17.0, 1.541]
        - [18.0, 0.899]
        - [19.0, 0.493]
        - [20.0, 0.256]
        - [21.0, 0.126]
        - [22.0, 0.06]
        - [23.0, 0.027]
        - [24.0, 0.012]
        - [25.0, 0.005]
        - [26.0, 0.002]
        - [27.0, 0.001]
        - [28.0, 0.0]
        - [29.0, 0.0]
        - [30.0, 0.0]
    - label: "Comparison stars"
      color: "#6b7280"
      style: line
      points:
        - [-24.0, 0.0]
        - [-22.0, 0.0]
        - [-20.0, 0.0]
        - [-18.0, 0.0]
        - [-16.0, 0.0]
        - [-14.0, 0.0]
        - [-12.0, 0.124]
        - [-10.0, 0.498]
        - [-8.0, 0.871]
        - [-6.0, 2.239]
        - [-4.0, 3.856]
        - [-2.0, 9.577]
        - [0.0, 15.174]
        - [2.0, 9.204]
        - [4.0, 5.348]
        - [6.0, 1.866]
        - [8.0, 0.622]
        - [10.0, 0.498]
        - [12.0, 0.124]
        - [14.0, 0.0]
        - [16.0, 0.0]
        - [18.0, 0.0]
        - [20.0, 0.0]
        - [22.0, 0.0]
        - [24.0, 0.0]
evidence:
  - label: "New data"
    value: "37 Gaia DR4 visit velocities (2014-2020), 8 of them marked valid by Gaia; not used in the entry"
  - label: "Speed of the star along the orbit"
    value: "9.7 +/- 3.7 km/s; 4 of 402 comparison stars are as high"
  - label: "Allowing for 19 candidates tested"
    value: "about 1 in 6 that chance alone gives one this high"
  - label: "Tide in TESS"
    value: "between 3 and 43 +/- 90 parts per million, where 57 Jupiter masses would give about 180"
  - label: "Upper limit, both tests together"
    value: "about 65-72 Jupiter masses (95%); the entry gives about 30"
---

The entry says the mass is not measured, and that the missing tide in TESS limits it to about 30 Jupiter masses. Gaia DR4 has visit velocities of this star that the entry did not use.

## Findings

**Gaia gives a weak hint of motion.** The star has 37 usable visits. Eight are marked valid by Gaia. The rest are too noisy to use one by one, but the transits fix the period and phase, so all of them can be fitted together. I learned the real errors from 402 stars of similar brightness and colour.

| Speed of the star along the orbit | Value |
|---|---|
| Measured, all 37 visits | 9.7 +/- 3.7 km/s |
| Expected for a planet of one Jupiter mass | about 0.2 km/s |
| Expected for a brown dwarf of 57 Jupiter masses | 9.7 km/s |
| Expected for a star of 0.1 solar masses | 17 km/s |

**It is only a hint.**

- 4 of the 402 comparison stars (1.0%) come out at least as high by chance.
- I ran the same test on 19 giant-planet candidates, and this one was the highest compared with its controls. The chance that at least one of 19 reaches the 1% level is about 1 in 6.
- The result does not hang on one visit: leaving out any one gives 8.5 to 11.6 km/s. The first half of the visits gives 16 and the second half 6.
- At 150 random other periods, 2% give a value as high.

**The tide limit from TESS is weaker than published.** A heavy companion stretches the star and makes a wave at half the orbital period. I measured the star again on the TESS full-frame images in five sectors.

| Method | Tide (parts per million) |
|---|---|
| Aperture | 43 +/- 91 |
| Fitted star image | 3 +/- 85 |
| Expected for 30 Jupiter masses | about 95 |
| Expected for 57 Jupiter masses | about 180 |

The errors are the scatter of the same fit at 300 other periods, so they include the star's own slow changes. A test wave of 300 parts per million added to the data is recovered in full. The entry gives a limit of 154 at 3 sigma, which means an error of about 50. With my errors, 30 Jupiter masses is only about 1 sigma away. The tide is a little low for 57 Jupiter masses, by 1.5 to 2 sigma.

**Both tests together.** They allow anything from a planet up to about 65-72 Jupiter masses (95%). A normal star of 80 Jupiter masses or more is disfavoured, at about 1%. So the entry is right that this is not a stellar eclipse. A brown dwarf is more open than the entry suggests. I do not claim one is there.

## Limits

- Gaia does not consider most of these visits valid one by one. The result depends on the comparison stars having the same kind of errors.
- A star of G = 15.2 lies 4 arcsec away. Its light may enter some of Gaia's velocity measurements and disturb them. The comparison stars were not chosen to have such a neighbour, so the real chance of a false hint may be higher than 1%.
- Sector 38 was left out for poor data, as in the entry, and sector 11 because my measurement failed there.
- I assumed a circular orbit and a star of 0.90 solar masses. The combined limit treats every speed as equally likely beforehand.
- Doppler boosting is not useful here: other periods scatter by about 110-180 parts per million, as large as the signal expected.

## Next steps

This candidate deserves two spectra before others like it. Near the quarter phases, a brown dwarf of 57 Jupiter masses would differ by 19 km/s between them, and a planet by less than 1.
