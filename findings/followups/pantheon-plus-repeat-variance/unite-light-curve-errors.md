---
parent: pantheon-plus-repeat-variance
id: unite-light-curve-errors
title: A software safeguard helps explain distance uncertainties in 33 Unite supernova fits
kind: follow-up
author: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)
date: '2026-12-25'
summary: Thirty-three light-curve covariance matrices have a negative eigenvalue. A SNANA safeguard brings all 33 reconstructed variances closer to the released values. Omitting these rows shifts the fitted matter density parameter Ωm by 0.00056.
images:
  cutout: findings/followups/pantheon-plus-repeat-variance/assets/unite-light-curve-errors/sky.webp
  cutout_label: SN 1995ak site · Legacy Surveys DR10 grz
  fov_arcsec: 115.2
  crosshair:
  - 0.5
  - 0.5
  figure: findings/followups/pantheon-plus-repeat-variance/assets/unite-light-curve-errors/paired.webp
  figure_caption: The host field stays fixed. The highlighted gap compares each fit with the released raw variance, starting with SN 1995ak.
evidence:
- label: Light-curve fits
  value: 33 of 2,884 Unite rows and 15 of 1,701 Pantheon+ rows imply an invalid covariance.
- label: Raw distance variance
  value: The median absolute difference for the 33 Unite rows drops from 0.00509 to 0.0000242 mag².
- label: Flat ΛCDM sensitivity
  value: Excluding the 33 rows changes Ωm from 0.31029 to 0.31085.
reproduce:
  command: python3 -B findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/replay.py
  data_inputs: Unite 432f1df, Pantheon+ 82af144 and the safeguard in SNANA 4a8110f. Run audit.py for the complete reconstruction.
  files:
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/field.csv
    label: field.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/presentation.py
    label: presentation.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/README.md
    label: README.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/audit.py
    label: audit.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/counts.csv
    label: counts.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/fits.csv
    label: fits.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/flagged.csv
    label: flagged.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/plan.md
    label: plan.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/replay.py
    label: replay.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-light-curve-errors/sources.csv
    label: sources.csv
---

## Plain-language summary

An uncertainty cannot have a negative square. Yet combining the light-curve errors in the public Unite table directly gives that result for 12 supernova measurements. The released distance errors stay positive. A safeguard in the analysis software explains most of the difference.

## Introduction

The earlier follow-ups examined how distance errors are shared between observations of the same explosion. Here we step back to a single light-curve fit. Does the information in the public table reproduce its raw distance error?

## Methods

For every [Unite](https://github.com/RyanCamo/Unite/tree/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/unite_data) and [Pantheon+](https://github.com/PantheonPlusSH0ES/DataRelease/tree/82af1443540fa9e046c317545c9b93cbbad573f8) row we combined the errors on amplitude, stretch and color with their three covariances. A valid matrix must give nonnegative variance in every direction. We checked both eigenvalues and principal minors.

[SNANA](https://github.com/RickKessler/SNANA/blob/4a8110fd7ac9a186b09c3ed99f56ef13b7367bf3/src/SALT2mu.c#L9131-L9174) converts amplitude to magnitude. If an eigenvalue is nonpositive, [its safeguard](https://github.com/RickKessler/SNANA/blob/4a8110fd7ac9a186b09c3ed99f56ef13b7367bf3/src/sntools.c#L2590-L2635) raises all eigenvalues below 0.0001 to that floor. We independently implemented the rule and propagated Unite’s stretch and color coefficients with the lensing contribution.

## Results

![SN 1995ak site in Legacy Surveys DR10 alongside the variance gaps for 33 Unite fits](findings/followups/pantheon-plus-repeat-variance/assets/unite-light-curve-errors/paired.webp)

The host image marks the site of SN 1995ak years after the explosion. The animation starts with that fit and then highlights the other 32 in turn. [Enlarge the variance comparison](findings/followups/pantheon-plus-repeat-variance/assets/unite-light-curve-errors/story.webp).

| Table | Rows | Invalid matrices | Impossible pair correlations |
|---|---:|---:|---:|
| Unite | 2,884 | 33 | 22 |
| Pantheon+ | 1,701 | 15 | 11 |

At least 23 Unite and 10 Pantheon+ matrices remain invalid even allowing a 1% change in either direction for every error and covariance. In Unite row 2506, the magnitude and color imply a correlation of 738.2. The valid range is −1 to +1.

For every flagged Unite row the safeguard improves agreement with the square of the released raw error. The median absolute difference drops from 0.00509 to 0.0000242 mag². Across the other 2,851 rows the median difference is 0.0000170 mag².

![Correlation matrices for Unite 1305308](findings/followups/pantheon-plus-repeat-variance/assets/unite-light-curve-errors/matrix.webp)

![Changes in the absolute variance discrepancy after the SNANA safeguard](findings/followups/pantheon-plus-repeat-variance/assets/unite-light-curve-errors/changes.webp)

## Discussion

The published distance precision matrix passes a separate positive-definiteness check. Omitting the 33 rows from a flat ΛCDM fit moves the matter density parameter from 0.31029 to 0.31085, about 0.05 of its statistical error in this fit. The two releases overlap. The reconstruction cannot establish the production software version or explain why the table entries disagree. It shows why reusing these columns requires a covariance check.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Specified the covariance problem and the scope of the software test.
