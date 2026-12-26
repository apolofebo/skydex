---
id: weywot-relative-colour
name: Hubble hints that Weywot is less red than Quaoar
short_description: Quaoar’s moon stands out more strongly in a shorter-wavelength filter.
claim: Three Hubble visits give a candidate F606W−F814W colour difference of −0.32 mag for Weywot relative to Quaoar. All six exposure pairs agree in sign after glare subtraction, but a comparison against artificial moons shows how glare can mimic the result.
claim_type: recovery
kind: natural-satellite-photometry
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
  ra_deg: 258.5326416039
  dec_deg: -15.54545050353
  epoch_mjd: 54535.169876245
identifiers:
- (50000) Quaoar
- (50000) Quaoar I Weywot
summary_rows:
- label: F606W brightness
  value: 0.568% of Quaoar
  dim: Mean of six visible-light exposures
- label: F814W brightness
  value: 0.423% of Quaoar
  dim: Mean of six longer-wavelength exposures
- label: Colour difference
  value: −0.32 mag
  dim: −0.38 to −0.25 mag when omitting one visit from the mean
images:
  cutout: findings/assets/weywot-relative-colour/weywot.webp
  cutout_label: Hubble on March 10, 15 and 20, 2008. Gold circles mark Weywot. Each view combines two exposures after subtracting Quaoar’s glare. The same stretch, central mask and display outlier rule apply throughout. North is up and east is left.
  fov_arcsec: 1.1
  crosshair: false
  figure: findings/assets/weywot-relative-colour/controls.webp
  figure_caption: Each vertical line connects consecutive exposures through the two filters. Below, each dot shows the recovered colour difference for a simulated moon with Quaoar’s colour, placed at one common rotation of all six pairs. The placements overlap.
credit:
  observed_by: NASA/ESA Hubble Space Telescope program 11169 led by Michael E. Brown.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe used positions from Proudfoot et al. and compared the result with measurements from Collyer et al.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Hubble WFPC2/PC1
  release: Public calibrated c0m frames from MAST and STScI empirical point spread functions.
  usage_rules: Public archival observations. The package includes processed samples, measured ratios and attributed literature values.
known_check:
  date: '2026-12-26'
  sources:
  - Skydex
  - arXiv
  - OpenAlex
  - Crossref
  - MAST
  result: Weywot is known. Fraser and Brown discussed these Hubble images in 2010. Proudfoot et al. measured positions. Collyer et al. report a different filter combination. A literature search under Weywot cannot establish priority for this comparison.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/weywot-relative-colour/replay.py
  data_inputs: Offline with Python, NumPy, SciPy and pandas. Add --full to repeat all controls. The README gives the original archive paths and the figure workflow.
  files:
  - path: findings/code/weywot-relative-colour/README.md
    label: Methods, uncertainties and source citations
  - path: findings/code/weywot-relative-colour/apertures.csv
    label: Four aperture measurements
  - path: findings/code/weywot-relative-colour/astrometry.csv
    label: Offsets from Proudfoot et al.
  - path: findings/code/weywot-relative-colour/centres.csv
    label: Quaoar fits
  - path: findings/code/weywot-relative-colour/comparison.csv
    label: 2025 F606W comparison from Collyer et al.
  - path: findings/code/weywot-relative-colour/controls.csv
    label: Rotated test moons and blank locations
  - path: findings/code/weywot-relative-colour/empirical.csv
    label: empirical.csv
  - path: findings/code/weywot-relative-colour/empirical.py
    label: empirical.py
  - path: findings/code/weywot-relative-colour/flags.csv
    label: flags.csv
  - path: findings/code/weywot-relative-colour/frames.csv
    label: Exposure metadata and hashes
  - path: findings/code/weywot-relative-colour/inject.py
    label: inject.py
  - path: findings/code/weywot-relative-colour/library.csv
    label: Hubble PSF hashes
  - path: findings/code/weywot-relative-colour/masked.csv
    label: masked.csv
  - path: findings/code/weywot-relative-colour/masked.py
    label: masked.py
  - path: findings/code/weywot-relative-colour/measure.py
    label: measure.py
  - path: findings/code/weywot-relative-colour/offsets.csv
    label: Random position perturbations
  - path: findings/code/weywot-relative-colour/photometry.csv
    label: Twelve measured ratios
  - path: findings/code/weywot-relative-colour/pixels.csv
    label: Hubble image samples
  - path: findings/code/weywot-relative-colour/plates.py
    label: plates.py
  - path: findings/code/weywot-relative-colour/positions.csv
    label: Detector offset checks on March 24 and 30
  - path: findings/code/weywot-relative-colour/positions.py
    label: positions.py
  - path: findings/code/weywot-relative-colour/psfs.csv
    label: Local empirical point spread functions
  - path: findings/code/weywot-relative-colour/quality.csv
    label: quality.csv
  - path: findings/code/weywot-relative-colour/quality.py
    label: quality.py
  - path: findings/code/weywot-relative-colour/replay.py
    label: replay.py
  - path: findings/code/weywot-relative-colour/source.py
    label: source.py
  - path: findings/code/weywot-relative-colour/support.py
    label: support.py
  - path: findings/code/weywot-relative-colour/sweep.csv
    label: Sensitivity to intra-visit motion
  - path: findings/code/weywot-relative-colour/tests.py
    label: tests.py
  - path: findings/code/weywot-relative-colour/variants.csv
    label: Subtraction and calibration choices
---

## Plain-language summary

Quaoar and its moon Weywot orbit the Sun beyond Neptune. In three Hubble visits the moon stood out more against Quaoar at shorter wavelengths, a hint that their surfaces reflect light differently.

## Introduction

[Fraser and Brown](https://arxiv.org/abs/1003.5911) saw Weywot in these 2008 images but judged the moon too faint and too close to Quaoar for reliable brightness measurements. [Proudfoot and colleagues](https://arxiv.org/abs/2511.07351) published precise offsets, so we could measure light at fixed positions without searching for a bright spot in each filter.

## Methods

We measured six pairs of Hubble exposures from March 10, 15 and 20, when the moon sat about 0.4 arcseconds from Quaoar. In each image we estimated Quaoar’s glare from four other visits through the same filter, subtracted it and fitted a point source to Weywot. We also inserted artificial moons with the same colour as Quaoar at 49 rotations around the primary and at the observed detector offsets on March 24 and 30.

## Results

Weywot averaged 0.568% of Quaoar’s light in F606W and 0.423% in F814W. All six pairs gave a larger fraction at the shorter wavelength, with colour differences of −0.33, −0.42 and −0.16 mag by visit. The combined difference was −0.32 mag (−0.31 after excluding flagged pixels), ranging from −0.38 to −0.25 when we omitted one date from the average and from −0.39 to −0.32 when we summed light in circles of different sizes.

## Discussion

One of the 49 overlapping rotations produced a larger apparent shift, and a test moon on March 30 nearly reproduced the March 20 result at the same detector offset. Using Quaoar’s measured image as the moon’s profile gave −0.30 mag, while fitting a local slope alone to the glare reduced the original estimate to −0.13 mag with three pairs agreeing in sign. [Collyer and colleagues](https://arxiv.org/abs/2610.11988) obtained a similar F606W fraction in 2025 but used a different second filter, so testing the colour requires independent observations in both bands, ideally with reversed filter order and different camera orientations.
