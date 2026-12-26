---
id: gaia-dr4-tic34040424-precessing-eclipsing-triple
name: "TIC 34040424 (Gaia DR4 2334050846881528576): Eight-Year Eclipse Turnaround, Changing Eclipse Separation, and Three-Body Photodynamics"
short_description: "G=10.7 Gaia DR4 triple: 8-yr TESS eclipse turnaround, +1.22d shift, 66m ETVs & rtol=1e-12 3-body photodynamics"
claim: "Five homogeneous 2-minute NASA TESS SPOC sectors (Sectors 2, 29, 69, 96, 107; 2018.66-2026.66; CROWDSAP = 0.9940-0.9991; TIC v8.2 Rcont = 0.0009) combined with raw ESA Gaia DR4 epoch products (68 OrbitalAlternativeMultiple AL transits at 33.7 uas RMS, 36 SB1SB1 RVs at 0.932 km/s RMS, plus 5 held-out valid RVs at 1.50 km/s) reveal a directly measured eight-year primary eclipse turnaround, a +1.217 d (+29.2 h) change in primary-to-secondary separation modulo the 20.8561399 d linear primary ephemeris, and 65.74-min primary / 43.62-min secondary eclipse timing variations (ETVs) in the Gaia DR4 hierarchical triple TIC 34040424 (TYC 6988-542-1, Gaia DR4 2334050846881528576, G = 10.698; d = 185.5 pc raw, 183.5 pc ZP-corrected, 183.6 pc fitted). Gaia DR4 NssOrbitalAlternativeValidationCriteriaK2A0 (zero-based row 719, strict_sample = True) already validates the astrometric triple with Delta BIC (K1 - K2) = +65.32 (Delta BIC_K0 = +215.09) and a 98.07% prograde mutual-inclination posterior peaking at 14-15 deg (sharing Gaia astrometry). Quadratic limb-darkened fits across all five sectors (4,309 dof, rchi2 = 0.9793 PDCSAP, 0.9697 SAP; shared k = 0.29821 +/- 0.00101) trace primary b/R1 = 0.859 -> 0.714 -> 0.204 -> 0.287 -> 0.532 (depths 62.7 -> 100.8 -> 94.8 ppt; model-free w40 = 3.37 -> 6.73 -> 6.57 -> 5.75 h), while periastron secondaries stay steady at 7.053 +/- 0.064 ppt (chi2 = 3.07 / 4 dof). SPOC Target Pixel File difference imaging (Sectors 2, 69, 107) pins primaries within 0.025\"-0.065\" and disfavors both tested resolved neighbors (Delta chi2 >= +146.7). Re-converged multistart DOP853 (rtol = 1e-12, atol = 1e-14; verified to 1e-13) three-body photodynamical modeling under adopted Gaia-band light caps (0 <= f2, f3 <= 0.15; uncapped 180-deg-node mirror reaches chi2_data = 86.29 with f1/f2/f3 = 0.350/0.449/0.201, disfavored by the 7.05 ppt secondary and single-lined RVS) favors the prograde upward-crossing family M3_pro_cross_lt90 (chi2_data = 86.59 / 99 nominal dof, pure-data -2 ln L = 79.49, penalized -2 ln L = 79.58, primary ETV RMS 0.057 min or 3.4 s, secondary RMS 1.150 min) over the closest converged rival by Delta(-2 ln L_pen) = +294.8 (+294.77; pure-data +293.78). Anchored by the weak nss_masses prior along a shallow pure-data mass valley (Delta chi2_data = 1.75 over m1 in [0.95, 1.25] Msun), the fit yields m1 = 1.058 +/- 0.077, m2 = 0.343 +/- 0.016, m3 = 0.160 +/- 0.011 Msun, R1 = 1.131 +/- 0.027, R2 = 0.337 +/- 0.008 Rsun, and i_mut = 16.07 +/- 0.30 deg. Across the conditional nominal ephemeris and 18-case nonlinear profile/sensitivity envelope, trajectories infer three 90-deg crossings in 2024 August-October, primary turn-off in late 2028 (2028 Nov 19 last nominal >= 5 ppt primary at 6.12 ppt; 2028 Dec 10 graze at 0.92 ppt), and secondary loss below 1 ppt after 2031 Feb 2 (2031 May 18 at 0.36 ppt; sub-0.1 ppt geometric grazes through 2031 Sep 20 before clean exit Oct 11)."
claim_type: new discovery
kind: hierarchical-triple-precessing-eclipses
uat:
  - Multiple stars
  - Trinary stars
  - Eclipsing binary stars
  - Astrometric binary stars
moving: false
discoverer: "River Tamoor Baig (@AlchemistChaos)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: findings/assets/gaia-dr4-tic34040424-precessing-eclipsing-triple/figure.webp
  figure_caption: "Original four-panel dossier figure for TIC 34040424 (TYC 6988-542-1 / Gaia DR4 2334050846881528576): (a) five homogeneous 2-minute SPOC primary transits (2018-2026) with joint limb-darkened fits (rchi2 = 0.98, k = 0.2982); (b) Bryson-style TPF difference-image localization (Sectors 2, 69, 107) pinning primaries to 0.025\"-0.065\" and disfavoring tested neighbors (Delta chi2 >= +147); (c)-(d) initial rtol = 1e-10 three-body ETV and inclination fit (0.24/1.24 min RMS, m1 = 1.11 Msun, i_mut = 16.2 deg). See the v1.5.2 text, summary table, and Corrections below (and s6c_reconverge_rtol1e12.py) for the re-converged rtol = 1e-12 solution (chi2_data = 86.59, primary RMS 0.057 min / 3.4 s, m1 = 1.058 +/- 0.077 Msun, i_mut = 16.07 +/- 0.30 deg, closest rival +294.8) and 18-case nonlinear turn-off envelope."
coords:
  ra_deg: 358.817805
  dec_deg: -27.861579
  epoch_mjd: null
identifiers:
  - "Gaia DR4 2334050846881528576"
  - "Gaia DR3 2334050846881528576"
  - "TIC 34040424"
  - "TYC 6988-542-1"
summary_rows:
  - label: Converged 3-body orbit
    value: "20.83 d (1.06+0.34 Msun) in 304.9 d (+0.16 Msun), i_mut = 16.07 +/- 0.30 deg"
    dim: "rtol=1e-12 DOP853: chi2_data = 86.59 / 99 nom dof, pen -2 ln L = 79.58, 68 AL (33.7 uas), 36 RV (0.932 km/s); m1 prior-dependent along shallow valley"
  - label: TESS eclipse turnaround
    value: "b/R1: 0.859 -> 0.714 -> 0.204 -> 0.287 -> 0.532 (w40: 6.73 -> 6.57 -> 5.75 h)"
    dim: "5 homogeneous 2-min SPOC sectors (2018-2026, Rcont = 0.0009, CROWDSAP >= 0.994); LD rchi2 = 0.98 (PDC/SAP); steady 7.053 +/- 0.064 ppt secondaries"
  - label: Separation shift & ETVs
    value: "+1.217 d (+29.2 h) shift; 65.7-min ETVs fit to 0.057 min (3.4 s) RMS"
    dim: "Secondary ETV RMS 1.150 min; mean d(omega_1)/dt = +1.935 deg/yr, Delta e_in = -0.01327; K2A0 row 719 K1 - K2 = +65.32 (98.07% prograde)"
  - label: Pixel-level TPF vetting
    value: "PRI r = 0.025\"-0.065\" (3s < 0.39\"-0.97\"); 2 tested neighbors Delta chi2 >= +147"
    dim: "SPOC TPFs (Sec 2, 69, 107); ~110 deg CCD 2-to-4 offset flip on 7.05 ppt SEC supports ~0.1 px systematic; sub-arcsecond AO imaging still needed"
  - label: Conditional turn-off envelope
    value: "PRI >= 5 ppt ends 2028 Nov 19 (6.12 ppt; Dec 10 graze 0.92 ppt); SEC >= 1 ppt 2031 Feb 2"
    dim: "Closest rival loses by Delta(-2 ln L_pen) = +294.8; SEC 2031 May 18 0.36 ppt, grazes through Sep 20 before Oct 11 exit (18-case nonlinear envelope)"
reproduce:
  command: "python3 code/wave10/tess_precessing_triples_survey/s6a_fetch_tic34040424_tpfs_and_dr4.py && python3 code/wave10/tess_precessing_triples_survey/s6b_tic34040424_tpf_and_eclipses.py && python3 code/wave10/tess_precessing_triples_survey/s6c_reconverge_rtol1e12.py"
  files:
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/agy_alpha/infra/datalink_fetch.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/data/schemas/dza_healpix_tiles.csv"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/s6a_fetch_tic34040424_tpfs_and_dr4.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/s6b_tic34040424_tpf_and_eclipses.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/s6c_reconverge_rtol1e12.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/tess_lcs/tic_34040424_spoc2min_homogeneous.parquet"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/gaia_2am_TIC_34040424.parquet"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/s4c_homogeneous_spoc2min_receipt.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/tic34040424_package/s6a_fetch_receipt.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/tic34040424_package/s6b_tpf_and_ld_eclipses.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/tic34040424_package/s6c_photodyn_converged_rtol1e12.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/tess_precessing_triples_survey/tic34040424_package/tic34040424_photodyn_curves_rtol1e12.npz"
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.5.2"
  data_inputs: "Public ESA Gaia DR4 (nss_multiple_orbits, NssOrbitalAlternativeValidationCriteriaK2A0, gaia_source, EpochAstrometry, RvsEpochParametersSingle, EpochPhotometry, NssEpochFlags), 2' Gaia DR3 cone, and MAST NASA TESS 2-min SPOC light curves (Sectors 2, 29, 69, 96, 107; DOI 10.17909/t9-nmc8-f686) and Target Pixel Files (Sectors 2, 69, 107; DOI 10.17909/t9-yk4w-zc73). Converged float64 state vectors archived in v1.5.2: https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307)."
credit:
  observed_by: "ESA Gaia (DPAC); NASA TESS (MAST/SPOC)"
  measured_by: "River Tamoor Baig (Independent Researcher, ORCID 0009-0007-9272-9577; with Google Antigravity and independent Codex verification)"
  found_by: "Gaia DR4 nss_multiple_orbits N-body precession survey (2,549 two-orbit sources screened, 1,102 OAM, 244 selected, 241 integrated), 5-sector 2-min TESS SPOC verification, pixel-level TPF localization, and converged rtol=1e-12 3-body photodynamical modeling by River Tamoor Baig."
data:
  survey: "Gaia DR4 + Gaia DR3 + TESS"
  release: "Gaia DR4 (Dec 2026) & TESS Sectors 2-107"
  usage_rules: "Public ESA Gaia DR4/DR3, MAST TESS, and VizieR archival data."
known_check:
  date: "2026-12-22"
  sources:
    - "Checked SIMBAD (TYC 6988-542-1, PM*), VizieR (VSX, GCVS, WDS, INT4, SB9, Tokovinin MSC, Prsa+22, Gaia DR3 VEB), ExoFOP-TESS TOI/CTOI lists, and Skydex (no prior eclipsing-binary characterization or eclipse-evolution study found)"
    - "Existing Gaia DR4 astrometric triple classification credited explicitly: NssOrbitalAlternativeValidationCriteriaK2A0 row 719 (strict_sample = True, Delta BIC K1 - K2 = +65.32, 98.07% prograde mode 14-15 deg, sharing Gaia astrometry)"
reported_to: "Draft manuscript and converged rtol=1e-12 package archived in v1.5.2 at https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307; GitHub https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2)"
---

## Plain-language summary

TIC 34040424 is an isolated 10.7-magnitude Sun-like star (183.6 pc fitted; Sculptor) cataloged by Gaia DR4 as a compact triple: a solar-type primary and M3 dwarf on a 20.8-day orbit, orbited every 305 days by an M5 tertiary inclined 16.1 degrees. Five 2-minute TESS SPOC sectors (2018-2026) show primary transits deepening 60% through 2023 before turning around in 2025-2026, while steady 7.05-ppt secondaries drift forward 29.2 hours with 65.7-minute ETVs. A converged Newtonian three-body model fits primary timings to 3.4 seconds RMS, infers three 90-degree crossings in 2024, and predicts late-2028 primary and 2031 secondary turn-off.

## Introduction

Screening `2,549` two-orbit sources in Gaia DR4 `nss_multiple_orbits` and `_supp` (`1,102` OAM; `244` selected; `241` integrated) isolated `TIC 34040424` (`TYC 6988-542-1`, `Gaia DR4 2334050846881528576`, `G = 10.698`, `Rcont = 0.0009`). Gaia DR4 `K2A0` (row `719`, `strict_sample = True`) validates the astrometric triple (`Delta BIC K1 - K2 = +65.32`, `Delta BIC_K0 = +215.09`, `98.07%` prograde mode `14-15 deg`). External catalogs through 2026 December 22 list no prior eclipsing-binary characterization or joint photodynamical model.

## Methods

I combined five 2-minute TESS SPOC sectors (`2, 29, 69, 96, 107`, `74,781` cadences, `CROWDSAP >= 0.994`), three SPOC Target Pixel Files (`2, 69, 107`, `144.5 MB`), and raw Gaia DR4 epochs (`68` OAM AL transits, `36` SB1SB1 RVs, `5` held-out valid RVs). TPF difference imaging used Bryson-style empirical shifted templates (`200` bootstraps, `100` null injections) and forced `5x5` neighbor tests. Light curves used exposure-integrated quadratic limb darkening (`0.0034 ppm` quadrature accuracy) across `PDCSAP`, `SAP`, Claret grids, and `w40` widths. All `123` observables were fit simultaneously on `BJD_TDB` via multistart `DOP853` (`rtol = 1e-12, atol = 1e-14`, verified to `1e-13`, `Delta chi2 = 5.5e-4`) across all seven family-enforced branches with exact fitted-parallax light caps (`0 <= f2, f3 <= 0.15`, `pi_phys >= 1.0 mas`) and one weak `nss_masses` prior (`1.0342 +/- 0.082 Msun`) tracked separately.

## Results

1. **Eclipse Turnaround and TPF Localization:** Limb-darkened fits (`4,309` dof, `rchi2 = 0.9793` `PDCSAP`, `0.9697` `SAP`, `k = 0.29821 +/- 0.00101`) trace `b/R1 = 0.859 -> 0.714 -> 0.204 -> 0.287 -> 0.532` (depths `62.7 -> 100.8 -> 94.8 ppt`; `w40 = 3.367 -> 4.787 -> 6.730 -> 6.568` [S96, CCD 2] `-> 5.755 h` [S107, CCD 4]). Periastron secondaries stay steady at `7.053 +/- 0.064 ppt` (`chi2 = 3.07 / 4`) and drift `+1.217 d` (`+29.20 h`) modulo `20.8561399 d` with `65.74-min` primary and `43.62-min` secondary ETVs. TPF localization pins primaries within `0.025"-0.065"` (internal `3-sigma < 0.39"-0.97"`) and disfavors both tested Gaia neighbors (`13.34"` `G = 21.01`: `Delta chi2 = +146.7 to +578.9`; `65.36"` `G = 16.26`: `+197.0 to +784.3`), while an `~110 deg` CCD 2-to-4 secondary flip points to an `~0.1 px` detector systematic.
2. **Converged `rtol = 1e-12` Fit and Mass Valley:** Under `0 <= f2, f3 <= 0.15`, `M3_pro_cross_lt90` reaches `chi2_data = 86.59` / `99` nom dof (`rchi2 = 0.875`, pure-data `-2 ln L = 79.49`, penalized `-2 ln L = 79.58`, `chi2_prior = 0.082`), matching `68` AL transits (`33.7 uas` RMS), `36` RVs (`0.932 km/s`; `5` held-out `1.50 km/s`), primary ETVs to `0.057 min` (`3.4 s`) RMS, and secondary ETVs to `1.150 min` RMS (`Delta e_in = -0.01327`, `<d(omega_1)/dt> = +1.935 deg/yr`). The closest converged rival (`M3_pro_nocross_gt90`) loses by `Delta(-2 ln L_pen) = +294.8` (`+294.77`; pure-data `+293.78`; opposite-quadrant `+398.82`, downward `+878.00`, retrograde `>= +1,641`). Without upper caps, a `180 deg`-node luminous mirror reaches `chi2_data = 86.29` with `(f1, f2, f3) = (0.350, 0.449, 0.201)`, disfavored by the `7.053 ppt` secondary and single-lined RVS. Because pure-data `chi2_data` varies by only `1.75` across `m1 in [0.95, 1.25] Msun`, `m1 = 1.058 +/- 0.077 Msun` is prior-dependent along a shallow mass valley, with `m2 = 0.343 +/- 0.016`, `m3 = 0.160 +/- 0.011 Msun`, `R1 = 1.131 +/- 0.027`, `R2 = 0.337 +/- 0.008 Rsun`, and `i_mut = 16.07 +/- 0.30 deg`.
3. **Conditional Ephemeris and 18-Case Nonlinear Envelope:** Across 10 fixed-`m1` (`0.85-1.25 Msun`) profile fits, 7 light/AL/prior sensitivity runs, and Claret radii, models infer three `90 deg` crossings in `2024.597-2024.783 TDB`. Separating detectable flux loss from geometric contact, the last nominal `>= 5 ppt` primary falls `2028 Nov 19` (`6.12 ppt`, `T14 = 3.28 h`; holds for `m1 >= 0.90 Msun`), followed by a `0.92 ppt` graze on `2028 Dec 10` (last geometric primary in all 18 cases) and miss `Dec 31`. The last nominal `>= 1 ppt` secondary falls `2031 Feb 2` (`1.005 ppt`; `2030 Dec 23` to `2031 Apr 6` across the profile), dropping to `0.36 ppt` on `2031 May 18`, while sub-`0.1 ppt` grazes continue through `2031 Sep 20` (`0.023 ppt`) before clean exit `Oct 11`.

## Discussion

Priority follow-up includes optical/NIR echelle spectroscopy (`R >= 40,000`, HARPS/FEROS/CHIRON) to break the `m1` degeneracy and bound third light, multi-longitude `2027-2029` transit photometry (`2028 Aug-Sep` Chile; `Dec 10` eastern Australia), and AO/speckle imaging.

## Corrections

- **2026-12-25 (`v1.5.2`):** Updated to the converged `rtol = 1e-12, atol = 1e-14` fit (`s6c_reconverge_rtol1e12.py`; `chi2_data = 86.59`, penalized `-2 ln L = 79.58`, primary RMS `0.057 min` / `3.4 s`, prior-dependent `m1 = 1.058 +/- 0.077 Msun`, `i_mut = 16.07 +/- 0.30 deg`, rival `+294.8`, `K2A0` `K1 - K2 = +65.32`), added the 18-case nonlinear turn-off envelope (`2028 Nov 19` `6.12 ppt` / `Dec 10` `0.92 ppt` primary; `2031 Feb 2` `>= 1 ppt` / `May 18` `0.36 ppt` / grazes through `Sep 20` before `Oct 11` exit secondary), and linked `v1.5.2` (`https://doi.org/10.5281/zenodo.25633718`, Concept `https://doi.org/10.5281/zenodo.25403307`, GitHub `https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2`).
