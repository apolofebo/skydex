---
parent: tic-7586789
id: independent-reduction-secondary-limit
title: "Depth confirmed by a separate reduction, and no star: a TRAPPIST-1-like companion would cause a 9,800 ppm eclipse"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "A separate pixel reduction gives a depth of 39,400 +/- 640 ppm, matching the published radius. No secondary eclipse deeper than 2,100-2,900 ppm exists at any phase tested. A star like TRAPPIST-1 would cause 9,800 ppm, so the companion is a planet or brown dwarf."
reproduce:
  command: cd findings/followups/tic-7586789/code/independent-reduction-secondary-limit && python3 audit.py
  files:
    - path: findings/followups/tic-7586789/code/independent-reduction-secondary-limit/audit.py
      label: "Depth, odd/even, secondary scan, injections"
    - path: findings/followups/tic-7586789/code/independent-reduction-secondary-limit/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-7586789/code/independent-reduction-secondary-limit/phase_scan.csv
      label: "Box depth at each orbital phase"
    - path: findings/followups/tic-7586789/code/independent-reduction-secondary-limit/results.json
      label: "All quoted numbers"
  data_inputs: "TESScut cutouts (MAST) for 6 sectors; Gaia DR3 sources within 3 arcmin; TIC magnitudes"
plot:
  mode: scatter
  x_label: "Orbital phase of the box"
  y_label: "Dip depth (ppm)"
  series:
    - label: "Measured depth at each phase"
      color: "#1d4ed8"
      style: points
      points:
        - [0.08, -216.0]
        - [0.09, -290.0]
        - [0.1, -859.0]
        - [0.11, -767.0]
        - [0.12, -370.0]
        - [0.13, -668.0]
        - [0.14, -256.0]
        - [0.15, -526.0]
        - [0.16, -96.0]
        - [0.17, -232.0]
        - [0.18, -206.0]
        - [0.19, -514.0]
        - [0.2, -996.0]
        - [0.21, -457.0]
        - [0.22, 221.0]
        - [0.23, 194.0]
        - [0.24, -191.0]
        - [0.25, -571.0]
        - [0.26, 409.0]
        - [0.27, -89.0]
        - [0.28, -27.0]
        - [0.29, 250.0]
        - [0.3, 395.0]
        - [0.31, 349.0]
        - [0.32, 289.0]
        - [0.33, 93.0]
        - [0.34, -93.0]
        - [0.35, 247.0]
        - [0.36, -67.0]
        - [0.37, 446.0]
        - [0.38, 460.0]
        - [0.39, 32.0]
        - [0.4, 48.0]
        - [0.41, 653.0]
        - [0.42, 938.0]
        - [0.43, 500.0]
        - [0.44, 388.0]
        - [0.45, 698.0]
        - [0.46, -125.0]
        - [0.47, -614.0]
        - [0.48, -775.0]
        - [0.49, -266.0]
        - [0.5, -205.0]
        - [0.51, 42.0]
        - [0.52, -320.0]
        - [0.53, -667.0]
        - [0.54, -802.0]
        - [0.55, -803.0]
        - [0.56, -912.0]
        - [0.57, -152.0]
        - [0.58, -64.0]
        - [0.59, -514.0]
        - [0.6, -281.0]
        - [0.61, 47.0]
        - [0.62, 293.0]
        - [0.63, 32.0]
        - [0.64, 292.0]
        - [0.65, -27.0]
        - [0.66, -283.0]
        - [0.67, -724.0]
        - [0.68, -22.0]
        - [0.69, -407.0]
        - [0.7, 114.0]
        - [0.71, 847.0]
        - [0.72, 682.0]
        - [0.73, -18.0]
        - [0.74, 406.0]
        - [0.75, 558.0]
        - [0.76, 426.0]
        - [0.77, 74.0]
        - [0.78, 8.0]
        - [0.79, 339.0]
        - [0.8, 220.0]
        - [0.81, 438.0]
        - [0.82, 565.0]
        - [0.83, -45.0]
        - [0.84, -168.0]
        - [0.85, -135.0]
        - [0.86, -51.0]
        - [0.87, -501.0]
        - [0.88, -722.0]
        - [0.89, -417.0]
        - [0.9, 236.0]
        - [0.91, 241.0]
        - [0.92, 415.0]
    - label: "Expected for a TRAPPIST-1-like star"
      color: "#b91c1c"
      style: line
      points:
        - [0.08, 9810]
        - [0.92, 9810]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 4, 5, 31, 32, 106 and 107 (62-64 transits)"
  - label: "Depth"
    value: "39,392 +/- 640 ppm (PSF); 38,458 +/- 691 ppm (aperture), corrected for Gaia neighbours"
  - label: "Odd / even"
    value: "40,695 +/- 810 / 38,270 +/- 936 ppm (2.0 sigma; 1.4-1.7 sigma in apertures)"
  - label: "Secondary at phase 0.5"
    value: "-205 +/- 479 ppm"
  - label: "3 sigma limit, phases 0.08-0.92"
    value: "2,080-2,940 ppm; companion fainter than TESS absolute magnitude 14.7"
  - label: "Eclipse of a TRAPPIST-1-like star"
    value: "9,810 ppm expected; injected copies recovered at 99%"
---

## Findings

**The depth holds.** The parent entry asked for a separate reduction of the full-frame images. A PSF fit with a Gaia model of the field gives 39,392 +/- 640 ppm, and an aperture gives 38,458 +/- 691 ppm, both corrected for neighbours. The published 36,980 +/- 1,750 ppm is before that correction; adding the 7% quoted there gives about 39,600 ppm. The 9.5 Earth-radius size stands for the adopted star.

**The companion is not a star.** This follows from the missing secondary eclipse, and the parent entry does not draw this conclusion. A companion that passes fully behind the star takes all of its own light away, whatever its size. The host is faint, with a TESS absolute magnitude of 8.36, so even the smallest stars would be noticed. TRAPPIST-1 (0.09 solar masses, absolute magnitude 13.38) in this orbit would cause a dip of 9,810 ppm. I searched every phase from 0.08 to 0.92. The deepest feature is 700-1,200 ppm, and the 3 sigma limit is 2,080-2,940 ppm. Injected copies of the expected dip come back at 99% of their depth.

**In terms of brightness**, the companion must be fainter than TESS absolute magnitude 14.7. TRAPPIST-1 is 1.3 mag brighter than that. This leaves a giant planet or a brown dwarf, and it cannot tell them apart.

**Odd and even transits.** The PSF photometry shows a 2.0 sigma difference (1.4-1.7 sigma in apertures). The parent entry found 0.8 sigma. I do not regard this as evidence for a binary, but it should be checked again when new sectors arrive.

## Caveats

- The argument needs a secondary eclipse to occur. At impact parameter 0.35 it does, unless the orbit is strongly eccentric, which is unlikely at 2.26 d.
- It assumes that the transit is on the red dwarf itself. An eclipsing pair hidden in unresolved light is not tested here.
- Phases within 0.08 of the transit were not searched.
- Radial velocities are still needed for the mass.
