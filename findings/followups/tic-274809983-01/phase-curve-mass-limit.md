---
parent: tic-274809983-01
id: phase-curve-mass-limit
title: "TESS phase curve disfavours a 0.1 solar-mass star as the transiting object at 2.9-3.7 sigma"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "Between transits, TESS shows no sign of the tidal and beaming signal of a 0.1 solar-mass star (disfavoured at 2.9-3.7 sigma). The 95% mass limit is 50-69 Jupiter masses. A 0.08 solar-mass star is only weakly disfavoured."
reproduce:
  command: cd findings/followups/tic-274809983-01/code/phase-curve-mass-limit && python3 audit.py
  files:
    - path: findings/followups/tic-274809983-01/code/phase-curve-mass-limit/audit.py
      label: "Phase-curve fit, control periods, KELT-1 control"
    - path: findings/followups/tic-274809983-01/code/phase-curve-mass-limit/shape.py
      label: "Transit-shape fit for a/R*"
    - path: findings/followups/tic-274809983-01/code/phase-curve-mass-limit/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-274809983-01/code/phase-curve-mass-limit/folded.csv
      label: "Out-of-transit curve in 20 phase bins"
    - path: findings/followups/tic-274809983-01/code/phase-curve-mass-limit/results.json
      label: "All apertures, at the measured a/R* and at its upper bound"
    - path: findings/followups/tic-274809983-01/code/phase-curve-mass-limit/shape.json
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
        - [0.041, 622.3, 440.8]
        - [0.075, -78.4, 259.6]
        - [0.1252, -214.0, 260.7]
        - [0.1756, 149.3, 257.0]
        - [0.2253, 404.5, 256.0]
        - [0.275, -255.6, 257.4]
        - [0.3251, 312.8, 258.6]
        - [0.3753, 131.8, 258.8]
        - [0.4251, -516.4, 257.8]
        - [0.4749, 98.0, 259.4]
        - [0.5249, -356.4, 259.3]
        - [0.5749, 253.2, 253.9]
        - [0.6251, 166.9, 248.9]
        - [0.675, -24.4, 251.3]
        - [0.7245, -262.3, 249.4]
        - [0.7748, -144.1, 250.8]
        - [0.8249, -118.2, 252.2]
        - [0.875, 68.3, 254.5]
        - [0.9249, 166.6, 255.4]
        - [0.9585, 6.4, 427.6]
    - label: "Expected for a 0.1 solar-mass star"
      color: "#b91c1c"
      style: line
      points:
        - [0.05, -320.9]
        - [0.075, -181.3]
        - [0.1, -16.4]
        - [0.125, 159.8]
        - [0.15, 332.1]
        - [0.175, 485.3]
        - [0.2, 605.7]
        - [0.225, 682.6]
        - [0.25, 709.0]
        - [0.275, 682.6]
        - [0.3, 605.7]
        - [0.325, 485.3]
        - [0.35, 332.1]
        - [0.375, 159.8]
        - [0.4, -16.4]
        - [0.425, -181.3]
        - [0.45, -320.9]
        - [0.475, -424.0]
        - [0.5, -483.0]
        - [0.525, -494.7]
        - [0.55, -460.6]
        - [0.575, -386.5]
        - [0.6, -282.1]
        - [0.625, -159.8]
        - [0.65, -33.6]
        - [0.675, 82.5]
        - [0.7, 175.8]
        - [0.725, 236.1]
        - [0.75, 257.0]
        - [0.775, 236.1]
        - [0.8, 175.8]
        - [0.825, 82.5]
        - [0.85, -33.6]
        - [0.875, -159.8]
        - [0.9, -282.1]
        - [0.925, -386.5]
        - [0.95, -460.6]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 16, 56 and 83"
  - label: "a/R* from the transit shape"
    value: "6.20 (5.69-6.54)"
  - label: "Signal, in units of a 0.1 solar-mass companion"
    value: "+0.04 +/- 0.27 (PSF); +0.04 +/- 0.26 and +0.21 +/- 0.28 (apertures)"
  - label: "0.10 solar masses"
    value: "disfavoured at 2.9-3.7 sigma; 0-2 of 1,500 controls scatter that far"
  - label: "0.08 solar masses"
    value: "only 2.2-2.9 sigma, not excluded"
  - label: "95% mass limit"
    value: "50-69 Jupiter masses; 62-84 at the upper bound of a/R*"
  - label: "Positive control"
    value: "KELT-1 tidal signal recovered at 420 +/- 30 ppm"
---

## Findings

**The test.** A Jupiter-size transit fits a planet, a brown dwarf or a star of about 0.1 solar masses. The mass still leaves a trace between transits. A heavy companion stretches the star (two brightness peaks per orbit) and moves it fast enough to change its brightness through Doppler beaming. For a 0.1 solar-mass companion here, the expected amplitudes are 483 and 226 ppm. For a planet of one Jupiter mass they are about 100 times smaller. I fitted this pattern, scaled so that s = 1 means 0.1 solar masses, together with slow trends and a free reflection term.

**The stellar size is measured, not assumed.** The tidal signal depends steeply on a/R*, the orbit size over the star's radius. I took it from the shape of the transit: a/R* = 6.20 (68% range 5.69-6.54).

**Controls.** Errors come from fitting the same data at 1,500 other periods and phases. They are larger than the formal errors. The same code recovers the tidal signal of KELT-1, which hosts a 27 Jupiter-mass brown dwarf, at 420 +/- 30 ppm, 0.78 of what my formula predicts. I scaled the expected tidal signal down by that factor, which weakens the limits below.

**Result.** The fit gives s = 0.04 +/- 0.27, and two apertures give 0.04 +/- 0.26 and 0.21 +/- 0.28. All three sectors are consistent with zero in the PSF photometry. A 0.1 solar-mass star is disfavoured at 2.9-3.7 sigma. The 95% upper limit is 50-69 Jupiter masses.

**What it adds.** The parent entry names a star of about 0.08 solar masses or a brown dwarf as the leading non-planet explanation, and the Gaia velocities only limit K to below 42 km/s, which allows a star of 0.1 solar masses (K about 18 km/s). This test reduces the room for a star but does not close it: 0.08 solar masses is disfavoured at only 2.2-2.9 sigma.

## Caveats

- At the 97.5% upper bound of a/R*, the exclusion of 0.1 solar masses falls to 2.3-2.9 sigma and the limit rises to 62-84 Jupiter masses. The shape fit assumes a circular orbit.
- Light from an unresolved companion star would dilute the signal and weaken the limit.
- The mass is still not measured. Radial velocities good to about 1 km/s, as the parent entry says, would settle it.
