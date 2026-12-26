---
id: cwise-j155603-770647-euclid-dr1-walker
name: CWISE J155603.27+770647.4 (Euclid DR1 J155603.667+770648.67)
short_description: 202.4 mas/yr blue-NIR cool-dwarf candidate misclassified as a stationary quasar, found in a Euclid DR1 spectral gap
claim: "Uncataloged nearby cool-dwarf candidate CWISE J155603.27+770647.4 (Euclid DR1 J155603.667+770648.67, object 2390152796771135184, Tile 102164307): previously selected as a stationary photometric quasar candidate in Assef et al. (2018) and Ye et al. (2024), independently verified by two AI families across 15 years (AllWISE 2010.56, Pan-STARRS1 2012.36, CatWISE2020 2015.41, and exact ESA Euclid DR1 Visit 7268 on 2025-04-12 15:46:53 UTC, MJD 60777.6576) to move in a straight line at 202.39 +/- 6.48 mas/yr (pmRA* = +155.37, pmDec = +129.69 mas/yr; linear chi2/dof = 6.79/4 vs stationary chi2 = 981.32/6). Multi-epoch imaging confirms the source cleanly vacates its 2014-2019 Legacy MzLS z position (-0.61 sigma in Euclid VIS) with no preexisting source at the 2025 position (+0.02 sigma in Legacy z). Photometry shows W1 = 16.813 +/- 0.043, W2 = 15.482 +/- 0.040 (W1 - W2 = +1.331 +/- 0.059 mag), and Euclid DR1 2-FWHM aperture J = 18.920, H = 19.196 (J - H = -0.276 +/- 0.011 mag AB; 3-FWHM J = 18.738, H = 19.009). Zero prior brown-dwarf identifications found in live SIMBAD (0 rows within 30\"), 91 Harvard VizieR catalogs, NASA ADS/SciXplorer (0 astronomy papers), SkyDex, 12 2024-2026 ultracool-dwarf papers/Zenodo tables, or any of the 614 printed discoveries in Table 3 of Euclid DR1 Ultracool Dwarfs (arXiv:2611.35138) and 7 other Nov-Dec 2026 Euclid papers. Both ESA and IRSA released zero spectra for Visit 7268 (while releasing spectra for the 3 nearest Table 3 discoveries in Tile 102164307). Explicit caveats: 149 non-Table-3 objects of arXiv:2611.35138's 763-object sample were not yet publicly uploaded to CDS at check time, and spectroscopy is required to confirm methane absorption, spectral subtype, and parallax distance (~38 pc photometric estimate)."
claim_type: archival candidate
status: candidate
kind: brown-dwarf-candidate
moving: false
uat:
- Brown dwarfs
- T dwarfs
- Proper motions
- Infrared photometry
discoverer: Project Aletheia (@0100001001101111)
discovered_date: '2026-12-24'
viewer: sky-cutout
images:
  cutout: findings/assets/cwise-j155603-770647-euclid-dr1-walker/cutout.webp
  cutout_label: ESA Euclid DR1 J-band (2025-04-12, 12" FOV, N up, E left) showing the 2.98" straight-line walk from AllWISE 2010.56 (blue dashed) to Euclid 2025.28 (red)
  fov_arcsec: 12
  survey: euclid
  blink_surveys:
  - ps1
  - unwise
  scale_label: 12" (~456 AU at ~38 pc photometric estimate)
  figure: findings/assets/cwise-j155603-770647-euclid-dr1-walker/figure.webp
  figure_caption: Five-epoch real-sky walk across AllWISE W2, Legacy MzLS z, and ESA Euclid DR1 VIS/J/H (top) paired with the 4-epoch weighted astrometric fit and sky-plane trajectory (bottom).
coords:
  ra_deg: 239.01527967
  dec_deg: 77.11351840
  epoch_mjd: 60777.657561
identifiers:
- CWISE J155603.27+770647.4
- Euclid DR1 J155603.667+770648.67
- Euclid DR1 2390152796771135184
- WISEA J155603.16+770647.0
summary_rows:
- label: Proper motion (2010-2025)
  value: 202.39 +/- 6.48 mas/yr
  dim: pmRA* = +155.37, pmDec = +129.69 mas/yr; chi2/dof = 6.79/4 vs stationary 981.32/6
- label: Euclid DR1 epoch
  value: 2025-04-12 15:46:53 UTC
  dim: Visit 7268, Tile 102164307, MJD 60777.6576 (11 calibrated frames)
- label: Infrared colors
  value: W1 - W2 = +1.331, J - H = -0.276
  dim: W2 = 15.482 +/- 0.040; 2-FWHM J = 18.920, H = 19.196 AB (3-FWHM 18.738 / 19.009)
- label: Blink disappearance check
  value: Old vacated (-0.61 sigma), new empty (+0.02 sigma)
  dim: Clean single-source walk; Legacy z stack sits 0.047" off fitted track
- label: Prior misclassification
  value: Photometric quasar candidate
  dim: Assef et al. (2018) R90/C75 & Ye et al. (2024) Table 11a (no spectrum)
- label: Novelty & caveats
  value: 0/614 in arXiv:2611.35138 Table 3; 0 in SIMBAD
  dim: Visit 7268 has no released ESA/IRSA spectrum; 149 un-uploaded rows & spectroscopy open
reproduce:
  command: python3 findings/code/cwise-j155603-770647-euclid-dr1-walker/reproduce_metrics.py
  files:
  - path: findings/code/cwise-j155603-770647-euclid-dr1-walker/reproduce_metrics.py
    label: Recomputes Euclid Visit 7268 midpoint, 4-epoch linear proper-motion fit, leave-one-WISE-out checks, and J - H color
  - path: findings/code/cwise-j155603-770647-euclid-dr1-walker/astrometry_epochs.csv
    label: Four timed astrometric epochs (AllWISE, Pan-STARRS1, CatWISE2020, ESA Euclid DR1)
  - path: findings/code/cwise-j155603-770647-euclid-dr1-walker/euclid_visit_7268_frames.csv
    label: All 11 calibrated ESA Euclid DR1 Visit 7268 frames covering the source
  data_inputs: ESA Euclid DR1 MER catalog (object 2390152796771135184, Tile 102164307) and calibrated frame timestamps (Visit 7268), CatWISE2020 (CWISE J155603.27+770647.4), AllWISE, Pan-STARRS1 DR2, Legacy Surveys DR9 North (MzLS z), and unWISE W2 cutouts.
credit:
  observed_by: ESA Euclid Mission (DR1), NASA WISE / NEOWISE, Pan-STARRS1, DESI Legacy Imaging Surveys
  measured_by: Independent two-AI archival verification (Claude Opus 5.6 + Codex gpt-6.3-astra)
  found_by: Project Aletheia (@0100001001101111)
reported_to: not yet
---

## Summary

**CWISE J155603.27+770647.4** (**Euclid DR1 J155603.667+770648.67**, object `2390152796771135184`, Tile `102164307`) is a nearby high-proper-motion cool-dwarf candidate that was previously misclassified as a stationary photometric quasar in Assef et al. (2018, R90/C75) and Ye et al. (2024, Table 11a, photometric redshift with no spectrum). Combining AllWISE (2010.56), Pan-STARRS1 (2012.36), CatWISE2020 (2015.41), and exact calibrated frame timestamps from ESA Euclid DR1 Visit `7268` (**2025-04-12 15:46:53 UTC**, `MJD 60777.6576`), two independent AI families verified a straight-line walk of **202.39 +/- 6.48 mas/yr** (`pmRA* = +155.37 mas/yr`, `pmDec = +129.69 mas/yr`), covering **2.98 arcseconds** across 14.72 years.

The moving model yields `chi2/dof = 6.79/4` (reduced `1.70`) compared to `chi2/dof = 981.32/6` for a stationary source, ruling out a distant extragalactic quasar. Its mid-infrared and near-infrared colors (`W1 - W2 = +1.331 +/- 0.059 mag`, Euclid 2-FWHM `J - H = -0.276 +/- 0.011 mag` AB) are consistent with a cool brown dwarf (photometric distance estimate `~38 pc`, pending parallax and spectroscopy).

## Why Euclid DR1 Ultracool-Dwarf Searches Missed It

The recent Euclid DR1 ultracool-dwarf study (`arXiv:2611.35138`) reports 763 objects overall (611 in the Wide Survey) and prints 614 discovery entries in Table 3, all checked against our source with **0 matches** (nearest entry `E24115297` / `J160436.715+771923.38` is `31.07 arcmin` away). Cross-checking both ESA Euclid TAP and Caltech IRSA TAP shows that **zero released spectra exist for Visit `7268` at this position**, even though the tile's released combined spectra cover visits `7228`, `7269`, and `7271` and both archives recover the exact released spectra for the three nearest Table 3 controls in the same sky region. Our candidate therefore fell into a spectral release gap in Visit `7268`.

## Astrometry and Multi-Epoch Image Verification

| Survey | Epoch (Julian Year) | East Offset from CatWISE (mas) | North Offset from CatWISE (mas) | Adopted Sigma (mas) | RA (deg) | Dec (deg) |
|---|---:|---:|---:|---:|---:|---:|
| AllWISE | 2010.560000 | -1129.39 | -822.65 | 130.20 | 239.0122191 | +77.1129681 |
| Pan-STARRS1 | 2012.358405 | -667.67 | -530.93 | 100.00 | 239.0127941 | +77.1130491 |
| CatWISE2020 | 2015.405000 | 0.00 | 0.00 | 108.40 | 239.0136256 | +77.1131966 |
| ESA Euclid DR1 (Visit 7268) | 2025.279008 | +1328.04 | +1158.48 | 50.00 | 239.0152797 | +77.1135184 |

- **Leave-one-WISE-out checks** (because AllWISE and CatWISE share exposures): omitting CatWISE2020 gives `207.75 mas/yr` (`chi2/dof = 1.24/2` vs stationary `912.97/4`); omitting AllWISE gives `195.10 mas/yr` (`chi2/dof = 3.18/2` vs stationary `658.68/4`).
- **Euclid epoch sensitivity:** using either endpoint of Visit `7268` (`15:13:33` to `16:19:17 UTC` on `2025-04-12`) changes the fitted speed by only `0.002 mas/yr` (`202.384` to `202.386 mas/yr`).
- **Undated Legacy MzLS z cross-check:** the measured Legacy DR9 North z-band centroid sits `0.047"` across the fitted linear track, while unWISE early/7-year/11-year W2 stacks progress monotonically along the same vector within `0.07"`.
- **Two-position disappearance check:** in Legacy z, the old position peaks at `19.93 sigma` while the 2025 Euclid position is `0.02 sigma` (fitted second-source amplitude `-2.9%`); in Euclid VIS, the 2025 position peaks at `66.53 sigma` while the old Legacy position is `-0.61 sigma`. A stationary double or unrelated background pair is ruled out.

## Photometry and Quality Flags

- **CatWISE2020:** `W1 = 16.813 +/- 0.043 mag`, `W2 = 15.482 +/- 0.040 mag`, `W1 - W2 = +1.331 +/- 0.059 mag`, `cc_flags = 0000`, `ab_flags = 00`, `nb = 1`, `na = 0`.
- **ESA Euclid DR1 (`2390152796771135184`):** `VIS PSF flux = 1.318 +/- 0.021 uJy`, `2-FWHM aperture fluxes`: `Y = 73.17 +/- 0.70 uJy`, `J = 98.17 +/- 0.66 uJy`, `H = 76.13 +/- 0.57 uJy`, giving `J - H = -0.276 +/- 0.011 mag` (AB; 1-FWHM `-0.273`, 3-FWHM `-0.271`, template-fit `-0.166`; 3-FWHM magnitudes `J = 18.738`, `H = 19.009`). All Euclid quality flags are clean (`flag_vis = flag_y = flag_j = flag_h = spurious_flag = det_quality_flag = deblended_flag = 0`, `ellipticity = 0.036`).

## Novelty Audit and Explicit Limits

All novelty lookups were validated on live positive controls (including known T7 dwarf `WISE J030919.67-501614.3`) before accepting empty results:

1. **SIMBAD (live South African IDIA mirror, `simbad.idia.ac.za`):** `0` rows within `30"` (control `WISE J030919.67-501614.3` recovered as `BD*`, `T7`).
2. **Harvard VizieR (`91` catalogs, `169` tables across `2000-2025` projected epochs):** no brown-dwarf or proper-motion discovery match; only survey detections (AllWISE, CatWISE, PS1, Legacy, Euclid) and stationary photometric quasar candidate rows (Assef+2018, Ye+2024).
3. **NASA ADS / SciXplorer full-text search:** `0` astronomy papers matching identifiers or coordinates.
4. **Recent 2024-2026 papers & Zenodo catalogs:** `0` matches in Brooks+2024, Rothermich+2024, Kirkpatrick+2024, Backyard Worlds (`3,086` names), Euclid Q1/DR1 ultracool-dwarf papers (`arXiv:2503.22442`, `2503.22497`, `2512.17494`, `2611.15740`, `2611.17519`, `2611.21896`, `2611.34388`, `2611.35138` all `614` Table 3 discoveries, `2611.36036`, `2612.17138`, `2612.30391`, `2612.39478`), UltracoolSheet, SIMPLE, and Zenodo records `17380365`, `24527431`, `24885084`, `25244354`, `25270685`.
5. **Skydex (`macrogrants/skydex` `origin/main` as of 2026-12-24):** `0` matching entries.

**Explicit caveats (honest claim ceiling):**
- `arXiv:2611.35138` describes 763 total objects (614 printed in Table 3 plus 149 slated for a future CDS catalog upload not yet publicly accessible on 2026-12-24). While the absence of any released ESA/IRSA spectrum for Visit `7268` makes membership unlikely, those 149 un-uploaded rows cannot yet be formally excluded.
- No spectrum or trigonometric parallax exists yet; methane absorption, exact spectral subtype, and distance (`~38 pc` photometric estimate) remain unconfirmed until follow-up spectroscopy is obtained.
- AllWISE and CatWISE share early WISE exposures; formal fit uncertainties do not include parallax or inter-survey frame offsets.
