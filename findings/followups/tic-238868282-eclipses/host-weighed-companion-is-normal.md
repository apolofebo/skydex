---
parent: tic-238868282-eclipses
id: host-weighed-companion-is-normal
title: "Confirmed with a second velocity source: the host is older and lighter, and the companion is a normal star of 0.133 suns"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "New TESS photometry, the 31 Gaia velocities and an unused GALAH spectrum agree on one 13.5663-day orbit. The host has 0.94 suns of mass, not 1.05. The companion has 0.133 +/- 0.013 suns of mass and 0.155 +/- 0.004 suns of radius, as theory expects."
reproduce:
  command: cd findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal && python3 tess.py && python3 dips.py && python3 getall.py && python3 galah.py && python3 joint.py && GALAH=1 python3 joint.py -1.69 1000 galah && GALAH=1 python3 joint.py -1.69 .08 host && python3 host.py && python3 final.py
  files:
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/tess.py
      label: "Light curves from the full-frame images"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/dips.py
      label: "Every eclipse, second-eclipse search, pixel test"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/getall.py
      label: "Gaia visit velocities (reads targets.csv)"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/galah.py
      label: "GALAH spectra of the host"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/joint.py
      label: "Eclipses and velocities fitted together"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/host.py
      label: "Host star from light, spectrum and star models"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/final.py
      label: "Companion, theory and velocity controls"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/targets.csv
      label: "Star list for getall.py"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/targets_rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/galah_mainspectable.csv
      label: "GALAH DR4 row"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/dips.csv
      label: "Depth of each eclipse"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/velocities.csv
      label: "Plotted points"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/dips.json
      label: "Second eclipse and pixel test"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/joint_free.json
      label: "Fit without GALAH or the host"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/joint_galah.json
      label: "Fit with GALAH"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/joint_host.json
      label: "Fit with GALAH and the host density"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/host.json
      label: "Host star"
    - path: findings/followups/tic-238868282-eclipses/code/host-weighed-companion-is-normal/final.json
      label: "Final numbers and controls"
  data_inputs: "TESScut full-frame images of sectors 1, 27, 28, 67, 68, 95, 101, 102, 103 and 104; Gaia DR4 visit velocities; GALAH DR3 and DR4; SkyMapper, Gaia and 2MASS magnitudes; Castelli-Kurucz spectra (STScI); MIST v1.2 and BHAC15 star models"
plot:
  mode: scatter
  x_label: "Part of the orbit since the eclipse"
  y_label: "Velocity (km/s)"
  series:
    - label: "Gaia"
      color: "#1d4ed8"
      style: points
      points:
        - [0.507, 13.79]
        - [0.41, 13.26]
        - [0.416, 9.82]
        - [0.462, 21.18]
        - [0.468, 21.21]
        - [0.467, 23.33]
        - [0.42, 16.63]
        - [0.844, 36.12]
        - [0.023, 16.61]
        - [0.029, 21.4]
        - [0.223, 9.48]
        - [0.76, 34.32]
        - [0.628, 27.95]
        - [0.941, 28.59]
        - [0.086, 16.63]
        - [0.964, 26.15]
        - [0.969, 35.35]
        - [0.581, 21.73]
        - [0.668, 28.03]
        - [0.916, 28.67]
        - [0.052, 15.69]
        - [0.057, 16.71]
        - [0.244, 10.72]
        - [0.383, 7.65]
        - [0.296, 16.63]
        - [0.341, 17.17]
        - [0.337, 18.06]
        - [0.677, 28.17]
        - [0.764, 32.46]
        - [0.399, 10.49]
    - label: "GALAH, 2015"
      color: "#b91c1c"
      style: points
      points:
        - [0.266, 12.03]
    - label: "Fitted orbit"
      color: "#0f766e"
      style: line
      points:
        - [0.0, 23.0]
        - [0.01, 22.18]
        - [0.02, 21.38]
        - [0.03, 20.6]
        - [0.04, 19.84]
        - [0.05, 19.12]
        - [0.06, 18.43]
        - [0.07, 17.77]
        - [0.08, 17.14]
        - [0.09, 16.55]
        - [0.1, 15.99]
        - [0.11, 15.46]
        - [0.12, 14.98]
        - [0.13, 14.52]
        - [0.14, 14.11]
        - [0.15, 13.72]
        - [0.16, 13.37]
        - [0.17, 13.06]
        - [0.18, 12.78]
        - [0.19, 12.53]
        - [0.2, 12.31]
        - [0.21, 12.12]
        - [0.22, 11.96]
        - [0.23, 11.84]
        - [0.24, 11.74]
        - [0.25, 11.67]
        - [0.26, 11.63]
        - [0.27, 11.62]
        - [0.28, 11.64]
        - [0.29, 11.68]
        - [0.3, 11.74]
        - [0.31, 11.84]
        - [0.32, 11.95]
        - [0.33, 12.09]
        - [0.34, 12.26]
        - [0.35, 12.45]
        - [0.36, 12.66]
        - [0.37, 12.9]
        - [0.38, 13.16]
        - [0.39, 13.44]
        - [0.4, 13.74]
        - [0.41, 14.07]
        - [0.42, 14.42]
        - [0.43, 14.79]
        - [0.44, 15.18]
        - [0.45, 15.59]
        - [0.46, 16.02]
        - [0.47, 16.48]
        - [0.48, 16.95]
        - [0.49, 17.44]
        - [0.5, 17.95]
        - [0.51, 18.48]
        - [0.52, 19.03]
        - [0.53, 19.6]
        - [0.54, 20.18]
        - [0.55, 20.78]
        - [0.56, 21.39]
        - [0.57, 22.02]
        - [0.58, 22.66]
        - [0.59, 23.32]
        - [0.6, 23.98]
        - [0.61, 24.65]
        - [0.62, 25.33]
        - [0.63, 26.01]
        - [0.64, 26.69]
        - [0.65, 27.37]
        - [0.66, 28.04]
        - [0.67, 28.71]
        - [0.68, 29.36]
        - [0.69, 29.99]
        - [0.7, 30.61]
        - [0.71, 31.19]
        - [0.72, 31.74]
        - [0.73, 32.26]
        - [0.74, 32.73]
        - [0.75, 33.16]
        - [0.76, 33.52]
        - [0.77, 33.83]
        - [0.78, 34.08]
        - [0.79, 34.25]
        - [0.8, 34.35]
        - [0.81, 34.37]
        - [0.82, 34.31]
        - [0.83, 34.18]
        - [0.84, 33.96]
        - [0.85, 33.66]
        - [0.86, 33.28]
        - [0.87, 32.83]
        - [0.88, 32.31]
        - [0.89, 31.72]
        - [0.9, 31.08]
        - [0.91, 30.38]
        - [0.92, 29.64]
        - [0.93, 28.86]
        - [0.94, 28.05]
        - [0.95, 27.22]
        - [0.96, 26.38]
        - [0.97, 25.53]
        - [0.98, 24.68]
        - [0.99, 23.83]
        - [1.0, 23.0]
evidence:
  - label: "Eclipses"
    value: "18 seen in 9 sectors, 0.86% deep (entry: 0.94%)"
  - label: "Independent velocity"
    value: "GALAH 12.0 +/- 0.2 km/s; the orbit predicts 10.8 +/- 1.5"
  - label: "Host star"
    value: "0.94 +/- 0.03 suns of mass, 1.72 +/- 0.03 suns of radius, metal-poor"
  - label: "Companion mass"
    value: "0.133 +/- 0.013 suns (entry: 0.15 +/- 0.02)"
  - label: "Companion radius"
    value: "0.155 +/- 0.004 suns (entry: 0.15)"
  - label: "Expected radius for that mass"
    value: "0.159 +/- 0.013 suns"
  - label: "Which star dims"
    value: "pixels prefer the bright star over its neighbour 3.2 arcsec away (misfit 503 against 539)"
---

The entry combines Gaia's velocities with TESS eclipses to weigh and measure a very small star. The result depends on the host star, which the entry took from Gaia's model values. I measured the eclipses again, added a spectrum that the entry did not use, and worked out the host from scratch.

## Findings

**The eclipses are real and regular.** I took new light curves from the raw images of all ten TESS sectors.

- There are 18 eclipses in nine sectors. In sector 67 one falls in a gap and one is only partly covered.
- My average depth is 0.86%, against 0.94% in the entry. The likely reason is the way nearby stars are subtracted. A star 13 arcsec away gives 22% as much light as the host.
- Even and odd eclipses are equally deep (0.865% and 0.844%, each +/- 0.014%).

**The bright star is the one that dims.** The entry calls its pixel test modest. I fitted the missing light in all nine sectors together.

| Star | Misfit (453 pixels) |
|---|---|
| Host | 503 |
| Neighbour 3.2 arcsec away | 539 |
| Star 13 arcsec away | 1,685 |

**A second instrument confirms the orbit.** The GALAH survey took a spectrum of the host on 31 August 2015. The orbit from TESS and Gaia predicts 10.8 +/- 1.5 km/s for that moment. GALAH measured 12.0 +/- 0.2 km/s. The average speed of the system is 21.6 km/s, so this is a real test.

**The host is an old, metal-poor star.** GALAH gives 5,550 K and half the Sun's iron. I compared this, ten magnitudes and Gaia's distance with star models.

| Host | Entry | This work |
|---|---|---|
| Mass (suns) | 1.05 | 0.94 +/- 0.03 |
| Radius (suns) | 1.65 | 1.72 +/- 0.03 |
| Density (Sun = 1) | 0.23 | 0.18 +/- 0.01 |
| Age (billion years) | not given | about 10 |

The eclipses give the density on their own: 0.16, with a range of 0.12 to 0.23. That fits.

**The companion is a normal small star.**

| Companion | Entry | This work |
|---|---|---|
| Mass (suns) | 0.15 +/- 0.02 | 0.133 +/- 0.013 |
| Radius (suns) | 0.15 | 0.155 +/- 0.004 |
| Radius expected for that mass (BHAC15) | 0.175 | 0.159 +/- 0.013 |

The entry's central values would make the star about 14% too small for its mass. With the better host that gap goes away. The surface gravity (log g 5.14 +/- 0.04) also fits the models. Without any input on the host it is 5.13 +/- 0.11.

## Controls

- **Clock moved.** With the eclipse clock fixed, the 31 Gaia velocities have a misfit of 24. With the clock moved by eighths of an orbit it is 41 to 134.
- **Velocities shuffled.** In 300 random orders the best misfit is 77.
- **Other periods.** A third of the period (4.522 days, the entry's first guess) gives 98. Twice the period gives 73.
- **Gaia quality flags.** All 31 visits are marked valid. The plot leaves out one visit with an error of 34 km/s. The fits use it.

## Limits

- The mass error comes almost only from the Gaia velocities. The speed of the host is 11.5 +/- 1.1 km/s.
- The radius error leaves out faults in the light subtraction. If the entry's depth is right, the radius goes up by about 5%, to 0.163 suns.
- I allowed 0.5 km/s for a different zero point between GALAH and Gaia.
- The host's mass and age depend on one set of star models. The theory radius is for the Sun's metal content. A metal-poor star should be slightly smaller.
- No eclipse of the companion itself is seen. The orbit is a little oval (0.16 +/- 0.05), so it should fall at 0.54 to 0.61 of the orbit. The deepest dip there is 0.04%, and random dips reach 0.07%.

## Next steps

I suggest using the new host and companion values in the entry, and listing the GALAH velocity. Five to ten precise velocities would cut the mass error to a few percent. The best times are about 3 to 4 days before and after an eclipse. Coming eclipses (UTC, good to a few minutes):

| 2027-01-08 08:58 | 2027-01-21 22:34 | 2027-02-04 12:09 |
|---|---|---|
| 2027-02-18 01:45 | 2027-03-03 15:20 | 2027-03-17 04:56 |
| 2027-03-30 18:31 | 2027-04-13 08:07 | 2027-04-26 21:42 |
