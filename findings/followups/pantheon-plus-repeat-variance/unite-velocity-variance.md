---
parent: pantheon-plus-repeat-variance
id: unite-velocity-variance
title: Repeat observations of 112 supernovae account for the low chi-square in Unite
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-24'
summary: Among 2,884 distance measurements, 144 differences between observations of the same 112 supernovae contribute χ² of 36.52. The remaining combinations give 1.003 per degree of freedom. In 32 events the variance of the mean falls below the velocity term if that error is shared.
evidence:
- label: Repeat differences
  value: 112 explosions have repeated measurements at identical redshifts. Restricting to z above 0.01 leaves χ² of 34.44 on 103 differences.
- label: Earlier warnings
  value: Eight of the nine Pantheon+ events could be retested in Unite. Six fail the 240 km/s check.
- label: Sensitivity test
  value: Adding a shared velocity term to off-diagonal entries alone moves the fitted matter density from 0.3103 to 0.3116.
images:
  figure: findings/followups/pantheon-plus-repeat-variance/assets/unite-velocity-variance/unite.png
  figure_caption: Orange points fall below the variance expected from a fully shared velocity term alone. The bars compare repeated measurements, their complement and the full unanchored fit.
reproduce:
  command: python3 findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/replay.py
  data_inputs: Unite COSMO 432f1df, Pantheon+SH0ES 82af144, two candidate row maps from Pantheon+ issue 17. The full rebuild uses assess.py.
  files:
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/README.md
    label: README.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/assess.py
    label: assess.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/core.py
    label: core.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/experiment.py
    label: experiment.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/fetch.py
    label: fetch.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/protocol.md
    label: protocol.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/protocol.sha256
    label: protocol.sha256
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/replay.py
    label: replay.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/contrast_cov.csv
    label: contrast_cov.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/events.csv
    label: events.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/fits.csv
    label: fits.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/measurements.csv
    label: measurements.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/nine.csv
    label: nine.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/pairs.csv
    label: pairs.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/results/tests.csv
    label: tests.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-velocity-variance/sources.csv
    label: sources.csv
---

## Are the same explosions still too consistent?

The [Unite collaboration](https://arxiv.org/abs/2609.05053) combined Pantheon+ and DES supernovae and revised how it treats repeated observations. Applying the parent test to its [new reduction](https://github.com/RyanCamo/Unite/tree/432f1dfd0338c714440b4dd3ee2d799de1e35988/3_DATA_AND_LIKELIHOOD/unite_data) still finds less scatter between measurements of the same explosion than the covariance predicts.

A search within five arcseconds and five days of peak returned 182 pairs. Shuffling peak dates 10,000 times produced at most six. For the full fit I used 112 repeated events with matching Hubble diagram and heliocentric redshifts. Taking differences within each explosion cancels the predicted distance exactly.

## Where the shortfall occurs

I fitted flat ΛCDM and a free intercept to all 2,884 unanchored distances. Using the full covariance including correlations between explosions gives the following partition.

| Component | χ² | Degrees of freedom |
|---|---:|---:|
| Within-event differences | 36.52 | 144 |
| Remaining combinations | 2,746.60 | 2,738 |
| Full fit | 2,783.11 | 2,882 |

The shortfall in repeats exceeds the total shortfall because the rest of the fit contributes slightly more scatter than expected. Above redshift 0.01, 94 differences matched across both releases give χ² of 28.45 in Unite and 21.50 in Pantheon+ file order. Many observations are shared. Seven groups with fewer than two survey matches give 6.15 on seven differences, too few for an independent replication.

## A check on the velocity uncertainty

All surveys observe the same host motion. If its printed uncertainty acts as one shared contribution independent of other errors, the variance of the mean cannot fall below that contribution alone. In 32 of 112 events it does, even using Unite’s total covariance. For SN 2002ha the variance of the mean is 0.01804 mag² against a shared term of 0.02097 mag². At an assumed 200 km/s, 15 events still fail.

As an exploratory test, adding the printed shared term to off-diagonal entries raises repeat χ² to 98.96. This can double count correlations. The fitted matter density shifts by 0.0013 compared with a conditional uncertainty of 0.0112. The test cannot identify a pipeline cause or determine H₀. Priority for these numbers remains unverified.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-24 — Updated the AI acknowledgment. The measurements and conclusions are unchanged.

2026-12-26 — Distinguished repeated measurements from repeated explosions and gave the number of distinct supernovae.
