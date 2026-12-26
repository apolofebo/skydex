---
parent: tic-333640020
id: pixel-check-and-unlisted-epochs
title: "The 15.2-day dip is recovered from full-frame pixels, and the five unlisted transit times are unusable, not missing"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "Full-frame pixels show the dip at 1,300 ppm (8.9 sigma in the best aperture, 5.0-7.1 in others). Five predicted transits are not in the published list: none has enough usable data to count against the period. The dip is within 20 arcsec of the star."
reproduce:
  command: cd findings/followups/tic-333640020/code/pixel-check-and-unlisted-epochs && python3 audit.py
  files:
    - path: findings/followups/tic-333640020/code/pixel-check-and-unlisted-epochs/audit.py
      label: "Depths, controls, unlisted epochs, dip position"
    - path: findings/followups/tic-333640020/code/pixel-check-and-unlisted-epochs/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-333640020/code/pixel-check-and-unlisted-epochs/results.json
      label: "All quoted numbers"
  data_inputs: "TESScut cutouts (MAST) for 6 sectors; Gaia DR3 sources within 3 arcmin"
plot:
  mode: scatter
  x_label: "Transit number (0 = BJD 2460048.0213)"
  y_label: "Depth (ppm)"
  series:
    - label: "Seven listed transits"
      color: "#1d4ed8"
      style: points
      points:
        - [-61, 1620, 269]
        - [-60, 998, 315]
        - [-38, 1953, 549]
        - [11, 932, 286]
        - [12, 1128, 227]
        - [59, 1827, 244]
        - [60, 842, 324]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 3, 30, 42, 43, 70 and 97"
  - label: "Depth of the seven transits"
    value: "1,302 +/- 146 ppm; 1,126-1,363 ppm in other extractions"
  - label: "Control"
    value: "0 of 20,000 sets of random times in the same sectors are as deep"
  - label: "Unlisted transit times"
    value: "S3 (two), S42, S43 and S97: none has enough usable data to test"
  - label: "Odd / even"
    value: "1,505 +/- 153 / 1,097 +/- 154 ppm (1.9 sigma, white-noise errors)"
  - label: "Position of the dip"
    value: "6.7 +/- 3.6 arcsec from the star; more than 20 arcsec excluded"
---

## Findings

**The dip is present in a separate reduction.** The parent entry uses mostly SPOC 2-minute light curves. I measured the seven transits from full-frame pixels, each against its own cubic baseline. The mean depth is 1,302 +/- 146 ppm in the best aperture (8.9 sigma). Other extractions give 1,126-1,363 ppm at 5.0-7.1 sigma. The errors come from the same fit at random times in the same sectors, and none of 20,000 random sets is as deep. The aperture was chosen after seeing all four results, so the lower figures are the safer guide. These are the same TESS photons, so this tests the reduction and is not a new observation.

**No transit is missing.** The ephemeris predicts five more transits during TESS sectors that cover this position, and the parent entry does not list them. I checked each one:

| Sector | BTJD | Status |
|---|---|---|
| 3 | 1391.04 | star not on usable pixels (no flux) |
| 3 | 1406.24 | star not on usable pixels (no flux) |
| 42 | 2455.16 | all frames flagged |
| 43 | 2485.56 | 35% of frames usable; 1,626 +/- 1,141 ppm |
| 97 | 3975.32 | strong scattered light as the data end; 372 +/- 974 ppm |

None can confirm or refute the period. The statement that all usable predicted transits were seen is correct.

**The dip is near the star.** The combined difference image places it 6.7 +/- 3.6 arcsec away. The target position is worse by delta chi-square 8.5, a mild offset for a star this bright. Every position more than 20 arcsec away is excluded (delta chi-square above 140), and the nearest Gaia star brighter than G = 19.5 is 55 arcsec away.

## What remains weak

- Odd transits are deeper than even ones by 1.9 sigma in the best aperture and 0.9-2.3 sigma in the others. The scatter between transits is larger than the white-noise errors (chi-square 12.7 for 6 degrees of freedom), so the true significance is lower. A binary at 30.4 d is not favoured by this, but it is not excluded.
- Transit 60 (sector 97) is not detected in the smallest aperture or in the PSF photometry (-272 +/- 458 and 272 +/- 406 ppm), but it is in the two larger apertures.
- An unresolved companion star is not tested here.
