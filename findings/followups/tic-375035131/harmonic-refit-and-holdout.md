---
parent: tic-375035131
id: harmonic-refit-and-holdout
title: "The 3.96-day dip survives a separate starspot removal and a blind period search, but early timing alone does not predict the later dips"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "A different starspot removal on the 41 two-minute sectors gives 930-1,070 ppm (6.7-7.6 sigma), and 3.962 d is the strongest period in a blind scan. Timing from sectors 1-39 alone does not recover the dip in sectors 62-98. A binary at 7.92 d is still allowed."
reproduce:
  command: cd findings/followups/tic-375035131/code/harmonic-refit-and-holdout && python3 run.py && python3 controls.py && python3 hold.py && python3 extra.py
  files:
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/photometry.py
      label: "Download, flare mask, local harmonic fit"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/run.py
      label: "Step 1: depth at every trial time"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/controls.py
      label: "Step 2: random ephemerides, seasons, odd/even, injections"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/hold.py
      label: "Step 3: hold-out tests and blind period scan"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/extra.py
      label: "Step 4: timing check on the failed hold-out; plotted profile"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/controls.json
      label: "Results of step 2"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/hold.json
      label: "Results of step 3"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/extra.json
      label: "Results of step 4"
    - path: findings/followups/tic-375035131/code/harmonic-refit-and-holdout/profile.csv
      label: "Plotted points"
  data_inputs: "MAST TESS SPOC 2-minute light curves, 41 sectors"
plot:
  mode: scatter
  x_label: "Hours from the predicted transit"
  y_label: "Fitted dip depth at that time (ppm)"
  series:
    - label: "Fitted depth, all sectors (error about 130 ppm)"
      color: "#1d4ed8"
      style: points
      points:
        - [-12.0, -1]
        - [-11.52, 57]
        - [-11.04, 124]
        - [-10.56, 224]
        - [-10.08, 108]
        - [-9.6, 125]
        - [-9.12, 60]
        - [-8.64, -7]
        - [-8.16, -76]
        - [-7.68, -183]
        - [-7.2, -302]
        - [-6.72, -403]
        - [-6.24, -437]
        - [-5.76, -343]
        - [-5.28, -245]
        - [-4.8, -185]
        - [-4.32, -162]
        - [-3.84, -196]
        - [-3.36, -298]
        - [-2.88, -491]
        - [-2.4, -605]
        - [-1.92, -333]
        - [-1.44, -41]
        - [-0.96, 365]
        - [-0.48, 800]
        - [0.0, 979]
        - [0.48, 861]
        - [0.96, 509]
        - [1.44, 1]
        - [1.92, -179]
        - [2.4, -206]
        - [2.88, -163]
        - [3.36, -118]
        - [3.84, 3]
        - [4.32, 39]
        - [4.8, -110]
        - [5.28, -139]
        - [5.76, -215]
        - [6.24, -307]
        - [6.72, -173]
        - [7.2, -58]
        - [7.68, -90]
        - [8.16, 152]
        - [8.64, 199]
        - [9.12, 234]
        - [9.6, 65]
        - [10.08, 71]
        - [10.56, -145]
        - [11.04, -280]
        - [11.52, -172]
        - [12.0, -90]
evidence:
  - label: "Data checked"
    value: "SPOC 2-minute light curves, all 41 sectors (1-98); full-frame pixels of sectors 61 and 88"
  - label: "Depth"
    value: "927-1,068 ppm in four versions of the spot model, 6.7-7.6 times the control scatter"
  - label: "Control"
    value: "0 of about 3,900 random ephemerides are as deep, in each version"
  - label: "Blind scan, 1-15 d"
    value: "3.9621 d is the highest peak (8.1); the best unrelated period reaches 5.6"
  - label: "Hold-out"
    value: "found in S87-98 from S1-69 timing (2.2-3.8 sigma) and in S1-13 from S27-98 (1.9-4.3); not in S62-98 from S1-39 (0.4-1.8)"
  - label: "Odd / even transits"
    value: "odd minus even: +43 to -424 ppm (0.1-1.7 sigma)"
---

## Findings

**The dip does not depend on the author's filter.** The star rotates every 0.928 d, so removing its spots can create or hide a shallow dip. I did not use a sliding filter. Around each possible transit time I fitted the rotation and its harmonics, a slow trend and a box together, so the spot model cannot absorb the dip unnoticed. An 1,100 ppm dip injected at four other phases is recovered at 1,064-1,074 ppm.

| Spot model (window, harmonics) | Depth | Control scatter | Significance | Odd minus even |
|---|---|---|---|---|
| +/- 1.0 d, 4 | 979 ppm | 128 ppm | 7.6 | -249 +/- 255 ppm |
| +/- 1.0 d, 6 | 929 ppm | 138 ppm | 6.7 | -394 +/- 276 ppm |
| +/- 0.7 d, 3 | 1,068 ppm | 149 ppm | 7.2 | +43 +/- 299 ppm |
| +/- 1.5 d, 6 | 927 ppm | 125 ppm | 7.4 | -424 +/- 248 ppm |

The parent gives 1,091 +/- 125 ppm. The dip is positive at 2.5 sigma or more in each of the four observing seasons in every version. The control is about 3,900 random periods and phases between 3.6 and 4.4 d.

**A blind scan finds the same period.** I scanned 1-15 d without using the published period, although one phase bin edge was aligned with the published transit time. The highest peak is 3.9621 d at 8.1 (white-noise units), followed by its half, double and triple. The best unrelated period reaches 5.6. With six harmonics these values are 7.7 and 5.8.

**The hold-out tests are mixed.** The published ephemeris uses all sectors, so finding the dip in the later ones with it is partly circular. I refitted the timing on some sectors only and measured the depth in the others:

| Timing from | Tested on | Depth, four versions | Significance |
|---|---|---|---|
| S1-69 | S87-98 | 728-1,064 ppm | 2.2-3.8 |
| S27-98 | S1-13 | 485-911 ppm | 1.9-4.3 |
| S1-39 | S62-98 | 86-453 ppm | 0.4-1.8 |

The last row fails. Its best timing has drifted 51-83 minutes from the published one by the later sectors, as long as half the transit. With the published timing those same sectors give 980-1,260 ppm. That comparison is partly circular, because the published timing was fitted to them too. The simplest reading is that the early data give a slightly wrong time. There is still mild tension: sectors 1-39 prefer their own timing to the published one by delta chi-square 4.3-9.2 for two parameters. This agrees with the parent's own warning that refitted timings weaken the recurrence.

**Sectors 61 and 88 add nothing.** TESScut lists both and the parent does not use them. The star falls on pixels with no starlight in both.

## What remains weak

- The odd/even test does not settle the parent's main doubt. An eclipsing binary at 7.92 d with similar eclipses is still allowed. Even-numbered dips are deeper in three of four versions, but by at most 1.7 sigma.
- There is no dip at half an orbit (103-148 ppm, about 1 sigma). That limits a binary at 3.96 d and says nothing about one at 7.92 d.
- The parent's unexplained 1.261 d dip also appears here, at 335-444 ppm in each season with four harmonics, but it is not among the top peaks with six. I cannot tell its origin.
- I did not test which star the dip comes from. My light curves use the same SPOC apertures, so light from neighbours is included.
- These are the same TESS photons that the parent used.
