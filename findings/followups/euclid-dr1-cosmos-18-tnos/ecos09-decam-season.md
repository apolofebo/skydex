---
parent: euclid-dr1-cosmos-18-tnos
id: ecos09-decam-season
title: DECam images suggest a possible third observing season for trans-Neptunian candidate ECOS09
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: A path selected using 73 DECam images also shows a signal in 119 images set aside for testing. None of 308 shifted paths scored as highly in the combined test. The link to the 2016 Subaru track remains provisional.
evidence:
- label: DECam evidence
  value: 192 exposures on 56 nights across two observing seasons
- label: Fixed prediction
  value: 24 of 32 test nights contribute positive signal
- label: Search controls
  value: 4 of 10,000 night-randomized maxima as high
- label: Next test
  value: 34 predicted Subaru frames on 13 earlier nights
images:
  cutout: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-decam-season/sky.webp
  cutout_label: DECam response after aligning on the candidate trajectory. Gold marks stay fixed at the prediction in the search, earlier check, later check and combined stack. These are filtered telescope images. Masked contaminants can appear as rings. North is up and east is left.
  crosshair: false
  figure: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-decam-season/controls.webp
  figure_caption: The adjusted path outperforms the original in two tests on disjoint nights. Each randomized search shifts all frames together within a night. The histogram shows the largest score among 313 trajectories in each draw.
reproduce:
  command: python3 -B findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/replay.py
  data_inputs: CTIO DECam InstCal images, Gaia DR3, Legacy DR10, Subaru SMOKA metadata, Euclid and MPC astrometry, Giorgi S5 detector labels and DE440s. Offline replay uses Python, NumPy, SciPy, pandas, Astropy and requests.
  files:
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/README.md
    label: Scope, measurement choices, data sources, caveats and full rebuild instructions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/apertures.py
    label: Circular-aperture check on the same registered pixels
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/apertures.csv
    label: Per-image circular-aperture responses on the selected and shifted tracks
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/replay.py
    label: Offline replay of grid maxima, controls, checks and detector predictions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/forecast_plan.txt
    label: Local analysis note on the frozen trajectory and data splits
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/checks.csv
    label: Candidate, nominal and static-background checks by season
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/nights.csv
    label: Nightly contributions to the exploratory peak
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/controls.csv
    label: Translated offsets and maximum response over all trials
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/nightmax.csv
    label: Maxima of 10,000 night-randomized searches
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/robust.csv
    label: Alternate weights and cuts, data splits and leave-one-night-out scores
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/injections.csv
    label: Conditional brightness and recovery checks
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/solutions.csv
    label: Original and candidate trajectories with fit costs
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/forecast.csv
    label: Cerro Tololo, Subaru and geocentric predictions for 2026–27
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/subaru.csv
    label: Subaru exposure times, detector candidates and two sky predictions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/files.csv
    label: NOIRLab image access, hashes and measurement status
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/frames.csv
    label: DECam measurements, weights, masks and sample labels
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/prior.csv
    label: Overlap with the earlier infrared follow-up
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/static.csv
    label: Legacy DR10 background controls and crop hashes
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/maps.csv
    label: Aligned angular response maps used by the animation
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/scores.csv
    label: Scores for all 313 trial trajectories
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/positions.csv
    label: Euclid and Subaru input astrometry and observer positions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/fits.csv
    label: Earlier 31-position fit and alternative historical fits
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/axes.csv
    label: Two directions in orbital state space used by the search
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/covariance.csv
    label: Covariance of the earlier joint orbit
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/exact.csv
    label: Exact dynamical predictions and linearization errors
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/trk.csv
    label: Projection of orbit uncertainty onto DECam image epochs
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/planets.csv
    label: Planetary interpolation samples from the earlier fit
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/obscodes.txt
    label: MPC observer geometry for CTIO and Subaru
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/hscentries.csv
    label: SMOKA pointing matches to the approximate sky path
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/shots.csv
    label: Subaru raw header timing and exposure geometry
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/rawcheck.csv
    label: Individual detector header checks
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/detectors.csv
    label: Raw geometry of the HSC focal plane
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/hsc-anchors.csv
    label: Giorgi table S5 detector tags matched to SMOKA centers
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/rebuild.py
    label: Rebuild scores and images from public CCD data
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/measure.py
    label: Flux response maps at the initial prediction
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/psf.py
    label: Gaia alignment and empirical stellar image templates
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/scan.py
    label: Trajectory sampling, masks and weighted response
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/tests.py
    label: Grid search and randomized control implementation
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/grid.py
    label: Fixed-path tests and injected signal responses
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/robust.py
    label: Sensitivity and split tests
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/stationary.py
    label: Independent stationary source check
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/map.py
    label: Register and combine DECam response images
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/art.py
    label: Render both figures
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/orbit.py
    label: Recover the two uncertainty directions and integrate the candidate
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/arc.py
    label: Dynamics and residuals of the original fit
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/eph.py
    label: Earth and observer geometry with light time
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/where.py
    label: Historical Subaru detector and pointing predictions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/hscmodel.py
    label: Fit and test the HSC detector mapping
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/stars0.csv
    label: Gaia DR3 reference stars, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/stars1.csv
    label: Gaia DR3 reference stars, part 2
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/nominal0.csv
    label: Fixed nominal-track measurements and translated controls, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/nominal1.csv
    label: Fixed nominal-track measurements and translated controls, part 2
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/candidate0.csv
    label: Fixed candidate measurements and translated controls, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/candidate1.csv
    label: Fixed candidate measurements and translated controls, part 2
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/response0.csv
    label: Trajectory-grid sums and translated searches, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-decam-season/response1.csv
    label: Trajectory-grid sums and translated searches, part 2
---

David Jiménez Alba identified ECOS09 in five days of Euclid images. [A proposed association with Subaru observations from 2016](https://skydex.org/euclid-dr1-cosmos-18-tnos/followups/ecos09-subaru-2016) predicts where to look years later. Our [infrared study](https://skydex.org/euclid-dr1-cosmos-18-tnos/followups/ecos09-infrared) found little evidence at the original prediction from Chile. Small differences in the orbit can move that prediction by several arcseconds.

## A different path through the same data

I searched 313 trajectories allowed by the working uncertainty model. One path aligned faint light in 73 DECam images from November 2025 to March 2026. The median displacement from the original prediction was 4.8″. **Twenty-two of 24 nights contributed positive signal.** The path costs an additional 3.40 in χ² against the original 31 positions.

I then froze the trajectory and tested it on two sets of images that had played no part in the search. The earlier images came from the same observing season as Euclid. The later images extended the Chilean coverage to June 2026.

| Images | Original path | Candidate |
|---|---:|---:|
| 73 used to choose the path | 0.86 | 4.97 |
| 93 from January–March 2025 | 1.51 | 3.96 |
| 26 from March 28–June 13, 2026 | −0.73 | 2.86 |
| 119 test images together | 1.39 | 4.71 |
| All 192 images | 1.80 | 6.51 |

Each value measures the signal relative to the scatter on nearby shifted tracks. In the combined 12″ map, the highest response lies 0.18″ from the prediction. No individual position here is suitable for reporting as astrometry.

In the early check 14 of 18 nights contributed positive signal. In the late check 10 of 14 did. Two of 308 shifted paths scored as highly in the late check. None did in the early check or the two combined. The brightest spot in the late image alone lies elsewhere in the field, so the test depends on using the position fixed in advance.

## How much could the search itself explain?

Of 10,000 searches with a different random shift each night, four produced a maximum at least as high as the exploratory result. Nearby controls overlap, and I chose processing cuts after inspecting some of the images. These comparisons cannot establish a global false-alarm probability or a Gaussian significance.

The 2025–26 subset covers 99 images on 38 nights. The earlier study measured 21 of those exposures. Restricting that season to 59 frames absent from the earlier downloads gives 4.98. Across both seasons, removing potential static contamination using Legacy DR10 leaves 171 images and a score of 7.71. A check that summed the light in circular apertures gave 2.75 in the later images. These are robustness checks on overlapping observations.

## Where to settle the question

The nine 2016 times match Subaru exposure midpoints within 0.427 seconds. A detector model selected the correct CCD on 883 of 884 held-out catalog measurements. It identifies **34 promising Subaru frames on 13 nights in 2017–19**. The two predictions differ by about 11″ in November 2018. The archive requires registration for the science images. I verified headers only.

A fresh observation could also distinguish the paths. At 06:00 UTC on December 26, 2026 the two predictions from Cerro Tololo differ by 10.97″. The attached tables give both positions and the candidate’s rate of motion. The evidence supports a candidate third season. The identity of the 2016 source remains open.

Credit goes to [David Jiménez Alba](https://doi.org/10.5281/zenodo.25100526) for ECOS09, the original H364715 reporters, the Subaru and DECam observers, and the survey teams listed in the README.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Identified the instrument, the candidate and the images used to test the proposed path.
