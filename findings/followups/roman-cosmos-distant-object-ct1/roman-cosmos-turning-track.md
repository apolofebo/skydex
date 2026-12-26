---
parent: roman-cosmos-distant-object-ct1
id: roman-cosmos-turning-track
title: Roman observations favor the proposed two-night track of distant object candidate CT1
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-25'
summary: Among 781 pairings, @pmcao’s CT1 gives a two-night fit with 7 milliarcseconds of scatter per coordinate versus 31 for a competing track. The possible Rubin alert was flagged as unreliable. A third observing date is still needed.
evidence:
  - label: Competing pair
    value: 0.91 and 0.74 mag differences
  - label: CT1
    value: 0.06 and 0.02 mag differences
  - label: Offset across the predicted path
    value: 0.180 to 0.193 arcsec at the possible Rubin detection
images:
  cutout: findings/followups/roman-cosmos-distant-object-ct1/assets/roman-cosmos-turning-track/blink.webp
  cutout_label: Four calibrated Roman exposures per date. November switches from F062 to F158. December shows the first four F062 images. Each frame has its own contrast stretch. Rings mark catalog positions.
  fov_arcsec: 2.16
  crosshair: false
  figure: findings/followups/roman-cosmos-distant-object-ct1/assets/roman-cosmos-turning-track/motion.webp
  figure_caption: All 12 positions measured from the start of each visit, with lines connecting the fitted endpoints. The starting points are 669 arcseconds apart on the sky.
reproduce:
  command: python3 -B findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/replay.py
  data_inputs: Bundled astrometry, Roman observer states and nine cutouts. NumPy, pandas, SciPy and astropy. See README for archive reconstruction.
  files:
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/december.py
      label: Forecast Roman positions for December 15 and compare published tracks
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/december.csv
      label: Predicted Roman position and distance to published detections
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/program1091.csv
      label: Published positions for five program 1091 tracks by Nickolas Oberg
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/WINDOWS.md
      label: Rubin association test and observing plan
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/check_window.py
      label: Offline check of Rubin position and observing windows
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/daily.csv
      label: Daily geocentric and site-specific predictions
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/families.csv
      label: Bound samples retained per assumed speed
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/forecast.py
      label: Generate sky predictions and observing windows
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/nights.csv
      label: Cerro Pachón dark observing windows for January to March 2027
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/pairs_window.csv
      label: Estimated velocity precision from January and February dates
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/robust.csv
      label: Separate filter and timing fits
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/rubin_test.csv
      label: Offsets from Rubin across viewing geometries
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/test_shift.py
      label: Sensitivity of the fit to filter, centroid and timing
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/README.md
      label: Search history, limitations and reconstruction instructions
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/all.csv
      label: Archive manifest for 864 source tables
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/grid.csv
      label: Conditional orbital elements and split-filter tests
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/README.md
      label: Scope and reproduction of catalog identity checks
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/orbit.py
      label: Light-time model, fit and orbital elements
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/pairs.csv
      label: Comparison of all 781 pairings
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/pix.csv
      label: Fitted image positions and offset controls
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/plates.py
      label: Rebuild the calibrated blink and track comparison
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/protocol.md
      label: Initial search plan before adaptation
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/replay.py
      label: Offline checks of the association, orbit and calibrated pixels
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/sensitivity.csv
      label: Sensitivity to the assumed astrometric errors
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/states.csv
      label: Roman observer states from L2 headers
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/two.csv
      label: Twelve time-stamped detections with fluxes and positions
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/affine.csv
      label: affine.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/alt.csv
      label: alt.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/alt.py
      label: alt.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/assess.py
      label: assess.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/blocks.py
      label: blocks.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/checks.csv
      label: checks.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/checks.py
      label: checks.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/control.csv
      label: control.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/coverage.csv
      label: coverage.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/fetch.py
      label: fetch.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/gather.py
      label: gather.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/closest.csv
      label: identity/closest.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/full.py
      label: identity/full.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/inputs.sha256
      label: identity/inputs.sha256
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/itf.py
      label: identity/itf.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/match.py
      label: identity/match.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/nearBase.csv
      label: identity/nearBase.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/nearOther.csv
      label: identity/nearOther.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/old.py
      label: identity/old.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/roman_orbit.py
      label: identity/roman_orbit.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/states.csv
      label: identity/states.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/identity/two.csv
      label: identity/two.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/index.py
      label: index.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/info.py
      label: info.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/initial.py
      label: initial.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/pairs.py
      label: pairs.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/pixassess.py
      label: pixassess.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/pixel_sha.csv
      label: pixel_sha.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/rangeget.py
      label: rangeget.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/readpixels.py
      label: readpixels.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/residuals.csv
      label: residuals.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/selectsrc.py
      label: selectsrc.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/shape.py
      label: shape.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/show.py
      label: show.py
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s00.csv
      label: stamps/s00.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s01.csv
      label: stamps/s01.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s02.csv
      label: stamps/s02.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s03.csv
      label: stamps/s03.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s04.csv
      label: stamps/s04.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s05.csv
      label: stamps/s05.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s06.csv
      label: stamps/s06.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s07.csv
      label: stamps/s07.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/stamps/s08.csv
      label: stamps/s08.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/step1.csv
      label: step1.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/step1reverse.csv
      label: step1reverse.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/step2.csv
      label: step2.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/step2reverse.csv
      label: step2reverse.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/step3.csv
      label: step3.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/step3reverse.csv
      label: step3reverse.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/times.csv
      label: times.csv
    - path: findings/followups/roman-cosmos-distant-object-ct1/code/roman-cosmos-turning-track/tracks.py
      label: tracks.py
---

## Why the closest motion match loses

An independent search of Roman program 1049 recovered the twelve detections that @pmcao reported on December 11 as CT1. Among 864 single-exposure catalogs, 11 November paths and 71 December paths passed the cuts. I compared the velocity along the line joining each pair of paths with the mean of their two velocities. CT1 ranked second among 781 pairs.

The closest competitor uses the same November detections and a different five-point December path. Its advantage disappears when the orbit has to account for each exposure and the brightness in both filters has to agree between dates.

| Test | CT1 | Competing pair |
| --- | ---: | ---: |
| Mean velocity mismatch, arcsec/h | 0.02485 | 0.02403 |
| F062 difference, mag | 0.059 | 0.908 |
| F158 difference, mag | 0.017 | 0.741 |
| Orbit RMS per coordinate, milliarcseconds | 7.1 | 31.2 |

Both short-arc fits fix the barycentric line-of-sight velocity at zero and include Roman’s motion and light travel time. Reversing the sign of the approximate observer motion during candidate selection still accepts the December path for CT1. The initial velocity filter alone offers weak discrimination.

## Testing each filter and the image centers

The F062-only fit predicts all six F158 positions within 0.0233 arcsec. Reversing the filters gives 0.0243 arcsec. In nine calibrated images I also fit a Gaussian and a local background. Every center falls within 0.012 arcsec of the catalog position, giving a conditional range of 36.1 au from Roman versus 36.7 au using all twelve catalog detections.

## Could Rubin have seen CT1?

I left out the possible December 8 Rubin alert reported by @pmcao and projected the Roman fits to Cerro Pachón. Across 39 bound trial orbits, the alert falls 0.180 to 0.193 arcsecond across the narrow predicted path. For an assumed alert error of 0.12 arcsecond this is 1.50 to 1.61 standard deviations. A 0.06 arcsecond error would make the offset about three standard deviations. The actual uncertainty is unknown and the broker flagged the alert as bogus.

At 06:40 UTC on 7 January 2027, the Roman-only model places CT1 in a strip about 400 by 7 arcseconds. Assuming the alert belongs to CT1 shrinks that strip to 22 by 6 arcseconds. The observing plan gives positions for both cases and a wider search allowing for correlated errors.

## A later Roman visit

[@pmcao’s earlier check](https://github.com/macrogrants/skydex/pull/441) covered Roman data through December 9. I compared 41 published positions from five movers found by Nickolas Oberg in program 1091 on December 15. Even the closest was over 18 arcminutes from the simulated CT1 positions. The archive failed to return the full program, so coverage of CT1 itself is unknown.

## Limitations

Both dates and both filters helped select CT1, so these are consistency checks on the original observations. I chose the pair comparison after inspecting the data. The last three December image requests failed, leaving those exposures with catalog measurements only. An unbound orbit fits comparably well. The conditional search windows assume a bound orbit. A third date is still needed.

Data from the Nancy Grace Roman Space Telescope WFI, program 1049 (Jacob Jencson), via STScI. CT1 was first reported here by @pmcao. Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Distinguished the two sets of Roman detections from the unconfirmed Rubin alert.
