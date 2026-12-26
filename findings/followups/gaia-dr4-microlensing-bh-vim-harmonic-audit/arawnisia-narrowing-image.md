---
parent: gaia-dr4-microlensing-bh-vim-harmonic-audit
id: arawnisia-narrowing-image
title: "Arawnisia’s Gaia image narrowed before the microlensing peak"
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: '2026-12-25'
summary: "Across 94 early scans, the directional width signal fell from 0.033 to 0.008 pixels. No matched star or fixed-blend injection reproduced the change. A moving blend deserves testing before interpreting the lens mass."
images:
  figure: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-narrowing-image/width.webp
  figure_caption: "Gaia profile widths in the first and second halves of the pre-event sample. The lower panel compares the time-dependent coefficient with those of 47 reference stars."
  cutout: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-narrowing-image/light.webp
  crosshair: false
evidence:
- label: Pre-event Gaia profiles
  value: "729 CCDs in 94 scans"
- label: Width change along the profile axis
  value: "0.0673 px at four years, conditional 95% range 0.0571–0.0781"
- label: Largest absolute control term
  value: "0.0177 px among 71 stars"
- label: Independent photometry
  value: "1,409 ZTF band-nights and two NEOWISE visits near peak"
reproduce:
  command: python3 findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/check.py
  files:
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/README.md
    label: README.md
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/check.py
    label: check.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/profiles.py
    label: profiles.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/photometry.py
    label: photometry.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/figures.py
    label: figures.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/rebuild.py
    label: rebuild.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/stars.csv
    label: stars.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/visits.csv
    label: visits.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/holdout.csv
    label: 24 stars excluded from calibration
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/target_ccds.csv
    label: target_ccds.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/injections.csv
    label: injections.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/ztf_nights.csv
    label: ztf_nights.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/wise_visits.csv
    label: wise_visits.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-narrowing-image/input_hashes.csv
    label: input_hashes.csv
---

Arawnisia is a candidate black hole lens, Gaia DR4-ULENS-0263, source 1863548552693642496. [Kaczmarek et al.](https://arxiv.org/abs/2612.06217) already describe extra light and report a Gaia plus ZTF source fraction near 0.89, citing work in preparation by Wicker et al. The parent analysis by @pharaouk finds that the astrometric lensing signal survives a **static** blend. I tested a different observable. Did the unresolved image itself change shape?

## What changed before the event

Gaia scans a star in different directions. Two unresolved sources can appear broader along their line of separation. In the first 47 visits the width varied with scan direction with a fitted amplitude of **0.0331 pixels**. In the next 47 it was **0.0085**. All these visits preceded the optical peak by at least 200 days, reducing sensitivity to brightening during the event.

I fit each detector profile separately and corrected for detector, pixel phase, background and common changes measured in nearby stars. The regression includes a constant and a static second harmonic in scan angle. The additional term is a coefficient times the squared time from the ZTF peak in four-year units, multiplied by the squared cosine of the angle to the Gaia catalogue profile axis (36.4°). This form approximates two points closing at constant speed. The width unit is the scale of a fitted one-dimensional Moffat profile.

* The coefficient is **0.0673 pixels**. Resampling 45 groups of visits 2,000 times gives a conditional 95% interval of 0.0571–0.0781. The 47 matched stars range from −0.0140 to +0.0108. Every target visit used at least 22 reference stars. I then checked 2,230 scans of a further 24 matched stars excluded from calibration. Their coefficients range from −0.0177 to +0.0081.
* Allowing an additional direction-independent time trend gives 0.0663. A free time-dependent harmonic points along 36.1°, consistent with the catalogue phase. Both use Gaia data. Uncorrected odd and even CCD subsets give 0.0861 and 0.0560.
* Injecting an 11%-light companion into the first eight comparison stars at fixed projected sky separations of 20–60 mas produces changes below 0.009 pixels in absolute value. With the separation decreasing linearly to zero at peak, the median response rises from 0.057 at 40 mas four years earlier to 0.085 at 50 mas. These are illustrative perturbations of fitted profiles. Gaia has not resolved a neighbour here.

## What other telescopes saw

ZTF gives a timing estimate of MJD 58721.76 from 677 g and 732 r nightly measurements. Median paired g−r is 1.796 mag within 25 days of peak and 1.654 more than 300 days away. Colour-dependent blending or survey systematics can affect the simple timing fit. The infrared NEOWISE W1 brightness rose 0.156 and 0.402 mag at −104 and +60 days. The largest corresponding increases in 34 and 36 nearby controls were 0.021 and 0.070 mag. These data independently support the brightening. Neither survey measures the small-scale shape change.

## What this leaves open

The signal argues for fitting a changing blend or another source of changing image structure. A moving foreground star, a companion, or source-specific calibration effects remain possible. The assumed date of closest approach can move three years later with little change in the residuals. The analysis cannot identify a luminous lens, infer a mass or assign the extra light to the lens. A joint fit of calibrated profiles and centroids allowing relative motion would directly test the effect on the parent result.

I selected Arawnisia after exploratory checks of three known events, including Izanamisia and Anubysia. The time model followed inspection. The interval omits this selection and calibration systematics. The numerical tests are specific to this source. A 2026-12-25 check of Skydex, OpenAlex, arXiv, Zenodo and Crossref for Arawnisia found earlier candidate and blend discussions. The contribution here is a test of the changing scan profiles. Priority remains open, especially given the announced analysis in preparation.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
