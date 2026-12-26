---
parent: tic-238891168
id: twelve-sector-eclipse-search
title: "No unexpected eclipse in TESS sectors 93-96, and the 152.74-152.82 d window reproduced from pixels"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "The four unanalysed 2025 TESS sectors show no eclipse. A separate pixel reduction of all 12 sectors gives the same allowed period, 152.737-152.821 d. The 12 arcsec neighbour is 23% as bright as the target, not 4.8%, but the published depths hold."
reproduce:
  command: cd findings/followups/tic-238891168/code/twelve-sector-eclipse-search && python3 audit.py
  files:
    - path: findings/followups/tic-238891168/code/twelve-sector-eclipse-search/audit.py
      label: "Eclipse search, period scan, scene-model depths"
    - path: findings/followups/tic-238891168/code/twelve-sector-eclipse-search/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-238891168/code/twelve-sector-eclipse-search/hourly_flux.csv
      label: "Hourly light curve, sectors 13, 68 and 93-96"
    - path: findings/followups/tic-238891168/code/twelve-sector-eclipse-search/results.json
      label: "Fitted eclipse shapes, period window, Gaia comparison"
  data_inputs: "TESScut cutouts (MAST) for 12 sectors; Gaia DR3 sources within 3 arcmin"
plot:
  mode: scatter
  x_label: "Hours from mid-eclipse"
  y_label: "TESS flux in the aperture (%, not corrected for dilution)"
  series:
    - label: "Sector 13 (2019)"
      color: "#1d4ed8"
      style: points
      points:
        - [-17.61, 99.37]
        - [-14.61, 99.83]
        - [-13.61, 99.99]
        - [-12.61, 100.24]
        - [-11.61, 100.3]
        - [-10.61, 100.02]
        - [-9.61, 100.2]
        - [-8.61, 99.83]
        - [-7.61, 100.47]
        - [-6.61, 100.15]
        - [-5.61, 100.42]
        - [-4.61, 100.84]
        - [-3.61, 99.84]
        - [-2.61, 99.55]
        - [-1.61, 93.04]
        - [-0.61, 81.45]
        - [0.39, 79.94]
        - [1.39, 90.65]
        - [2.39, 99.39]
        - [3.39, 99.9]
        - [4.39, 99.67]
        - [5.39, 99.95]
        - [6.39, 100.32]
        - [7.39, 100.08]
        - [8.39, 99.61]
        - [9.39, 100.08]
        - [10.39, 100.03]
        - [11.39, 100.17]
        - [12.39, 100.02]
        - [13.39, 100.19]
        - [14.39, 100.1]
        - [15.39, 100.03]
        - [16.39, 100.63]
        - [17.39, 100.0]
    - label: "Sector 68 (2023)"
      color: "#b91c1c"
      style: points
      points:
        - [-17.23, 100.17]
        - [-16.23, 99.87]
        - [-15.23, 100.1]
        - [-14.23, 100.23]
        - [-13.23, 100.22]
        - [-12.23, 100.09]
        - [-11.23, 100.15]
        - [-10.23, 100.16]
        - [-9.23, 100.16]
        - [-8.23, 100.1]
        - [-7.23, 100.14]
        - [-6.23, 100.08]
        - [-5.23, 99.99]
        - [-4.23, 99.89]
        - [-3.23, 100.21]
        - [-2.23, 95.76]
        - [-1.23, 82.55]
        - [-0.23, 71.19]
        - [0.77, 75.84]
        - [1.77, 90.35]
        - [2.77, 99.42]
        - [3.77, 100.2]
        - [4.77, 100.06]
        - [5.77, 100.14]
        - [6.74, 99.91]
        - [7.77, 100.34]
        - [8.77, 100.47]
        - [9.77, 100.14]
        - [10.77, 100.22]
        - [11.77, 100.38]
        - [12.77, 100.23]
        - [13.77, 100.3]
        - [14.77, 99.87]
        - [15.77, 100.41]
        - [16.77, 99.91]
        - [17.77, 99.95]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 1, 2, 13, 27, 28, 66-68 and 93-96; Gaia DR3 neighbours"
  - label: "Sectors 93-96"
    value: "no eclipse; 30-min scatter 0.29-0.37%, eclipses are 21-30% deep before dilution correction"
  - label: "Allowed period"
    value: "152.737-152.821 d, the only window between 145 and 160 d"
  - label: "Undiluted depths"
    value: "29-30% (2019) and 41% (2023)"
  - label: "Neighbour at 12 arcsec"
    value: "23% of the target flux in the TESS band (4.8% in the parent entry)"
  - label: "Mid-eclipse, Dec 2026"
    value: "2026-12-19 20:12 to 12-20 12:20 UTC; no data from that date checked"
---

## Findings

**Sectors 93-96 do not refute the period.** The parent entry left these four sectors open. I extracted them from the full-frame images together with the eight sectors already used. The search recovers both known eclipses and finds no other in good-quality data. Three other dips crossed the 8% threshold. Those in sectors 66 and 68 are entirely in quality-flagged frames, and the one in sector 94 (BTJD 3868.6-3869.3) occurs while scattered light raises the background about 100-fold.

**The period window is reproduced.** I fitted the shape of each eclipse and tested every predicted repeat against the data. Between 145 and 160 d, only 152.737-152.821 d survives (parent: 152.735-152.823 d).

**The window depends on two data gaps, not one.** Repeats of the 2023 eclipse must fall in the sector 1 gap (BTJD 1338.5-1339.7), and repeats of the 2019 eclipse in the sector 2 gap (BTJD 1367.1-1368.6). Only 10.7% of the Gaia DR4 period distribution (152.953 +/- 0.242 d) and 4.8% of the DR3 one lies in the window. That is not a contradiction, but it is a reason to keep the word candidate until a third eclipse is seen.

**One number in the parent entry needs a correction.** It cites a contamination ratio of 0.048 for all neighbours together. That is the TIC value, but Gaia DR3 4633052007552687872 alone, 12.0 arcsec away, gives 23% of the target's TESS-band flux from Gaia colours, and 21% from TIC magnitudes (15.49 against 13.79). The SPOC and TESS-SPOC headers agree: CROWDSAP is 0.74-0.78 in sectors 13 and 68. The published 27% and 41% depths still stand, because those light curves are already corrected for crowding. My scene model gives 29-30% and 41%.

**The dips are on the red dwarf.** Their positions are within 0.13 pixel of the target in both sectors. The neighbour is 0.5-0.6 pixel away.

## What remains open

The December 2026 eclipse window has passed, but I had no data covering it. Photometry from 2026-12-19/20 would settle the period. The next window is 2027-01-16/18.
