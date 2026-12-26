---
parent: tic-137479581-01
id: gaia-velocities-mass-limit
title: "All 43 Gaia visits together lower the mass limit to about 36 Jupiter masses, so a heavy brown dwarf is now unlikely"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "The entry limits the companion to about 45-70 Jupiter masses. Fitting all 43 Gaia DR4 visit velocities, including the 24 that Gaia marks as not valid, gives -0.2 +/- 2.3 km/s. That limits it to about 36 Jupiter masses (95%) or 52 (99%), checked on 402 comparison stars."
reproduce:
  command: cd findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit && python3 getall.py && python3 controls.py && python3 vel.py && python3 limits.py
  files:
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/controls.py
      label: "Comparison stars and their velocities"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/vel.py
      label: "Noise model, orbit speeds and controls"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/getall.py
      label: "Reader for the public Gaia velocity files"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/targets.csv
      label: "The candidates, with published periods and times"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/targets_rv.csv
      label: "Gaia visit velocities of the candidates"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/vel_results.csv
      label: "Orbit speed found for each candidate"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/k_curves.csv
      label: "Chance per orbit speed for each candidate"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/control_K.csv
      label: "Orbit speeds found for the comparison stars"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/cs_12.5.csv
      label: "Comparison stars, brightest group"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/cs_13.1.csv
      label: "Comparison stars, middle group"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/cs_13.5.csv
      label: "Comparison stars, faintest group"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/limits.py
      label: "Mass limits"
    - path: findings/followups/tic-137479581-01/code/gaia-velocities-mass-limit/limits.csv
      label: "Mass limits of all candidates tested"
  data_inputs: "Gaia DR4 visit velocities (public files) and source table"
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
        - [-10.0, 0.002]
        - [-9.0, 0.012]
        - [-8.0, 0.052]
        - [-7.0, 0.203]
        - [-6.0, 0.672]
        - [-5.0, 1.862]
        - [-4.0, 4.282]
        - [-3.0, 8.13]
        - [-2.0, 12.708]
        - [-1.0, 16.349]
        - [0.0, 17.336]
        - [1.0, 15.189]
        - [2.0, 11.03]
        - [3.0, 6.665]
        - [4.0, 3.365]
        - [5.0, 1.426]
        - [6.0, 0.51]
        - [7.0, 0.155]
        - [8.0, 0.041]
        - [9.0, 0.009]
        - [10.0, 0.002]
        - [11.0, 0.0]
        - [12.0, 0.0]
        - [13.0, 0.0]
        - [14.0, 0.0]
        - [15.0, 0.0]
        - [16.0, 0.0]
        - [17.0, 0.0]
        - [18.0, 0.0]
        - [19.0, 0.0]
        - [20.0, 0.0]
        - [21.0, 0.0]
        - [22.0, 0.0]
        - [23.0, 0.0]
        - [24.0, 0.0]
        - [25.0, 0.0]
        - [26.0, 0.0]
        - [27.0, 0.0]
        - [28.0, 0.0]
        - [29.0, 0.0]
        - [30.0, 0.0]
    - label: "Comparison stars, nothing added"
      color: "#6b7280"
      style: line
      points:
        - [-24.0, 0.0]
        - [-22.0, 0.0]
        - [-20.0, 0.0]
        - [-18.0, 0.0]
        - [-16.0, 0.0]
        - [-14.0, 0.0]
        - [-12.0, 0.373]
        - [-10.0, 0.124]
        - [-8.0, 0.995]
        - [-6.0, 2.239]
        - [-4.0, 4.851]
        - [-2.0, 10.945]
        - [0.0, 12.562]
        - [2.0, 8.955]
        - [4.0, 5.597]
        - [6.0, 1.99]
        - [8.0, 0.746]
        - [10.0, 0.498]
        - [12.0, 0.0]
        - [14.0, 0.124]
        - [16.0, 0.0]
        - [18.0, 0.0]
        - [20.0, 0.0]
        - [22.0, 0.0]
        - [24.0, 0.0]
    - label: "Comparison stars with 16 km/s added (star of 0.1 solar masses)"
      color: "#1d4ed8"
      style: line
      points:
        - [-7.8, 0.0]
        - [-5.8, 0.0]
        - [-3.8, 0.0]
        - [-1.8, 0.0]
        - [0.2, 0.0]
        - [2.2, 0.0]
        - [4.2, 0.373]
        - [6.2, 0.124]
        - [8.2, 0.995]
        - [10.2, 2.239]
        - [12.2, 4.851]
        - [14.2, 10.945]
        - [16.2, 12.562]
        - [18.2, 8.955]
        - [20.2, 5.597]
        - [22.2, 1.99]
        - [24.2, 0.746]
        - [26.2, 0.498]
        - [28.2, 0.0]
        - [30.2, 0.124]
        - [32.2, 0.0]
        - [34.2, 0.0]
        - [36.2, 0.0]
        - [38.2, 0.0]
        - [40.2, 0.0]
evidence:
  - label: "Data"
    value: "43 Gaia DR4 visit velocities (2014-2020), of which 19 are marked valid"
  - label: "Speed of the star along the orbit"
    value: "-0.2 +/- 2.3 km/s; comparison stars scatter by 3.6"
  - label: "Upper limit on the mass"
    value: "36 Jupiter masses (95%), 52 (99%); the entry gives about 45-70"
  - label: "A star of 0.1 solar masses"
    value: "would give 16 km/s; 0 of 402 comparison stars could hide it"
---

The entry leaves the mass open. Its tide limit is about 70 Jupiter masses, and it says the Gaia velocities exclude 80 and more. More can be drawn from Gaia.

## Findings

**Using every visit.** Gaia measured the star's velocity on 43 visits. It marks 19 as valid. The other 24 are noisier and include some wild outliers, but the transits give the exact period and phase, so all of them can be fitted together. Only the speed is unknown.

**The errors come from other stars.** I took 402 stars of similar brightness and colour, learned from them how large the errors really are and how often a visit fails, and used that pattern for this star.

| Quantity | Value |
|---|---|
| Speed of the star along the orbit | -0.2 +/- 2.3 km/s |
| Scatter of the same fit on comparison stars | 3.6 km/s |
| Expected for a star of 0.1 solar masses | 16 km/s |
| Upper limit on the mass, 95% | 36 Jupiter masses |
| Upper limit on the mass, 99% | 52 Jupiter masses |

The limits use the larger scatter of the comparison stars and not the smaller fitted error, and count the negative speed as zero.

**What this means.** None of the 402 comparison stars could hide a star of 0.1 solar masses, so a stellar companion is excluded by a second method. A brown dwarf in the upper half of its mass range (13-80 Jupiter masses) is now unlikely. A planet, or a light brown dwarf, remains.

## Limits

- Gaia does not consider 24 of the visits valid one by one. The result depends on the comparison stars having the same kind of errors as this star.
- An equally bright star lies 19.5 arcsec away. Gaia separates the two in position, but its light could disturb some visits. That would add scatter, and could hide some motion.
- I assumed a circular orbit and a star of 0.98 solar masses.
- The star is slightly bright for its colour. Steady light from an unresolved second star would dilute the motion and raise the limits.
- This star was one of 19 candidates I tested in the same way. It is reported because its limit improves most on what its entry says.

## Next steps

Two spectra with errors of about 1 km/s would test the remaining range down to about 10 Jupiter masses.
