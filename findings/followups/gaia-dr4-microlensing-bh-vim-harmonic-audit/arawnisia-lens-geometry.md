---
parent: gaia-dr4-microlensing-bh-vim-harmonic-audit
id: arawnisia-lens-geometry
title: "A luminous lens could explain the changing Gaia image of microlensing event Arawnisia"
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: '2026-12-25'
summary: "A model sharing the light equally between source and lens fits Gaia’s image narrowing, colours and motion. A separate moving star still fits. The two examples predict separations of 48 and 74 milliarcseconds in late 2026."
images:
  cutout: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-lens-geometry/event.webp
  cutout_label: "SDSS gri field in 2003, eight Gaia scans from 2019 and the event in Gaia BP, G and RP. Each detector row is a separate one-dimensional measurement."
  crosshair: false
  figure: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-lens-geometry/comparison.webp
  figure_caption: "Top, the measured four-year width change and predictions before using image widths in the fit. Shading shows the scatter from 71 comparison stars. Bottom, the colour required of a bright lens after including the widths, compared with stars of similar magnitude and parallax."
evidence:
- label: "Observed angle-averaged four-year broadening"
  value: "0.0340 Gaia samples across 94 earlier scans"
- label: "Predicted with 13%, 50% or 89% source light before fitting widths"
  value: "0.0041, 0.0270 or 0.0088 samples"
- label: "Lens BP−RP with 50% source light"
  value: "1.96 mag, local middle 80% spans 1.82–2.24 mag"
- label: "Two examples for high-resolution imaging"
  value: "48 or 74 mas in late 2026, growing to 72 or 109 mas by mid-2030"
reproduce:
  command: python3 findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/check.py
  files:
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/README.md
    label: README.md
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/calibration.csv
    label: calibration.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/check.py
    label: check.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/colour_variants.csv
    label: colour_variants.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/colours.csv
    label: colours.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/deletions.csv
    label: deletions.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/dr3.csv
    label: dr3.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/epochs.csv
    label: epochs.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/event_scans.csv
    label: event_scans.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/exact_injections.csv
    label: exact_injections.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/field.csv
    label: field.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/field_pixels.csv
    label: field_pixels.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/figures.py
    label: figures.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/gaia_al.csv
    label: gaia_al.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/gaia_g.csv
    label: gaia_g.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/infrared.csv
    label: infrared.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/injections.py
    label: injections.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/jackknife.py
    label: jackknife.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/models.py
    label: models.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/moving.csv
    label: moving.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/pictures.py
    label: pictures.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/predictions.csv
    label: predictions.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/published.csv
    label: published.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/published.py
    label: published.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/rebuild.py
    label: rebuild.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/refits.csv
    label: refits.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/scans.csv
    label: scans.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/search.py
    label: search.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/sloan.csv
    label: sloan.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/solutions.csv
    label: solutions.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/spectral.csv
    label: spectral.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/stress.csv
    label: stress.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/width_controls.csv
    label: width_controls.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/wise.csv
    label: wise.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-lens-geometry/ztf.csv
    label: ztf.csv
---

## Could the extra light come from the lens?

Arawnisia is a possible black hole lens in GaiaDR4-ULENS-0263, source 1863548552693642496. The [earlier archive test](https://github.com/macrogrants/skydex/pull/3802) left room for two stars very close together. If all the additional light comes from the lens, the same motion and distances must explain where Gaia sees the light and how the image narrows.

I fitted 122 Gaia brightness measurements, 1,613 ZTF band-nights and 118 Gaia positions. At each assumed source fraction I required a nonnegative source parallax and tied the relative motion to the light curve. I then predicted how the two gravitational images and the lens light together would broaden Gaia’s scans.

**An intermediate share fits the images.** The observed angle-averaged four-year change is 0.0340 detector samples. Before fitting the widths, a 50% source predicts 0.0270. Examples with 13% or 89% source light predict 0.0041 and 0.0088 respectively. [Wicker et al., Table 4](https://arxiv.org/html/2611.24561v1) previously reported two blend ratios for this event under its alert name Gaia19dae. These correspond to **47.6% and 58.8%** source light. Holding only those fractions fixed and refitting the geometry with the image widths gives almost identical scores. Both predict about 49 milliarcseconds separation in late 2026. The calibration uses nearby stars and simplified profiles.

## A separate colour check

As the source brightens, its changing contribution reveals its colour. From 111 complete Gaia colour epochs I infer a source BP−RP of 2.51 mag. At a 50% split the remaining star needs BP−RP of **1.96**, within the middle 80% of 89 local stars of similar brightness and parallax. At 89% it needs **0.43**, bluer than all 165 corresponding stars. Contamination in the colour measurements could bias this comparison.

NEOWISE also recorded more brightening than the 89% fit allows at its central values. The excess is only 0.042 mag in W1 after peak. Two of 36 comparison stars fluctuated more.

## A test for a future telescope

A second model lets a separate star move independently, with only 13% of the light from the source. Even without astrometric deflection this model fits nearly as well. The ranking reverses in four of 56 observing-block deletions. Independent SDSS colour-dependent positions lack the precision to distinguish the examples.

The 50% bright-lens and 13% moving-star examples predict an extra star northeast of the source at **48 or 74 milliarcseconds** in late 2026. Resolved imaging could test those examples. Brightness ratios matter because an independent star at 50% source light also predicts about 51 milliarcseconds. The measurements share scans, and these models assume simple stellar motion. They cannot establish the lens mass or identity.

The Gaia team and [Kaczmarek et al.](https://arxiv.org/abs/2612.06217) identified the candidate and discussed blending. [Mathur](https://doi.org/10.5281/zenodo.25104126) reported the low-source-light mode. This extends Farouk Elghamry’s static-blend audit and the earlier Skydex image tests. Literature checks and limits are in the README. No priority claim.

Data from ESA Gaia/DPAC, ZTF and NEOWISE via NASA/IPAC IRSA, SDSS and CDS. Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Identified Arawnisia as a microlensing event and the luminous lens as a possible explanation.
