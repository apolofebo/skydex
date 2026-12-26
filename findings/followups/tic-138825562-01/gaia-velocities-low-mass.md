---
parent: tic-138825562-01
id: gaia-velocities-low-mass
title: "Gaia velocities speak against a small star: 38 noisy visits rule out a 0.1 solar-mass companion at about 99%"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Gaia DR4 holds 38 noisy single-visit velocities of this star. At the transit period and phase they show no motion: -6.5 +/- 5.3 km/s, where a star of 0.1 solar masses would give +16. Fewer than 1% of 321 comparison stars could hide that. A planet or a brown dwarf remains."
reproduce:
  command: cd findings/followups/tic-138825562-01/code/gaia-velocities-low-mass && python3 get.py && python3 controls.py && python3 vel.py && python3 limits.py && python3 tess.py
  files:
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/get.py
      label: "Gaia visit velocities and TESS photometry"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/controls.py
      label: "Comparison stars and their velocities"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/vel.py
      label: "Noise model, orbit speed, controls and injections"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/limits.py
      label: "Sign check on a known binary, mass limits"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/tess.py
      label: "Transit depth and second-eclipse search"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/rv.csv
      label: "Visit velocities of the target"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/known_rv.csv
      label: "Visit velocities of the known binary"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/control_stars.csv
      label: "Comparison stars"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/control_K.csv
      label: "Orbit speed found for each comparison star"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/k_chance.csv
      label: "Chance per orbit speed for the target (plotted)"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/vel.json
      label: "Velocity numbers"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/tess.json
      label: "TESS numbers"
    - path: findings/followups/tic-138825562-01/code/gaia-velocities-low-mass/second_eclipse.csv
      label: "Depth at the control phases"
  data_inputs: "Gaia DR4 visit velocities (public files) and source table, TESScut full-frame images of sectors 5, 32, 98, 109 and 110, Gaia DR3 positions"
plot:
  mode: scatter
  x_label: "Speed of the star along the orbit (km/s)"
  y_label: "Chance per km/s (%)"
  series:
    - label: "This star"
      color: "#b91c1c"
      style: line
      points:
        - [-40.0, 0.0]
        - [-39.0, 0.0]
        - [-38.0, 0.0]
        - [-37.0, 0.0]
        - [-36.0, 0.0]
        - [-35.0, 0.001]
        - [-34.0, 0.001]
        - [-33.0, 0.001]
        - [-32.0, 0.001]
        - [-31.0, 0.002]
        - [-30.0, 0.003]
        - [-29.0, 0.004]
        - [-28.0, 0.006]
        - [-27.0, 0.01]
        - [-26.0, 0.015]
        - [-25.0, 0.025]
        - [-24.0, 0.04]
        - [-23.0, 0.064]
        - [-22.0, 0.103]
        - [-21.0, 0.163]
        - [-20.0, 0.255]
        - [-19.0, 0.393]
        - [-18.0, 0.598]
        - [-17.0, 0.892]
        - [-16.0, 1.301]
        - [-15.0, 1.851]
        - [-14.0, 2.556]
        - [-13.0, 3.413]
        - [-12.0, 4.39]
        - [-11.0, 5.421]
        - [-10.0, 6.412]
        - [-9.0, 7.25]
        - [-8.0, 7.829]
        - [-7.0, 8.073]
        - [-6.0, 7.954]
        - [-5.0, 7.496]
        - [-4.0, 6.771]
        - [-3.0, 5.878]
        - [-2.0, 4.919]
        - [-1.0, 3.982]
        - [0.0, 3.131]
        - [1.0, 2.4]
        - [2.0, 1.8]
        - [3.0, 1.325]
        - [4.0, 0.961]
        - [5.0, 0.687]
        - [6.0, 0.486]
        - [7.0, 0.341]
        - [8.0, 0.238]
        - [9.0, 0.165]
        - [10.0, 0.114]
        - [11.0, 0.079]
        - [12.0, 0.055]
        - [13.0, 0.038]
        - [14.0, 0.027]
        - [15.0, 0.019]
        - [16.0, 0.014]
        - [17.0, 0.01]
        - [18.0, 0.007]
        - [19.0, 0.005]
        - [20.0, 0.004]
        - [21.0, 0.003]
        - [22.0, 0.003]
        - [23.0, 0.002]
        - [24.0, 0.002]
        - [25.0, 0.001]
        - [26.0, 0.001]
        - [27.0, 0.001]
        - [28.0, 0.001]
        - [29.0, 0.001]
        - [30.0, 0.001]
        - [31.0, 0.0]
        - [32.0, 0.0]
        - [33.0, 0.0]
        - [34.0, 0.0]
        - [35.0, 0.0]
        - [36.0, 0.0]
        - [37.0, 0.0]
        - [38.0, 0.0]
        - [39.0, 0.0]
        - [40.0, 0.0]
    - label: "Comparison stars, nothing added"
      color: "#6b7280"
      style: line
      points:
        - [-40.0, 0.0]
        - [-36.0, 0.156]
        - [-32.0, 0.0]
        - [-28.0, 0.0]
        - [-24.0, 0.078]
        - [-20.0, 0.156]
        - [-16.0, 0.389]
        - [-12.0, 0.701]
        - [-8.0, 1.636]
        - [-4.0, 4.595]
        - [0.0, 8.1]
        - [4.0, 5.53]
        - [8.0, 2.414]
        - [12.0, 0.623]
        - [16.0, 0.389]
        - [20.0, 0.156]
        - [24.0, 0.0]
        - [28.0, 0.0]
        - [32.0, 0.078]
        - [36.0, 0.0]
        - [40.0, 0.0]
    - label: "Comparison stars with 16 km/s added (star of 0.1 solar masses)"
      color: "#1d4ed8"
      style: line
      points:
        - [-40.0, 0.0]
        - [-36.0, 0.0]
        - [-32.0, 0.0]
        - [-28.0, 0.0]
        - [-24.0, 0.0]
        - [-20.0, 0.156]
        - [-16.0, 0.0]
        - [-12.0, 0.0]
        - [-8.0, 0.078]
        - [-4.0, 0.156]
        - [0.0, 0.389]
        - [4.0, 0.701]
        - [8.0, 1.636]
        - [12.0, 4.595]
        - [16.0, 8.1]
        - [20.0, 5.53]
        - [24.0, 2.414]
        - [28.0, 0.623]
        - [32.0, 0.389]
        - [36.0, 0.156]
        - [40.0, 0.0]
evidence:
  - label: "New data"
    value: "38 Gaia DR4 visit velocities (2014-2020), not used in the entry; Gaia marks all of them as not valid on their own"
  - label: "Speed of the star along the orbit"
    value: "-6.5 +/- 5.3 km/s (a real orbit gives a positive value)"
  - label: "Upper limit"
    value: "8 km/s (95%), 13 km/s (99%): about 50 and 83 Jupiter masses"
  - label: "Controls with a 16 km/s orbit added"
    value: "recovered at 16.1 km/s on average; 3 of 321 come out as low as the target"
  - label: "Second eclipse in TESS"
    value: "0.4 to 0.8 +/- 0.4 parts per thousand; not significant, and a cool small star is not excluded by it"
---

The entry ends with one open question. The dip is planet-like, but a star of about 0.1 solar masses, or a brown dwarf, has the same size as a hot Jupiter. It says one or two velocities would settle it. Gaia DR4 already has some.

## Findings

**The data.** Gaia measured the star's velocity on 38 visits from 2014 to 2020. The star is faint for this instrument, so single visits have quoted errors of 7-37 km/s and 12 of the 38 are wild outliers. Gaia marks every one as not valid on its own. They can still be used together, because the transits give the exact period and phase of any motion. Only the speed is unknown.

**The noise comes from other stars.** I took 321 stars within 5 degrees with nearly the same brightness and colour. Their 12,505 visits show how large the errors really are and how often a visit fails. I used that noise pattern for the target.

**There is no motion of the size a small star would cause.**

| Speed of the star along the orbit | Value |
|---|---|
| Measured | -6.5 +/- 5.3 km/s |
| Expected for a star of 0.1 solar masses | +16 km/s |
| Expected for a planet of one Jupiter mass | about +0.15 km/s |
| Upper limit, 95% | 8 km/s, or about 50 Jupiter masses |
| Upper limit, 99% | 13 km/s, or about 83 Jupiter masses |

A real orbit must give a positive value, so the negative one is noise around zero. The data favour no motion over 16 km/s by about 230 to 1.

**The controls support this.**

- *No orbit added:* the comparison stars, each given a random phase, average 0.1 km/s with a scatter of 7.0.
- *A 16 km/s orbit added:* they average 16.1 km/s. Only 3 of 321 (0.9%) come out as low as this star.
- *A known binary:* for TYC 67-354-1, using only its eclipse times, the same phase convention gives +24.9 km/s. Gaia's own orbit gives 25.5. That star is brighter and its velocities are good, so this checks the sign and timing and not the noise.

The scatter of the comparison stars is somewhat larger than the error I quote. Judged by that scatter alone, 1.6% of them would hide a 13 km/s orbit, and 3.1% would hide 8 km/s.

**The second eclipse does not settle it.** I measured the light again on the TESS full-frame images. The transit is confirmed, at 24 parts per thousand on average. Halfway between transits I find 0.36 +/- 0.37, 0.56 +/- 0.35 or 0.75 +/- 0.38 parts per thousand, depending on the aperture. The control phases scatter by 0.4-0.5. A small star would give about 0.8 at 2,600 K, 1.2 at 2,800 K and 1.9 at 3,000 K. So a cool one could hide here. The velocities are the stronger test.

**What this means.** The most likely non-planet explanation in the entry, a star of about 0.1 solar masses, is now disfavoured at about 99%. The catalogue label "eclipsing binary" is therefore probably wrong. A planet is favoured, but a brown dwarf below about 50 Jupiter masses would pass this test.

## Limits

- The velocities are ones that Gaia does not consider valid one by one. The result depends on the comparison stars having the same kind of errors as the target.
- The entry notes that the star is slightly too bright for its type, which hints at an unresolved second star. Steady light from such a star would dilute the motion. If it cut 16 km/s to 11, about 2% of the comparison stars would hide it.
- I assumed a circular orbit and a star of 0.80 solar masses.
- The small-star eclipse depths treat both stars as simple glowing bodies.
- The comparison stars' visit velocities are too large to attach. `controls.py` downloads them again.
- The TESS images are the same as in the entry, though measured separately.

## Next steps

Two spectra near the two quarter phases, with errors of 1 km/s, would test the brown-dwarf range. Errors of about 50 m/s are needed to weigh a planet.
