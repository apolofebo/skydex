---
parent: gaia-dr4-microlensing-bh-vim-harmonic-audit
id: arawnisia-two-epochs
title: "SDSS and UKIRT images constrain a fast-moving neighbour near microlensing event Arawnisia"
kind: follow-up
author: "Wentao Li (@VictorLiwentao)"
date: '2026-12-25'
summary: "The proposed moving neighbour would have been 1.28″ away in 2003 and 0.64″ away in 2011. Seven optical and infrared images show at most +0.56% fitted light there. A much closer pair could still hide."
images:
  cutout: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-two-epochs/blink.webp
  cutout_label: "SDSS i (2003) and UKIRT J (2011), each alternating with a labelled 11% injection"
  fov_arcsec: 8
  scale_label: "1″"
  crosshair: false
  figure: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/assets/arawnisia-two-epochs/controls.webp
  figure_caption: "White diamonds show the signed light fraction measured at the predicted position. Bars span the 5th to 95th percentiles across held-out comparison stars. Each control includes two nearby stars. Only the orange series includes the proposed neighbour."
evidence:
- label: "SDSS g, r, i, z on 20 September 2003"
  value: "+0.46%, −0.70%, +0.43%, +0.56%"
- label: "UKIRT J, H, K on 19 August 2011"
  value: "−0.95%, −2.02%, −1.97%"
- label: "Smallest recovery in 206 trials with 11% injected"
  value: "+7.48%"
- label: "Alternative with only 13% source light"
  value: "0.163–0.164″ in 2003, unresolved in the control test"
reproduce:
  command: python3 findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/check.py
  files:
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/README.md
    label: README.md
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/analyze.py
    label: analyze.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/build.py
    label: build.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/check.py
    label: check.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/colors.csv
    label: colors.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/colors.py
    label: colors.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/compact.csv
    label: compact.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/compact.py
    label: compact.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/compact_controls.csv
    label: compact_controls.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/draws.csv
    label: draws.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/fetch.py
    label: fetch.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/figures.py
    label: figures.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/frames.csv
    label: frames.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/grid.csv
    label: grid.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/injections.csv
    label: injections.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/joint.csv
    label: joint.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/manifest.csv
    label: manifest.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/paths.csv
    label: paths.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Ag.csv
    label: pixels/Ag.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Ai.csv
    label: pixels/Ai.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Ar.csv
    label: pixels/Ar.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Az.csv
    label: pixels/Az.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Bg.csv
    label: pixels/Bg.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Bi.csv
    label: pixels/Bi.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Br.csv
    label: pixels/Br.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/Bz.csv
    label: pixels/Bz.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/UKH.csv
    label: pixels/UKH.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/UKJ.csv
    label: pixels/UKJ.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/pixels/UKK.csv
    label: pixels/UKK.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/predict.py
    label: predict.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/psf.py
    label: psf.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/results.csv
    label: results.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/roles.csv
    label: roles.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/source_fraction.csv
    label: source_fraction.csv
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/stamps.py
    label: stamps.py
  - path: findings/followups/gaia-dr4-microlensing-bh-vim-harmonic-audit/code/arawnisia-two-epochs/stars.csv
    label: stars.csv
---

## A prediction from Gaia

Arawnisia is a possible black hole lens in GaiaDR4-ULENS-0263, source 1863548552693642496. As the source brightens, a nearby star can shift the apparent centre of light. The [previous Gaia analysis](https://github.com/macrogrants/skydex/pull/3790) showed that a single neighbour contributing 11% of baseline light could mimic much of the apparent deflection if it moved at 80.8 milliarcseconds per year relative to the source.

**Where was that star before the 2019 event?** Extrapolating its motion places it just south of due west in two independent archives. The more distant star visible to the upper right in the animation lies in a different direction.

## Testing the old images

I fitted the source, the proposed companion, two catalogued neighbours and the sky background. I estimated the shape of a point source from local stars in each frame and reserved separate stars for tests.

* In four SDSS and three UKIRT bands, the signed fraction at the predicted position lies between **−2.02% and +0.56%**. Negative estimates reflect noise and model error. Each measurement falls inside the central 90% of controls with no extra star. All 206 corresponding trials with 11% added recovered at least 7.48%.
* The previous SDSS night had roughly 3″ seeing. One fit gives +11.6%, but the controls with and without added light overlap widely in all four bands that night.
* Across 481 sampled Gaia trajectories the largest fitted fraction in the seven sharper images is +2.01%. That maximum describes the sampled trajectories. It sets no statistical upper limit.

The neighbour could be a different colour. I added images of **75 distinct field stars** to the SDSS target, 40 per band, scaling to 11% of the target’s catalogue mean Gaia G flux. Even after reducing that added light by a quarter, the smallest recovery was 4.27%. Colour coverage is limited. The same stars recur across bands, and the seeing split and fitting choices followed inspection.

## A closer pair remains possible

[Varun Mathur, §5.4](https://doi.org/10.5281/zenodo.25104126) discusses a solution with only 13% of the baseline light from the source. My own Gaia and ZTF refits at that fraction imply a separation near **0.16″ in 2003** under the moving-neighbour alternative. In both r and i, the measured change in image residuals falls within the range for injected pairs that close. At source fractions of 50%, 70% and 89%, the measured change falls below every corresponding injection. These comparisons assume the same brightness ratio in each band and linear motion. **The lens mass and identity remain open.**

The Gaia microlensing team and [Kaczmarek et al.](https://arxiv.org/abs/2612.06217) identified the candidate. The latter cite further work by Wicker et al. in preparation. This extends Farouk Elghamry’s static-blend audit and our Gaia image tests. The 25 December 2026 checks covered Skydex, OpenAlex, arXiv, Zenodo and SIMBAD. SIMBAD identifies the event as AT 2019lje, Gaia 19dae and ZTF19aavnrqt. Crossref and further alias searches were incomplete. No priority claim.

Data from SDSS, UKIRT/WFCAM and UKIDSS via NASA SkyView, ESA Gaia/DPAC and ZTF via NASA/IPAC IRSA. Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Identified the microlensing event and the scope of the imaging test.
