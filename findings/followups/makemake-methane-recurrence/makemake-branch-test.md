---
parent: makemake-methane-recurrence
id: makemake-branch-test
title: Webb spectra of Makemake’s methane band differ from both atmosphere and outflow models
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: 2026-12-26
summary: In four 2026 visits, the short-wavelength side was stronger relative to the central peak than four atmosphere models predicted. The long-wavelength side was stronger relative to the short side than the outflow model predicted.
images:
  cutout: findings/followups/makemake-methane-recurrence/assets/makemake-branch-test/worlds.webp
  cutout_label: Webb NIRSpec images and spectra of Makemake in 2023 and 2026 beside Chiron in 2024. The images show all light across 3.18–3.44 µm.
  figure: findings/followups/makemake-methane-recurrence/assets/makemake-branch-test/models.webp
  figure_caption: Each teal point represents a 2026 visit. Two almost coincide. Squares show five published models for Makemake.
  crosshair: false
evidence:
  - label: Short side relative to the central peak
    value: 1.22 for the 2026 mean versus 0.42–0.65 for four bound atmospheres
  - label: Long side relative to the short side
    value: 0.76 for the 2026 mean versus 0.23 for the outflow model and 0.16 for Chiron
  - label: Leaving out one 2026 visit
    value: Short to central ratios of 1.13–1.30 and long to short ratios of 0.61–0.84
  - label: Increasing the aperture
    value: The long to short ratio falls to 0.28 within 0.4 arcsec, close to the outflow model.
reproduce:
  command: python3 -B findings/followups/makemake-methane-recurrence/code/makemake-branch-test/replay.py
  data_inputs: Public Webb programs 1254, 9453, 4621, 1191 and 1538. NumPy, SciPy and pandas suffice for offline checks.
  files:
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/README.md
      label: Provenance, spectral windows, model assumptions, limitations and full rebuild
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/observations.csv
      label: 27 individual Webb pointings, spectrum frames and image hashes
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/groups.csv
      label: Wavelengths used in the earlier methane analysis
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/spectra.csv
      label: Extracted spectra by visit and aperture with separate pointing profiles
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/templates.csv
      label: Digitized Makemake spectrum and five model curves from Protopapa et al. (2025)
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/offsets.csv
      label: Displaced measurements at up to 48 locations per visit
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/rates.csv
      label: Contrasts on four sets of detector rows in 2026
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/stamps.csv
      label: Median Webb images on the original pixel grids
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/replay.py
      label: Calculate all ratios and checks offline
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/filters.py
      label: Common wavelength grid and local continuum subtraction
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/measure.py
      label: Measure spectra and control positions from the Webb data
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/trace.py
      label: Recover model samples from the published figure
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/planes.py
      label: Public MAST retrieval and verification
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/geometry.py
      label: Measure centres and circular apertures
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/rates.py
      label: Recalculate the separate detector check
    - path: findings/followups/makemake-methane-recurrence/code/makemake-branch-test/figures.py
      label: Rebuild the animated Webb comparison and model diagram
---

## Does the gas stay or escape?

[Protopapa et al. (2025)](https://doi.org/10.3847/2041-8213/adfe63) discovered methane gas near Makemake in Webb data from 2023. They showed that a thin atmosphere and a cloud of escaping gas could each explain parts of the spectrum. They also pointed out where each model struggled. I tested whether the same problems appeared in observations taken after their paper.

## Comparing the two sides of the band

The methane band has a central peak near 3.313 µm (Q). I measured the excess above the local background at Q and summed the excess at four groups of shorter wavelengths (R) and three groups of longer wavelengths (P). I used the same windows on the published curves and the data after bringing the spectra to approximately the same resolution.

All four 2026 visits showed more light on the short side relative to the centre than any of the four atmosphere curves predicted. The long side was also stronger relative to the short side than the expanding cloud model predicted.

| Webb observation or prediction | R/Q | P/R |
|---|---:|---:|
| Makemake, January 2023 | 1.54 | 1.54 |
| Makemake, February 3, 2026 | 1.68 | 0.73 |
| February 3–4 | 1.01 | 1.24 |
| February 6 | 1.20 | 0.55 |
| June 10 | 1.16 | 0.55 |
| Makemake, 2026 mean | 1.22 | 0.76 |
| Chiron, January 2024 | 2.86 | 0.16 |
| Four published atmosphere models | 0.42–0.65 | 0.86–4.96 |
| Published outflow model | 2.21 | 0.23 |

For a real example of escaping gas, I also extracted four Webb exposures of [Chiron](https://arxiv.org/abs/2605.23038). The long side there was much weaker. The two worlds differ in temperature, illumination and viewing geometry.

## What the comparison leaves open

These measurements emphasize light close to Makemake. Both differences persist in the 2026 average when I omit any visit, including one flagged unsuccessful, or remove one wavelength group on each side. Wider apertures weaken the long-side result. At 0.4 arcsec its ratio to the short side drops to 0.28. A separate detector-row check also fails the short-side test on one row.

I tested mixtures of the five curves, allowing any positive or zero contribution from each. Some reproduce both mean ratios exactly. Even if I let both ratios and the total brightness vary, the closest possible fit across all eight groups still misses at least one by about 13.5% of the central peak. That measures a discrepancy in the data, with no allowance for measurement or model uncertainties. Ice absorption, unresolved lines and background subtraction could all contribute. Whether Makemake has a bound atmosphere or changed since 2023 remains open.

The model samples are adapted from Figure 5 of Protopapa et al. (2025), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data from NASA, ESA and CSA’s JWST via STScI and MAST. No claim of discovery priority.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Specified the spectral ratios being compared with the two types of model.
