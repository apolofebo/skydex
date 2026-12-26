---
parent: tic-466169044-01
id: secondary-eclipse-limit
title: "No secondary eclipse: a companion as bright as TRAPPIST-1 is disfavoured, but fainter stars and brown dwarfs remain"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "TESS pixels show no second dip at half orbit: 436 +/- 1,074 ppm in the cleanest aperture. A companion as bright as TRAPPIST-1 would give 6,170 ppm, excluded at 5.3 sigma there but only 1.9 sigma in the widest aperture. Fainter objects are still possible."
reproduce:
  command: cd findings/followups/tic-466169044-01/code/secondary-eclipse-limit && python3 audit.py
  files:
    - path: findings/followups/tic-466169044-01/code/secondary-eclipse-limit/audit.py
      label: "Secondary-eclipse search, phase scan, injections"
    - path: findings/followups/tic-466169044-01/code/secondary-eclipse-limit/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-466169044-01/code/secondary-eclipse-limit/phase_scan.csv
      label: "Fitted depth at each orbital phase, 1.0 px aperture"
    - path: findings/followups/tic-466169044-01/code/secondary-eclipse-limit/results.json
      label: "All quoted numbers"
  data_inputs: "TESScut cutouts (MAST) for 8 sectors; Gaia DR3 sources within 3 arcmin"
plot:
  mode: scatter
  x_label: "Orbital phase (0 = transit)"
  y_label: "Fitted dip depth (ppm)"
  series:
    - label: "Measured depth (error about 1,100 ppm)"
      color: "#1d4ed8"
      style: points
      points:
        - [0.025, -258]
        - [0.045, 1829]
        - [0.065, -1279]
        - [0.085, -64]
        - [0.105, -998]
        - [0.125, 131]
        - [0.145, -414]
        - [0.165, -822]
        - [0.185, -368]
        - [0.205, -123]
        - [0.225, -2208]
        - [0.245, -286]
        - [0.265, -588]
        - [0.285, -1565]
        - [0.305, 177]
        - [0.325, -180]
        - [0.345, 932]
        - [0.365, -1343]
        - [0.385, -494]
        - [0.405, -1978]
        - [0.425, -490]
        - [0.445, 241]
        - [0.465, 2393]
        - [0.485, -1850]
        - [0.505, -1431]
        - [0.525, 711]
        - [0.545, 570]
        - [0.565, -1008]
        - [0.585, 1043]
        - [0.605, -225]
        - [0.625, 1487]
        - [0.645, -988]
        - [0.665, 84]
        - [0.685, 988]
        - [0.705, 251]
        - [0.725, -860]
        - [0.745, 903]
        - [0.765, -1491]
        - [0.785, 114]
        - [0.805, -2395]
        - [0.825, 2600]
        - [0.845, -1249]
        - [0.865, -67]
        - [0.885, -2093]
        - [0.905, 363]
        - [0.925, -1320]
        - [0.945, -132]
        - [0.965, -149]
    - label: "Expected for a TRAPPIST-1-like star"
      color: "#b91c1c"
      style: line
      points:
        - [0.025, 6168]
        - [0.975, 6168]
evidence:
  - label: "Data checked"
    value: "TESS full-frame pixels, sectors 13, 27, 67, 94 and 101-104; 16 half-orbit times"
  - label: "Dip at half orbit"
    value: "436 +/- 1,074 ppm (1.0 px aperture); 557 +/- 1,345 (1.5 px); 2,636 +/- 1,883 (2.0 px)"
  - label: "Expected for a star like TRAPPIST-1"
    value: "6,170 ppm in the TESS band (absolute magnitude 13.38 against 7.86 for the host)"
  - label: "Exclusion at half orbit"
    value: "5.3, 4.2 and 1.9 sigma in the three apertures"
  - label: "Other phases (eccentric orbit)"
    value: "excluded above 3 sigma at 100%, 93% and 61% of phases 0.025-0.975"
  - label: "Control"
    value: "an injected 6,170 ppm eclipse is recovered at full depth"
---

## Findings

**The question.** The parent entry could not exclude a very small star as the transiting object, because its limit on a dip at half an orbit was too weak. A star of Jupiter's size still shines. When it passes behind the red dwarf, the total light should drop. A planet this cool (about 477 K) would give no measurable drop.

**The size of the expected drop.** I used TRAPPIST-1, a star of about 0.09 solar masses, as the comparison. Its absolute TESS magnitude is 13.38 and the host's is 7.86, so its light would be 6,170 ppm of the host's.

**No drop is seen.** The field is crowded and my absolute flux scale was unreliable there. I therefore measured each candidate dip in the same pixels as the transits and scaled it to the parent's 54.3 ppt depth, which cancels the neighbours' light. The scale rests on 16 transits, two in each sector.

| Aperture radius | Dip at half orbit | TRAPPIST-1-like star | 3-sigma limit | Phases excluded above 3 sigma |
|---|---|---|---|---|
| 1.0 px | 436 +/- 1,074 ppm | excluded at 5.3 sigma | 3,660 ppm | 100% |
| 1.5 px | 557 +/- 1,345 ppm | excluded at 4.2 sigma | 4,590 ppm | 93% |
| 2.0 px | 2,636 +/- 1,883 ppm | excluded at 1.9 sigma | 8,280 ppm | 61% |

The errors are the scatter of the same measurement at other times in each sector. The wider apertures collect more light from neighbours and are noisier. The last column scans the whole orbit, because an eccentric orbit moves the second dip away from phase 0.5. No phase shows a dip above 2.8 sigma in any aperture.

## What this does and does not show

- It disfavours a companion as bright as TRAPPIST-1. The strength of that depends on the aperture, and the smallest one gives the best case.
- It does not show that the object is a planet. The tightest limit corresponds to an absolute TESS magnitude of about 13.95. The very faintest stars and all but the youngest brown dwarfs are below it.
- On an eccentric orbit the companion could miss the star at the far side and give no second dip.
- The depth scale is taken from the parent entry. An error in the 54.3 ppt depth would change these limits in proportion.
- These are the same TESS photons that the parent used, reduced separately. A few radial velocities remain the decisive test.
