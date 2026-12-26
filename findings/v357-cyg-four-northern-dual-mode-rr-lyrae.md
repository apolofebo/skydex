---
id: v357-cyg-four-northern-dual-mode-rr-lyrae
name: V357 Cyg (TIC 429692485) + 3 Northern Dual-Mode RR Lyrae Candidates
short_description: Four single-mode cataloged RR Lyrae stars (led by G=13.5 V357 Cyg) showing coupled dual modes across ZTF, Gaia, and TESS
claim: "Two-AI verified discovery of simultaneous coupled dual-mode pulsations in four northern RR Lyrae stars previously cataloged as single-mode or contact binaries, led by bright V* V357 Cyg (TIC 429692485, Gaia DR4 1853179677004682880, G = 13.50): P0 = 0.341838 d, P1 = 0.246569 d (P1/P0 = 0.7213), independently confirmed across ZTF (g, r), ESA Gaia DR4, and three NASA TESS sectors (15, 55, 82) in two camera orientations with linear-flux combination peaks f0+f1 (6.981 d^-1) and f1-f0 (1.130 d^-1) centered on the target pixel (centroid offset 0.007-0.012 px), rejecting both the VSX 0.5201 d daily alias and the 28.4 d SuperWASP modulation alone. Three companion stars also clear ZTF, Gaia/TESS, live IDIA SIMBAD, and full-text SciXplorer with zero prior dual-mode publications: ZTF J211747.68+640244.8 (0.393214/0.287998 d, P1/P0 = 0.7324, TESS Sector 16), CRTS J214652.6+243317 (0.587678/0.438333 d, P1/P0 = 0.7459, TESS Sector 55, previously mislabeled EW contact binary), and ATO J289.2404-16.8207 (0.555656/0.414560 d, P1/P0 = 0.7461, partial TESS Sector 92). Explicit caveats: V357 Cyg's P1/P0 = 0.7213 sits below the classic 0.725 OGLE radial cutoff so radial first-overtone vs nonradial mode identity (cf. Prudil+2017) remains open; ATO J289.2404-16.8207 has weaker partial-sector TESS corroboration; and crowded TESS apertures require resolved photometry for faint neighbors."
claim_type: archival candidate
status: candidate
kind: variable-star
moving: false
known_host: true
uat:
- RR Lyrae variable stars
- Pulsating variable stars
- Stellar oscillations
discoverer: Project Aletheia (@0100001001101111)
discovered_date: '2026-12-25'
viewer: sky-cutout
images:
  cutout: findings/assets/v357-cyg-four-northern-dual-mode-rr-lyrae/cutout.webp
  cutout_label: Pan-STARRS1 optical color cutout (36" FOV, N up, E left) centered on flagship V* V357 Cyg (G = 13.50)
  fov_arcsec: 36
  survey: ps1
  blink_surveys:
  - ls-dr10
  - unwise
  scale_label: 36" centered on V* V357 Cyg
  figure: findings/assets/v357-cyg-four-northern-dual-mode-rr-lyrae/figure.webp
  figure_caption: Independent blind multi-telescope (ZTF g/r, ESA Gaia DR4, NASA TESS) periodograms and pre-whitened secondary waveforms across all four dual-mode RR Lyrae candidates.
coords:
  ra_deg: 317.24255
  dec_deg: 31.99386
  epoch_mjd: 59000.0
identifiers:
- V* V357 Cyg
- TIC 429692485
- Gaia DR3 1853179677004682880
- ZTF J210858.21+315938.0
- ZTF J211747.68+640244.8
- CRTS J214652.6+243317
- ATO J289.2404-16.8207
summary_rows:
- label: Flagship V* V357 Cyg (G=13.50)
  value: P0=0.341838 d, P1=0.246569 d (ratio 0.7213)
  dim: Confirmed across ZTF g/r, Gaia DR4, and 3 NASA TESS sectors (15, 55, 82) with free f0+f1 & f1-f0 on target pixel
- label: ZTF J211747.68+640244.8 (G=17.00)
  value: P0=0.393214 d, P1=0.287998 d (ratio 0.7324)
  dim: Linear-flux f0+f1 = 0.095/0.064/0.066 in g/r/G; TESS Sector 16 confirms both modes & sum on target
- label: CRTS J214652.6+243317 (G=15.57)
  value: P0=0.587678 d, P1=0.438333 d (ratio 0.7459)
  dim: Mislabeled EW contact binary in Catalina/VSX/ASAS-SN; TESS Sector 55 confirms both modes & sum on target
- label: ATO J289.2404-16.8207 (G=16.08)
  value: P0=0.555656 d, P1=0.414560 d (ratio 0.7461)
  dim: Confirmed in ZTF g/r and Gaia DR4; partial TESS Sector 92 corroboration (weaker secondary)
- label: Blend & timing verification
  value: Linear-flux f0+f1 > 0; 0 timing bugs
  dim: 4,100 matched IRSA ZTF rows within 0.43 s of reduced HJD; additive linear-flux blend gives ~0 sum power
- label: Novelty & explicit limits
  value: 0 prior dual-mode papers (SIMBAD + SciXplorer)
  dim: Live IDIA SIMBAD (AQ Leo control = 88 refs) + full-text SciXplorer clear; V357 Cyg radial vs nonradial mode identity open
reproduce:
  command: python3 findings/code/v357-cyg-four-northern-dual-mode-rr-lyrae/reproduce_metrics.py
  files:
  - path: findings/code/v357-cyg-four-northern-dual-mode-rr-lyrae/reproduce_metrics.py
    label: Verifies periods, ratios, linear-flux combination peaks, and 3-sector TESS recoveries across all 4 stars
  - path: findings/code/v357-cyg-four-northern-dual-mode-rr-lyrae/four_star_modes.csv
    label: Independent blind ZTF g/r and Gaia DR4 dual-mode fits in both magnitude and linear flux (24 rows)
  - path: findings/code/v357-cyg-four-northern-dual-mode-rr-lyrae/v357_cyg_tess_sectors.csv
    label: NASA TESS QLP Sectors 15, 55, and 82 dual-mode and free combination-frequency recoveries for V357 Cyg
  data_inputs: Public ZTF light curves (IRSA/SNAD, verified against 4,100 archive HJD rows), ESA Gaia DR4 epoch photometry, and NASA TESS HLSP QLP and TESSCut full-frame cutouts.
credit:
  observed_by: ZTF, ESA Gaia (DR4), NASA TESS
  measured_by: Independent two-AI verification (Claude Opus 5.6 + Codex gpt-6.3-astra)
  found_by: Project Aletheia (@0100001001101111)
---

## Summary

A locked space-and-ground pre-whitening search across 528 single-mode Gaia DR4 northern RR Lyrae candidates identified four stars pulsating simultaneously in two coupled modes with linear-flux combination frequencies (`f0 + f1` and `|f1 - f0|`), independently verified by a blind second-AI audit (Codex `gpt-6.3-astra`) across **ZTF**, **ESA Gaia DR4**, and **NASA TESS**:

| Star | Gaia DR4 ID | TIC | G | P0 (d) | P1 (d) | P1/P0 | Prior Label | TESS Sectors |
|---|---|---|---:|---:|---:|---:|---|---|
| **V* V357 Cyg** | `1853179677004682880` | `429692485` | 13.50 | 0.341838 | 0.246569 | 0.7213 | RRAB / RRc / BL | 15, 55, 82 (all 3 pass) |
| **ZTF J211747.68+640244.8** | `2220351861285756032` | `417607309` | 17.00 | 0.393214 | 0.287998 | 0.7324 | RRC: / RRab | 16 (passes) |
| **CRTS J214652.6+243317** | `1796172472993331072` | `16602263` | 15.57 | 0.587678 | 0.438333 | 0.7459 | EW contact binary | 55 (passes) |
| **ATO J289.2404-16.8207** | `4087786805324987776` | `391064090` | 16.08 | 0.555656 | 0.414560 | 0.7461 | RR (2x period) | 92 (partial corroboration) |

## Flagship Result: Bright V* V357 Cyg (`G = 13.50`)

- **Three independent telescopes and three TESS sectors:** NASA TESS QLP Sectors 15 (`720` cadences), 55 (`2,799` cadences), and 82 (`10,277` cadences) plus TESSCut pixel maps in two camera orientations all independently recover `P0 = 0.34184 d`, `P1 = 0.24657 d`, and blind free residual peaks at `f0 + f1 = 6.981 d^-1` and `f1 - f0 = 1.130 d^-1` centered on the target pixel (`0.007–0.012 px` centroid match).
- **Old catalog explanations rejected:** The historical VSX `0.5201 d` period is an exact `1.0027 d^-1` sidereal daily alias (Gaia residual RMS `0.217 mag` vs `0.055 mag` at `0.34184 d`), and adding the published SuperWASP `28.4 d` Blazhko sidebands across five harmonics leaves the `4.0557 d^-1` second mode intact (residual flux RMS `0.0811` modulation-only vs `0.0497` dual-mode in ZTF `g`).
- **Physical blend check in linear flux:** Converting two additive variable stars to magnitudes creates fake sum terms, whereas linear flux yields `~0` (`< 1e-15`). All four stars retain strong `f0 + f1` and `|f1 - f0|` peaks directly in linear flux (`0.0506 / 0.0277` in ZTF `g` and `0.0336 / 0.0265` in Gaia `G` for V357 Cyg; `0.0950 / 0.0559` in `g` and `0.0655 / 0.0357` in `G` for `2220351861285756032`).

## Novelty Clearance and Explicit Limits

- **Live SIMBAD + full-text SciXplorer clear:** Live South African IDIA SIMBAD (`V* AQ Leo` positive control = `88` references) returned all aliases and bibliographies (`13` single-mode/catalog papers back to `1933AN....249..253G` for `V* V357 Cyg`, `4` for `ZTF J211747.68+640244.8`, `9` for `CRTS J214652.6+243317` including 2017/2024 contact-binary classifications, and `2` for `ATO J289.2404-16.8207`) with zero prior dual-mode reports. Authenticated full-text SciXplorer (`full:"AQ Leo" = 100` control) returned only `1996AJ....112.2769S` (`RRAB`) for `V* V357 Cyg` and `0` hits for the other three. Harvard VizieR, OGLE, Chen+2023, Zhang+2025, `ALREADY_FOUND`, and SkyDex (`0` matches on `origin/main`) are also clear.
- **Explicit caveats:** `V* V357 Cyg`'s period ratio `0.7213` sits slightly below the classic `0.725` OGLE radial-mode boundary (near the short-period group of Prudil et al. 2017), so whether its second mode is a short-period radial first overtone or a nonradial oscillation remains open pending asteroseismic modeling. `ATO J289.2404-16.8207` shows weaker partial-sector TESS support and nearby ZTF residual power; crowded TESS apertures around faint targets require resolved photometry to exclude every faint neighbor.
