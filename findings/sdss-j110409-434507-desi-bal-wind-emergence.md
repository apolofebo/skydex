---
id: sdss-j110409-434507-desi-bal-wind-emergence
name: SDSS J110409.96+434507.0 (DESI DR1 39633144374102108)
short_description: Emergent ~19,000-27,000 km/s C IV BAL wind in X-ray-weak quasar J1104+4345 seen 6 days before a 2022 Chandra visit
claim: "Two-AI verified emergence of a strong relativistic C IV broad absorption-line (BAL) wind in the z = 1.807 weak-line quasar SDSS J110409.96+434507.0 (DESI DR1 TARGETID 39633144374102108): the archival 2004-02-18 SDSS spectrum shows no C IV BAL trough (BI = 0 km/s; Shen+2011 DR7 BAL flag = 0; DR16Q BI = 0), whereas two separate DESI DR1 nights on 2022-01-08 and 2022-02-20 both recover the same deep high-velocity trough from ~18,800 to ~27,000 km/s (independent Codex recount BI = 1,462 and 1,380 km/s; DESI DR1 public BAL catalog BI_CIV = 1,310.8 +/- 7.7 km/s, AI_CIV = 2,197.3 km/s; core flux reduced to 51% of 2004; Delta EW = +14.43 +/- 0.35 A and +13.47 +/- 0.48 A; ZWARN = 0; zero dichroic-seam overlap). The second DESI observation occurred just 6 calendar days before the 2022-02-26 Chandra visit (ObsID 25556) reported in Reich et al. (2026, ApJ 1009, 68), which selected this object from older non-BAL catalogs and reported X-ray upper limits across 2016-2024 with no mention of the 2022 optical BAL emergence. Explicit caveats: individual epoch measurements already exist separately in SDSS DR16Q and DESI DR1 VAC tables; onset between 2004 and 2022 is undated; Si IV lacks 2004 SDSS coverage; and all five Chandra visits are upper limits so no causal link to X-ray change is claimed."
claim_type: archival candidate
status: candidate
kind: quasar-variability
moving: false
uat:
- Broad-absorption line quasar
- Quasars
- Quasar absorption line spectroscopy
- Active galactic nuclei
discoverer: Project Aletheia (@0100001001101111)
discovered_date: '2026-12-24'
viewer: sky-cutout
images:
  cutout: findings/assets/sdss-j110409-434507-desi-bal-wind-emergence/cutout.webp
  cutout_label: Legacy Surveys DR10 optical color (36" FOV, N up, E left) centered on SDSS J110409.96+434507.0 (z = 1.8069)
  fov_arcsec: 36
  survey: ls-dr10
  blink_surveys:
  - ps1
  - unwise
  scale_label: 36" at z = 1.8069
  figure: findings/assets/sdss-j110409-434507-desi-bal-wind-emergence/figure.webp
  figure_caption: Rest-frame normalized C IV spectra comparing 2004-02-18 SDSS (blue, BI = 0) against two independent 2022 DESI DR1 nights (orange/gold, BI = 1,462 and 1,380 km/s) and DESI-minus-SDSS residuals.
coords:
  ra_deg: 166.04152226
  dec_deg: 43.75195659
  epoch_mjd: 59630.328765
identifiers:
- SDSS J110409.96+434507.0
- DESI 39633144374102108
- WISEA J110409.96+434507.0
summary_rows:
- label: 2004 SDSS state
  value: BI = 0 km/s (non-BAL)
  dim: 2004-02-18 SDSS spectrum; Shen+2011 DR7 BAL flag = 0; DR16Q BI = 0
- label: 2022 DESI DR1 state
  value: BI = 1,462 & 1,380 km/s
  dim: Two separate nights (2022-01-08 & 2022-02-20); DESI DR1 VAC BI = 1,310.8 +/- 7.7 km/s
- label: Absorption depth & speed
  value: Core flux 51% (19k-27k km/s)
  dim: Delta EW = +14.43 +/- 0.35 A & +13.47 +/- 0.48 A; 0% dichroic-seam overlap
- label: X-ray monitoring timing
  value: 6 days before Chandra ObsID 25556
  dim: Reich et al. (2026, ApJ 1009, 68) 2016-2024 Chandra visits all 90% upper limits
- label: Continuum stability
  value: ~3% optical change
  dim: ZTF r 18.19 -> 18.17; NEOWISE W1 15.47 -> 15.52; ZWARN = 0 in both surveys
- label: Explicit limits
  value: Separate catalog rows public; undated onset
  dim: No public intermediate SDSS-V spectrum between 2004 and 2022; Si IV lacks 2004 coverage
reproduce:
  command: python3 findings/code/sdss-j110409-434507-desi-bal-wind-emergence/reproduce_metrics.py
  files:
  - path: findings/code/sdss-j110409-434507-desi-bal-wind-emergence/reproduce_metrics.py
    label: Recomputes C IV BI, core Delta EW, median core flux ratio, and seam-overlap check across all 3 nights
  - path: findings/code/sdss-j110409-434507-desi-bal-wind-emergence/spectra_j1104_w01.csv
    label: Continuum-normalized rest-frame spectra (1375-1585 A) for 2004 SDSS and both 2022 DESI DR1 nights
  data_inputs: Public SDSS DR17 FITS spectrum (2004-02-18), DESI DR1 iron coadd spectra (TARGETID 39633144374102108, 2022-01-08 and 2022-02-20), DESI DR1 BAL VAC (v1.0), and Reich et al. (2026, ApJ 1009, 68) electronic tables.
credit:
  observed_by: SDSS, DESI (DR1), NASA Chandra (Reich et al. 2026)
  measured_by: Independent two-AI archival verification (Claude Opus 5.6 + Codex gpt-6.3-astra)
  found_by: Project Aletheia (@0100001001101111)
reported_to: emailed Reich & Brandt (Penn State) on 2026-12-24
---

## Summary

Comparing archival SDSS spectroscopy against DESI DR1 reveals the emergence of a strong relativistic C IV broad absorption-line (BAL) outflow in the `z = 1.8069` weak-line quasar **SDSS J110409.96+434507.0** (`DESI DR1 TARGETID 39633144374102108`). In the `2004-02-18` SDSS spectrum, the C IV trough region is flat (`BI = 0 km/s`; `Shen et al. 2011` DR7 BAL flag = `0`; `SDSS DR16Q BI = 0`). On two separate DESI DR1 nights (**2022-01-08** and **2022-02-20**), both independent exposures show the same deep, broad trough spanning roughly `18,800` to `~27,000 km/s`, dropping the core flux to **51%** of the 2004 level (`BI = 1,462` and `1,380 km/s` in independent Codex recount; `DESI DR1 BAL VAC BI_CIV = 1,310.8 +/- 7.7 km/s`, `AI_CIV = 2,197.3 km/s`; `Delta EW = +14.43 +/- 0.35 A` and `+13.47 +/- 0.48 A` across `18,800-25,000 km/s`).

## Context with 2026 Chandra Monitoring

Reich et al. (2026, *ApJ* 1009, 68, `arXiv:2603.24673`) monitored ten bright weak-line quasars originally selected from older SDSS DR7 non-BAL catalogs to study extreme X-ray variability. For `J1104+4345`, all five Chandra visits (`2016-01-03`, `2020-02-10`, **`2022-02-26` — six calendar days after the second DESI spectrum**, `2023-03-19`, and `2024-05-28`) yielded 90% X-ray upper limits (`Delta alpha_OX` limits `-0.22` to `-0.49`). While the paper discusses thick-disk winds broadly, neither the text, figures, nor electronic tables mention the newly emerged 2022 C IV BAL trough. Because all five Chandra visits are upper limits and no intermediate 2004-2022 optical spectrum was found in public SDSS-V / BOSS / eBOSS releases, we do not claim a causal link between the wind emergence and X-ray weakness or constrain the exact onset date.

## Verification and Explicit Limits

- **Two-AI raw-FITS verification:** Independent Codex audit downloaded the raw SDSS DR17 FITS spectrum and exact DESI DR1 per-camera wavelength/flux/variance/mask arrays by byte range, confirmed `ZWARN = 0` in both surveys, confirmed `0%` overlap with spectrograph dichroic seams, and verified `+/-5%` continuum-shift stability and local shoulder-ratio consistency (`0.506` and `0.510`).
- **Prior-work record & caveats:** The individual single-epoch BAL measurements already exist separately in SDSS DR16Q (`BI = 0`) and DESI DR1 BAL VAC (`BI = 1,311`). Live IDIA SIMBAD, authenticated SciXplorer full-text search, SkyDex (`0/2,421`), and BAL-variability tables (Filiz Ak+12/13, Vivek+16, McGraw+17, De Cicco+18, Rogerson+18, Yi & Timlin 2021, Filbert+24) returned no prior report of this 2004-to-2022 emergence, though paywalled pre-2022 tables (Mishra+21) and a full unrestricted VizieR enumeration were incomplete. Si IV falls outside the 2004 SDSS wavelength range, so confirmation relies on the two independent 2022 DESI C IV exposures.
