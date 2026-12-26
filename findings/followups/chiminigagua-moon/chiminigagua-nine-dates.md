---
parent: chiminigagua-moon
id: chiminigagua-nine-dates
title: Three more Hubble positions favor a 15.014-day orbit for Chiminigagua’s moon
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: 2026-12-26
summary: The leading orbit now puts the closest alignment about four hours before Hubble measured a dip in brightness. An alternative orbit could still explain a crossing. A February 2027 observation could tell the two apart.
images:
  cutout: findings/followups/chiminigagua-moon/assets/chiminigagua-nine-dates/moon.webp
  cutout_label: Three additional dates after subtracting the primary’s light. July pairs show two filters. January compares four exposures with a fifth.
  figure: findings/followups/chiminigagua-moon/assets/chiminigagua-nine-dates/forecast.webp
  figure_caption: Predicted moon positions on February 7, 2027. Both orbits put the moon northwest of the primary, at different distances.
  crosshair: false
evidence:
  - label: Three additional positions
    value: July 8 and 11, 2018 and January 7, 2026. The measured separations are 101, 110 and 82 milliarcseconds.
  - label: Nine dates
    value: The leading period stays between 15.013 and 15.014 days in all nine searches omitting one visit at a time.
  - label: December 10, 2025 at 03:41 UTC
    value: The leading solution gives 687 km between centres. The leading shorter-period alternative gives 413 km.
  - label: February 7, 2027 at 00:00 UTC
    value: The two groups predict 171 versus 107–109 milliarcseconds of separation, seen from Earth.
reproduce:
  command: python3 -B findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/replay.py
  data_inputs: Public NASA and ESA Hubble WFC3 images, STScI focus-dependent responses and JPL Horizons. Offline replay uses NumPy, pandas and SciPy.
  files:
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/README.md
      label: Measured positions, assumptions, timing limits and full reconstruction
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/replay.py
      label: Offline checks from individual Hubble cutouts
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/visits.csv
      label: Measurements, adopted errors and artificial moon recovery by visit
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/circular.csv
      label: Circular orbit search results for both orientations
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/eccentric.csv
      label: Local eccentric orbit checks
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/heldout.csv
      label: Predictions for the three additional dates from the original six
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/variants.csv
      label: Weight, filter, response and omission tests
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/rescans.csv
      label: Full period searches after dropping each visit
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/alignment.csv
      label: Apparent separations at five exposure times and at closest approach
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/clock.csv
      label: Sensitivity of timing and projected overlap to astrometric errors
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/perturbations.csv
      label: Results of 2,000 perturbations of all nine positions
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/windows.csv
      label: Geocentric observing dates to distinguish the leading solutions
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/forecast_checks.csv
      label: Separation ranges for other model fits and nearby times
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/frames.csv
      label: 54 exposure IDs, Hubble coordinates and hashes
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/detector.csv
      label: Native 17 by 17 pixel images with median sky subtracted
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/fits.csv
      label: Individual two-source fits, costs and search peaks
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/alternatives.csv
      label: Alternate detector response and loss-scale fits
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/injections.csv
      label: Recovered offsets and errors for 936 artificial moons
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/angles.csv
      label: Rotated controls for the 11 images from the three additional dates
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/library.csv
      label: Checksums for the two STScI point spread function libraries
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/psf_F606W.csv
      label: F606W response for seven focus values
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/psf_F814W.csv
      label: F814W response for seven focus values
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/psf_small.csv
      label: Broad response for the smaller subarray
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/psf_large.csv
      label: Broad response for the larger subarray
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/psf_full.csv
      label: Broad response for the full-frame position
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/view48.csv
      label: JPL Horizons vectors from HST to the target
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/sun.csv
      label: Estimated illumination vectors reused from the parent study
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/ephemeris.csv
      label: 2027 geocentric vectors for the Sun and Chiminigagua
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/rebuild.py
      label: Fetch public detector files and build local responses
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/ephemeris.py
      label: Retrieve 2027 vectors from JPL Horizons
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/fit.py
      label: Search residual fields and fit the two sources together
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/control.py
      label: Insert the moon predicted by six dates at varying angles
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/inject.py
      label: Remove the measured moon and recover a simulated moon elsewhere
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/quality.py
      label: Determine errors and visit selection from simulations
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/alternate.py
      label: Vary the filter weights and robust loss
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/dynamics.py
      label: Kepler orbit, camera projection and period scan
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/evaluate.py
      label: Compare orbit solutions and predict withheld positions
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/rescan.py
      label: Repeat the search from scratch without each visit
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/perturb.py
      label: Propagate measured errors with repeated nonlinear orbit fits
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/alignment.py
      label: Compute December geometry and closest approach
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/clock.py
      label: Calculate the duration of geometric overlap under each perturbation
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/planning.py
      label: Choose times for an independent observing test
    - path: findings/followups/chiminigagua-moon/code/chiminigagua-nine-dates/plates.py
      label: Regenerate the animated data comparison and forecast panel
---

## Three more dates change the timing

The earlier six positions left a puzzle. Hubble saw less light from Chiminigagua and its moon on December 10, 2025, close to a possible crossing. Did one body block the other?

I fitted the primary and moon together in 54 individual Hubble images. Two filters absent from my earlier analysis show the moon northwest of the primary on July 8, 2018 and southeast on July 11. I also recovered the moon much closer to the primary on January 7, 2026.

I tested the positions by moving artificial moons around the primary at 24 angles per date and filter group. On July 8 the original broad filter recovered only 7 of 24 within 20 milliarcseconds. The other two filters together recovered 17. I used their combined position.

## Predictions from the first six dates

With just those dates, the best orbit still takes 14.934 days. A slightly slower alternative predicts all three additional positions more closely. The table shows each prediction’s distance from the measured position on the sky.

| Hubble date | Error for 14.934 days | Error for 15.014 days |
|---|---:|---:|
| July 8, 2018 | 18 mas | 5 mas |
| July 11, 2018 | 24 mas | 11 mas |
| January 7, 2026 | 13 mas | 6 mas |

One mas is a thousandth of an arcsecond. This is a retrospective check. I had seen broad-filter data on these dates before.

The nine-date fit gives a 15.014-day orbit about 9,740 km in radius and a combined mass near 3.25 × 10²⁰ kg. The longer period wins 1,829 of 2,000 trials in which I moved the measurements by amounts drawn from the recovery tests plus an allowance for systematic errors. That count measures sensitivity to the assumed errors.

## Did Hubble see a crossing?

The leading circular orbit places closest alignment near 23:38 UTC on December 9. In the five December 10 exposures it puts the centres 652 to 748 km apart, beyond the estimated 465 km combined radii. Timing errors or a shorter orbit could still allow overlap. I left the dim visit out of the orbit fit.

A new image on February 7, 2027 at 00:00 UTC could settle the cycle count. The two leading groups then predict positions about 63 mas apart. Letting the orbits be slightly elliptical still leaves more than 55 mas between their predicted separations.

[Sheppard and colleagues](https://doi.org/10.3847/1538-3881/aae92a) discovered the moon. [Sheppard and Ragozzine](https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-1537-1.pdf) raised the possibility of crossings. This reanalysis uses NASA and ESA Hubble programs 15248, 15460 and 18133 and [STScI’s instrument models](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/psf).

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
