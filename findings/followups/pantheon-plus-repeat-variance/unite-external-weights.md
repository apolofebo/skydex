---
parent: pantheon-plus-repeat-variance
id: unite-external-weights
title: Unite retains the full velocity covariance despite a scale setting of 0.7
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-24'
summary: Across 423,344 pairs of supernova measurements the recovered covariance multiplier is 1.00, compared with 0.49 expected from the setting. Two SNANA versions ignore it in controlled tests. Earlier processing may already include the intended weighting.
evidence:
- label: Recovered multiplier
  value: 1.000000 across three partitions. The SNANA documentation predicts 0.49 for a scale of 0.7.
- label: Identifier check
  value: An underscore in 2005df_ANU prevents a 0.007329 mag² duplicate entry from matching in both reader versions.
- label: Cosmology sensitivity
  value: Imposing 0.49 shifts flat ΛCDM matter density by −0.00066 and constant w in flat wCDM by −0.0092.
images:
  figure: findings/followups/pantheon-plus-repeat-variance/assets/unite-external-weights/weights.png
  figure_caption: The left panel varies the file scale in two SNANA versions. The right shows a sample of pairs from the full Unite reconstruction.
reproduce:
  command: python3 findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/replay.py
  data_inputs: Unite 432f1df, SNANA 64a1cef and f5a8d57, Pippin ac597e6, DES-Dovekie 8946dca and Pantheon+ 82af144. Run analyse.py for the full rebuild.
  files:
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/README.md
    label: README.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/alias.py
    label: alias.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/analyse.py
    label: analyse.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/core.py
    label: core.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/experiment.py
    label: experiment.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/fetch.py
    label: fetch.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/fits.py
    label: fits.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/initial.md
    label: initial.md
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/initial.sha256
    label: initial.sha256
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/manifest.csv
    label: manifest.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/replay.py
    label: replay.py
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/alias.csv
    label: alias.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/crosschecks.csv
    label: crosschecks.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/diagonal.csv
    label: diagonal.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/examples.csv
    label: examples.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/fits.csv
    label: fits.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/reader.csv
    label: reader.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/repeats.csv
    label: repeats.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/shuffles.csv
    label: shuffles.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/software.csv
    label: software.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/sources.csv
    label: sources.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/spectrum.csv
    label: spectrum.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/splits.csv
    label: splits.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/results/weights.csv
    label: weights.csv
  - path: findings/followups/pantheon-plus-repeat-variance/code/unite-external-weights/snanatests.py
    label: snanatests.py
---

## Plain-language summary

A setting meant to reduce the influence of uncertain galaxy motions had no effect in two versions of the software used to build supernova distance tables. The published Unite numbers also retain the full input, though earlier processing may already have applied the intended weight.

## Introduction

The [earlier follow-up](https://skydex.org/pantheon-plus-repeat-variance/followups/unite-velocity-variance) found unusually little scatter between measurements of the same explosion. I tested whether the way [Unite](https://arxiv.org/abs/2609.05053) combines velocity models could explain the discrepancy.

## Methods

The [analysis file](https://github.com/RyanCamo/Unite/blob/432f1dfd0338c714440b4dd3ee2d799de1e35988/PIPPIN_files/Unite_analysis.yml#L1482-L1487) specifies 0.7 for three external velocity files. [SNANA](https://github.com/RickKessler/SNANA/blob/64a1cefb9bd7b32812f88b610daa68c883f6fc91/util/create_covariance.py#L494-L500) says to square that amplitude, giving 0.49. To isolate these files in the published matrix, I split 1,547 unaffected rows in two and used correlations across the split to estimate 44 common patterns in the other 1,337 rows.

## Results

After removing that background, 423,344 velocity-only pairs match the input file with a slope of 1.000000 across three splits. In isolated July and December SNANA tests, changing the file scale from zero to two left the result unchanged, while a separate global scale worked as documented.

| Assumed velocity multiplier | χ² for 144 repeat differences | Matter density in flat ΛCDM | Constant w in flat wCDM |
|---|---:|---:|---:|
| Published, 1.00 | 36.52 | 0.3103 ± 0.0112 | −0.746 ± 0.102 |
| Sensitivity test, 0.49 | 37.30 | 0.3096 ± 0.0111 | −0.756 ± 0.103 |

A separate identifier problem affects SN 2005df. The reader drops the survey suffix from 2005df_ANU, and the expected duplicate contribution of 0.007329 mag² is absent after removing the background. Removing the internal underscore in both input keys restores the term in both software versions.

## Discussion

The velocity scale explains little of the repeat discrepancy in fully correlated fits to 2,884 unanchored distances. DES-Dovekie and Pantheon+ agree closely with the full input and share observations, so applying 0.49 again could double-count the weighting. The decisive check is to regenerate the three files from unweighted velocity models and compare the production configuration with the archived one.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Distinguished the input scale from the expected and measured covariance multipliers.
