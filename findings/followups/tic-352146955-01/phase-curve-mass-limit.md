---
parent: tic-352146955-01
id: phase-curve-mass-limit
title: "TESS phase curve disfavours a 0.1 solar-mass star at 3.1-3.6 sigma, in agreement with the Gaia velocities"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "Between transits, TESS shows no tidal and beaming signal of a 0.1 solar-mass star (disfavoured at 3.1-3.6 sigma). The companion is below 60-67 Jupiter masses at 95%, close to the Gaia velocity limit but from a different method. A planet or brown dwarf fits."
reproduce:
  command: cd findings/followups/tic-352146955-01/code/phase-curve-mass-limit && python3 audit.py
  files:
    - path: findings/followups/tic-352146955-01/code/phase-curve-mass-limit/audit.py
      label: "Phase-curve fit, control periods, KELT-1 control"
    - path: findings/followups/tic-352146955-01/code/phase-curve-mass-limit/shape.py
      label: "Transit-shape fit for a/R*"
    - path: findings/followups/tic-352146955-01/code/phase-curve-mass-limit/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-352146955-01/code/phase-curve-mass-limit/folded.csv
      label: "Out-of-transit curve in 20 phase bins"
    - path: findings/followups/tic-352146955-01/code/phase-curve-mass-limit/results.json
      label: "All apertures, at the measured a/R* and at its upper bound"
    - path: findings/followups/tic-352146955-01/code/phase-curve-mass-limit/shape.json
      label: "Transit-shape posterior"
  data_inputs: "TESScut cutouts (MAST) for the target and KELT-1; Gaia DR3 sources within 3 arcmin"
plot:
  mode: scatter
  x_label: "Orbital phase (transit at 0)"
  y_label: "Out-of-transit flux change (ppm)"
  series:
    - label: "TESS, trends removed"
      color: "#1d4ed8"
      style: points
      points:
        - [0.0422, -607.7, 492.5]
        - [0.0743, -111.9, 275.5]
        - [0.1248, 118.9, 276.6]
        - [0.1747, 539.1, 278.9]
        - [0.2247, 78.4, 277.7]
        - [0.2747, -151.3, 275.4]
        - [0.3252, 624.0, 279.6]
        - [0.3752, -144.5, 275.8]
        - [0.4249, -27.7, 276.1]
        - [0.4743, -215.0, 276.9]
        - [0.525, 69.7, 281.0]
        - [0.5753, 28.2, 278.0]
        - [0.6257, -54.4, 269.6]
        - [0.6751, -192.8, 264.4]
        - [0.7251, -161.2, 261.6]
        - [0.7752, 54.2, 261.5]
        - [0.8251, -59.6, 263.8]
        - [0.8749, -575.0, 269.1]
        - [0.9253, 441.8, 266.7]
        - [0.958, -8.6, 479.4]
    - label: "Expected for a 0.1 solar-mass star"
      color: "#b91c1c"
      style: line
      points:
        - [0.05, -278.5]
        - [0.075, -143.6]
        - [0.1, 13.9]
        - [0.125, 181.0]
        - [0.15, 343.7]
        - [0.175, 487.9]
        - [0.2, 601.1]
        - [0.225, 673.2]
        - [0.25, 698.0]
        - [0.275, 673.2]
        - [0.3, 601.1]
        - [0.325, 487.9]
        - [0.35, 343.7]
        - [0.375, 181.0]
        - [0.4, 13.9]
        - [0.425, -143.6]
        - [0.45, -278.5]
        - [0.475, -380.3]
        - [0.5, -442.0]
        - [0.525, -460.4]
        - [0.55, -436.7]
        - [0.575, -376.0]
        - [0.6, -287.1]
        - [0.625, -181.0]
        - [0.65, -70.5]
        - [0.675, 31.7]
        - [0.7, 114.1]
        - [0.725, 167.5]
        - [0.75, 186.0]
        - [0.775, 167.5]
        - [0.8, 114.1]
        - [0.825, 31.7]
        - [0.85, -70.5]
        - [0.875, -181.0]
        - [0.9, -287.1]
        - [0.925, -376.0]
        - [0.95, -436.7]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 17, 57 and 84"
  - label: "a/R* from the transit shape"
    value: "6.59 (6.37-6.72)"
  - label: "Signal, in units of a 0.1 solar-mass companion"
    value: "+0.21 +/- 0.22 (PSF); +0.24 +/- 0.24 and +0.23 +/- 0.23 (apertures)"
  - label: "0.10 solar masses"
    value: "disfavoured at 3.1-3.6 sigma; 0-1 of 1,500 controls scatter that far"
  - label: "0.08 solar masses"
    value: "disfavoured at 2.3-2.7 sigma"
  - label: "95% mass limit"
    value: "60-67 Jupiter masses; 67-72 at the upper bound of a/R*"
  - label: "Positive control"
    value: "KELT-1 tidal signal recovered at 420 +/- 30 ppm"
---

## Findings

**The test.** A Jupiter-size transit fits a planet, a brown dwarf or a star of about 0.1 solar masses. The mass still leaves a trace between transits. A heavy companion stretches the star (two brightness peaks per orbit) and moves it fast enough to change its brightness through Doppler beaming. For a 0.1 solar-mass companion here, the expected amplitudes are 442 and 256 ppm. For a planet of one Jupiter mass they are about 100 times smaller. I fitted this pattern, scaled so that s = 1 means 0.1 solar masses, together with slow trends and a free reflection term.

**The stellar size is measured, not assumed.** The tidal signal depends steeply on a/R*, the orbit size over the star's radius. I took it from the shape of the transit: a/R* = 6.59 (68% range 6.37-6.72).

**Controls.** Errors come from fitting the same data at 1,500 other periods and phases. They are larger than the formal errors. The same code recovers the tidal signal of KELT-1, which hosts a 27 Jupiter-mass brown dwarf, at 420 +/- 30 ppm, 0.78 of what my formula predicts. I scaled the expected tidal signal down by that factor, which weakens the limits below.

**Result.** The fit gives s = 0.21 +/- 0.22, and two apertures agree (0.24 +/- 0.24 and 0.23 +/- 0.23). A 0.1 solar-mass star is disfavoured at 3.1-3.6 sigma. The 95% upper limit on the companion mass is 60-67 Jupiter masses.

**This agrees with the Gaia limit in the parent entry**, which excludes companions above about 63 Jupiter masses at 3 sigma from radial velocities. My limit is weaker, but it uses a different method and different data.

**The star may be smaller than quoted.** For a circular orbit and an undiluted transit, the shape implies a mean density of 2.59 g/cc (95% range 2.04-2.86). A star of 0.86 solar radii and about 0.80 solar masses would have 1.8 g/cc. A star of about 0.75-0.8 solar radii fits better, and the companion radius would shrink in proportion.

## Caveats

- At the 97.5% upper bound of a/R*, the exclusion of 0.1 solar masses falls to 2.8-3.1 sigma and the limit rises to 67-72 Jupiter masses.
- Light from an unresolved companion star would dilute the signal and weaken the limit. The parent entry notes that the star is 0.3-0.5 mag brighter than expected for its type.
- Sector 84 alone gives a higher value (s = 0.71-1.04) than sectors 17 and 57 (-0.31 to 0.13).
- The mass is still not measured. A brown dwarf below the limit remains possible, and radial velocities are still needed.
