---
parent: bd-06-1124-eccentric-eclipsing-binary
id: orbit-turns-as-relativity-predicts
title: "The orbit turns by 0.030 degrees per year, as relativity and tides predict"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry suspects that the long axis of the orbit turns. A fourth TESS sector and 50 Gaia DR4 velocities confirm it. The rate is 0.0297 +- 0.0007 degrees per year. Tides alone would give 0.011. With general relativity the prediction is 0.0287 +- 0.0018."
reproduce:
  command: cd findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts && python3 tess.py && python3 fit.py && python3 gapfit.py && python3 joint.py && python3 theory.py
  files:
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/tess.py
      label: "Downloads and measures the TESS cutouts"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/look.py
      label: "Which eclipses are covered"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/eb.py
      label: "Eclipse and orbit model"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/fit.py
      label: "Shape of the eclipses and one time for each"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/fit_ap2.3.json
      label: "Eclipse times"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/fit_ap1.6.json
      label: "Times with a smaller aperture"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/fit_psf.json
      label: "Times with image fitting"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/gapfit.py
      label: "Simple test of the gap between eclipses"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/gaps.json
      label: "Gap by sector"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/g.py
      label: "Gaia orbit and velocities"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/gq.py
      label: "Gaia archive query"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/getall.py
      label: "Gaia DR4 velocity files"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/rv.csv
      label: "Gaia DR4 velocities"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/nss_gaiadr4.csv
      label: "Gaia DR4 orbit"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/src_gaiadr3.csv
      label: "Gaia DR3 magnitudes and parallax"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/joint.py
      label: "Joint model"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/joint_ap2.3.json
      label: "Result of the joint model"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/check.py
      label: "Check of the timing formula"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/shapes.py
      label: "Other choices, and one sector left out"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/shapes.json
      label: "Results for these"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/stars.py
      label: "Masses and sizes from stellar models"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/stars.json
      label: "Results for these"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/theory.py
      label: "Expected turning rate"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/theory.json
      label: "Results for this"
    - path: findings/followups/bd-06-1124-eccentric-eclipsing-binary/code/orbit-turns-as-relativity-predicts/predict.py
      label: "Future eclipses"
  data_inputs: "TESS full-frame cutouts (TESScut), sectors 5, 32, 98 and 110; Gaia DR4 epoch velocities and nss_two_body_orbit; Gaia DR3 and 2MASS magnitudes; MIST isochrones; k2 values from Baroch et al. (2021, arXiv:2103.03140)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Gap from main to second eclipse, minutes above 3 days"
  series:
    - label: "Measured in TESS"
      color: "#2563eb"
      style: points
      points:
        - [2018.9, -0.25]
        - [2020.92, 2.1]
        - [2025.94, 7.62]
        - [2026.86, 8.6]
    - label: "Best straight line"
      color: "#dc2626"
      style: line
      points:
        - [2018, -1.12]
        - [2027.5, 9.34]
    - label: "Tides and rotation only, no relativity"
      color: "#6b7280"
      style: line
      points:
        - [2018, 1.36]
        - [2027.5, 5.17]
evidence:
  - label: "Turning rate"
    value: "0.0297 +- 0.0007 degrees per year, one full turn in about 12,000 years"
  - label: "Prediction"
    value: "0.0287 +- 0.0018, of which relativity gives 0.0179"
  - label: "Direct evidence"
    value: "gap from main to second eclipse grew from 2.9998 days (2018) to 3.0060 days (2026)"
  - label: "Without turning"
    value: "chi-square worse by about 4700"
  - label: "Eccentricity"
    value: "0.344 from eclipses and velocities together; Gaia DR4 velocities alone 0.345 +- 0.006"
  - label: "Stars"
    value: "about 1.52 and 0.91 suns, radii 1.70 and 0.90 suns"
  - label: "New data"
    value: "TESS sector 110 (November 2026) and 50 Gaia DR4 velocities"
---

The entry confirms an oval eclipsing binary with a period of 6.52 days. It notes that the second eclipse drifts, which suggests that the long axis of the orbit turns. It leaves the rate as an open question. I measured the rate and compared it with theory.

## Findings

**The drift is real and steady.** The star is in four TESS sectors. Sector 110, from November 2026, was not used by the entry. I fitted 31 eclipses with one shared shape and a free time for each.

| Sector | Date | Gap from main to second eclipse (days) |
|---|---|---|
| 5 | November 2018 | 2.99983 +- 0.00014 |
| 32 | December 2020 | 3.00146 +- 0.00004 |
| 98 | December 2025 | 3.00529 +- 0.00011 |
| 110 | November 2026 | 3.00597 +- 0.00014 |

The gap grows by 66 +- 2 seconds per year. A straight line fits all four sectors (chi-square 0.4 for 2 degrees of freedom). A constant gap is ruled out.

**The long axis turns by 0.0297 +- 0.0007 degrees per year.** This comes from a joint model of all eclipses and 50 Gaia DR4 velocities. The same model without turning is worse by about 4700 in chi-square. One full turn takes about 12,000 years.

**This is what theory predicts, and relativity is needed.** For the tides I used the published structure constants (k2) of very similar stars.

| Part | Degrees per year |
|---|---|
| General relativity | 0.0179 +- 0.0005 |
| Tides on both stars | 0.0091 +- 0.0015 |
| Rotation of both stars | 0.0017 +- 0.0004 |
| Sum | 0.0287 +- 0.0018 |
| Measured | 0.0297 +- 0.0007 |

Without relativity the prediction would be 0.0108 +- 0.0017, about a third of what is seen. If the tides are taken as given, the relativity part is 1.06 +- 0.11 times the value from Einstein's theory. Only some known eclipsing binaries have a turning rate that is mostly due to relativity.

**The rest of the entry holds.** The present time between main eclipses is 6.516486 days, the same as in the entry. The second eclipses repeat every 6.516499 days. The eccentricity is 0.344. Gaia DR4 velocities alone give 0.345 +- 0.006, with the same direction of the axis (260.1 +- 1.2 degrees, against 260.3).

**The stars.** The main star has about 1.52 +- 0.08 suns and 1.70 +- 0.03 solar radii. The smaller one has 0.91 +- 0.03 suns and 0.90 +- 0.02 solar radii. The larger mass comes from stellar models, magnitudes and the parallax. The rest follows from the eclipses and the velocities.

## Controls

- **Clock errors.** TESS clocks can be off by some seconds in a sector. This shifts both kinds of eclipses alike, so it cancels in the gap.
- **Three ways to measure the light.** Two apertures and image fitting give 66.1, 66.3 and 65.7 seconds per year.
- **One sector left out.** Leaving out any one sector gives 0.0293 to 0.0297 degrees per year.
- **Other model choices.** Stray light set to zero, other edge darkening, or no velocities give 0.0297 to 0.0305.
- **Timing formula.** A direct search for the smallest distance on the turning orbit gives the same times to 0.01 seconds.
- **No sign of a third star.** After the turning is included, the clock offsets of the four sectors stay below about 30 seconds in every version of the fit.

## Limits

- The error of 0.0007 includes my estimate for the model choices. The fit alone gives 0.0004.
- The k2 values are not computed for this star. I took log k2 = -2.50 +- 0.08 and -1.88 +- 0.12 from similar stars. With relativity taken as given, the main star needs -2.43 (+0.06, -0.08), which agrees.
- The spin of the main star comes from the line width in Gaia. The spin axes are assumed to be upright on the orbit.
- Only the main star's velocity is measured, so the masses depend on stellar models. The relativity part changes only slowly with mass.
- The model prefers a stray light value of -4%, which is not physical. It hints at small flaws in the shape of the eclipses. It changes the turning rate by less than 3%.
- The smaller star is about 9% larger than the models say for its mass. This is known for such stars, but the flaws above could cause part of it.

## Next steps

Velocities of the smaller star would give the masses directly. It gives about a tenth of the light, so its lines should be visible in good red spectra. Each later TESS sector will sharpen the rate. The gap should reach 3.0075 days in late 2028.
