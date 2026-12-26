---
id: decam-four-bright-tnos
name: DECam images could extend the observation arc of 2026 HT28 from 75 days to 12.23 years
short_description: Nine positions from April 2014 fit this trans-Neptunian object. We also tested three other Rubin objects.
claim: Nine measurements on 20 April 2014 fall within 0.54″ radial RMS of the later prediction for 2026 HT28. A fit using only DECam dates predicts all 18 published Rubin positions to 0.092″ RMS. We also test earlier links for three other objects.
claim_type: precovery
kind: trans-neptunian-precovery
uat: [Trans-Neptunian objects, Orbit determination, Astrometry]
moving: true
batch_count: 4
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github: [VictorLiwentao, eidolon3, mithils3]
discovered_date: '2026-12-26'
viewer: solar-orbit
coords: {ra_deg: 295.86733864, dec_deg: -7.81366458, epoch_mjd: 56767.33807747}
identifiers: [2026 HT28, 2026 DC93, 2025 MB349, 2025 NY190]
summary_rows:
- label: Longest proposed record
  value: 75 days to 12.23 years
  dim: 2026 HT28 from 20 April 2014 to 14 July 2026
- label: Motion in 29 minutes
  value: 0.317″ north
  dim: The later orbit predicts 0.308″ north
- label: Another decade-long record
  value: 145 days to 11.29 years
  dim: Six earlier dates for 2026 DC93
viewer_data:
  orbits_file: findings/code/decam-four-bright-tnos/catalog.csv
images:
  cutout: findings/assets/decam-four-bright-tnos/sequence.webp
  cutout_label: The gold ring marks a possible sighting of 2026 HT28 on 20 April 2014. Three DECam i-band images show a source that disappears in four later images of the same sky. The false-color stacks are aligned and matched for sharpness. North is up and east is left.
  crosshair: false
  figure: findings/assets/decam-four-bright-tnos/records.webp
  figure_caption: Gold marks earlier DECam dates and blue marks published Rubin observations. Each 10.8″ square shows the first DECam image centered on the prediction from the remaining dates, with north up and east left. Nearby dates overlap. The longer records assume the links hold.
credit:
  observed_by: Blanco 4 m and DECam at Cerro Tololo, Vera C. Rubin Observatory at Cerro Pachón
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe for DECam. Rubin observers and the Minor Planet Center provided the published astrometry.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Dark Energy Camera, Rubin astrometry from the MPC and Gaia DR3
  release: NOIRLab InstCal images, MPC OBS80, MPCORB, ITF and JPL DE440s, December 2026
  usage_rules: Public research data with attribution to the original observers, facilities and archives. See README.md for sources and usage notes.
known_check:
  date: '2026-12-26'
  sources: [MPC OBS80, MPCORB, MPC ITF, JPL SBDB, Skydex, GitHub, arXiv, Zenodo]
  result: All four are known. The MPC and JPL records we checked start in 2025 or 2026. We found no earlier matches in our nominal ITF screen or public Skydex searches. Designation searches may miss work under other names. We do not claim priority.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/decam-four-bright-tnos/check.py
  data_inputs: Bundled positions, images as tables and orbit inputs. Use Python, NumPy, pandas, SciPy, Astropy, requests and C++17. See README.md for the archive reductions.
  files:
    - path: findings/code/decam-four-bright-tnos/DE440.csv
      label: DE440.csv
    - path: findings/code/decam-four-bright-tnos/README.md
      label: README.md
    - path: findings/code/decam-four-bright-tnos/arc.csv
      label: arc.csv
    - path: findings/code/decam-four-bright-tnos/archive.py
      label: archive.py
    - path: findings/code/decam-four-bright-tnos/catalog.csv
      label: catalog.csv
    - path: findings/code/decam-four-bright-tnos/check.py
      label: check.py
    - path: findings/code/decam-four-bright-tnos/controls.py
      label: controls.py
    - path: findings/code/decam-four-bright-tnos/dynamics.py
      label: dynamics.py
    - path: findings/code/decam-four-bright-tnos/engine.cpp
      label: engine.cpp
    - path: findings/code/decam-four-bright-tnos/geom.py
      label: geom.py
    - path: findings/code/decam-four-bright-tnos/geometry.py
      label: geometry.py
    - path: findings/code/decam-four-bright-tnos/ht28/README.md
      label: ht28/README.md
    - path: findings/code/decam-four-bright-tnos/ht28/contrast.py
      label: ht28/contrast.py
    - path: findings/code/decam-four-bright-tnos/ht28/forecast.py
      label: ht28/forecast.py
    - path: findings/code/decam-four-bright-tnos/ht28/ht28.py
      label: ht28/ht28.py
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_anchors.csv
      label: ht28/ht28_anchors.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_controls.csv
      label: ht28/ht28_controls.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_cutouts.csv
      label: ht28/ht28_cutouts.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_gaia.txt
      label: ht28/ht28_gaia.txt
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_injections.csv
      label: ht28/ht28_injections.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_input.csv
      label: ht28/ht28_input.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_positions.csv
      label: ht28/ht28_positions.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_scales.csv
      label: ht28/ht28_scales.csv
    - path: findings/code/decam-four-bright-tnos/ht28/ht28_starfit.csv
      label: ht28/ht28_starfit.csv
    - path: findings/code/decam-four-bright-tnos/ht28/inject.py
      label: ht28/inject.py
    - path: findings/code/decam-four-bright-tnos/ht28/motion.py
      label: ht28/motion.py
    - path: findings/code/decam-four-bright-tnos/ht28/render.py
      label: ht28/render.py
    - path: findings/code/decam-four-bright-tnos/ht28/replay.py
      label: ht28/replay.py
    - path: findings/code/decam-four-bright-tnos/itf.py
      label: itf.py
    - path: findings/code/decam-four-bright-tnos/itf.txt
      label: itf.txt
    - path: findings/code/decam-four-bright-tnos/knots0.csv
      label: knots0.csv
    - path: findings/code/decam-four-bright-tnos/knots1.csv
      label: knots1.csv
    - path: findings/code/decam-four-bright-tnos/knots2.csv
      label: knots2.csv
    - path: findings/code/decam-four-bright-tnos/manifest.csv
      label: manifest.csv
    - path: findings/code/decam-four-bright-tnos/mpc.csv
      label: mpc.csv
    - path: findings/code/decam-four-bright-tnos/obscodes.txt
      label: obscodes.txt
    - path: findings/code/decam-four-bright-tnos/off/README.md
      label: off/README.md
    - path: findings/code/decam-four-bright-tnos/off/control.py
      label: off/control.py
    - path: findings/code/decam-four-bright-tnos/off/controls.csv
      label: off/controls.csv
    - path: findings/code/decam-four-bright-tnos/off/mb349_pixels.csv
      label: off/mb349_pixels.csv
    - path: findings/code/decam-four-bright-tnos/off/measurements.csv
      label: off/measurements.csv
    - path: findings/code/decam-four-bright-tnos/off/references.csv
      label: off/references.csv
    - path: findings/code/decam-four-bright-tnos/omissions.csv
      label: omissions.csv
    - path: findings/code/decam-four-bright-tnos/photometry.csv
      label: photometry.csv
    - path: findings/code/decam-four-bright-tnos/pixels.py
      label: pixels.py
    - path: findings/code/decam-four-bright-tnos/psf.py
      label: psf.py
    - path: findings/code/decam-four-bright-tnos/replay.py
      label: replay.py
    - path: findings/code/decam-four-bright-tnos/seed.py
      label: seed.py
    - path: findings/code/decam-four-bright-tnos/seeds.csv
      label: seeds.csv
    - path: findings/code/decam-four-bright-tnos/selection.py
      label: selection.py
    - path: findings/code/decam-four-bright-tnos/stamps.csv
      label: stamps.csv
    - path: findings/code/decam-four-bright-tnos/starts.csv
      label: starts.csv
    - path: findings/code/decam-four-bright-tnos/starts.py
      label: starts.py
    - path: findings/code/decam-four-bright-tnos/summary.csv
      label: summary.csv
    - path: findings/code/decam-four-bright-tnos/timeline.py
      label: timeline.py
    - path: findings/code/decam-four-bright-tnos/translated.csv
      label: translated.csv
    - path: findings/code/decam-four-bright-tnos/weights.csv
      label: weights.csv
---

## Plain-language summary

On 20 April 2014 a faint point near two bright stars moved north in images from Chile. Twelve years later, Rubin Observatory recorded an object called 2026 HT28. An orbit fitted to the older images predicts where Rubin saw it to about a tenth of an arcsecond.

## Introduction

The Minor Planet Center lists just 75 days of measurements for 2026 HT28. A longer record could narrow its orbit. We looked for earlier images of bright, poorly tracked objects beyond Neptune. Their brightness alone cannot establish their size or whether they are dwarf planets.

## Methods

We screened 8,956 outer Solar System orbits and selected 43 bright objects with at most two observed oppositions. We searched a subset in the public [DECam archive](https://astroarchive.noirlab.edu/). We used Gaia stars to measure candidate positions and checked the same sky on other dates.

We fitted each orbit again after removing each earlier date in turn. We also tested whether DECam positions alone could predict the published Rubin positions. Rubin guided the initial search, so these checks share selection information.

## Results

| Object | DECam dates | Published span | Proposed span | Error predicting Rubin |
|---|---:|---:|---:|---:|
| 2026 HT28 | 8 | 75 days | 12.23 years | 0.092″ |
| 2026 DC93 | 6 | 145 days | 11.29 years | 0.369″ |
| 2025 MB349 | 7 | 383 days | 7.09 years | 0.146″ |
| 2025 NY190 | 4 | 74 days | 4.15 years | 4.976″ |

Errors are radial root mean squares. Without the 2014 night, the later orbit for HT28 misses the nine earlier positions by 0.539″ RMS. The source moves 0.317″ north in 29 minutes. The prediction is 0.308″. No comparable point appears there in four later images.

Eight of 160 artificial stationary sources showed as much apparent northward motion. None of the 88 that passed all six image checks did. We chose the cuts after inspecting the data.

## Discussion

The 2014 evidence comes from one night. The exposures share background stars and different filters may shift a faint source. A second early night would provide a stronger test.

For DC93, omitting 2015 and 2016 together leaves a 0.266″ prediction error on those two dates. We removed one MB349 position after spotting a likely blend in 2013 images. NY190 has the weakest forward prediction. These are proposed associations for review. The official orbits are unchanged by this analysis.

## Corrections

2026-12-26 — Specified the proposed observation arc for 2026 HT28 and distinguished it from the three other targets.
