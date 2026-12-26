---
parent: gaia-dr4-microlensing-bh-vim-harmonic-audit
id: arawnisia-moving-blend
title: "Can a moving neighbour mimic the astrometric shift in microlensing event Arawnisia?"
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: '2026-12-25'
summary: "A fast neighbour could mimic much of Arawnisia’s astrometric signal. At 11% of the light the best fit predicts a distinct excess on one side of the image. Gaia shows 0.33% wing asymmetry across 23 scans, compared with about 9.5% in injections."
images:
  cutout: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-moving-blend/profiles.webp
  crosshair: false
  figure: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-moving-blend/test.webp
  figure_caption: "Top, improvement when lensing deflection is allowed at each upper limit on the neighbour’s relative speed. Bottom, asymmetry in 23 observed scans and in matched reference stars with a secondary injected in either direction."
evidence:
- label: Gain from fitting astrometric lensing
  value: "Δχ² 23.59 with a static blend, 3.78 with a moving blend"
- label: Required speed at 11% light
  value: "80.8 mas/yr using Gaia, 81.5 with ZTF photometry"
- label: Wing asymmetry in 166 CCD windows
  value: "0.33%, conditional 95% interval −0.29 to +1.16%"
- label: Matched star injections
  value: "+9.59% and −9.39% for opposite directions"
reproduce:
  command: python3 findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/check.py
  files:
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/README.md
    label: README.md
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/check.py
    label: check.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/extract.py
    label: extract.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/figures.py
    label: figures.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/fit.py
    label: fit.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/wings.py
    label: wings.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/Arawnisia_AL.csv
    label: Arawnisia_AL.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/Arawnisia_G.csv
    label: Arawnisia_G.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/Izanamisia_AL.csv
    label: Izanamisia_AL.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/Izanamisia_G.csv
    label: Izanamisia_G.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/ZTF.csv
    label: ZTF.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/inputs.csv
    label: inputs.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/matches.csv
    label: matches.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/models.csv
    label: models.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/trajectories.csv
    label: trajectories.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/windows_0.csv
    label: windows_0.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/windows_1.csv
    label: windows_1.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/windows_2.csv
    label: windows_2.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/windows_3.csv
    label: windows_3.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/windows_4.csv
    label: windows_4.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-moving-blend/windows_5.csv
    label: windows_5.csv
---

Arawnisia is a candidate black hole lens in GaiaDR4-ULENS-0263, source 1863548552693642496. When the background star brightens, an unresolved neighbour can make the centre of light shift. **Could a moving neighbour explain the apparent gravitational deflection?** It fits the positions surprisingly well. The same fit predicts extra light on one side of the image that Gaia should have recorded years before the event.

## What the positions require

[Kaczmarek et al.](https://arxiv.org/abs/2612.06217) report a Gaia source fraction of 0.89 using Gaia and ZTF. The parent audit by @pharaouk found a deflection signal after allowing a fixed neighbour. My [previous analysis](https://skydex.org/gaia-dr4-microlensing-bh-vim-harmonic-audit/followups/arawnisia-narrowing-image) found a narrowing image, which motivated a direct test of relative motion.

I reduced 118 Gaia astrometric transits and fit 122 G measurements. Both models retain the observed microlensing brightening. I let the displacement due to the neighbour vary with brightness and either a constant separation or a separation changing linearly in time.

* With fixed separation, adding gravitational deflection improves χ² by **23.59**. With free relative motion the improvement falls to **3.78**. In 20,000 moving-blend simulations, 4,753 Gaussian trials and 8,957 grouped residual trials matched or exceeded this smaller gain. Positions alone have little power to separate these models.
* To explain the positions without deflection, one neighbour contributing 11% of baseline light needs a best-fit relative speed of **80.8 milliarcseconds per year**. The formal 95% velocity ellipse spans speeds of 37.9–123.7. Limiting the speed to 20 leaves a gain of 14.84. Assuming 20% neighbour light instead gives a best fit of 44.4.
* Adding **1,613 public ZTF g, r and i band-nights** gives 81.5 mas/yr. ZTF checks the timing of the brightening. It cannot resolve this motion. Applying the same flexible test to [Izanamisia](https://skydex.org/izanamisia-probable-isolated-black-hole-gaia-dr4) leaves a larger gain of 15.12.

## Looking for the predicted light

In 23 earlier scans the model places the neighbour three or four detector samples to one side along Gaia’s scan. I measured how much brighter that side was than the opposite side, relative to the central three samples, and subtracted the contemporary median from nearby stars. The animation alternates real one-dimensional Gaia profiles with a labelled injection into those profiles. The orange box marks the predicted side after alignment.

Across **166 individual CCD windows** the mean difference is **+0.33%**. Resampling 11 groups of scans gives a conditional 95% interval from −0.29% to +1.16%. The five comparison stars tested in turn range from −0.91% to +0.91%. Adding an 11% shifted copy to the reference stars gives **+9.59% or −9.39%** depending on detector direction. These percentages measure image asymmetry.

Two checks address dependence on the fitted trajectory.

* Fitting only Gaia data from 2017 onward predicts a speed of 83.0 mas/yr. In 17 qualifying earlier scans the observed asymmetry is −0.13% against injected values of +9.86% and −9.81%.
* Across 481 sampled trajectories inside the formal 95% region for the four offset and motion coefficients, the observed absolute mean stays below one tenth of the weaker injected response. These trials reuse the same images.

## What remains open

The simplest single-neighbour model fails this image test. **The lens mass remains unresolved.** The image cuts were developed after inspecting the fits. The check assumes flux-weighted centroids and a shifted copy of the measured profile. Real Gaia windows can lose light or separate sources, and centroids can respond nonlinearly. Multiple neighbours, differing colours or changing detector response could change the result. A useful observational test is high-resolution imaging. Extrapolating the specific 11% model to 2026 December 25 predicts a star about **0.60 arcsec east and 0.05 arcsec north** of the source, with conditional one-coordinate errors of 0.13 and 0.17 arcsec.

The Gaia microlensing team and Kaczmarek et al. identified the event. The latter discuss blending and cite further work by Wicker et al. in preparation. I checked Skydex, OpenAlex, arXiv, Zenodo and Crossref by event name on 2026 December 25. Separate catalogue-ID and SIMBAD queries were incomplete. This is a test of the predicted image signature with no priority claim.

Data from ESA Gaia/DPAC and the Zwicky Transient Facility via NASA/IPAC IRSA. Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Specified the astrometric signal that the proposed moving neighbor could mimic.
