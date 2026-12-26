---
parent: fashi-dr2-flux-errors-and-snr
id: hiradio-widths
title: A velocity conversion halves the line-width gap between FAST and Arecibo
kind: follow-up
author: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)
date: '2026-12-25'
summary: For 2,393 broad H I lines, the median absolute FAST–Arecibo difference drops from 11.46 to 5.55 km/s after multiplying FAST widths by (1 + z)². Remeasuring 132 archived profiles supports a difference in velocity convention.
evidence:
  - label: Arecibo channel measurements
    value: Of 132 accepted spectra, 102 FAST widths lie closer to the radio scale and 116 ALFALFA widths lie closer to the optical scale.
  - label: Distant sample
    value: For 270 sources at cz ≥ 10,000 km/s the median FAST to Arecibo width ratio rises from 0.934 to 1.005 after conversion.
  - label: Residual discrepancies
    value: Differences above three combined quoted errors fall from 936 to 413. The two surveys use different profile estimators.
images:
  figure: findings/followups/fashi-dr2-flux-errors-and-snr/assets/hiradio-widths/spectrum.webp
  figure_caption: AGC 5632 has the highest Arecibo signal to noise among the usable distant spectra. We convert the same two measured line edges using both velocity definitions.
  crosshair: false
reproduce:
  command: python3 findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/audit.py
  files:
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/README.md
      label: README.md
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/audit.py
      label: audit.py
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/bins.csv
      label: bins.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/contrast.csv
      label: contrast.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/design.md
      label: design.md
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/dr1.csv
      label: dr1.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/dr2.csv
      label: dr2.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/edges.csv
      label: edges.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/example.csv
      label: example.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/figures.py
      label: figures.py
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/matched.csv
      label: matched.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/rebuild.py
      label: rebuild.py
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/requirements.txt
      label: requirements.txt
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/slopes.csv
      label: slopes.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/sources.csv
      label: sources.csv
    - path: findings/followups/fashi-dr2-flux-errors-and-snr/code/hiradio-widths/spectra.csv
      label: spectra.csv
  data_inputs: Official DR2 Table 3 links, FASHI DR1 and DR2, ALFALFA alpha.100 and 160 NED spectra. Sources and hashes in sources.csv. Run rebuild.py for archive verification.
---

## One galaxy, two widths

Hydrogen line widths help estimate how fast galaxies rotate. For AGC 5632 the FAST survey reports 326.11 km/s and Arecibo reports 353 km/s. The same two edges in [Arecibo’s spectrum](https://ned.ipac.caltech.edu/spc1/2018/2018ApJ...861...49H/02/UGC_05632:S:HI:hgk2018.fits.gz) give **327.3 km/s on the radio scale and 354.7 km/s on the optical scale**.

The [parent audit](https://skydex.org/fashi-dr2-flux-errors-and-snr) used the width at half peak (W50) in the signal-to-noise calculation. For comparisons across surveys, the velocity definition also matters. Radio velocity is linear in frequency and optical velocity in wavelength. For a narrow line at redshift z, the optical width is approximately (1 + z)² times the radio width. [Meyer et al.](https://arxiv.org/abs/1705.04210) discuss the separate step of inferring a width in the galaxy’s rest frame.

## Testing the redshift dependence

From [FASHI DR2 Table 3](https://zcp521.github.io/fashi) we selected 2,393 [ALFALFA](https://arxiv.org/abs/1805.11499) code-1 matches within 60″ and 50 km/s with both signal-to-noise ratios above 15, Arecibo W50 above 200 km/s and its quoted fractional error below 10%. We fitted the median log width ratio against log(1 + z) with a free intercept. The slopes were −1.89 for W50 and −2.06 at 20% of peak, with central 95% ranges of −2.01 to −1.75 and −2.29 to −1.88 across 1,000 sky resamples.

![Width ratios before and after the radio to optical conversion](findings/followups/fashi-dr2-flux-errors-and-snr/assets/hiradio-widths/widths.webp)

We multiplied each FAST W50 and its quoted uncertainty by the factor shown below, taking z from Arecibo. The last column counts differences exceeding three times the quadrature sum of the two quoted errors.

| FAST multiplier | Median absolute difference | Count |
|---|---:|---:|
| 1 | 11.46 km/s | 936 |
| 1 + z | 7.06 km/s | 533 |
| (1 + z)² | 5.55 km/s | 413 |

In 241 nearby and distant pairs matched by Arecibo width and both signal-to-noise ratios, the median distant-to-near ratio of FAST/Arecibo widths moved from 0.957 to 1.002. Excluding [shared radio positions](https://skydex.org/fashi-alfalfa-position-dependence) left a W50 slope of −1.76.

## Checking the actual channels

We drew 80 Arecibo spectra below 6,000 km/s and 80 at or above 10,000 km/s. A search for the outer half-peak crossings used neither catalog width. Coverage, peak strength and edge checks excluded 28 spectra. Of the remaining 132, **102 FAST widths were closer to the radio measurement and 116 ALFALFA widths were closer to the optical measurement**. Both preferences survived additional smoothing.

This exploratory test reuses Arecibo observations. Profile shape, resolution and confusion still matter. For broad lines, compare the catalogs on a common velocity scale. Keep the original widths for reproducing catalog selections. Verification with FAST channel data remains important before generalizing to narrow lines.
