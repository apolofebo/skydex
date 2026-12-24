---
parent: rubin-dp2-four-large-tnos
id: tess-han-candidate-6-dp2-u001
title: "Evidence linking TESS Candidate 6 to DP2-U001 and a possible 2010–2012 Pan-STARRS1 recovery"
kind: follow-up
author: "Ivan Martinez (@apolofebo)"
date: "2026-12-24"
summary: "The DP2-U001 orbit follows my reconstruction of Han et al.'s Candidate 6 within 8.1 arcsec in both TESS sectors. A DECam-only prediction also recovers a stacked signal in 20 earlier Pan-STARRS1 images."
evidence:
  - label: TESS Sectors 6 and 45
    value: "Median separations of 3.32 and 4.09 arcsec between two model tracks. These samples are correlated."
  - label: Archive check
    value: "15 positions over nine UTC dates, median separation 0.282 arcsec, maximum 0.387 arcsec after rounding up. Five exposures shared."
  - label: Pan-STARRS1
    value: "20 of 67 distinct pre-2013 exposures contributed. The score at the prediction exceeded all 3,140 shifted controls."
images:
  figure: findings/followups/rubin-dp2-four-large-tnos/assets/tess-han-candidate-6-dp2-u001/comparison.png
  figure_caption: "Left, model separation as viewed from TESS. Right, the filtered PS1 score map centered on the prediction from 14 DECam positions."
reproduce:
  command: python3 findings/followups/rubin-dp2-four-large-tnos/code/tess-han-candidate-6-dp2-u001/verify.py
  data_inputs: "Derived tables for the model and stack checks. The optional aperture test uses public PS1 DR2 warp cutouts."
  files:
    - path: findings/followups/rubin-dp2-four-large-tnos/code/tess-han-candidate-6-dp2-u001/verify.py
      label: Recompute summary statistics offline
    - path: findings/followups/rubin-dp2-four-large-tnos/code/tess-han-candidate-6-dp2-u001/track_offsets.csv
      label: Model offsets at 51 sample times per TESS sector
    - path: findings/followups/rubin-dp2-four-large-tnos/code/tess-han-candidate-6-dp2-u001/archive_check.csv
      label: Comparison to 15 published archive positions
    - path: findings/followups/rubin-dp2-four-large-tnos/code/tess-han-candidate-6-dp2-u001/ps1_inputs.csv
      label: Warp names, predicted coordinates, scores and weights
    - path: findings/followups/rubin-dp2-four-large-tnos/code/tess-han-candidate-6-dp2-u001/apertures.py
      label: Optional aperture test using PS1 FITS files
---

## Proposed identification

I propose that DP2-U001 (JWU001, AP3612) is **Candidate 6** in Table 3 of [Han et al. 2026](https://arxiv.org/abs/2611.18452). Han et al. reported the TESS candidate. Joshua Wolk, Will DePue and Luke Farritor published the Rubin identification and the orbital solution used here. Jean-François Gout and Gioele Cerati have reported follow-up work on this object. My contribution is the proposed link and an archival check. The original TESS team has yet to confirm this correspondence to me.

I started with an approximate position from Figure 3a and fit the moving signal in public TESS SPOC full-frame images. I compared that TESS-only solution with the [published barycentric elements](https://github.com/macrogrants/skydex/blob/06bb3e362e685036f48aee9c4ccde51d9e79ae03/findings/code/rubin-dp2-four-large-tnos/catalog.csv) propagated with a two-body model, light time and the TESS observer position. The maximum separation was 4.83 arcsec in Sector 6 and 8.01 arcsec in Sector 45. A TESS pixel spans about 21 arcsec. The point I read from the figure alone differs by about 21 arcsec at the adopted reference epoch.

I also compared my earlier ground-based orbit with the 15 published archive positions from 2013–2024. Five of those exposures contributed to that fit. My original fixed DECam test for Candidate 6 failed. I recovered the track during later exploratory work. The comparisons here cannot establish the reliability of the search pipeline on an unseen population.

## Earlier images

I fit six free state parameters to the 14 W84 positions in the [parent table](https://github.com/macrogrants/skydex/blob/06bb3e362e685036f48aee9c4ccde51d9e79ae03/findings/code/rubin-dp2-four-large-tnos/archival_astrometry.csv) using the Sun and four giant planets. The radial RMS was 0.068 arcsec. All PS1 positions were excluded from that fit. I evaluated the prediction at the mid-exposure time at Haleakala. I had previously inspected these fields with a different orbit, so this is a retrospective test.

Of 67 distinct exposures in the 2010–2012 inventory, 20 contributed on 11 UTC dates. Thirty were masked or outside usable pixels, 15 failed calibration or expected sensitivity cuts, and two lacked enough local controls. I sampled the existing PSF-filtered maps at the prediction, scaled each by the local median and MAD, clipped scores to ±7 and weighted by expected signal. The combined score was 9.56. Dropping each UTC date in turn gave a minimum of 8.58. No trial on a 2 arcsec grid shifted 10–64 arcsec reached 9.56. These correlated comparisons do not give a Gaussian significance. The strongest pixel in the 2011 map lies away from the prediction.

An alternative unweighted aperture measurement on the same selected images gave positive flux relative to controls in 19 of 20 exposures. None of 2,247 sufficiently covered shifted trials equalled its combined score. The 2011 aperture result alone was weak. **I am not reporting any single PS1 position or a formal extension of the astrometric arc.** Independent reductions of the earliest images and confirmation of the TESS identification would be especially helpful.

## Reproduction and credits

The verification script reproduces summary statistics from derived tables. It does not rerun the TESS search or the orbit fit. The optional aperture script accepts a directory of public [PS1 DR2](https://ps1images.stsci.edu/cgi-bin/ps1cutouts) warp FITS cutouts, named after the listed warp with a .fits suffix. Use native 0.25 arcsec pixels and include the full 64 arcsec control radius plus at least 3 arcsec. The coordinates in the table are calculated predictions. The list records the 20 contributing exposures. The aperture test uses a radius of 0.75 arcsec, a 1.75–2.75 arcsec sky annulus and at least 80% exposure coverage per trial.

Data and services include NASA TESS, SPOC and MAST, PS1 and STScI, the DECam programs credited in the parent report, NOIRLab, JPL Horizons and the MPC observatory list. I used Claude and Codex to assist with code, analysis and drafting. I welcome corrections and independent tests.
