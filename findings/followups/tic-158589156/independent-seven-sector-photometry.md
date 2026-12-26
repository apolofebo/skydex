---
parent: tic-158589156
id: independent-seven-sector-photometry
title: "The 2.9-day dip is confirmed from pixels in seven sectors, at the shallower depth of about 0.2%"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "Separate pixel photometry of 7 TESS sectors recovers the dip at 1930 +/- 220 ppm (8.9 sigma) on the target star. Injection tests show no loss of depth, which favours about 3.6 Earth radii over 4.4. Odd and even transits agree within 1.2 sigma."
reproduce:
  command: cd findings/followups/tic-158589156/code/independent-seven-sector-photometry && python3 audit.py
  files:
    - path: findings/followups/tic-158589156/code/independent-seven-sector-photometry/audit.py
      label: "Photometry, control folds, injections, dip position"
    - path: findings/followups/tic-158589156/code/independent-seven-sector-photometry/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-158589156/code/independent-seven-sector-photometry/transit_depths.csv
      label: "Depth of each of the 51 transits"
    - path: findings/followups/tic-158589156/code/independent-seven-sector-photometry/folded.csv
      label: "Folded light curve in 30-minute bins"
    - path: findings/followups/tic-158589156/code/independent-seven-sector-photometry/results.json
      label: "All quoted numbers"
  data_inputs: "TESScut cutouts (MAST) for 7 sectors; Gaia DR3 sources within 3 arcmin; the parent light curve for comparison"
plot:
  mode: scatter
  x_label: "Hours from mid-transit"
  y_label: "Relative flux (%)"
  series:
    - label: "Seven sectors, 30-min bins"
      color: "#1d4ed8"
      style: points
      points:
        - [-7.5, 100.006, 0.032]
        - [-7.0, 100.013, 0.032]
        - [-6.5, 99.984, 0.032]
        - [-6.0, 100.016, 0.032]
        - [-5.5, 99.975, 0.033]
        - [-5.0, 100.019, 0.032]
        - [-4.5, 100.023, 0.032]
        - [-4.0, 100.054, 0.032]
        - [-3.5, 99.977, 0.032]
        - [-3.0, 100.028, 0.032]
        - [-2.5, 99.995, 0.032]
        - [-2.0, 100.041, 0.032]
        - [-1.5, 99.96, 0.033]
        - [-1.0, 99.862, 0.033]
        - [-0.5, 99.775, 0.033]
        - [0.0, 99.777, 0.033]
        - [0.5, 99.855, 0.032]
        - [1.0, 99.968, 0.032]
        - [1.5, 100.072, 0.033]
        - [2.0, 100.01, 0.032]
        - [2.5, 100.003, 0.032]
        - [3.0, 100.022, 0.033]
        - [3.5, 100.01, 0.033]
        - [4.0, 99.995, 0.033]
        - [4.5, 99.974, 0.033]
        - [5.0, 100.001, 0.032]
        - [5.5, 99.961, 0.033]
        - [6.0, 100.018, 0.033]
        - [6.5, 99.953, 0.032]
        - [7.0, 99.982, 0.032]
        - [7.5, 99.916, 0.032]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 15, 22, 23, 49, 50, 76 and 77"
  - label: "Depth"
    value: "1929 +/- 217 ppm from 51 transits; other apertures 1889 +/- 247 and 1988 +/- 329 ppm"
  - label: "2024 sectors alone"
    value: "1459 +/- 382 ppm (3.8 sigma), data not used in the original search"
  - label: "Injected 3000 ppm transits"
    value: "95-99% of the depth recovered"
  - label: "Odd / even"
    value: "2186 +/- 301 / 1647 +/- 314 ppm (1.2 sigma, permutation p = 0.22)"
  - label: "Position of the dip"
    value: "1 +/- 2 arcsec from the star; 9.4 and 11.8 arcsec disfavoured by delta chi-square 29 and 41"
---

## Findings

**The signal is real in a separate reduction.** I used the published period and epoch with new photometry: a PSF fit to the full-frame pixels with a Gaia model of the field. Each transit was compared with its own surroundings. The mean depth is 1929 +/- 217 ppm, or 8.9 sigma. In 1,500 folds at random periods and phases the strongest result was 3.3 sigma. The 2024 sectors, which were not part of the original search, show the dip at 3.8 sigma on their own. This uses the same TESS photons as the parent entry, so it tests the reduction and is not a new observation.

**The shallower of the two published depths is favoured.** The parent entry gives 3080 ppm from TGLC and 1970 ppm from separate photometry. Over the 34 transits in common, the TGLC depth is larger than mine by 714 +/- 310 ppm. My pipeline does not suppress transits: it recovers 95-99% of 3000 ppm signals injected into the pixels. Dilution cannot explain the gap either, since no Gaia DR3 star brighter than G = 19.5 lies within 75 arcsec. I did not find the cause of the TGLC excess. For a 0.76 solar-radius star, my depth gives about 3.6 Earth radii.

**No sign of a binary at twice the period.** Odd and even transits differ by 1.2 sigma. A first pass with one global baseline gave a 2.7 sigma difference, which dropped to 1.2 sigma once each transit had a local baseline. Anyone repeating this test should use local baselines. There is no dip half an orbit later (-4 +/- 187 ppm).

**The dip is on the star.** The combined difference image places it 1 +/- 2 arcsec from the target. Any position 9.4 or 11.8 arcsec away, the distances of the two faint neighbours in the parent entry, is worse by delta chi-square of at least 29 and 41.

## What remains open

An unresolved companion within about 2 arcsec is not tested here. I did not recompute the false-positive probability. High-resolution imaging and radial velocities are still the decisive tests.
