---
id: wd-photometric-periods-four-wd-binaries
name: Four Periodic White-Dwarf Binary Candidates (2.63–7.87 h)
batch_count: 4
short_description: "WITHDRAWN (2026-12-26): Gaia DR4 already lists the periods of these four white dwarf binary candidates"
claim: "WITHDRAWN (2026-12-26) as not a new discovery: Gaia DR4's classifier table (vari_classifier_feature) already lists the periods of all four stars, and Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess listed GALEX J233155.4-471754 (18 December) and GALEX J103039.6-275438 (19 December) with these periods first. The measurements stand: TESS independently shows all four periods (2.63–7.87 h; Baluev FAP ≤7.7e-32), and the 0.24681 d that the ZTF catalogue of 2020 (J/ApJS/249/18) gives for GALEX J233031.2+520005 is a daily alias of 0.327831744 d."
claim_type: new discovery
status: withdrawn
withdrawn: true
kind: irradiated-wd-binary-candidate-catalogue
uat:
- White dwarf stars
- Close binary stars
- Common envelope binary stars
- Periodic variable stars
moving: false
discoverer: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
discovered_date: '2026-12-19'
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 352.630571
  dec_deg: 52.00138
  epoch_mjd: null
identifiers:
- TIC 632386014
- WDJ020936.77-250539.95
- Gaia DR3 5121265024601961472
- Gaia DR4 5121265024601961472
- GALEX J103039.6-275438
- WDJ103039.63-275438.60
- Gaia DR3 5467851842959399808
- Gaia DR4 5467851842959399808
- TIC 874589139
- GALEX J233155.4-471754
- WDJ233155.50-471755.46
- Gaia DR3 6528026659841832576
- Gaia DR4 6528026659841832576
- TIC 382463935
- GALEX J233031.2+520005
- WDJ233031.35+520005.28
- Gaia DR3 1991625199004379520
- Gaia DR4 1991625199004379520
- TIC 25771075
- ZTFJ233031.33+520005.0
summary_rows:
- label: Withdrawn (2026-12-26)
  value: Periods already in Gaia DR4
  dim: Table vari_classifier_feature; two of the four also earlier on Skydex (white-dwarf-periodic-candidates-gaia-dr4-ztf-tess)
- label: Sample funnel
  value: 82 vetted → 12 deep → 4 batched
  dim: 1 standalone (UCAC4 550); 2 dropped (DR4 periods)
- label: Claim breakdown
  value: 4 periods confirmed by TESS, 1 of them an alias-fix
  dim: All candidates pending phase-resolved RVs
- label: Period range
  value: 2.63–7.87 h (0.1094–0.3278 d)
  dim: 11.8–17.1 yr multi-survey baselines
- label: Detection floor
  value: Gaia ≤1.2e-11; TESS ≤7.7e-32
  dim: Baluev FAPs (permutation p<0.0025/0.0034)
- label: Notable flags
  value: j233155 S96 neighbor; j103039 crowding
  dim: tic-632386 43 S97 outliers; j233031 b=−8.9°
- label: Follow-up test
  value: 4–8 m phase-resolved spectroscopy
  dim: R≥3,000, 10–12 exposures/orbit for K1
viewer_data:
  export_pill: Period vs Gaia DR4 G error-scaled amplitude for the four batched WD binary candidates
  plot:
    mode: scatter
    title: 'Four WD binary candidates: orbital period vs. Gaia DR4 G amplitude (error-scaled)'
    x_label: Orbital period (h)
    y_label: Gaia DR4 G a1 (mag, error-scaled)
    series:
    - label: Period in Gaia DR4, confirmed by TESS (3)
      color: '#1d4ed8'
      style: markers
      points:
      - - 2.626
        - 0.0208
        - 0.0018
      - - 4.0082
        - 0.0757
        - 0.0021
      - - 6.0817
        - 0.035
        - 0.0008
    - label: Same, corrects an alias (1)
      color: '#0f766e'
      style: markers
      points:
      - - 7.868
        - 0.0198
        - 0.0008
reproduce:
  command: python3 findings/code/wd-photometric-periods-four-wd-binaries/verify.py
  files:
  - path: findings/code/wd-photometric-periods-four-wd-binaries/verify.py
    label: Runs all four component bundle verifiers and checks table.csv receipts
  - path: findings/code/wd-photometric-periods-four-wd-binaries/table.csv
    label: Four-object summary table with IDs, P±σ, T0, amplitudes, claim levels, and caveats
  - path: findings/code/wd-photometric-periods-four-wd-binaries/README.md
    label: Reproduction instructions and photometry.csv SHA-256 checksums
  repo: null
  data_inputs: ESA Gaia DR4 epoch photometry; NASA MAST TESS PRF light curves; IRSA ZTF zg/zr; Pan-STARRS DR2; SDSS DR12; GALEX AIS; 2MASS; VHS DR5; AllWISE/CatWISE2020.
credit:
  observed_by: ESA Gaia, NASA TESS, ZTF, Pan-STARRS, SDSS, LAMOST, 2MASS, VISTA VHS, WISE/CatWISE, GALEX
  measured_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
  found_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
data:
  survey: Gaia DR4, TESS, ZTF, Pan-STARRS DR2, SDSS, 2MASS, VHS DR5, AllWISE, CatWISE2020, GALEX
  release: Gaia DR4; TESS S1–S110; ZTF DR; PS1 DR2; SDSS DR12; VHS DR5; AllWISE; CatWISE2020; GALEX AIS
  usage_rules: All observations are public archive releases; cite originating surveys.
known_check:
  date: '2026-12-18'
  sources:
  - Gaia DR4 vari_*/NSS TAP, incl. vari_classifier_feature
  - CfA SIMBAD sim-id
  - Chen et al. (2020, J/ApJS/249/18)
  - Kosakowski et al. (2023, Table A2 / J/ApJ/950/141/tablea2)
  - Wang et al. (2026, arXiv:2603.10481)
  - Gentile Fusillo et al. (2019, 2021)
  - Vincent et al. (2024, A&A 682, A5)
  - VSX, Skydex
  result: 'Gaia DR4 vari_classifier_feature already lists all four periods as unvetted classifier inputs: 9.13945, 5.98772, 3.94631 and 3.05037 per day (log FAP -8.8 to -64.9) for TIC 632386014, GALEX J103039.6-275438, GALEX J233155.4-471754 and GALEX J233031.2+520005. Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess listed J233155 (18 December 2026, Gaia and TESS) and J103039 (19 December 2026, Gaia and ZTF) with these periods first. No period elsewhere for TIC 632386014 (3 non-variability SIMBAD bibcodes incl. Vincent+2024 XP DA) nor in Kosakowski+2023 Table A2, which lists J103039 and J233155 as variables; Chen+2020 gives 0.24681 d for J233031, a +1 d⁻¹ alias (Wang+2026 WD+M). Two other audited targets were dropped because Gaia DR4 vari_short_timescale already publishes their periods (TIC 1052091518, with ECL class; and one whose DR4 period we confirm within 1.4σ). Search logs in findings/code/<slug>/searches.json for each component.'
reported_to: not yet
---

> **WITHDRAWN (2026-12-26):** Gaia DR4 already lists the periods of all four stars; see Corrections.

## Plain-language summary

Four white dwarfs (three spectroscopically hot) brighten and fade smoothly every 2.6 to 7.9 hours in Gaia DR4 and TESS, with ZTF where available. Stronger red-band modulation and infrared excess point to heated cool companions. Gaia DR4's classifier table already lists the four periods; TESS confirms them.

## Introduction

Short-period detached white-dwarf binaries probe common-envelope evolution and companion irradiation, and need a trusted period first. Gaia DR4's table `vari_classifier_feature` lists periods for these four stars as unvetted input of its classifier. The Skydex entry `white-dwarf-periodic-candidates-gaia-dr4-ztf-tess` listed `GALEX J233155.4-471754` (18 December) and `GALEX J103039.6-275438` (19 December) with these periods before this one. `UCAC4 550-000280` was released separately.

## Methods

From 41,018 GF21 WDs (`P_WD>0.75`, `G<18.5`), 11,512 showed DR4 flags or excess scatter (`ratio≥2.2`/`z≥5.0`), yielding 82 vetted candidates (48 DR4 `ECL` (14 with DR4 periods), 19 TESS LS/eclipse, 15 priority var/X-ray/WD). Twelve zero-VSX/EB targets (8 `ECL`, 2 blank, 2 TESS) entered multi-survey follow-up (`Gaia G`, `1,800–2,700 s` `TESS PRF`, `ZTF`/`PS1`). Cuts required permutation `p≤0.01` (`n=400/300`, observed `<0.0025/0.0034`), `|P_G−P_T|/P_joint<5e-4`, `PRF S/N≥4.0`, and `Δχ²=χ²_nb−χ²_target≥9.0` (`>0` favors target). Five failed (`12−5=7`): 4 in period recovery, 1 in per-sector localization (`5396196464019146112`, `ΣΔχ²=−76.81`, `7.04″` neighbor). Of 7 audited, `UCAC4 550-000280` (nearest and brightest, with a contested companion type) is standalone, and two were dropped because Gaia DR4 `vari_short_timescale` already publishes their periods (`TIC 1052091518`, `0.165258447 d`, `ECL`; and one whose DR4 period we confirm within `1.4σ`). Baluev FAPs (`≤1.2e-11` Gaia, `≤7.7e-32` TESS) yield a white-noise bound of `82×1.2e-11=9.8e-10` across 82 trials, but `0/4` are RV-confirmed; astrophysical mimicry (spots, blends, ellipsoidal pairs) remains possible.

## Results

Full identifiers, coordinates, `T0`, and receipts reside in `table.csv`.

| Target | Claim level | `P` (d) | `G a1` (mag, scaled) | `TESS a1` (flux, scaled) | Prior lit |
|---|---|---|---:|---:|---|
| `TIC 632386014` | confirmed | `0.109415885±1.16e-7` | `0.0208±0.0018` | `0.0331±0.0025` | `GF19/21`, `Vincent+24` XP `DA` |
| `GALEX J103039.6-275438` | confirmed | `0.167008592±1.49e-7` | `0.0757±0.0021` | `0.1121±0.0072` | Kosakowski+23 Table A2 (`a,b`) |
| `GALEX J233155.4-471754` | confirmed | `0.253402145±1.64e-7` | `0.0350±0.0008` | `0.0490±0.0012` | Kosakowski+23 Table A2 (`a`) |
| `GALEX J233031.2+520005` | alias-correction | `0.327831744±7.48e-7` | `0.0198±0.0008` | `0.0350±0.0022` | Chen+20 `0.24681 d`; Wang+26 |

`GALEX J233031.2+520005` breaks Chen+2020's `+1 d⁻¹` alias (`zr/zg=3.41×`, `TESS/G_flux=1.90×`); for the other three TESS confirms the period of Gaia DR4's table (`TESS/G_flux=1.50–1.71×`; `j103039` `zr/zg=2.36×`).

## Discussion

Across all four, `1,800–2,700 s` bins smear narrow eclipses, and null `2P` subharmonic power cannot exclude equal-minima ellipsoidal variation; `BP/RP` scatter is high (`χ²/dof=4.8–24.5`), and `GF21` fits are companion-reddened. Flags: `tic-632386014` has marginal/aliased `zr` (`zg` null) and 43 `S97` outliers (`|flux|>0.6`/`>5σ` MAD; 60 at `4σ`); `j103039` has `contratio=48.1–66.1`, `χ²/dof=5.04`, singular `PS1 r`; `j233155` has `S96 Δχ²=−50.11` (`15.36″` neighbor) and scaled `S29` `0.0653±0.0324` (`2.0σ`, `χ²/dof=5.63`); `j233031` lies at `b=−8.9°` (`S17 Δχ²=−9.43`, `zr 2P` `2.5σ`). One stress test settles all four: 4–8 m phase-resolved spectroscopy (`R≥3,000`, `10–12` exposures/orbit, checking Zenodo `doi:10.5281/zenodo.7849976` for `j103039`/`j233155`). Phased Balmer RVs (`K1`) confirm binaries; flat lines indicate spots/blends, half-frequency RVs reveal `2P` ellipsoidal pairs.

## Corrections

- **2026-12-26 (Withdrawn as a discovery):** Gaia DR4's table `vari_classifier_feature` lists all four periods, and `white-dwarf-periodic-candidates-gaia-dr4-ztf-tess` listed two of them on Skydex first. The TESS measurements stand as independent confirmation, and the corrected alias of `GALEX J233031.2+520005` stands.
