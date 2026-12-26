---
id: gaia-dr4-hip11526-massive-faint-companion
name: "HIP 11526 (HD 15305 / Gaia DR4 131473694870545152): Nearby F-Type Pulsator with a Dynamically Massive, Optically Faint Companion System"
short_description: "Nearby (134-135 pc) F1-F2V pulsator with dynamically massive (3s>=1.87 Msun), optically faint (Delta G>=4.80) companion"
claim: "Coordinate-specific joint Gaia DR4 (52 AGIS-clean EpochAstrometryGoldenSample AL transits, RMS 52.9 uas, 53.3-sigma acceleration; 23 valid RvsEpochParametersSingle velocities) and Brandt HGCA astrometry (2x2 block-diagonal covariance, Hipparcos RA 1991.3 / Dec 1991.6 fit epochs, official DR4 tentative_parallax_bias = -60.67 uas, empirical rescaling) of the nearby F1-F2V pulsator HIP 11526 (HD 15305, BD+29 419, TYC 1778-529-1, TIC 118417718, NSV 15517, Gaia DR4 131473694870545152; G = 8.463, V = 8.534, catalog ZP-corrected d = 133.7 pc, orbital-fit profiled d = 135.1 pc) identifies a dynamically massive, optically faint outer companion with no prior compact-object claim found through 2026 December 22 (prior PMa in HGCA chi2 = 73,030 and Kervella et al. 2022 180.3-sigma; DR4 lists a folded 1995 d OrbitalPoorlyConstrained entry and 2.888 d SB1). Searching short (15-95 yr) and long (95-520 yr) branches at M1 = 1.50 Msun yields best-found chi2 = 68.44 (M3 = 2.184 Msun, P = 52.05 yr, e = 0.371, i = 133.9 deg), conditional profile Delta chi2(1.45 Msun) = +64.25 ((Delta chi2)^1/2 = 8.02, a conditional profile scale rather than an 8-sigma Gaussian remnant detection), continuous Delta chi2 = 9 floor M3 >= 1.868 Msun (1.858 Msun finer DR3 epochs; 1.874 Msun zero-RV), and an open upper tail reaching 3.0-4.2 Msun (520 yr ceiling), weakening to (Delta chi2)^1/2 = 2.73-3.28 without Hipparcos proper motion and remaining conditional on one outer orbit. Branch-specific variability-induced photocenter motion (VIM, N = 48 Gaia G+AL transits over 0.137 mag) limits constant light inside Gaia's AL window to l_G < 0.0119 (Delta G >= 4.80, 3-sigma) at 52 yr (< 0.0189 / Delta G >= 4.3 at 37 yr; < 0.0075 / >= 5.3 at 138 yr; < 0.0059 / >= 5.6 at 292 yr), awaiting color-centroid and partial-window injection tests. Consistent 3.0 Gyr solar MIST modeling disfavors single MS stars and bright MS+MS pairs, leaving a 2.2-4.2 Msun NS/mass-gap BH, cool double WD (~1.1+1.1 Msun), or hybrid 1.30 Msun WD + 2x0.45 Msun (l_G = 0.0054, Delta Ks = 3.14) / faint multiple (6x0.37 Msun, l_G = 0.0090); by contrast, 4x0.55 Msun (l_G = 0.0241) exceeds all full-capture VIM limits (0.0059-0.0189) and is excluded under full AL-window capture, surviving only under partial capture or wider separation. TESS S18 supports gamma Dor pulsation (f1 = 0.5011 c/d, Gaia G-RV rho = -0.916), while 2.888 d SB1 separation needs >= 244 d spectroscopy. 2027 northern follow-up pairs all-PA speckle/NIR AO, time-series spectroscopy, and conditional HST/COS BOA/MIRRORB + G140L/1105 FUV (Cycle 35 deadline 2027-04-01) explicitly gated on full STScI BOP/ETC screening."
claim_type: new discovery
kind: compact-object-candidate
uat:
  - Astrometric binary stars
  - Neutron stars
  - Stellar mass black holes
  - White dwarf stars
  - Gamma Doradus variable stars
moving: false
discoverer: "River Tamoor Baig (@AlchemistChaos)"
discovered_date: "2026-12-22"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-hip11526-massive-faint-companion/figure.webp
  figure_caption: "Multi-epoch astrometric, VIM, and pulsation audit for HIP 11526 (HD 15305 / Gaia DR4 131473694870545152): (a) 100-yr proper-motion arc and illustrative Tycho-favored 138 yr (2.26 Msun) orbit; (b) 0.8-6.0 Msun multi-branch conditional profile (M1 = 1.50 Msun, chi2 = 68.44, continuous 3-sigma floor 1.868 Msun, zero-RV and zero-pm_HIP sensitivity curves); (c) 3.0 Gyr MIST Delta Ks vs Delta G matrix with the 138 yr VIM line (f_const < 0.0075, Delta G >= 5.3) and illustrative AO reach (see v1.5.2 text for all branch-specific VIM limits including l_G < 0.0119 / Delta G >= 4.80 at 52 yr and full-capture exclusion of 4x0.55 Msun at l_G = 0.0241); (d) TESS Sector 18 gamma Dor periodogram and Gaia G-RV correlation (rho = -0.916)."
coords:
  ra_deg: 37.150826
  dec_deg: 29.736870
  epoch_mjd: null
identifiers:
  - "HIP 11526"
  - "HD 15305"
  - "BD+29 419"
  - "TYC 1778-529-1"
  - "TIC 118417718"
  - "NSV 15517"
  - "Gaia DR4 131473694870545152"
summary_rows:
  - label: Dynamical companion mass
    value: "Delta chi2 = 9 floor >= 1.868 Msun (M1 = 1.50); open upper tail to 4.2 Msun"
    dim: "Best found 2.184 Msun at 52.05 yr (chi2 = 68.44); conditional (Delta chi2)^1/2 = 8.02 full HGCA (8.06 zero-RV), weakening to 2.73-3.28 without pm_HIP"
  - label: Branch-specific VIM limits
    value: "52 yr: l_G < 0.0119 (Delta G >= 4.80, 3-sigma); 138/292 yr: >= 5.3 / 5.6"
    dim: "N = 48 Gaia G+AL transits (0.137 mag); 37 yr limit < 0.0189 (Delta G >= 4.3); applies within Gaia AL window, awaits color-centroid/partial-capture tests"
  - label: Viable vs excluded multiples
    value: "NS/BH, cool DWD, hybrid 1.30 WD+2x0.45 Msun, or 6x0.37 Msun viable"
    dim: "4x0.55 Msun (l_G = 0.0241) exceeds all full-capture VIM limits (0.0059-0.0189) and is excluded under full AL capture (survives only if partial/wider)"
  - label: Primary pulsation & 2.888 d SB1
    value: "TESS S18 gamma Dor pulsator (f1 = 0.5011 c/d, 14.75 mmag); G-RV rho = -0.916"
    dim: "F1-F2V (Teff = 6712-6958 K); 0.3463 vs 0.3504 c/d unresolved in 1 TESS sector (needs >= 244 d baseline; residual K = 2.18 +/- 0.45 km/s)"
  - label: 2027 northern follow-up
    value: "All-PA speckle + NIR AO + spectroscopy; conditional HST/COS (BOP/ETC gated)"
    dim: "2027.8 branches span 82.6-415.6 mas; COS BOA/MIRRORB + G140L/1105 (Cycle 35 deadline 2027-04-01) requires full STScI BOP/ETC & GALEX FUV screening"
reproduce:
  command: "python3 code/wave10/track10B_dark_tertiaries/step6_hip11526_dual_audit_rebuild.py && python3 code/wave10/track10B_dark_tertiaries/step7_rebuild_wave10b_plots.py"
  files:
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/redteam_10B/rt10b_3_independent_orbits_and_resolved_window.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/track10B_dark_tertiaries/step6_hip11526_dual_audit_rebuild.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/track10B_dark_tertiaries/step6a_bd29_419_antiscoop_and_galex.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/track10B_dark_tertiaries/step7_rebuild_wave10b_plots.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/track10B_dark_tertiaries/cache/step6_hip11526_dual_audit_rebuild.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/code/wave10/track10B_dark_tertiaries/cache/step6a_bd29_419_antiscoop_and_galex.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/outputs/publication/hip11526_ao_package/HIP11526_2027_OBSERVING_BRIEF.md"
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.5.2"
  data_inputs: "Public ESA Gaia DR4 (EpochAstrometryGoldenSample, RvsEpochParametersSingle, EpochPhotometry, XpContinuousMeanSpectrum, nss_two_body_orbit, nss_masses), Brandt HGCA-EDR3, Hipparcos-1/2, Tycho-2, 2MASS (Ks = 7.714), AllWISE, GALEX AIS (J022836.1+294411 FUV/NUV), TESS Sector 18 2-min SPOC lightcurve, and 3.0 Gyr solar MIST v1.2 isochrones. Release v1.5.2: https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307)."
credit:
  observed_by: "ESA Hipparcos & Gaia (DPAC); NASA TESS; 2MASS; WISE; GALEX"
  measured_by: "River Tamoor Baig (Independent Researcher, ORCID 0009-0007-9272-9577; with Google Antigravity and independent Codex verification)"
  found_by: "Short-period Gaia DR4 NSS and HGCA screening, coordinate-specific raw-epoch multi-branch orbital modeling, VIM photocenter analysis, TESS Sector 18 forensics, and adversarial verification by River Tamoor Baig."
data:
  survey: "Gaia DR4 + Hipparcos/HGCA + TESS S18 + 2MASS + AllWISE + GALEX"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "Public ESA Gaia/Hipparcos, NASA MAST/TESS, 2MASS, AllWISE, GALEX, and VizieR archival data."
known_check:
  date: "2026-12-22"
  sources:
    - "Local known_compact_objects.csv (23,495 IDs), Gaia DR4 bh_two_body_orbit, and published_exclusions (0 hits)"
    - "Six-alias search (HIP 11526, HD 15305, BD+29 419, TYC 1778-529-1, TIC 118417718, 131473694870545152) across skydex.org/llms.txt, arXiv, and Zenodo (0 compact-object claims)"
    - "VizieR multiplicity catalogs (WDS, INT4, ORB6, SB9, Tokovinin MSC, HIP1 DMSA, eRASS1: 0 resolved companions; prior PMa in HGCA chi2 = 73,030 & Kervella+22 180.3-sigma; cached Skiff 1979RA......9..479C 'composite?' remark noted)"
reported_to: "Prepared for AAS Research Notes (RNAAS); archived in v1.5.2 at https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307; GitHub https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2)"
---

## Plain-language summary

At `133.7-135.1 pc` (`G = 8.463`, Triangulum), **HIP 11526** (`HD 15305`, `Gaia DR4 131473694870545152`) is an F1-F2V gamma Doradus-like pulsator with a strong Hipparcos-Gaia proper-motion anomaly (HGCA `chi2 = 73,030`; Kervella et al. 2022, `180.3-sigma`). Fitting 52 Gaia DR4 AL transits, 23 radial velocities, and coordinate-specific Hipparcos-Gaia proper motions indicates a massive outer companion (`Delta chi2 = 9` floor `>= 1.868 Msun`, open tail to `4.2 Msun`), while variability-induced photocenter motion (`VIM`) restricts constant light to `< 0.0119` (`Delta G >= 4.80`, 3-sigma) at `52 yr`, leaving a dormant neutron star or mass-gap black hole, cool double white dwarf, or hybrid WD plus M-dwarf multiple viable for 2027 northern observations.

## Methods

1. **Multi-Branch Orbit Modeling:** I jointly fit `52` AGIS-clean `EpochAstrometryGoldenSample` AL transits (`53.3-sigma` acceleration, RMS `52.9 uas`), `23` `RvsEpochParametersSingle` velocities, and `2x2` block-diagonal HGCA proper motions using coordinate-specific Hipparcos fit epochs (`RA 1991.3`, `Dec 1991.6`; ref `1991.25`), HGCA spin ratios, linear parallax profiling (`tentative_parallax_bias = -60.67 uas`; profiled `7.403 mas` / `135.1 pc`, catalog `7.482 mas` / `133.7 pc` for SED checks), and empirical rescaling (`s_AL = 1.388`, `s_RV = 4.936`), searching short (`15-95 yr`) and long (`95-520 yr`) branches over `M3 = 0.8-6.0 Msun` at `M1 = 1.50 Msun`.
2. **Branch-Specific VIM, MIST Contrast, and Pulsation Audit:** Across `N = 48` Gaia `G`+`AL` transits (`0.137 mag`), I fit cubic sky motion plus Wielen (1996) VIM per orbital branch. Contrast used a `3.0 Gyr` solar MIST v1.2 isochrone across mixed-`alpha` dynamics and 2MASS photometry (`V - Ks = +0.820` vs `N = 163` controls, median `0.840`), paired with TESS Sector 18 (`N = 14,762`, `23.76 d`) and simultaneous Gaia `G`-RV epochs.

## Results and Caveats

- **Mass Floor and Conditional Caveats:** Full `HGCA + AL + RV` gives `chi2 = 68.44` (`M3 = 2.184 Msun`, `P = 52.05 yr`, `e = 0.371`, `i = 133.9 deg`), conditional `Delta chi2(1.45 Msun) = +64.25` (`(Delta chi2)^1/2 = 8.02`; `8.06` / `>= 1.874 Msun` without RVs), and continuous `Delta chi2 = 9` floor `M3 >= 1.868 Msun` (`1.858 Msun` finer DR3 epochs; `1.684-1.948 Msun` for `M1 = 1.20-1.64 Msun`). Upper families reach `3.00 Msun` (`292.3 yr`, `+3.29`, `412.6/415.6 mas` at `2027.5/2027.8`; short `37.00 yr`, `+5.63`, `84.8/82.6 mas`, `PA 173.5/170.7 deg`), `3.50 Msun` (`+3.61`), and `4.20 Msun` (`+7.94`, `520 yr` ceiling); an approximate `1905-1991` Tycho-2 chord favors `138.26 yr`, `2.260 Msun` (`chi2_tyc = 73.56`, `314.1/316.2 mas`). Crucially, `(Delta chi2)^1/2` is a conditional profile scale, not an `8-sigma` remnant detection: omitting `pm_HIP` yields `3.28` (`M1 = 1.50`), `2.73` (`M1 = 1.39`), and `2.90` (`rho_AL = 0.25`), and a two-Keplerian counterexample reaches `chi2 ~ 73.3` before Tycho-2 (`~120` with Tycho-2).
- **VIM Limits and Companion Classes:** Branch-specific constant-light limits inside Gaia's AL window are `f_const = +0.00252 +/- 0.00311` (`3-sigma < 0.0119`, `Delta G >= 4.80`) at `52 yr`, `< 0.0189` (`>= 4.3`) at `37 yr`, `< 0.0075` (`>= 5.3`) at `138 yr`, and `< 0.0059` (`>= 5.6`) at `292 yr` (awaiting color-centroid and partial-window injection tests). Single MS stars and bright pairs are disfavored (`DR4 XP bp_rchi2 = 44.5` and `GALEX NUV Nafl = 8` excluded; separate `GALEX J022836.1+294411` FUV `15.676 +/- 0.029 AB`, `Fafl = 0`, `1.52"` from NUV needs image/nonlinearity vetting and probes broad FUV rather than `130 nm`). Viable classes are: (1) a `2.2-4.2 Msun` NS or mass-gap BH; (2) a cool double WD (`~1.1 + 1.1 Msun`, `~4.06e-17 erg s^-1 cm^-2 A^-1` at `130 nm` at `135.1 pc`); or (3) a hybrid `1.30 Msun WD + 2 x 0.45 Msun` (`l_G = 0.0054`, `Delta G = 5.67`, `Delta Ks = 3.14`, `chi2_tyc = 74.01`) or faint multiple (`6 x 0.37 Msun`, `l_G = 0.0090`, `Delta Ks = 2.39`). Notably, `4 x 0.55 Msun` (`l_G = 0.0241`) exceeds all full-capture VIM limits (`0.0059-0.0189`) and is excluded under full AL-window capture, surviving only under partial capture or wider separation.
- **Pulsation and `2.888 d` SB1:** TESS S18 confirms gamma Dor pulsation (`f1 = 0.5011 c/d`, `14.75 mmag`) and tight Gaia `G`-RV correlation (`rho = -0.916`, `N = 21`), while `f_SB1 = 0.3463` vs TESS `0.3504 c/d` (`Delta f = 0.0041 c/d`) needs `>= 244 d` baseline (`K = 2.18 +/- 0.45 km/s`).

## 2027 Observing Plan

Northern follow-up in 2027 August-2028 January (`V = 8.53`, `Dec = +29.7 deg`) comprises: (1) all-PA (`0-360 deg`) sub-`0.10"` speckle (Gemini-N/'Alopeke, WIYN/NESSI) covering the short `37 yr` branch (`82.6 mas`, `PA 170.7 deg` at `2027.8`); (2) all-PA `0.08"-0.60"` NIR AO (`Ks, H`; Keck/NIRC2, Palomar/PHARO) with measured contrast curves targeting the hybrid (`Delta Ks = 3.14`) and faint multiples (`0.15 Msun` at `Delta Ks = 6.34`); (3) time-series spectroscopy/photometry (HARPS-N, FIES; `>= 244 d` baseline) checking Skiff `1979RA......9..479C` `"composite?"` and `2027.8` RV (`+12.82`, `+5.53`, `+3.09`, or `+1.90 km/s`); and (4) conditional *HST*/COS FUV (`G140L/1105`, Cycle 35 deadline `2027-04-01`) via attenuated `BOA/MIRRORB` NUV acquisition (`V = 8.53` F1V trips BOP under `PSA MIRRORA/B` and `BOA MIRRORA`), explicitly gated on full STScI BOP/ETC screening (including GALEX FUV, reddening, and primary-wing subtraction).

## Corrections

- **2026-12-25 (`v1.5.2`):** Synced exact branch-specific VIM limits foregrounding `Delta G >= 4.80` (`l_G < 0.0119` at `52 yr`), explicitly qualified `4 x 0.55 Msun` (`l_G = 0.0241`) as excluded under full AL-window capture (surviving only under partial capture or wider separation), kept conditional *HST*/COS `BOA/MIRRORB` + `G140L/1105` (Cycle 35 deadline `2027-04-01`) explicitly gated on full STScI BOP/ETC screening, and linked `v1.5.2` (`https://doi.org/10.5281/zenodo.25633718`, Concept `https://doi.org/10.5281/zenodo.25403307`, GitHub `https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2`).
