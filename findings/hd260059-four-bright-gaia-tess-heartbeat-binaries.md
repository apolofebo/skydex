---
id: hd260059-four-bright-gaia-tess-heartbeat-binaries
name: HD 260059 (TIC 220114970) + 3 Bright Gaia x TESS Heartbeat Binaries
short_description: Four bright HD binaries matching Gaia DR4 tidal geometry in NASA TESS plus an 8-year n=17 oscillation in HD 260059
claim: "Archival candidate package for four bright HD eccentric binaries (HD 260059, HD 60448, HD 22562, HD 87702) whose independent NASA TESS SAP light curves match ESA Gaia DR4 spectroscopic orbital geometry (Kumar+1995 Eq. 44) within <19 deg in argument of periastron, led by flagship HD 260059 (TIC 220114970, Gaia DR4 3132149400771316480, G = 10.13, P = 9.39345 d, e = 0.4641) which also exhibits an n = 17 residual oscillation (513-702 ppm, 6.7-9.2x above the 76.71 ppm pure equilibrium-tide overtone floor) localized on the target pixel (0.20-0.52 px centroid) and phase-locked within 0.0792 cycles across four TESS sectors (6, 33, 87, 111; 2,905 days, 309 orbits) on its independent 6-eclipse clock (P_ecl = 9.3929706 d). Prior-art note: TIC 220114970 (HD 260059) was previously listed on SkyDex as an eclipsing-binary candidate by Project VULTUR (Gilang Adam @bO-05, vultur-sb1-eclipsing-candidates.md, 2026-12-17) without tidal heartbeat geometry or n = 17 oscillation analysis; HD 60448, HD 22562, and HD 87702 have 0 prior SkyDex finding entries. All four clear Callahan+2025 (112/112 rows), full-text NASA SciXplorer (0 heartbeat/tidal/TESS hits), and Harvard VizieR (VSX, J/A+A/647/A12, J/ApJS/259/16; HD 87702 listed only as EA). Explicit caveats: Strasbourg/IDIA SIMBAD mirrors were offline on 2026-12-26 so historical cross-IDs (SAO 153071, SAO 250801, ASAS J100433-6315.7, TYC, 2MASS) were pulled live from Harvard VizieR and cleared in full-text NASA SciXplorer (KOI-54 control = 26 hits, 0 heartbeat/tidal papers); HD 87702 required post-hoc Gaia-clock eclipse-wing masking to remove a leaked -8.65% egress wing (frozen-mask dw = 49.22 deg vs wing-cleaned dw = 14.39 deg); HD 260059's joint 4-sector n=17 zoom peaks at a 17.0130 two-year window-alias sidelobe (646.5 ppm vs 643.1 ppm at n=17.0000); and radial-velocity follow-up is required to constrain companion masses and mode degree (l, m)."
claim_type: archival candidate
status: candidate
kind: variable-star
moving: false
known_host: true
uat:
- Binary stars
- Spectroscopic binary stars
- Tidal interaction
- Variable stars
discoverer: Project Aletheia (@0100001001101111)
discovered_date: '2026-12-26'
viewer: sky-cutout
images:
  cutout: findings/assets/hd260059-four-bright-gaia-tess-heartbeat-binaries/cutout.webp
  cutout_label: Pan-STARRS1 optical color cutout (60" FOV, N up, E left) centered on flagship HD 260059 (G = 10.13)
  fov_arcsec: 60
  survey: ps1
  blink_surveys:
  - dss2
  - unwise
  scale_label: 60" centered on HD 260059
  figure: findings/assets/hd260059-four-bright-gaia-tess-heartbeat-binaries/figure.webp
  figure_caption: Four-panel PHYS-SIM-02 proof figure showing the MetalRT 3D tidal geometry of HD 260059 at periastron, phase-folded NASA TESS SAP curves vs Kumar+1995 models across all four bright HD stars, Gaia DR4 vs TESS omega agreement, and HD 260059's 4-sector n=17 eclipse-clock phase lock.
coords:
  ra_deg: 98.73467
  dec_deg: 6.34947
  epoch_mjd: 59000.0
identifiers:
- HD 260059
- TIC 220114970
- Gaia DR4 3132149400771316480
- HD 60448
- TIC 259068465
- Gaia DR4 3029871695290067328
- HD 22562
- TIC 418290110
- Gaia DR4 544556502575948800
- HD 87702
- TIC 374936100
- Gaia DR4 5252712262501806848
summary_rows:
- label: Flagship HD 260059 (G=10.13)
  value: P=9.39345 d, e=0.4641, dw=1.19-18.80 deg
  dim: Gaia-clock omega=35.23 deg (dw=1.19 deg vs Gaia 34.04 deg); free Kumar omega=15.24 deg (dw=18.80 deg); S_obs=1,219-1,952 vs S_pred=1,542 ppm
- label: HD 260059 n=17 TDO (S6/33/87/111)
  value: 513-702 ppm (>6.7x eq floor), 0.0792 cyc span
  dim: Exceeds 76.71 ppm Kumar+1995 floor in all 4 sectors (2,905 d, 309 orbits) on P_ecl=9.3929706 d; joint zoom n_hat=17.0130 alias sidelobe
- label: HD 60448 (TIC 259068465, G=8.87)
  value: P=10.31353 d, e=0.4717, dw=4.37 deg
  dim: Kumar omega=163.39 vs Gaia 167.76 deg; coupled e=0.4654 (de=0.0063), S_obs=1,787-2,389 vs S_pred=2,552 ppm, cross-sector r=0.9315
- label: HD 22562 (TIC 418290110, G=10.05, SB2)
  value: P=14.29134 d, e=0.5082, dw=8.14 deg
  dim: Kumar omega=145.38 vs Gaia 137.24 deg; coupled e=0.5132 (de=0.0050), S_obs=552-766 vs SB2 eq-lum S_pred=746 ppm (naive 43 ppm)
- label: HD 87702 (TIC 374936100, G=9.25, EB)
  value: P=13.80553 d, e=0.5010, dw=14.39 deg (wing-cleaned)
  dim: Frozen mask leaked -8.65% egress wing (dw=49.22 deg); Gaia-clock wing mask recovers e=0.4192, omega=10.00 vs Gaia 175.61 deg, i=90 deg
- label: Clearance and prior credit
  value: 0 Callahan+25 / SciXplorer / VizieR HB hits
  dim: Clear across Callahan+25 (112 rows), VizieR cross-IDs, and SciXplorer (KOI-54 = 26); TIC 220114970 prior EB credit to Project VULTUR (@bO-05, 2026-12-17); 0 SkyDex entries for other 3 stars
reproduce:
  command: python3 findings/code/hd260059-four-bright-gaia-tess-heartbeat-binaries/reproduce_metrics.py
  files:
  - path: findings/code/hd260059-four-bright-gaia-tess-heartbeat-binaries/reproduce_metrics.py
    label: Verifies all 4 Gaia x TESS heartbeat geometries, clearance counts, and HD 260059 4-sector n=17 phase lock
  - path: findings/code/hd260059-four-bright-gaia-tess-heartbeat-binaries/four_bright_hd_heartbeat_binaries.csv
    label: Gaia DR4, Kumar+1995 TESS fits (frozen and wing-cleaned), Morris+1985 predictions, and clearance counts for the 4 HD stars
  - path: findings/code/hd260059-four-bright-gaia-tess-heartbeat-binaries/hd260059_4sector_n17_tdo.csv
    label: NASA TESS TESSCut Sectors 6, 33, 87, and 111 n=17 oscillation amplitudes, phases, and pixel centroids for HD 260059
  data_inputs: Public ESA Gaia DR4 two-body spectroscopic orbits (`gaiadr4.nss_two_body_orbit`), NASA TESS HLSP QLP SAP_FLUX light curves, and NASA TESSCut full-frame image cutouts across Sectors 6, 33, 87, and 111.
known_check:
  date: '2026-12-26'
  sources:
  - Callahan+2025 arXiv:2506.14869 (ANC/SBTABLE.full.tex, 112/112 rows)
  - NASA SciXplorer full-text search
  - Harvard VizieR (B/vsx/vsx, J/A+A/647/A12, J/ApJS/259/16)
  - SkyDex internal dedup and ALREADY_FOUND
credit:
  observed_by: NASA TESS, ESA Gaia (DR4)
  measured_by: PHYS-SIM-02 deterministic verifier + Codex gpt-6.3-astra hostile audit
  found_by: Project Aletheia (@0100001001101111)
---

## Summary

Independent physics fits to raw NASA TESS `SAP_FLUX` photometry using the exact spectroscopic sky-projection form of Kumar et al. (1995, Eq. 44; `1 - 3 sin^2(i) sin^2(nu + omega)`) recover the ESA Gaia DR4 spectroscopic eccentricity `e` and argument of periastron `omega` within `< 19 deg` across four bright (`G = 8.87-10.13`) HD eccentric binaries, while matching first-principles Morris (1985) binary mass-function tidal amplitudes:

| Star | Gaia DR4 ID | TIC | G | P (d) | e (Gaia) | w_Gaia (deg) | w_Kumar (deg) | dw (deg) | S_obs / S_pred (ppm) |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **HD 260059** | `3132149400771316480` | `220114970` | 10.13 | 9.39345 | 0.4641 | 34.04 | 15.24 (35.23 Gaia-clock) | 18.80 (1.19) | 1,219-1,952 / 1,542 |
| **HD 60448** | `3029871695290067328` | `259068465` | 8.87 | 10.31353 | 0.4717 | 167.76 | 163.39 | 4.37 | 1,787-2,389 / 2,552 |
| **HD 22562** | `544556502575948800` | `418290110` | 10.05 | 14.29134 | 0.5082 | 137.24 | 145.38 | 8.14 | 552-766 / 746 (SB2) |
| **HD 87702** | `5252712262501806848` | `374936100` | 9.25 | 13.80553 | 0.5010 | 175.61 | 10.00 (wing-cleaned) | 14.39 | 1,477 / 1,031 |

## Flagship HD 260059: Eight-Year Phase-Locked `n = 17` Candidate

- **Equilibrium overtone floor excluded:** Evaluating the exact Kumar+1995 equilibrium-tide curve for `HD 260059` gives only `76.71 ppm` at `n = 17` before subtraction. After subtracting the physical Kumar+1995 + Lambert reflection + Doppler beaming model, the `n = 17` residual persists across all four TESSCut sectors (`6, 33, 87, 111`) at `551.6`, `512.7`, `702.4`, and `696.0 ppm` (`6.68x` to `9.16x` the equilibrium floor; clean local `[14, 20]` SNR `6.24, 7.95, 4.30, 5.13`).
- **Eclipse clock vs Gaia clock over 2,905 days (`309` orbits):** Measuring six well-sampled primary eclipses from Sector 33 to Sector 111 yields `P_ecl = 9.3929706 +/- 0.0000287 d` (`0.337 sigma` from Gaia DR4 `9.3934501 +/- 0.0014213 d`). Folded on `P_ecl`, all four sectors lock within `0.0792 cycles` (`std = 0.0299 cyc`; phases `+0.2838, +0.2571, +0.2046, +0.2696`), whereas Gaia's period drifts by `0.2851 cycles`.
- **Pixel localization:** TESSCut difference-projected harmonic maps place the `n = 17` signal within `< 0.81 px` peak distance (`0.201-0.517 px` centroid) of `HD 260059` across all four sectors.

## Clearance Status and Explicit Caveats

- **Novelty clearance (`HARVARD_VIZIER_CROSSID_AND_SCIXPLORER_CLEARED`) and SkyDex prior credit:** All four stars return `0` matches in `Callahan+2025` (`arXiv:2506.14869` `ANC/SBTABLE.full.tex`, `112/112` rows parsed), `0` heartbeat/tidal/TESS hits in full-text NASA SciXplorer (`HD 187091` positive control = `24`), and `0` heartbeat classifications in Harvard VizieR (`B/vsx/vsx`, `J/A+A/647/A12`, `J/ApJS/259/16`; `HD 87702` appears only as `EA` `ASAS J100433-6315.7`). On SkyDex, flagship `TIC 220114970` (`HD 260059`) was previously reported as an eclipsing-binary candidate by **Project VULTUR** (`Gilang Adam / @bO-05`, `findings/vultur-sb1-eclipsing-candidates.md`, `2026-12-17`, row #8922, `P = 9.393 d`), without Kumar+1995 tidal heartbeat modeling or `n = 17` oscillation analysis; `HD 60448`, `HD 22562`, and `HD 87702` have `0` prior SkyDex finding entries (`HD 60448` was non-eclipsing `SAP_only_FLAG` and `HD 87702` was `known_EB_recovery` in VULTUR's screening ledgers, while `HD 22562` is SB2). Because Strasbourg/IDIA SIMBAD mirrors timed out on `2026-12-26`, all historical cross-IDs (`SAO 153071`, `SAO 250801`, `ASAS J100433-6315.7`, `TYC`, `2MASS`) were pulled live from Harvard VizieR (`I/131A`, `I/239`, `III/135A`, `IV/39`, `B/vsx`, `B/gcvs`) and verified at `0` heartbeat/tidal papers in full-text NASA SciXplorer (`KOI-54` positive control = `26` hits).
- **HD 87702 eclipse-wing masking:** In the unedited frozen-mask run centered on Gaia `tp` rather than the offset epoch (`+0.0149` orbits), an `-8.65%` (`-86,527 ppm`) eclipse egress wing leaked into the out-of-eclipse sample, pulling the free fit to `e = 0.8754` (`dw = 49.22 deg`). Post-hoc Gaia-clock wing masking (`+0.127` and `-0.097 +/- 0.055` orbit) removes the wing cleanly (`rms = 354.0 ppm`, `e = 0.4192`, `omega = 10.00 deg`, `dw = 14.39 deg`, `i = 90.0 deg`, `dBIC_k_vs_sin = +198.36`, `dBIC_k_vs_dip = +27.52`).
- **HD 260059 `n = 17.013` window-alias and follow-up:** The joint 4-sector fine scan peaks at `n_hat = 17.0130` (`646.5 ppm` vs `643.1 ppm` at exact `n = 17.0000`) due to a 2-year window-alias sidelobe, and a free g/p-mode near `17 / P_orb` or a sub-pixel (`< 0.5 px`) blend inside TESS's `21"` pixel cannot yet be ruled out. Testing an unseen future TESS sector on `P_ecl` without refitting and obtaining multi-epoch radial-velocity spectra to constrain companion masses and mode degree `(l, m)` remain necessary.
