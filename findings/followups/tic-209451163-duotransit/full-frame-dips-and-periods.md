---
parent: tic-209451163-duotransit
id: full-frame-dips-and-periods
title: "Both dips are present in the full-frame images, and the same thirteen periods survive"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "Both dips are recovered from full-frame pixels at 1,230-1,560 and 1,390-1,490 ppm, somewhat shallower than published. The same thirteen periods survive. Two more, 63.96 and 29.91 d, are not excluded by my data. Two of four extractions are too noisy to test all periods."
reproduce:
  command: cd findings/followups/tic-209451163-duotransit/code/full-frame-dips-and-periods && python3 audit.py
  files:
    - path: findings/followups/tic-209451163-duotransit/code/full-frame-dips-and-periods/audit.py
      label: "Depths, controls, period test, dip positions"
    - path: findings/followups/tic-209451163-duotransit/code/full-frame-dips-and-periods/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-209451163-duotransit/code/full-frame-dips-and-periods/dips.csv
      label: "Half-hour light curve around each dip"
    - path: findings/followups/tic-209451163-duotransit/code/full-frame-dips-and-periods/results.json
      label: "All quoted numbers, with every period and time tested"
  data_inputs: "TESScut cutouts (MAST) for 8 sectors; Gaia DR3 sources within 3 arcmin"
plot:
  mode: scatter
  x_label: "Hours from mid-dip"
  y_label: "Flux change (ppm)"
  series:
    - label: "Sector 30 (2020)"
      color: "#1d4ed8"
      style: points
      points:
        - [-13.8, 488]
        - [-13.3, -36]
        - [-12.8, 606]
        - [-12.3, 62]
        - [-11.8, -416]
        - [-11.3, -559]
        - [-10.8, 314]
        - [-10.3, 353]
        - [-9.8, 623]
        - [-9.3, 208]
        - [-8.8, 309]
        - [-8.3, -93]
        - [-7.8, -388]
        - [-7.3, -526]
        - [-6.8, -339]
        - [-6.3, -721]
        - [-5.8, 258]
        - [-5.3, 811]
        - [-4.8, -114]
        - [-4.3, -542]
        - [-3.8, 129]
        - [-3.3, 34]
        - [-2.8, -115]
        - [-2.3, -679]
        - [-1.8, -1129]
        - [-1.3, -1837]
        - [-0.8, -2106]
        - [-0.3, -1710]
        - [0.2, -1396]
        - [0.7, -1442]
        - [1.2, -1465]
        - [1.7, -890]
        - [2.2, 18]
        - [2.7, 353]
        - [3.2, 140]
        - [3.7, -31]
        - [4.2, -422]
        - [4.7, -274]
        - [5.2, -49]
        - [5.7, -14]
        - [6.2, 307]
        - [6.7, 112]
        - [7.2, -329]
        - [7.7, 441]
        - [8.2, 127]
        - [8.7, 166]
        - [9.2, -763]
        - [9.7, 275]
        - [10.2, 34]
        - [10.7, -40]
        - [11.2, -129]
        - [11.7, 621]
        - [12.2, 319]
        - [12.7, 195]
        - [13.2, -109]
        - [13.7, -371]
    - label: "Sector 97 (2025)"
      color: "#b91c1c"
      style: points
      points:
        - [-13.76, 365]
        - [-13.26, -627]
        - [-12.76, 366]
        - [-12.26, 642]
        - [-11.76, 326]
        - [-11.26, -30]
        - [-10.76, -348]
        - [-10.26, 687]
        - [-9.76, -232]
        - [-9.26, -65]
        - [-8.76, -359]
        - [-8.26, 768]
        - [-7.76, 237]
        - [-7.26, -935]
        - [-6.76, -376]
        - [-6.26, -706]
        - [-5.76, -116]
        - [-5.26, -225]
        - [-4.76, -324]
        - [-4.26, -246]
        - [-3.76, 29]
        - [-3.26, -249]
        - [-2.76, -653]
        - [-2.26, -224]
        - [-1.76, -1644]
        - [-1.26, -1743]
        - [-0.76, -978]
        - [-0.26, -1152]
        - [0.24, -2160]
        - [0.74, -1605]
        - [1.24, -1656]
        - [1.74, -644]
        - [2.24, -33]
        - [2.74, -105]
        - [3.24, 790]
        - [3.74, 97]
        - [4.24, 751]
        - [4.74, 634]
        - [5.24, 242]
        - [5.74, 428]
        - [6.24, 708]
        - [6.74, -311]
        - [7.24, -122]
        - [7.74, -28]
        - [8.24, 85]
        - [8.74, -313]
        - [9.24, 259]
        - [9.74, 789]
        - [10.24, -1339]
        - [10.74, -860]
        - [11.24, 474]
        - [11.74, -139]
        - [12.24, 73]
        - [12.74, 121]
        - [13.24, -1224]
        - [13.74, 199]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 3, 4, 30, 31, 97, 105, 106 and 107"
  - label: "Depths"
    value: "S30 1,230-1,560 ppm; S97 1,390-1,490 ppm (four extractions; the finding gives 1,690)"
  - label: "Control"
    value: "dips this deep appear at 0-0.2% (S30) and 0.1-2.7% (S97) of other times"
  - label: "Surviving periods"
    value: "all 13 published; also 63.96 d (no usable data here) and 29.91 d (2.4-2.5 sigma)"
  - label: "Weakest exclusions above 60 d"
    value: "123.7 d (3.2-4.6 sigma) and 97.6 d (3.3-4.2 sigma), each from one predicted time"
  - label: "Position of the dips"
    value: "within 30 arcsec; formal offsets 14 and 11 arcsec in different directions"
---

## Findings

**Both dips are in the full-frame images.** The parent entry measured them in SPOC 2-minute light curves. I extracted the star from the full-frame pixels in four ways and fitted a 5.1-hour box with a cubic baseline and a background term.

| Extraction | Sector 30 | Sector 97 | Other times as deep (S30, S97) |
|---|---|---|---|
| PSF | 1,492 ppm | 1,467 ppm | 0.2%, 2.7% |
| 1.0 px aperture | 1,565 ppm | 1,396 ppm | 0%, 2.6% |
| 1.6 px aperture | 1,279 ppm | 1,390 ppm | 0%, 1.3% |
| 2.3 px aperture | 1,231 ppm | 1,486 ppm | 0%, 0.1% |

The depths are 7-27% below the published mean of 1,690 ppm. My box fit does not model the ingress, and the cubic baseline can absorb part of a dip, so this is not evidence of a problem. The planet would be slightly smaller. The last column is a one-star rate. It does not allow for the search of 3,964 stars, so it is not a false-alarm probability for the discovery.

**The same periods survive.** I tested all 62 periods from 29.9 to 1,854.7 d that connect the two dips. The predicted depth was my own shallower value, and the error was the scatter at other times in each sector. The 1.6 and 2.3 px apertures agree with each other:

- All 13 published periods survive. None of them has a third predicted time in usable data.
- 63.96 d also survives here, because both predicted times fall in data I do not use. The parent excludes it at 4.1 sigma from quality-flagged sector 106 frames. I have not checked that step.
- 29.91 d is excluded at only 2.4-2.5 sigma. The parent rules it out.
- Every other period is excluded at 3.2 sigma or more (1.6 px) and 3.8 sigma or more (2.3 px).

The PSF and 1.0 px extractions have two to three times more scatter in several sectors. With them, many short periods and some long ones, such as 309.1 d, are left at 1-3 sigma. The period list therefore depends on having low-noise photometry.

**The thinnest exclusions.** Among periods longer than 60 d, four are removed by a single predicted time at modest significance (1.6 and 2.3 px apertures):

| Period | Predicted time (BTJD) | Sector | Significance |
|---|---|---|---|
| 123.65 d | 4226.77 | 105 | 3.2, 4.6 sigma |
| 97.62 d | 4272.33 | 107 | 3.3, 4.2 sigma |
| 309.12 d | 4288.59 | 107 | 3.6, 4.4 sigma |
| 154.56 d | 4288.59 | 107 | 3.6, 4.4 sigma |

In those sectors, up to about 1% of other times have a fluctuation large enough to hide a dip. These periods are worth keeping in mind if a third dip appears at an unexpected time.

**Position.** Fits to the difference images put the dip 14 arcsec from the star in sector 30 and 11 arcsec in sector 97, in nearly opposite directions. The star's own position is formally worse by delta chi-square 11.6 and 7.6. Offsets that disagree point to pixel systematics and not to another star. Positions more than 30 arcsec away are worse by at least 55 and 106. The nearest Gaia star brighter than G = 19.5 is 39 arcsec away and 7.4 magnitudes fainter, so even a total eclipse of it could give only about 1,100 ppm.

## What remains weak

- These are the same TESS photons as in the parent entry. This checks the reduction and is not a new observation.
- Two dips do not prove a planet. The star is active, and I did not test the parent's remark that a downward step fits the sector 30 dip almost as well as a transit.
- An unresolved companion star is not tested.
