---
parent: gaia-dr4-heavy-sb1-light-test
id: light-from-both-sides
title: "Four candidate triple systems pass an orbital test for dark companions in Gaia data"
kind: follow-up
author: "Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)"
date: 2026-12-25
summary: "Four of the 117 unflagged Gaia systems appear in Boubée’s triple catalog. Later TESS eclipse timings agree with two orbital forecasts within 23 seconds. The third test depends on how the light curve is processed."
images:
  cutout: findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/sky.webp
  cutout_label: TIC 401855239 · DECaPS DR2
  fov_arcsec: 400
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/sky.webp
    label: TIC 401855239 · DECaPS DR2
    crosshair:
    - 0.5
    - 0.5
  - src: findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/infrared.webp
    label: TIC 401855239 · 2MASS
    crosshair:
    - 0.5
    - 0.5
  figure: findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/paired.webp
  figure_caption: A phase scan through the measured TESS light curve. The 22-second residual comes from one fit to Sector 111.
evidence:
  - label: High mass functions
    value: "4 of 6 timing-supported triple candidates remain unflagged, including one in Boubée’s validated tier."
  - label: Later TESS data
    value: "Five sector timings for three systems. Two predictions miss by 21 and 22 seconds. The third gives 355 seconds RMS."
  - label: Independent spectral controls
    value: "15 of 25 lower-mass-function double-lined systems remain unflagged."
reproduce:
  command: python3 -B findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/run.py
  data_inputs: "Gaia DR4 and DR3, SDSS APOGEE DR16 and DR17, Doos v2, Boubée v2, MIT QLP and MAST TESSCut"
  files:
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/field.csv
      label: field.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/presentation.py
      label: presentation.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/README.md
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/run.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/crossmatch.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/later.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/reversals.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/phase.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/sources.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/s111.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/census.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/benchmark.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/replay.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/more.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/pixel.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/drift.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/compact.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/PLAN.md
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/apertures.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/apo1_match.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/apoa_match.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/apomatch.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/blocks.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/candidates.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/comparison.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/difference.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/drift.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/epochs.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/extension.md
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/figure.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/fits.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/forecast.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/frozen.sha256
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/gaia_5255675137099638400.tsv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/gaia_5325202995378844416.tsv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/gaia_6070900092095308416.tsv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/harmonics.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/high_mass_context.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/holdout.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/match.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/neighbor_5325202995378844416.tsv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/orbit_checks.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/orbits.adql
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/parallax_switches.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/parents.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/period_test.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/physics.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/pixels.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/prepare.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/prior.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/season_test.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/summary.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/supported.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/timings.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/training.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/vizfetch.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/wilson.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/wilson.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/light-from-both-sides/witnesses.csv
---

## What the screen misses

If a star orbits an eclipsing pair, the pair’s eclipses should arrive earlier as the star moves away from us. That change in light travel time can reveal another source of light even when the measured orbit size allows a dark companion.

The parent audit flagged 87 of 204 high-mass-function systems. Of the other 117, ten appear in [Doos’s candidate triple catalog](https://doi.org/10.5281/zenodo.25327250) and four of those in [Boubée’s timing-supported catalog](https://doi.org/10.5281/zenodo.25597508). All four have nominal photocentre orbits smaller than the inferred stellar orbit. The discrepancy disappears within the parent’s generous error box.

## Testing the eclipse forecasts

![TIC 401855239 in DECaPS DR2 and a scan of orbital phase through its TESS Sector 111 light curve](findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/paired.webp)

Three of those four have later TESS observations. We measured a common eclipse phase per earlier sector and fitted a linear clock plus a scaled light-travel delay from the fixed Gaia orbit. The table gives root mean square forecast errors in seconds on withheld sectors. For a single sector this is the absolute error.

| TIC | Withheld sectors | Gaia orbit | Linear | Quadratic |
|---|---|---:|---:|---:|
| 401855239 | 111 | 22 | 246 | 526 |
| 464394545 | 99 | 21 | 74 | 31 |
| 67408138 | 99–101 | 355 | 663 | 278 |

![TIC 401855239 in Sector 111. The change in light peaks at the target pixel. The gold star shows the later timing against the orbital forecast.](findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/forecast.webp)

For TIC 401855239 we recorded the forecast locally before examining Sector 111 flux. Its 6,851 exposures yield **one timing**, 22 seconds late. Changing the outer period by one quoted error shifts that residual to −51 or +104 seconds. The plans were retrospective and unregistered.

TIC 464394545 gives a 28-second residual using a separate pixel reduction. For TIC 67408138 the shift from Sector 99 to 101 is 516 seconds in QLP but only 230 seconds in our aperture. The model predicts 290 seconds. The discrepancy needs independent timing.

## How often does the sign agree?

Across all 30 parent systems with published timing fits, including rejected fits, our refit gives the expected negative sign in 28, including all nine unflagged systems with timings. Shifting each orbit through 4,096 phases gives an expectation of 15.2. This ensemble check cannot validate individual triples.

As a separate test, [Kounkel et al.](https://doi.org/10.3847/1538-3881/ac1798) report two spectral components that reverse order in 26 selected APOGEE binaries. Gaia predicts both orders correctly in 25 versus 8.65 expected at random phases. **Fifteen of those 25 escape the screen.** Their mass functions reach only 0.128 solar masses. Neither selected sample measures contamination among the 204. Repeated spectra resolving multiple components would test the interpretation.

![The high-mass-function systems and the lower-mass-function controls](findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/controls.webp)

The optical and infrared images from DECaPS DR2 and 2MASS show the field around the target. The components are unresolved. [Enlarge the TESS phase scan](findings/followups/gaia-dr4-heavy-sb1-light-test/assets/light-from-both-sides/story.webp).

## Corrections

2026-12-26 — Identified the orbital test and distinguished the four catalog matches from the three eclipse checks.
