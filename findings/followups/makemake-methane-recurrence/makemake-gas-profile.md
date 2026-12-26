---
parent: makemake-methane-recurrence
id: makemake-gas-profile
title: Makemake’s methane feature is more concentrated than a simple outflow model predicts
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: 2026-12-25
summary: In 15 Webb pointings, 60% of the 3.313 µm excess within 15,200 km of Makemake falls inside 5,700 km. A steady spherical outflow gives 33% with the observed blur. A compact plume or a bound atmosphere could both contribute.
images:
  cutout: findings/followups/makemake-methane-recurrence/assets/makemake-gas-profile/core.webp
  cutout_label: Measured light at left and a simulated outflow at right, scaled to the same signal inside the outer circle. The four-visit average is followed by each visit.
  figure: findings/followups/makemake-methane-recurrence/assets/makemake-gas-profile/growth.webp
  figure_caption: The observed feature lies closer to the centre than the extended gas model predicts. The lower plot compares the same two apertures on each date.
  crosshair: false
evidence:
  - label: Central share of the 3.313 µm excess
    value: 60.1% overall and 56.5–63.7% when omitting one visit at a time
  - label: Steady spherical outflow
    value: 45.3% before blurring, 39.3% with idealized diffraction and 32.9% with the measured continuum as a blur estimate
  - label: Two date groups
    value: 53.1% on February 3–4 and 69.1% on February 6 and June 10 combined
  - label: Separate analysis of pointing differences
    value: A compact component of 2.05 µJy remains after fitting an extended outflow and a source at the predicted moon position.
reproduce:
  command: python3 -B findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/replay.py
  data_inputs: Public Webb NIRSpec IFU program 9453. NumPy and pandas suffice for the bundled measurements. The README covers archive reconstruction.
  files:
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/README.md
      label: Physics of the outflow model, selection history, tests and limitations
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/plan.txt
      label: Pilot and validation split
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/input.csv
      label: Nineteen single-exposure products, background associations and hashes
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/groups.csv
      label: Methane group centres from the parent HITRAN analysis
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/distance.csv
      label: Webb-to-Makemake vectors and predicted moon offsets
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/profiles.csv
      label: Cumulative aperture measurements and brightness model predictions
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/pointings.csv
      label: Per-pointing centroids, missing samples and clipping rates
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/shifts.csv
      label: Shifted wavelengths and injected broad and compact emission
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/differential.csv
      label: Compact and outflow fits to differences between pointings
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/maps.csv
      label: Measured excess and spatial templates on original grids
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/replay.py
      label: Offline checks of the cutouts, growth curves and control ranks
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/planes.py
      label: MAST retrieval and SHA-256 checks
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/geometry.py
      label: Apertures, projected outflow, empirical blur and circular pupil
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/spectrum.py
      label: Fixed-wavelength filters
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/measure.py
      label: Extract profiles and perform spatial injections
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/differential.py
      label: Remove fixed field structure and fit alternative emission shapes
    - path: findings/followups/makemake-methane-recurrence/code/makemake-gas-profile/figures.py
      label: Draw the Webb comparison and aperture curves
---

## How close to Makemake is the light?

[Protopapa et al.](https://doi.org/10.3847/2041-8213/adfe63) identified methane fluorescence in Webb’s 2023 observations. A thin atmosphere and escaping gas could both explain it. I used 15 individual pointings from [their 2026 program](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9453/) to test one prediction of a long-lived, steady outflow.

In a steady flow extending well beyond 1″, with gas spreading evenly in every direction at constant speed, the number of molecules per unit volume falls with the square of distance. If each molecule emits equally and the gas is transparent, the image brightness falls in inverse proportion to projected distance. This predicts how much light should appear in a small central circle.

I measured the excess at 3.31283 µm above the nearby spectrum within radii of 0.15″ and 0.40″. These correspond to about 5,700 and 15,200 km at Webb’s distance. After the same background correction, the outflow predicts that 45.3% of the larger circle’s signal falls inside the smaller circle before blurring. Using Makemake’s continuum image to estimate the blur gives 32.9%.

**Webb shows 60.1%.** Averaging within each visit and then across visits gives 1.395 µJy in the inner aperture and 2.321 µJy in the outer one. Fourteen of 15 pointings exceed the ideal 45.3% prediction. The mean over nine other methane groups also favours a central source.

## Checks against false concentration

I developed the aperture test on February 3–4 and applied it to February 6 and June 10. The second pair had a 69.1% central share. The earlier [sky analysis](https://skydex.org/makemake-methane-recurrence#followup-makemake-sky-test) had already examined these observations. This is an internal check.

I also injected an artificial outflow at 162 shifted wavelengths. The measured inner excess over the blurred model was 0.631 µJy, compared with a maximum of 0.480 µJy for injections matched to the outer signal. The real feature also exceeded the injections in each date pair separately. These controls overlap. Their ranks cannot give an independent detection probability.

Finally I subtracted the average image across the telescope pointings in each visit to remove fixed background structure. Even after fitting an extended outflow and light at [the predicted moon position](https://skydex.org/makemake-mk2-orbit), a compact component of 2.05 µJy remains at Makemake. The largest compact coefficient at the shifted wavelengths was 0.99 µJy. This check bypasses the approximate sky restoration used in the aperture analysis.

## What remains open

The central share falls to 54.2% with the original pipeline background subtraction and to 49.6% with the widest spectral window tested. The dates share calibration and individual pointings are noisy. I cannot infer a change between dates. The data disfavor an extended steady outflow as the sole source of this feature. A compact plume, a short-lived flow, a bound atmosphere or a mixture with a faint halo remain possible.

NASA, ESA, CSA and STScI provided the Webb data. The analysis reuses the parent observations. Literature coverage was incomplete and I make no priority claim.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
