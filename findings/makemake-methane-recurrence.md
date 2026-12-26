---
id: makemake-methane-recurrence
name: Makemake’s methane signal returns in four Webb observations
short_description: Webb saw the same distinctive pattern in February and June 2026, three years after the original observation.
claim: Four 2026 JWST visits show a 1.65–2.44 µJy excess at 3.313 µm in a 0.22″ aperture, with a positive mean across nine other methane groups on each date. This supports recurring methane emission.
claim_type: recovery
kind: dwarf-planet-spectroscopy
uat: [Dwarf planets, Methane, Infrared spectroscopy, Trans-Neptunian objects]
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
viewer: figure
coords: {ra_deg: 202.35379017, dec_deg: 20.41887975, epoch_mjd: 61074.70458}
identifiers: ['(136472) Makemake', 'JWST 9453']
summary_rows:
- label: Repeat visits
  value: 4 of 4
  dim: February 3, 4 and 6 and June 10, 2026
- label: Central methane group
  value: 2.09 µJy
  dim: Four-date mean above local continuum
- label: Nine other groups
  value: 0.44 µJy
  dim: Mean excess excluding the central feature
images:
  cutout: findings/assets/makemake-methane-recurrence/line.webp
  cutout_label: Four 3.313 µm excess maps. The plus predicts MK2. June has additional structure of uncertain origin.
  fov_arcsec: 1.0
  crosshair: false
  figure: findings/assets/makemake-methane-recurrence/spectra.webp
  figure_caption: Gold shows the central band. Teal dots set the local baseline. The lower panel excludes the central feature.
credit:
  observed_by: NASA/ESA/CSA JWST NIRSpec, programs 1254 (Alex Parker) and 9453 (Silvia Protopapa). Public products from MAST at STScI.
  measured_by: Wentao Li, archival extraction using HITRAN line positions. Protopapa et al. discovered the gas and designed the repeat observations.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: JWST NIRSpec IFU
  release: MAST G395M and G395H S3D products, calibration 3.0.0. Nine product IDs and SCI hashes accompany the reduction.
  usage_rules: Public MAST data. Only processed views, derived tables and analysis scripts are redistributed.
known_check:
  date: '2026-12-25'
  sources: [Skydex, MAST, STScI, arXiv, OpenAlex, Crossref, DataCite, Zenodo]
  result: Protopapa et al. identified the gas in 2023 data and designed program 9453 to test for changes. This is an archival recovery. Conference coverage and ADS were incomplete. No priority claim.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/makemake-methane-recurrence/replay.py
  data_inputs: Bundled aperture spectra and spatial maps. NumPy and pandas suffice for offline checks. README covers archive reconstruction and graphics.
  files:
    - path: findings/code/makemake-methane-recurrence/README.md
      label: Data, archive instructions, controls and limitations
    - path: findings/code/makemake-methane-recurrence/visits.csv
      label: MAST IDs, times, SCI hashes and predicted MK2 offsets
    - path: findings/code/makemake-methane-recurrence/groups.csv
      label: Ten methane wavelength groups derived from HITRAN
    - path: findings/code/makemake-methane-recurrence/spectra.csv
      label: Target and separate background spectra in microjanskys
    - path: findings/code/makemake-methane-recurrence/offsets.csv
      label: Spectra from 48 displaced apertures
    - path: findings/code/makemake-methane-recurrence/stamps.csv
      label: Measured map pixels relative to Makemake
    - path: findings/code/makemake-methane-recurrence/get.py
      label: MAST and HITRAN retrieval
    - path: findings/code/makemake-methane-recurrence/measure.py
      label: Cube reduction and aperture extraction
    - path: findings/code/makemake-methane-recurrence/replay.py
      label: Offline verification of the spectral measurements
    - path: findings/code/makemake-methane-recurrence/robust.py
      label: Pixel removal, channel deletion and wider passband
    - path: findings/code/makemake-methane-recurrence/specificity.py
      label: Line spacing and continuum checks
    - path: findings/code/makemake-methane-recurrence/art.py
      label: Draw both plates from the tables
    - path: findings/code/makemake-methane-recurrence/scores.csv
      label: Primary, moon and blank comparisons
    - path: findings/code/makemake-methane-recurrence/lines.csv
      label: Ten individual group measurements per date
    - path: findings/code/makemake-methane-recurrence/sensitivity.csv
      label: Aperture and spectral width grid
    - path: findings/code/makemake-methane-recurrence/shifts.csv
      label: Wavelength shift controls
    - path: findings/code/makemake-methane-recurrence/robust.csv
      label: Pixel and channel removal results
    - path: findings/code/makemake-methane-recurrence/continuum.csv
      label: Continuum contrast, two spectral branches and peak shifts
    - path: findings/code/makemake-methane-recurrence/spacing.csv
      label: Alternative spacing patterns around the central line
---

## Plain-language summary

Webb saw a distinctive pattern of infrared light from methane gas near the dwarf planet Makemake in 2023. The pattern appears again on four dates in 2026, leaving open whether the gas stayed there or returned between observations.

## Introduction

[Protopapa et al.](https://doi.org/10.3847/2041-8213/adfe63) found the original emission and showed that either a thin atmosphere or escaping gas could explain it. Their [Webb program 9453](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9453/) specifically sought to learn whether the signal would fade.

## Methods

I extracted spectra within 0.22″ of Makemake from four public NIRSpec G395H cubes and estimated the local continuum from wavelengths 2–4 nm on either side of each feature. I tested the published 3.313 µm feature and averaged nine other groups selected from [HITRAN](https://hitran.org/) methane wavelengths. I repeated the measurement at shifted wavelengths, in four separate sky fields and at the [predicted positions of the moon MK2](https://skydex.org/makemake-mk2-orbit).

## Results

The central excess ranged from 1.65 to 2.44 µJy and exceeded all 198 wavelength shifts on each date. Across the four visits it averaged 2.09 µJy, while the nine other groups averaged 0.44 µJy. The respective standard deviations across shifted four-visit averages were 0.29 and 0.11 µJy. These overlapping controls measure background structure and noise and cannot give independent detection probabilities.

## Discussion

The nine-group average stayed positive in each visit after dropping the two brightest contributing pixels. In the smaller 0.14″ apertures the nine-group average was stronger at Makemake than at MK2’s predicted position. The June map of the central feature alone shows unexplained bright patches to the north, including near MK2. Individual exposure checks and a solar comparison spectrum are needed before interpreting that structure or distinguishing a bound atmosphere from escaping gas.
