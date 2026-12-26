---
id: 2026-ek137-precovery
name: Archival images may trace the trans-Neptunian object 2026 EK137 back to 2010
short_description: Seven earlier positions could extend the 37-day observation arc to 11 years. Fainter images reach back further.
claim: Seven candidate DECam precoveries extend the 36.71-day Rubin observation arc of 2026 EK137 to 11.00 years if accepted. Pan-STARRS1 images on 19 nights show light along the predicted path back to February 2010, giving a possible 16.17 years of imaging coverage.
claim_type: precovery
kind: trans-neptunian-object
uat:
- Trans-Neptunian objects
- Photometry
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-26'
viewer: figure
coords:
  ra_deg: 131.66902894
  dec_deg: 10.16329319
  epoch_mjd: 58167.21689736
identifiers:
- 2026 EK137
- K26ED7K
summary_rows:
- label: Published observation arc
  value: 36.71 days
  dim: Ten Rubin positions in March and April 2026
- label: Proposed observation arc
  value: 11.00 years
  dim: Seven DECam nights plus Rubin, or 8.14 years without the weakest night
- label: Earlier imaging evidence
  value: 16.17 years
  dim: From the first Pan-STARRS1 image to the last Rubin position
images:
  cutout: findings/assets/2026-ek137-precovery/first.webp
  cutout_label: DECam on 18 and 19 February 2018 in g and r. The gold ring follows the predicted position across 58 arcseconds. North is up and east is left. The frames share a sky grid with separate brightness stretches.
  fov_arcsec: 94.5
  crosshair: false
  figure: findings/assets/2026-ek137-precovery/stacks.webp
  figure_caption: Pan-STARRS1 images aligned on the predicted motion, split by date and combined. The rings mark the forecast from later data. The lower panel compares the average signal on that path with 192 displaced paths after masking persistent light.
credit:
  observed_by: Vera C. Rubin Observatory discovered 2026 EK137. Archival observations by DECam at CTIO, Pan-STARRS1, the Palomar Transient Factory and the Zwicky Transient Facility.
  measured_by: Rubin Observatory supplied the ten published measurements. Wentao Li, Samir Mohammad and Mithil Salunkhe measured the archival images using Gaia and Legacy Surveys reference data.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Rubin, DECam, Pan-STARRS1, PTF, ZTF, Gaia and the DESI Legacy Imaging Surveys
  release: MPC OBS80 and MPCORB, JPL SBDB and DE440s, NOIRLab archive, PS1 DR2 warps, Legacy DR10, public IRSA PTF and ZTF images.
  usage_rules: Public archive products. The files contain measurements, identifiers, analysis code and processed figures. Archive links and checksums are in the README and tables.
known_check:
  date: '2026-12-26'
  sources:
  - MPC observations
  - MPCORB
  - MPC Distant
  - MPC ITF
  - JPL SBDB
  - Skydex and its pull requests
  - SkyBoT (partial)
  - NED
  - arXiv
  - OpenAlex
  - Zenodo
  result: 2026 EK137 is a designated Rubin discovery. MPC and JPL list ten observations. We found no previous Skydex entry for this designation. The nearest other nominal orbit in the distant-object screen was 33.46 arcseconds from a DECam position. The Skydex proximity flag concerns a variable star 102.73 arcminutes away. At the displayed epoch the nearest geocentric SkyBoT hit is 2005 SP201 at 54.6 arcseconds. The nearest NED match is a star 14.3 arcseconds away. None follows this track. SIMBAD, some Gaia services and several SkyBoT queries failed. Priority for the archival identifications remains open.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/2026-ek137-precovery/replay.py
  data_inputs: Offline measurement replay with Python, NumPy, SciPy, pandas, Astropy, requests, jplephem and a C++17 compiler. The README covers image downloads, figure reconstruction and optional REBOUND simulations.
  files:
  - path: findings/code/2026-ek137-precovery/2026EK137.mpc
    label: 2026EK137.mpc
  - path: findings/code/2026-ek137-precovery/DE440.csv
    label: DE440.csv
  - path: findings/code/2026-ek137-precovery/JPL.json
    label: JPL.json
  - path: findings/code/2026-ek137-precovery/MPC.json
    label: MPC.json
  - path: findings/code/2026-ek137-precovery/README.md
    label: README.md
  - path: findings/code/2026-ek137-precovery/angles.py
    label: angles.py
  - path: findings/code/2026-ek137-precovery/aperture.csv
    label: aperture.csv
  - path: findings/code/2026-ek137-precovery/april.csv
    label: april.csv
  - path: findings/code/2026-ek137-precovery/archive.py
    label: archive.py
  - path: findings/code/2026-ek137-precovery/basic.csv
    label: basic.csv
  - path: findings/code/2026-ek137-precovery/blink.py
    label: blink.py
  - path: findings/code/2026-ek137-precovery/candidate-W84.mpc
    label: candidate-W84.mpc
  - path: findings/code/2026-ek137-precovery/candidates25.csv
    label: candidates25.csv
  - path: findings/code/2026-ek137-precovery/check_pixels.py
    label: check_pixels.py
  - path: findings/code/2026-ek137-precovery/checkitf.py
    label: checkitf.py
  - path: findings/code/2026-ek137-precovery/clearance.csv
    label: clearance.csv
  - path: findings/code/2026-ek137-precovery/complete.csv
    label: complete.csv
  - path: findings/code/2026-ek137-precovery/coverage.csv
    label: coverage.csv
  - path: findings/code/2026-ek137-precovery/crossps.csv
    label: crossps.csv
  - path: findings/code/2026-ek137-precovery/decam.py
    label: decam.py
  - path: findings/code/2026-ek137-precovery/downps.py
    label: downps.py
  - path: findings/code/2026-ek137-precovery/dynamics.py
    label: dynamics.py
  - path: findings/code/2026-ek137-precovery/edge_tests.csv
    label: edge_tests.csv
  - path: findings/code/2026-ek137-precovery/edges.py
    label: edges.py
  - path: findings/code/2026-ek137-precovery/engine.cpp
    label: engine.cpp
  - path: findings/code/2026-ek137-precovery/epochs.csv
    label: epochs.csv
  - path: findings/code/2026-ek137-precovery/figures.py
    label: figures.py
  - path: findings/code/2026-ek137-precovery/fits.csv
    label: fits.csv
  - path: findings/code/2026-ek137-precovery/forecast.py
    label: forecast.py
  - path: findings/code/2026-ek137-precovery/foreground.csv
    label: foreground.csv
  - path: findings/code/2026-ek137-precovery/frozen.csv
    label: frozen.csv
  - path: findings/code/2026-ek137-precovery/geom.py
    label: geom.py
  - path: findings/code/2026-ek137-precovery/getptf.py
    label: getptf.py
  - path: findings/code/2026-ek137-precovery/hypotheses.py
    label: hypotheses.py
  - path: findings/code/2026-ek137-precovery/integrate.py
    label: integrate.py
  - path: findings/code/2026-ek137-precovery/itf-check.txt
    label: itf-check.txt
  - path: findings/code/2026-ek137-precovery/jobs.csv
    label: jobs.csv
  - path: findings/code/2026-ek137-precovery/knots0.csv
    label: knots0.csv
  - path: findings/code/2026-ek137-precovery/knots1.csv
    label: knots1.csv
  - path: findings/code/2026-ek137-precovery/knots2.csv
    label: knots2.csv
  - path: findings/code/2026-ek137-precovery/legacy.csv
    label: legacy.csv
  - path: findings/code/2026-ek137-precovery/legacy.py
    label: legacy.py
  - path: findings/code/2026-ek137-precovery/maps.csv
    label: maps.csv
  - path: findings/code/2026-ek137-precovery/masked.csv
    label: masked.csv
  - path: findings/code/2026-ek137-precovery/mpc.csv
    label: mpc.csv
  - path: findings/code/2026-ek137-precovery/nearest.csv
    label: nearest.csv
  - path: findings/code/2026-ek137-precovery/neighbors.py
    label: neighbors.py
  - path: findings/code/2026-ek137-precovery/night.py
    label: night.py
  - path: findings/code/2026-ek137-precovery/nights.csv
    label: nights.csv
  - path: findings/code/2026-ek137-precovery/obscodes.txt
    label: obscodes.txt
  - path: findings/code/2026-ek137-precovery/orbit.py
    label: orbit.py
  - path: findings/code/2026-ek137-precovery/pairs.py
    label: pairs.py
  - path: findings/code/2026-ek137-precovery/pan.py
    label: pan.py
  - path: findings/code/2026-ek137-precovery/peaks.csv
    label: peaks.csv
  - path: findings/code/2026-ek137-precovery/pixels.py
    label: pixels.py
  - path: findings/code/2026-ek137-precovery/positions.csv
    label: positions.csv
  - path: findings/code/2026-ek137-precovery/pred.csv
    label: pred.csv
  - path: findings/code/2026-ek137-precovery/prime.csv
    label: prime.csv
  - path: findings/code/2026-ek137-precovery/protocols.txt
    label: protocols.txt
  - path: findings/code/2026-ek137-precovery/pscheck.py
    label: pscheck.py
  - path: findings/code/2026-ek137-precovery/psf.py
    label: psf.py
  - path: findings/code/2026-ek137-precovery/ptf_fg.csv
    label: ptf_fg.csv
  - path: findings/code/2026-ek137-precovery/ptf_grid.csv
    label: ptf_grid.csv
  - path: findings/code/2026-ek137-precovery/ptf_scores.csv
    label: ptf_scores.csv
  - path: findings/code/2026-ek137-precovery/ptf_summary.csv
    label: ptf_summary.csv
  - path: findings/code/2026-ek137-precovery/ptf_target.csv
    label: ptf_target.csv
  - path: findings/code/2026-ek137-precovery/ptfmeasure.py
    label: ptfmeasure.py
  - path: findings/code/2026-ek137-precovery/ptfsky.py
    label: ptfsky.py
  - path: findings/code/2026-ek137-precovery/ranges_long_0.5.csv
    label: ranges_long_0.5.csv
  - path: findings/code/2026-ek137-precovery/reduction.py
    label: reduction.py
  - path: findings/code/2026-ek137-precovery/replay.py
    label: replay.py
  - path: findings/code/2026-ek137-precovery/retry.py
    label: retry.py
  - path: findings/code/2026-ek137-precovery/rubin.csv
    label: rubin.csv
  - path: findings/code/2026-ek137-precovery/sampleps.py
    label: sampleps.py
  - path: findings/code/2026-ek137-precovery/schedule.py
    label: schedule.py
  - path: findings/code/2026-ek137-precovery/scores.csv
    label: scores.csv
  - path: findings/code/2026-ek137-precovery/seed.py
    label: seed.py
  - path: findings/code/2026-ek137-precovery/seeds_test.py
    label: seeds_test.py
  - path: findings/code/2026-ek137-precovery/skytest.py
    label: skytest.py
  - path: findings/code/2026-ek137-precovery/spatial.csv
    label: spatial.csv
  - path: findings/code/2026-ek137-precovery/swaps.csv
    label: swaps.csv
  - path: findings/code/2026-ek137-precovery/test.csv
    label: test.csv
  - path: findings/code/2026-ek137-precovery/training.csv
    label: training.csv
  - path: findings/code/2026-ek137-precovery/translated.csv
    label: translated.csv
  - path: findings/code/2026-ek137-precovery/verify_geometry.py
    label: verify_geometry.py
  - path: findings/code/2026-ek137-precovery/wide.csv
    label: wide.csv
  - path: findings/code/2026-ek137-precovery/wide.py
    label: wide.py
  - path: findings/code/2026-ek137-precovery/ztf.py
    label: ztf.py
  - path: findings/code/2026-ek137-precovery/ztf0.csv
    label: ztf0.csv
  - path: findings/code/2026-ek137-precovery/ztf1.csv
    label: ztf1.csv
  - path: findings/code/2026-ek137-precovery/ztf2.csv
    label: ztf2.csv
  - path: findings/code/2026-ek137-precovery/ztf3.csv
    label: ztf3.csv
  - path: findings/code/2026-ek137-precovery/ztf_fetch.py
    label: ztf_fetch.py
  - path: findings/code/2026-ek137-precovery/ztf_get.py
    label: ztf_get.py
  - path: findings/code/2026-ek137-precovery/ztf_maps.py
    label: ztf_maps.py
  - path: findings/code/2026-ek137-precovery/ztf_measure.py
    label: ztf_measure.py
  - path: findings/code/2026-ek137-precovery/ztf_summary.csv
    label: ztf_summary.csv
---

## Plain-language summary

Rubin Observatory recorded 2026 EK137, a small body beyond Neptune, for just 37 days. In two images taken eight years earlier in Chile, a faint dot moves against the stars where we expect it. A second telescope in Hawaii may have seen the same body as early as 2010. The 16 years measure how far apart those observations are. A trip around the Sun would take centuries.

## Introduction

The [Minor Planet Center](https://minorplanetcenter.net/) lists ten Rubin positions from March and April 2026. Over such a short arc, several orbits can explain the motion. Earlier positions could tell us whether EK137 makes three trips around the Sun in roughly the time Neptune makes eight.

## Methods

We used three exploratory DECam detections from December 2018 and December 2023 together with Rubin to predict positions in other exposures. We measured all 23 DECam images against Gaia and repeated the search along 432 displaced paths. We then predicted the earlier Pan-STARRS1 images using only observations from 2018 onward. We measured the light at each prediction and at nearby offsets, weighting nights equally.

## Results

Seven DECam positions passed, including four on dates outside the original fit. No displaced path passed on two dates. The joint fit to 17 positions has a root mean square residual of 0.063 arcseconds. Omitting the April 2015 position predicts it within 0.091 arcseconds, though only one of six images that night passed.

After masking persistent sources, all 19 Pan-STARRS1 nights showed positive signals. None of 192 eligible comparison paths scored as high. On 7 and 8 February 2010 the predictions are 52 arcseconds apart. Swapping the nights makes the measured signals negative. Independent ZTF difference images show positive signals on 212 of 245 nights.

## Discussion

The joint fit places the barycentric semimajor axis at 57.79 au and perihelion at 41.52 au. In 43 simulations the angle testing Neptune’s 8:3 resonance stayed bounded over a million years. This suggests a resonance if the positions hold up.

Pan-STARRS1 supplied no positions to that fit. A stricter mask removes both early February images, and nearby comparisons share noise. The Palomar Transient Factory test failed our criteria for a 2009 extension. The [catalog orbit](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20EK137) remains unchanged. These measurements leave the object’s size uncertain.
