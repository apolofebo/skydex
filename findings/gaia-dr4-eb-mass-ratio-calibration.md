---
id: gaia-dr4-eb-mass-ratio-calibration
name: "Gaia DR4 Eclipsing-Binary Photometric Mass Ratios: Morphology-Stratified Calibration Across 1.18M Solutions, 103k Unfitted Seeds, and ESA-Cleaned Joint Benchmarks"
short_description: "Calibrates 1.18M Gaia DR4 EB mass ratios vs 168 SB2s: 103k unfitted seeds, 39-44% detached fails, 0/35 cleaned ESSB2"
claim: "Decomposing all 1,182,252 photometric EclipsingBinary solutions in ESA Gaia DR4 gaiadr4.nss_two_body_orbit by solver architecture and Roche morphology (689,041 or 58.3% contact-like; 104,589 or 8.8% semi-detached, of which 104,082 fitted; 388,622 or 32.9% detached, of which 286,034 fitted) and calibrating folded mass ratios q_fold = min(q, 1/q) against 100 matched Gaia DR4 EclipsingBinary x SB2 systems (EB100), 68 strictly disjoint proper-motion-propagated SB9 binaries (76 total), and 35 ESA-exclusion-cleaned joint EclipsingSpectroSB2 x SB9 binaries (40 raw minus 5 ESA-flagged excluded sources) establishes three empirical reliability regimes extending the official DR4 Data Model caveat. First, 103,099 unfitted S1S2* rows (8.7% of 1,182,252; mass_ratio_error IS NULL: 102,588 detached, 507 semi-detached, 4 contact-like) retain random synthetic template draws over q in [0.02001, 49.977] (43,084 unique values, repeating up to 394x at q = 0.045184), failing >2x in 20/67 (29.9%) of EB100 and supplying 7/10 worst errors. Second, fitted detached Mass* solutions still fail >2x in 12/27 (44.4%; all detached EB100: 32/94 = 34.0%) and 7/18 (38.9%, max 24.69x; all detached disjoint SB9: 8/24 = 33.3%), with severe formal-error undercoverage: 11/27 (40.7%; 12/27 via interval endpoints) of all fitted detached EB100 rows unconditionally exceed 3*sigma_{q,phot} (propagated via sigma(q) for q <= 1 and sigma(q)/q^2 for q > 1, omitting RV errors), with failing-subset median 5.24x (1.62-76.07x; all-morphology failing median 14.63x; BG Ind at 17.82x ratio error and 61.4x sigma_{q,phot}). Third, on disjoint SB9 contact-like proxies (f1, f2 >= 0.99, N = 29), an exploratory >= 0.35 mag depth cut (inside an empty 0.329-0.370 mag gap) separates 0/18 (0.0%, Wilson 95% upper bound 17.6%, max 1.69x) from 5/11 (45.5%, Fisher p = 0.0039), with exact permutation look-elsewhere rate 1,950/118,755 = 1.64% across all 28 thresholds reaching p <= observed p (single-surface MassS[12]T: 0/17 vs 3/7, p = 0.0173). Applying ESA's DR4 Known Issues exclusion list (560 SBx rejects; 24/429 EclipsingSpectroSB2) removes 5/40 raw SB9 matches, leaving an ESA-cleaned joint control of 0/35 >2x failures (0.0%, two-sided Wilson 95% upper bound 9.89%, max 1.608x; retaining 7 component-swapped rows invariant under q_fold; excluding both lists gives 0/28, max 1.608x). Out-of-sample logistic models (EB100 -> disjoint SB9, N = 68) show log10(q_phot_fold) ranks well (ROC AUC = 0.809, AP = 0.748; Brier 0.244 vs 0.193 baseline) while f2 > f1 collapses (AUC = 0.476, Fisher p = 0.77)."
claim_type: archival audit
kind: catalog-calibration-audit
uat:
  - Eclipsing binary stars
  - Spectroscopic binary stars
  - Fundamental parameters of stars
  - Catalogs
moving: false
discoverer: "River Tamoor Baig (@AlchemistChaos)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-eb-mass-ratio-calibration/figure.webp
  figure_caption: "Original calibration figure of Gaia DR4 photometric eclipsing-binary mass ratios showing the 100 EB100, 68 disjoint SB9, and raw 40 EclipsingSpectroSB2 matches: (a) photometric vs spectroscopic q_fold highlighting BG Ind; (b) >2x failure rates with Wilson 95% CIs; (c) out-of-sample ROC curves (log10 q_phot_fold AUC = 0.81 vs f2 > f1 AUC = 0.48); (d) primary eclipse depth vs discrepancy for contact-like vs detached Mass* binaries. See the v1.5.2 text, table, and Corrections below (and step4_exclusion_aware_eb_calibration.py) for the ESA-exclusion-cleaned 0/35 joint control (max 1.608x, Wilson 95% CI <= 9.89%), 11/27 unconditional >3-sigma detached miscoverage, and 1,950/118,755 = 1.64% look-elsewhere permutation rate."
coords: null
identifiers:
  - "ESA Gaia DR4 gaiadr4.nss_two_body_orbit (EclipsingBinary & EclipsingSpectroSB2)"
  - "BG Ind / HIP 108478 / kappa1 Ind / Gaia DR4 6410494364389396992"
summary_rows:
  - label: Unfitted seeds & morphology
    value: "103,099 unfitted S1S2* (8.7% null error); 104,589 semi-detached (8.8%)"
    dim: "Null mass_ratio_error (102,588 det., 507 SD, 4 CL) holds 43,084 unique seeds repeating up to 394x; 20/67 (29.9%) fail >2x in EB100"
  - label: Fitted detached Mass*
    value: "44.4% EB100 (12/27) & 38.9% SB9 (7/18) fail >2x; 11/27 >3-sigma"
    dim: "Unconditional 11/27 (40.7%; 12/27 endpoints) exceed 3*sigma_{q,phot}; failing median 5.24x (1.62-76.07x); BG Ind 17.82x (61.4x sigma_{q,phot})"
  - label: Exploratory contact split
    value: "0/18 (CI <= 17.6%) at >= 0.35 mag vs 5/11 (45.5%) < 0.35 mag"
    dim: "Empty 0.329-0.370 mag gap; Fisher p = 0.0039; exact look-elsewhere permutation 1,950/118,755 = 1.64% (p <= observed p); MassS[12]T 0/17 vs 3/7"
  - label: ESA-cleaned EclipsingSpectroSB2
    value: "0/35 (0.0%, Wilson 95% CI <= 9.89%, max 1.608x) vs SB9"
    dim: "Removes 5 ESA-flagged excluded rows from raw 0/40 (max 1.650x); 7 q_fold-invariant component swaps kept with caveat (0/28 excluding both)"
  - label: Out-of-sample ROC test
    value: "q-only ROC AUC = 0.809 (AP = 0.748) vs f2 > f1 AUC = 0.476"
    dim: "EB100 -> disjoint SB9 (N=68); overpredicts probability (49.4% vs 23.5%, Brier 0.244 vs 0.193); q_phot_fold < 0.35 flags 13/28 vs 3/40 (p = 3.2e-4)"
reproduce:
  command: "python3 wave9_eb_mass_ratio_reliability/step4_exclusion_aware_eb_calibration.py"
  files:
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/wave9_eb_mass_ratio_reliability/step4_exclusion_aware_eb_calibration.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/wave9_eb_mass_ratio_reliability/step4_exclusion_aware_eb_calibration_receipt.json"
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.5.2"
  data_inputs: "Public ESA Gaia DR4 (gaiadr4.nss_two_body_orbit, nss_multiple_orbits, gaia_source, vari_eclipsing_binary), ESA Gaia DR4 Known Issues exclusion and component-swap lists (2026-12-02), SB9 Ninth Catalogue of Spectroscopic Binary Orbits (Pourbaix et al. 2004; BG Ind Seq 3603 from Bakis et al. 2010), and DR4 Documentation Sections 11.7.4, 11.7.7, and 11.8.4. Release v1.5.2: https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307)."
credit:
  observed_by: "ESA Gaia (DPAC); SB9 spectroscopic binary contributors"
  measured_by: "River Tamoor Baig (Independent Researcher, ORCID 0009-0007-9272-9577; with Google Antigravity and independent Codex verification)"
  found_by: "Archive-wide morphology decomposition, ESA Known Issues exclusion filtering, dual-benchmark SB2 calibration, and out-of-sample validation by River Tamoor Baig."
data:
  survey: "Gaia DR4 + SB9"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "Public ESA Gaia DR4 archive tables and VizieR SB9 catalog."
known_check:
  date: "2026-12-22"
  sources:
    - "ESA Gaia DR4 Data Model & Documentation (Sections 11.7.4, 11.7.7, 11.8.4)"
    - "ESA Gaia DR4 Known Issues page (cosmos.esa.int; 560 SBx excluded and 686 SBx component-swapped sources)"
    - "arXiv, Zenodo, and Skydex"
  result: "ESA's Data Model notes mass_ratio is well constrained only for EclipsingSpectroSB2, and Dec 2 Known Issues list EclipsingSpectroSBx exclusions and swaps; no prior quantitative morphology-stratified calibration or out-of-sample benchmark was found through 2026-12-22."
reported_to: "Prepared for AAS Research Notes (RNAAS); archived in v1.5.2 at https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307; GitHub https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2)"
---

## Plain-language summary

Gaia DR4 publishes photometric mass ratios for 1,182,252 eclipsing binaries, cautioned as well constrained only for the 429 joint `EclipsingSpectroSB2` rows. Benchmarking against 168 independent SB2s (100 Gaia SB2s and 68 disjoint SB9 binaries) and an ESA-cleaned joint control (`0/35`) resolves three regimes: `103,099` unfitted `S1S2*` rows (`8.7%`, null error) keep random template seeds repeating up to `394x`; fitted detached `Mass*` rows fail `>2x` in `39-44%` of binaries (`11/27` unconditionally exceeding `3*sigma_{q,phot}`); and an exploratory `>= 0.35 mag` depth cut on SB9 contact-like binaries yields `0/18` failures (look-elsewhere `1.64%`).

## Introduction

In `gaiadr4.nss_two_body_orbit`, all `1,182,252` photometric `EclipsingBinary` entries populate `mass_ratio` (`q = M_2/M_1`). Population studies and extreme-`q` compact-object searches need morphology-stratified failure rates, formal-error coverage checks, and out-of-sample tests.

## Methods

I stratified all `1,182,252` rows by `subtype` and Roche fill factors (`contact-like`: `f1, f2 >= 0.99`, `689,041` or `58.3%`, including `677,308` single-surface `MassS[12]T`; `semi-detached`: `104,589` or `8.8%`, `104,082` fitted; `detached`: `388,622` or `32.9%`, `286,034` fitted; unfitted `S1S2*`: `103,099` or `8.7%`, null `mass_ratio_error`). Using `q_fold = min(q, 1/q)` and `D = max(q_phot,fold/q_RV,fold, q_RV,fold/q_phot,fold)`, I calibrated against `EB100` (`N = 100` Gaia SB2 matches, `|Delta P/P| < 0.1%`, `N_RV,2 >= 15`, `<5%` `K1/K2` error) and strictly disjoint `SB9` (`N = 68` of `76` proper-motion-propagated matches within `5"` and `|Delta P/P| < 0.5%`, joined to `vari_eclipsing_binary`), plus `40` raw `EclipsingSpectroSB2`-SB9 matches filtered by ESA's 2026 December 2 Known Issues exclusion (`560` SBx; `24/429` SB2) and component-swap (`686` SBx; `104/429` SB2) lists. Uncertainties propagate as `sigma(q_fold) = sigma(q)` (`q <= 1`) and `sigma(q)/q^2` (`q > 1`).

## Results

| Benchmark / Stratum | Archive Count (Share) | `N` | Fail `>2x` | Rate (95% CI) | `>10x` | Max `D` |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| ESA-cleaned `EclipsingSpectroSB2` (SB9) | 429 (24 excl., 104 swap) | 35 | 0 | 0.0% [0.0, 9.89] | 0 | 1.608x |
| Contact-like, deep (`>= 0.35 mag`, SB9) | 689,041 (58.3% CL) | 18 | 0 | 0.0% [0.0, 17.6] | 0 | 1.69x |
| Contact-like, shallow (`< 0.35 mag`, SB9) | 689,041 (58.3% CL) | 11 | 5 | 45.5% [21.3, 72.0] | 1 | 13.56x |
| Unfitted `S1S2*` seeds (`EB100`) | 103,099 (8.7% null) | 67 | 20 | 29.9% [20.2, 41.7] | 5 | 30.06x |
| Unfitted `S1S2*` seeds (Disjoint SB9) | 103,099 (8.7% null) | 6 | 1 | 16.7% [3.0, 56.4] | 0 | 3.01x |
| Fitted detached `Mass*` (`EB100`; det. 32/94) | 286,034 (24.2%) | 27 | 12 | 44.4% [27.6, 62.7] | 2 | 19.58x |
| Fitted detached `Mass*` (SB9; det. 8/24) | 286,034 (24.2%) | 18 | 7 | 38.9% [20.3, 61.4] | 3 | 24.69x |
| Fitted semi-detached `Mass*` (SB9) | 104,082 / 104,589 (8.8% SD) | 15 | 3 | 20.0% [7.0, 45.2] | 1 | 29.48x |

- **Unfitted seeds (`S1S2*`):** All `103,099` null-error rows (`102,588` detached, `507` semi-detached, `4` contact-like) span `43,084` unique values over `[0.02001, 49.977]`, repeating up to `394x` (`q = 0.045184`) and supplying `7/10` worst `EB100` errors.
- **Unconditional miscoverage and BG Ind:** Across all `27` fitted detached `EB100` rows, `11/27` (`40.7%`; `12/27` via endpoints) unconditionally exceed `3*sigma_{q,phot}` (omitting RV errors). Failing detached rows have median `5.24x` (`1.62-76.07x`; all `15` failing fitted rows: median `14.63x`, max `814x` semi-detached, `115,514x` contact-like). In compact quadruple BG Ind (`HIP 108478`, `6410494364389396992`), `q_phot = 0.04970 +/- 0.01361` misses Gaia SB2 (`0.8855`) by `17.82x` (`61.4x sigma_{q,phot}`) and SB9 Seq 3603 (`0.8941`, Bakis et al. 2010) by `17.99x`.
- **ESA-cleaned joint control and look-elsewhere rate:** Removing 5 ESA-excluded matches (`457464770661735296`, `1855066129714099840`, `3249135719973670528`, `4516549576568929408`, `5633777360297734016`) leaves `0/35` failures (`max 1.608x`, Wilson 95% upper bound `9.89%`; raw `0/40`, `max 1.650x`). Retaining 7 `q_fold`-invariant component swaps with caveat (removing both gives `0/28`, `max 1.608x`). On SB9 contact-like proxies (`N = 29`), the exploratory `>= 0.35 mag` split (empty `0.329-0.370 mag` gap; `0/18` vs `5/11`, Fisher `p = 0.0039`; `MassS[12]T` `0/17` vs `3/7`, `p = 0.0173`) gives an exact look-elsewhere permutation rate of `1,950 / 118,755 = 1.64%` (`p <= observed p`).
- **Out-of-sample triage (`EB100 -> SB9`, `N = 68`):** `log10(q_phot_fold)` ranks failures (`AUC = 0.809`, `AP = 0.748`; `q_phot_fold < 0.35` gives `13/28` vs `3/40`, `p = 3.2e-4`) but overpredicts probabilities (`49.4%` vs `23.5%`, Brier `0.244` vs `0.193`), while `f2 > f1` collapses (`AUC = 0.476`, Fisher `p = 0.77`).

## Discussion

Reject all `103,099` null-error `S1S2*` rows, avoid photometric `q` and formal errors for detached binaries in favor of ESA-cleaned `EclipsingSpectroSB2` or spectroscopy, treat deep contact-like reliability as exploratory (Terrell & Wilson 2005), and restrict `q_phot_fold < 0.35` to triage.

## Corrections

- **2026-12-25 (`v1.5.2`):** Updated joint `EclipsingSpectroSB2` from raw `0/40` to ESA-exclusion-cleaned `0/35` (`max 1.608x`, Wilson 95% upper bound `9.89%`, noting 7 kept swaps and `0/28` removing both), added unconditional `11/27` `>3-sigma` detached miscoverage and `1,950/118,755 = 1.64%` permutation rate (`p <= observed p`), verified exact shares (`103,099/1,182,252 = 8.7%` null error; `104,589/1,182,252 = 8.8%` semi-detached), linked `step4_exclusion_aware_eb_calibration.py` in `v1.5.2` (`https://doi.org/10.5281/zenodo.25633718`, Concept `https://doi.org/10.5281/zenodo.25403307`), and updated author attribution to River Tamoor Baig (ORCID `0009-0007-9272-9577`).
