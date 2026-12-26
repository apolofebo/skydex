---
parent: pantheon-plus-repeat-variance
id: unite-delensing-variance
title: Lensing uncertainty in 206 Unite supernova distances with zero lensing correction
kind: follow-up
author: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)
date: '2026-12-25'
summary: Above redshift 0.2, 87 of these 206 distances have a total uncertainty smaller than the tabulated statistical error. The covariance is consistent with subtracting the nominal lensing variance. Restoring it shifts Ωm by −0.00037.
images:
  cutout: findings/followups/pantheon-plus-repeat-variance/assets/unite-delensing-variance/goods-s.webp
  cutout_label: Primo and Aphrodite sites · JWST JADES GOODS-S
  fov_arcsec: 30.715
  crosshair: false
  figure: findings/followups/pantheon-plus-repeat-variance/assets/unite-delensing-variance/variance.webp
  figure_caption: The two marked sites fall on opposite sides of zero. Adding back the lensing variance removes all 181 negative directions.
evidence:
- label: Unchanged distances
  value: 169 SNLS, 33 PS1MD and 4 HST measurements have zHD above 0.2 and zero LENSDMU.
- label: Residual covariance
  value: After subtracting MUERR², 181 eigenvalues fall below −10⁻⁸ mag². Restoring 99% of the lensing variance leaves 168, and 100% leaves none.
- label: Matter density
  value: Restoring that variance for all 206 rows moves Ωm from 0.31029 to 0.30992, about 0.03 of its fitted uncertainty.
reproduce:
  command: python3 -B findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/replay.py
  data_inputs: Unite COSMO distances, metadata, precision matrix, external covariance inputs and chains at 432f1df. JWST JADES DR2 for the finder chart. Run audit.py to rebuild.
  files:
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/README.md
    label: README.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/audit.py
    label: audit.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/chains.csv
    label: chains.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/events.csv
    label: events.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/external.csv
    label: external.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/fetch.py
    label: fetch.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/field.py
    label: field.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/folds.csv
    label: folds.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/jades.csv
    label: jades.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/mosaic.py
    label: mosaic.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/plot.py
    label: plot.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/positions.csv
    label: positions.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/predict.py
    label: predict.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/prediction.csv
    label: prediction.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/profiles.csv
    label: profiles.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/replay.py
    label: replay.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/requirements.txt
    label: requirements.txt
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/sources.csv
    label: sources.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-delensing-variance/unchanged.csv
    label: unchanged.csv
---

## Plain-language summary

Foreground galaxies can brighten or dim a supernova. In Unite, even some distances left unchanged by the correction for this effect lose a source of uncertainty. The difference matters when reusing individual error bars. It barely moves the inferred matter density.

## Introduction

[Unite](https://arxiv.org/abs/2609.05053v2) replaces a statistical scatter of 0.055 times redshift with uncertainty in a lensing estimate for each supernova. The earlier audits examined repeated observations, velocity correlations and light-curve fits. What happens to the lensing scatter when the distance correction is exactly zero?

## Methods

We inverted the full [2,884-row precision matrix](https://github.com/RyanCamo/Unite/tree/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/unite_data) before selecting 206 unchanged distances above redshift 0.2. Their listed lensing uncertainties also vanish.

If the tabulated statistical variances MUERR² enter the final matrix unchanged and independently, subtracting them from the diagonal should leave a valid covariance for other contributions. We tested how much of the nominal lensing variance must be added back for this to hold. Separately, we estimated the shared systematic variance by learning 44 correlated modes from disjoint groups of supernovae.

## Results

![Catalog positions of Primo and Aphrodite in JWST JADES GOODS-S](findings/followups/pantheon-plus-repeat-variance/assets/unite-delensing-variance/goods-s.webp)

The later [JWST image](https://archive.stsci.edu/hlsp/jades) marks two explosion sites. For Aphrodite the total uncertainty is 0.13683 mag against a listed 0.14875. For Primo it is slightly larger than listed.

![Individual error differences and the lensing variance restoration test](findings/followups/pantheon-plus-repeat-variance/assets/unite-delensing-variance/variance.webp)

In 87 cases the total uncertainty falls below MUERR. The residual matrix has 181 negative eigenvalues below −10⁻⁸ mag². Restoring the full lensing term removes all 181. Shuffling redshifts leaves 80–98 in 100 trials. Even allowing for rounding, a common restoration fraction must exceed 99.95% under this model.

The inferred replacement variance is within 7.3 × 10⁻⁹ mag² of zero for every selected row. A zero in the uncertainty column alone is less informative. Of 282 other rows with zero listed lensing uncertainty but a nonzero distance correction, 278 have inferred replacement variance above 10⁻⁷ mag². Other diagonal changes could contribute.

Using the reconstructed pre-correction covariance, delensing improves χ² by 35.30, consistent with Unite’s reported 35.

## Discussion

Adding the nominal variance to these 206 rows moves the flat ΛCDM matter density from 0.31029 ± 0.01119 to 0.30992 ± 0.01122. Predicting them from the other 2,678 rows gives only a 1.41 improvement in −2 log predictive density after accounting for the wider errors.

A zero correction need not mean zero lensing. Other fitted scatter could absorb it. The released covariance is positive definite. The practical lesson is to use that matrix directly, as the [Unite likelihood](https://github.com/RyanCamo/Unite/blob/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/SN-Unite_likelihood.py) does.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Distinguished unchanged supernova distances from the lensing contribution to their uncertainties.
