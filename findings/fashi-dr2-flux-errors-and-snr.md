---
id: fashi-dr2-flux-errors-and-snr
name: FASHI DR2 flux errors and signal-to-noise ratios differ from the published formulas
short_description: At a signal-to-noise threshold of 10, the catalog and paper disagree on 29,082 neutral hydrogen sources.
claim: In FASHI DR2, 116,851 of 156,411 flux errors fall below the manuscript’s one-channel bound after rounding. Its signal-to-noise prescription fits no DR2 row, while a capped half-width rule fits every row.
claim_type: catalog audit
kind: catalog audit
uat: ["H I line emission", "Radio source catalogs"]
moving: false
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
viewer: figure
viewer_data: {}
images:
  cutout: findings/assets/fashi-dr2-flux-errors-and-snr/sky.webp
  cutout_label: FASHI 20260100594 · Legacy Surveys DR10 grz
  fov_arcsec: 106.24
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/assets/fashi-dr2-flux-errors-and-snr/sky.webp
    label: FASHI 20260100594 · Legacy Surveys DR10 grz
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/fashi-dr2-flux-errors-and-snr/panstarrs.webp
    label: FASHI 20260100594 · Pan-STARRS1 DR1
    crosshair:
    - 0.5
    - 0.5
  figure: findings/assets/fashi-dr2-flux-errors-and-snr/story.webp
  figure_caption: Counts above each threshold for the DR2 table and Eq. 2. Source 20260100594 changes groups at S/N > 10.
reproduce:
  command: cd findings/code/fashi-dr2-flux-errors-and-snr && python3 -B audit.py && python3 plot.py
  files:
  - path: findings/code/fashi-dr2-flux-errors-and-snr/field-source.csv
    label: field-source.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/field.csv
    label: field.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/presentation.py
    label: presentation.py
  - path: findings/code/fashi-dr2-flux-errors-and-snr/thresholds.csv
    label: thresholds.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/README.md
    label: README.md
  - path: findings/code/fashi-dr2-flux-errors-and-snr/audit.py
    label: audit.py
  - path: findings/code/fashi-dr2-flux-errors-and-snr/cuts.csv
    label: cuts.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/exact.py
    label: exact.py
  - path: findings/code/fashi-dr2-flux-errors-and-snr/inputs.csv
    label: inputs.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/mass.csv
    label: mass.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/pairs.csv
    label: pairs.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/plot.py
    label: plot.py
  - path: findings/code/fashi-dr2-flux-errors-and-snr/profiles.csv
    label: profiles.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/releases.csv
    label: releases.csv
  - path: findings/code/fashi-dr2-flux-errors-and-snr/requirements.txt
    label: requirements.txt
  repo: null
  data_inputs: FASHI DR1 and DR2 extragalactic H I Table 2 releases and the DR2 ReadMe, with public URLs and checksums in inputs.csv.
credit:
  observed_by: FAST and the FASHI survey team. Field images from Legacy Surveys DR10 and Pan-STARRS1.
  measured_by: FASHI survey team. Catalog comparisons by Wentao Li with AI assistance.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: FAST All Sky H I Survey
  release: DR1 and DR2
  usage_rules: Public catalog extracts, derived tables and public survey cutouts. FAST acknowledgment in README.md.
known_check:
  date: '2026-12-25'
  sources:
    - Zhang et al. DR2 accepted arXiv 2606.31539v3 and v1, DR1, project site and release ReadMe
    - Haynes et al. ALFALFA Eq. 4 and Bera et al. arXiv 2611.04351
    - Crossref, Crossmark, arXiv, OpenAlex and Skydex index
  result: The ALFALFA smoothing rule and the DR1 benchmark are published. No earlier report of both DR2 discrepancies located. Journal full text and some search services unavailable. Details in README.md. Priority remains open.
reported_to: not yet
---

## Plain-language summary

Two astronomers selecting strong hydrogen signals from the same FAST survey can end up with samples that differ by 29,082 sources. One reads the signal-to-noise column and the other calculates it from the accompanying paper, both requiring a value above ten.

## Introduction

[Zhang et al.](https://arxiv.org/pdf/2606.31539v3#page=6) give neighboring prescriptions for integrated flux uncertainty and signal to noise (S/N). Both depend on the noise measured in a spectral channel 6.4 km/s wide.

## Methods

We allowed half a printed digit of rounding in each field of both [FASHI catalogs](https://zcp521.github.io/fashi). With N signal channels, the manuscript’s flux error is 6.4 × rms × √N, so even one channel sets a lower bound regardless of the line profile. For S/N we tested Eq. 2 against the [ALFALFA](https://arxiv.org/abs/1805.11499) convention adapted to FAST resolution, reproducing the [DR1 benchmark](https://arxiv.org/abs/2611.04351).

## Results

Of 156,411 DR2 entries, **116,851 fall below the one-channel bound**, compared with none of 41,741 in DR1. Every DR2 error matches the numerical value rms × √(W20/6.4), where W20 is the width at 20% of peak in km/s. Taking W20/6.4 as N makes the manuscript prediction 6.4 times larger.

| Test allowing for rounding | DR1 | DR2 |
|---|---:|---:|
| S/N using W50/6.4 smoothing channels (Eq. 2) | 41,741 | 0 |
| S/N using min(W50, 400)/12.8 | 0 | 156,411 |
| Flux error matching rms × √(W20/6.4) | 0 | 156,411 |

We found 31,745 reciprocal sky matches within 30 arcsec and 30 km/s, versus one at each ±1° shift in right ascension. Even among the 3,114 pairs agreeing within 10% in flux, noise and both widths, the median DR1 to DR2 flux-error ratio is 8.95.

At the Fig. 4 threshold S/N > 10, the table selects 117,378 entries and Eq. 2 selects 146,460. At least 28,658 additions survive rounding. The velocity uncertainty formula accommodates all DR2 rows using tabulated S/N and at most 13 using Eq. 2.

For **FASHI 20260100594**, the catalog gives 9.16 and Eq. 2 gives 12.97. A user applying the same cut of 10 would exclude this source with the first value and include it with the second. The Legacy Surveys and Pan-STARRS1 images show the field around the radio position. The test uses radio measurements alone.

![FASHI integrated flux uncertainty relative to the spectral noise](findings/assets/fashi-dr2-flux-errors-and-snr/flux.png)

![The DR2 smoothing width levels off at 31.25 channels](findings/assets/fashi-dr2-flux-errors-and-snr/snr.png)

## Discussion

Use the tabulated S/N to reproduce selections made on that column. At fixed redshift, propagating the tabulated flux and distance uncertainties accommodates every reported log mass uncertainty, whereas multiplying the flux uncertainty by 6.4 would put 143,289 predictions above the reported range under the joint rounding constraints. This sensitivity test leaves central masses unchanged. The overlapping releases cannot calibrate true errors, so line masks, noise covariance and a survey pipeline check are needed before adopting a correction or revising the H I mass function.

## Corrections

2026-12-26 — Specified the selection threshold and the two prescriptions being compared.
