---
parent: makemake-methane-recurrence
id: makemake-sky-test
title: A shared sky exposure explains a bright patch near Makemake
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: 2026-12-25
summary: In four June pointings the bright patch near Makemake’s moon stays on the instrument grid. Adding the sky exposure back removes most of it. The main methane feature survives a separate test in all 13 usable detector spectra across four visits.
images:
  cutout: findings/followups/makemake-methane-recurrence/assets/makemake-sky-test/steps.webp
  cutout_label: Four Webb pointings on June 10. Circles track Makemake and the predicted position of MK2. The right panel adds the shared sky back approximately.
  figure: findings/followups/makemake-methane-recurrence/assets/makemake-sky-test/detector.webp
  figure_caption: The upper curve shifts the wavelength of the test. Each dot below measures the excess at the fixed methane wavelength in one pointing.
  crosshair: false
evidence:
  - label: June bright patch
    value: The peak moves 1 pixel while Makemake moves 4.54 pixels.
  - label: Strongest excess at the predicted moon
    value: 1.93 µJy falls to 0.25 µJy on adding back the sky in pointing 2.
  - label: Main methane feature
    value: Median detector contrast of 35.8% across 13 usable spectra. Removing one visit gives 35.8–38.8%.
  - label: Solar atlas
    value: At most 0.99% in 2,379 tests at the same detector wavelengths.
reproduce:
  command: python3 -B findings/followups/makemake-methane-recurrence/code/makemake-sky-test/check.py
  data_inputs: Bundled measurements from JWST program 9453 and the ACE-FTS solar atlas. The offline check uses NumPy and pandas.
  files:
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/README.md
      label: Archive instructions, apertures, masks and limitations
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/check.py
      label: Offline test of the detector, solar and positional evidence
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/input.csv
      label: All 19 Webb products and their background associations
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/groups.csv
      label: Ten methane wavelengths from the parent analysis
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/checksums.csv
      label: SHA-256 of the archive image arrays
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/spectrum.py
      label: Fixed wavelength and shifted filters
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/links.py
      label: Check the stage 2 association members at MAST
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/download.py
      label: Retrieve Webb image slices and the ACE-FTS solar spectrum
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/reduce.py
      label: Extract detector rows and simulate the solar controls
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/spatial.py
      label: Recover the June images and compare sky rotations
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/art.py
      label: Draw the animation and diagnostic plots
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/bright.csv
      label: Brightest continuum rows with the strict mask
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/second.csv
      label: Second-ranked rows
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/third.csv
      label: Third-ranked rows
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/inclusive.csv
      label: Repeat with only DO_NOT_USE rejected
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/detector.csv
      label: June detector comparison at a flagged patch
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/sky_core.csv
      label: All finite June sky count rates within 2 nm
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/maps.csv
      label: June pointing maps before and after adding back the sky
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/sun.csv
      label: Solar controls on a regular grid at five sampling phases
    - path: findings/followups/makemake-methane-recurrence/code/makemake-sky-test/sun_rows.csv
      label: Solar controls at the retained detector wavelengths
---

## What moved with Makemake?

The June map in the original finding showed unexplained light near MK2, Makemake’s moon. Webb stepped between four pointings. Makemake moved 0.45″ across the instrument field, but the brightest 3.313 µm patch in the central 1.7″ square stayed within one 0.1″ pixel of the same location.

All four exposures used the same sky frame. Three adjacent samples in that frame carry a saturation flag and rank among its five most negative count rates out of 5,864 within 2 nm of the feature. Subtracting a negative value makes the target appear brighter. At those detector positions none of the 12 target samples carried that flag before subtraction. All 12 carried it afterwards.

Adding the rotated sky image back to each cube reduces the excess in a fixed aperture on the patch from 2.58–2.86 to 0.06–0.33 µJy. In the second pointing the patch overlapped [MK2’s predicted position](https://skydex.org/makemake-mk2-orbit). The excess there fell by 87%. This approximate reversal after image reconstruction strongly implicates the shared sky. It cannot identify the exact contribution of each detector pixel. The patch supplies no reliable evidence of gas on MK2, and the June brightness near Makemake also needs caution.

## Does the methane feature survive?

I used the other pointings in each visit as a background directly on the detector, before dedicated sky subtraction. I selected the brightest row using wavelengths away from the central feature. Of 15 exposures, 13 retained enough samples after masking defects. All 13 showed a positive excess at 3.31283 µm. The median was 35.8% of the nearby signal, versus at most 17.4% across 162 wavelength shifts of at least 6 nm. The shifted tests overlap and have varying coverage. The first February visit is flagged unsuccessful. Excluding it gives 38.8%.

A [measured solar spectrum](https://databace.scisat.ca/solarspectrum/) sampled like the detector gave at most 0.99% across the tested velocities and resolutions. Ordinary solar lines alone appear insufficient. This check leaves surface absorption and instrument response open. These are new reductions of the same [Webb program 9453](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9453/) data. They support recurrence of the feature [Protopapa et al.](https://doi.org/10.3847/2041-8213/adfe63) identified in 2023 data. They cannot distinguish a bound atmosphere from escaping gas. Literature coverage remains incomplete and I make no priority claim.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
