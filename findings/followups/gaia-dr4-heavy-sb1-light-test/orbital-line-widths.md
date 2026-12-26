---
parent: gaia-dr4-heavy-sb1-light-test
id: orbital-line-widths
title: "Gaia spectral line widths track orbital motion in 27 of 92 known double-lined binaries"
kind: follow-up
author: "Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)"
date: 2026-12-25
summary: "The correlation is strongest where the center of light traces a small orbit. The original test based on orbital size missed four of the 27 systems. None of 94 measurable systems with high mass functions passed the line-width test."
images:
  figure: findings/followups/gaia-dr4-heavy-sb1-light-test/assets/orbital-line-widths/widths.webp
  figure_caption: "Each point on the left is one binary. At right, both APOGEE peaks fall beyond the nominal Gaia velocity bound for 2M01440222+0106154."
evidence:
  - label: Held-out width series
    value: "92 systems, 1,881 dates. Rank correlation −0.566 across systems. No equally negative result in 100,000 random phase trials."
  - label: Positive width trends
    value: "23 of 52 systems flagged by geometry and 4 of 40 unflagged, after Bonferroni correction across 92 tests."
  - label: High mass functions
    value: "94 of 204 had enough valid dates. None cleared the corrected threshold, including 73 newly tested."
reproduce:
  command: python3 -B findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/run.py
  data_inputs: "Gaia DR4 joint orbits, source properties and RVS epoch widths, Kounkel et al. APOGEE DR16 and SDSS DR17 visit spectra"
  files:
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/README.md
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/run.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/analysis.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/catalog.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/summary.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/widths.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/daily.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/phase.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/margins.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/spans.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/RvsEpochParametersSingle.keys
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/additional.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/apo1_match.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/chart.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/controls.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/coverage.adql
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/coverage.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/cross.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/extra.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/extra_ccf.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/guard.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/heavy.adql
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/heavy.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/importers.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/match.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/pairs.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/parents.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/peaks.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/physics.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/pilot.md
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/prior.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/profile_fig.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/remoteparq.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/reversals.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/rv_fetch.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/sdss.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/sensitivity.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/shift.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/spec.csv
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/spectra.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/timing.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/transverse.py
    - path: findings/followups/gaia-dr4-heavy-sb1-light-test/code/orbital-line-widths/visits.csv
---

When an unresolved companion shines, it can pull the centre of light toward the middle of the binary. Its spectral lines can also blend with the primary's. As the stars move apart in velocity, a single fitted line should widen. The parent flagged binaries where the photocentre orbit stayed too small even after shifting each input by up to three quoted errors. Can line widths catch systems that escaped this screen?

### A test on known binaries

The [earlier follow-up](https://skydex.org/gaia-dr4-heavy-sb1-light-test#followup-light-from-both-sides) matched 238 Gaia single-lined solutions to double-lined systems in [Kounkel et al.](https://doi.org/10.3847/1538-3881/ac1798). I set aside 34 systems with reversing APOGEE velocities after finding a promising trend in 14 of them with usable widths. Of the rest, 92 had usable Gaia widths on at least eight dates. Gaia reports zero double-lined fraction for all 92.

For each binary I measured how closely Gaia's line width tracks the absolute radial velocity predicted relative to the system's centre of mass. Across binaries, that rank correlation was strongest where the photocentre orbit was smallest relative to the inferred stellar orbit. Spearman's correlation between these two quantities was **−0.566**, or −0.686 after adjusting for velocity amplitude and date count. Neither shuffling the systems nor shifting their orbital phases independently reproduced so negative a result in 100,000 trials each.

**Four of 40 systems that escaped the geometric flag** showed positive width trends after correcting for 92 tests. In one, 2M01440222+0106154, the correlation reached +0.93 over 19 dates. On MJD 58055 both APOGEE velocities (−25.0 and +25.7 km/s) lay beyond the most generous interval allowed by the nominal Gaia orbit (−14.5 to +11.2 km/s). Allowing three quoted errors on every input still leaves a 3.8 km/s gap.

### Check the velocity scale directly

![APOGEE visit profiles and measured changes for HD 80234 and KIC 7271556](findings/followups/gaia-dr4-heavy-sb1-light-test/assets/orbital-line-widths/spans.webp)

In the two strongest exploratory reversals, I cross-correlated the DR17 visit spectra against one fixed template. Matching peaks by strength, both moved more than 36 km/s in each binary. Gaia's full ranges are 21.1 and 22.6 km/s. Peak swaps, triples and biased orbits remain possible. [Chevalier et al.](https://doi.org/10.1051/0004-6361/202347111) already studied HD 80234 with Gaia and APOGEE.

### Limits for dark-companion searches

Among 94 measurable systems with mass functions of at least one solar mass, none met the individual threshold of 0.05/94. The population correlation was −0.118, matched or exceeded in the negative direction in 12.7% of phase trials. Their median period was 763 days versus 117 in the 92 controls. Temperatures and sampling also differ, 110 systems lack sufficient data, and Gaia derives velocities and widths from shared spectra. A null result cannot establish a dark companion or measure its prevalence.

## Corrections

2026-12-26 — Specified the sample size and clarified that the test measured line widths in known binaries.
