---
id: gaia-dr4-142-table-archive-schema-audit
name: "Complete 142-Table ESA Gaia DR4 Archive Schema Audit: 23 Defective Products, Reference Sanitizer, and G=13 Window-Class Step"
short_description: "142/142 DR4 products audited: 23 defective products (3 XML crashes, 71.4M+ unit errors), sanitizer & G=13 IPD step"
claim: "Auditing representative headers across all 142 public ESA Gaia DR4 VOParquet bulk products (6,076 column declarations) against live ESA TAP schema metadata and ESA Gaia DR4 Known Issues documents 23 defective products absent from the checked Known Issues list (7 core orbital T0-01 products plus 16 additional NEW-01 through NEW-08 products; updated in v1.5.2 from the initial 14-table NEW-01 through NEW-07 baseline by adding NEW-08 upstream UCD swaps on ApHot and ApXpSupp). Key confirmed defects include: 3 products whose malformed XML crashes astropy.io.votable and xml.etree.ElementTree (7,956,211 rows), a 1,000,000x mm-vs-nm unit typo on 32,708,467 ApEmission Ca II uncertainty values, a triple <TIMESYS> plus undocumented +5,197.500 d (JD - 2450000.0) origin split in VariMicrolensing (1,360/1,360 rows), extension of the +2,739.375 d J2017.5-vs-J2010.0 periastron contradiction to all 10/10 orbital products (6,596,994 primary solutions) plus a +6,722 yr full-JD double-offset hazard (6,725 confirmed rows) and invalid '?ISOTime'' VOUnit string, km/s on dimensionless AllSourceRvs SNR (38,692,178 rows), unit='mag' on VariAgn slopes (1,966,371 rows), mismatched <TIMESYS> frames/scales in GumSn, SsoObservation, and CommandedScanLaw, and upstream UCD swaps in ApHot and ApXpSupp. An all-sky N = 5,691 (12/12 HEALPix-0, RUWE < 1.2) DR3-to-DR4 benchmark further resolves a sharp 3.1x cliff in ipd_gof_harmonic_amplitude > 0.15 right at Gaia's G = 13.0 2D-to-1D CCD window boundary (46.3% -> 15.2%, driven by ESA's intended restoration of GoF input). Release v1.5.2 ships the Draft 2020-12 JSON Schema (dr4_metadata_rules.schema.json), ruleset (dr4_metadata_rules.json), and reference sanitizer (dr4_client_sanitize.py, audited across all 142 raw XML headers and 6,076 declarations with 46/46 epoch rules matched and 0/32 error fields shifted)."
claim_type: archival audit
kind: data-release-schema-defect
uat:
  - Astronomy databases
  - Astrometry
  - Catalogs
moving: false
discoverer: "River Tamoor Baig (@AlchemistChaos)"
discovered_date: "2026-12-19"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: findings/assets/gaia-dr4-142-table-archive-schema-audit/figure.webp
  figure_caption: "Empirical proofs from the 142-product ESA Gaia DR4 archive audit: (A) ApEmission Ca II t2 uncertainties labeled unit='mm' (10^6x typo) despite matching t1/t3 in nm across 32.7M values; (B) ResolvedPairOrbit J2017.5 median sky residual 20.25 mas vs XML J2010.0 159.49 mas; (C) RvConstrainedSingleSystems dual TIMESYS conflict (t_periastron J2017.5 vs full-JD t0_rv); and (D) all 1,360 VariMicrolensing events proving paczynski2_t0_parallax uses undocumented JD - 2450000.0 (+5,197.500 d offset)."
coords: null
identifiers:
  - "ESA Gaia DR4 142-Table VOParquet & TAP Archive Audit (T0-01 and NEW-01 through NEW-08)"
summary_rows:
  - label: Archive coverage
    value: "142 / 142 public DR4 products (6,076 columns): 23 defective products"
    dim: "7 core orbital T0-01 + 16 NEW-01..08 (incl. NEW-08 UCD swaps), 2 ESA Known Issues credited, 20 advisories, 97 residual"
  - label: NEW-01 XML crashes
    value: "3 products crash astropy.io.votable & ElementTree (7,956,211 rows)"
    dim: "NssAccelerationAstro & _Supp (unescaped <Fg> at L353:10); GravLensInputList (unescaped & in 2021A&A at L82:78)"
  - label: NEW-02, 05, 06, 08 units/UCD
    value: "ApEmission mm vs nm (32.71M); AllSourceRvs km/s on SNR (38.69M)"
    dim: "TAP + XML unit/UCD errors; VariAgn slopes unit='mag' (1.97M); ApHot phys.magField & ApXpSupp phys.size.radius UCD swaps"
  - label: NEW-03, 04a/b, 07 time
    value: "10/10 orbital tables (+2,739.375 d), +6,722 yr full-JD, +5,197.5 d split"
    dim: "VariMicrolensing (1,360/1,360), ResolvedPair/RvConstrained/Gbot ('?ISOTime''), GumSn, SsoObservation, CommandedScanLaw"
  - label: Reference sanitizer & G=13 step
    value: "dr4_client_sanitize.py (0/32 error cols shifted); G<13 IPD 46.3% -> 15.2%"
    dim: "Draft 2020-12 dr4_metadata_rules.schema.json audited across 142 XMLs / 6,076 cols; N=5,691 DR3->DR4 RUWE<1.2 step at G=13.0"
reproduce:
  command: "python3 manuscript_arxiv_astro_ph_IM/dr4_client_sanitize.py"
  files:
    - path: findings/code/gaia-dr4-142-table-archive-schema-audit/archive_142_tables_audit.csv
      label: Initial 142-table ESA Gaia DR4 VOParquet classification table (6,076 columns)
    - path: findings/code/gaia-dr4-142-table-archive-schema-audit/dr3_dr4_scale_shifts_summary.csv
      label: All-sky N=5,691 (12/12 HEALPix-0) DR3-to-DR4 column-scale benchmark across 80 column-sample pairs
    - path: findings/code/gaia-dr4-142-table-archive-schema-audit/empirical_verification_results.json
      label: Persisted empirical ESA TAP and shard verification receipts for NEW-03, NEW-04b, NEW-06, and NEW-07
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/manuscript_arxiv_astro_ph_IM/dr4_client_sanitize.py"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/manuscript_arxiv_astro_ph_IM/dr4_metadata_rules.json"
    - "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/blob/v1.5.2/manuscript_arxiv_astro_ph_IM/dr4_metadata_rules.schema.json"
  repo: "https://github.com/AlchemistChaos/gaia-dr4-dark-companions/tree/v1.5.2"
  data_inputs: "142/142 official ESA Gaia DR4 CDN77 VOParquet headers (cdn.gea.esac.esa.int/Gaia/gdr4/), live ESA Gaia Archive TAP (gea.esac.esa.int/tap-server/tap), ARI Heidelberg TAP, and live ESA Gaia DR4 Known Issues (cosmos.esa.int/web/gaia/dr4-known-issues, checked through 2026-12-22 UTC). Release v1.5.2: https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307)."
credit:
  observed_by: "ESA Gaia (DPAC)"
  measured_by: "River Tamoor Baig (Independent Researcher, ORCID 0009-0007-9272-9577; with Google Antigravity and independent Codex verification)"
  found_by: "Archive-wide 142-product VOParquet/TAP forensic scan, live ESA Known Issues deduplication, reference sanitizer development, and N=5,691 all-sky DR3-to-DR4 scale-shift audit by River Tamoor Baig."
data:
  survey: "Gaia DR4"
  release: "Gaia DR4 (Dec 2026)"
  usage_rules: "Public ESA Gaia DR4 VOParquet headers, shards, and TAP metadata."
known_check:
  date: "2026-12-22"
  sources:
    - "Live ESA Gaia DR4 Known Issues page (cosmos.esa.int/web/gaia/dr4-known-issues, fetched 2026-12-19 and re-checked 2026-12-22 UTC)"
    - "Live ESA Gaia TAP tap_schema.columns and ARI Heidelberg TAP"
    - "Prior orbital schema audit (gaia-dr4-voparquet-tperiastron-schema-audit), Skydex, Zenodo, and arXiv"
  result: "All 23 defective products (7 core T0-01 plus 16 NEW-01 through NEW-08) confirmed absent from checked ESA DR4 Known Issues; 2 Known-Issue products (ApRvsEpoch, ApXpEpoch) and SsoObservation.phase_angle are explicitly credited to ESA."
reported_to: "Reported to ESA Gaia Helpdesk (2026-12-19); archived in v1.5.2 at https://doi.org/10.5281/zenodo.25633718 (Concept DOI https://doi.org/10.5281/zenodo.25403307; GitHub https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2)"
---

## Plain-language summary

Extending our earlier orbital-table audit to 100% of ESA's `142` public Gaia DR4 VOParquet bulk products (`6,076` column declarations) uncovers `23` defective products absent from ESA's checked Known Issues list (`7` core orbital products plus `16` additional products across `NEW-01` through `NEW-08`). Defects include three products whose malformed XML crashes `astropy.io.votable` across `7.96 million` rows, upstream TAP/XML unit typos affecting `32.7 million` Ca II uncertainty values (`mm` instead of `nm`) and `38.7 million` RVS SNR values (`km/s`), mixed-clock hazards across all `10/10` orbital products, and upstream UCD swaps in `ApHot` and `ApXpSupp`. A separate `12/12`-HEALPix all-sky benchmark of `5,691` clean single stars (`RUWE < 1.2`) also pinpoints a sharp `3.1x` step in `ipd_gof_harmonic_amplitude > 0.15` at Gaia's `G = 13.0` 2D-to-1D CCD window boundary (`46.3%` for `G < 13` vs `15.2%` for `13 <= G < 14`), reflecting ESA's intended restoration of the GoF harmonic input.

## Introduction

Nearly all numerical science measurements in Gaia DR4 are sound, yet automated IVOA workflows (`astropy.io.votable`, PyVO, TOPCAT/STILTS) trust embedded `IVOA.VOTable-Parquet.content` XML headers and TAP unit metadata verbatim. Across all `142` products, only a single `<TIMESYS>` definition (`timeorigin="2455197.5" timescale="TCB" refposition="BARYCENTER"`) appears (`35` products, `66` bound fields), creating silent corruption whenever tables store `J2017.5`, full JD, `JD - 2450000.0`, durations, UTC, or Gaiacentric epochs.

## Methods

I extracted representative `IVOA.VOTable-Parquet.content` headers from all `142 / 142` public ESA CDN77 products, parsed every header with both `xml.etree.ElementTree` and `astropy.io.votable` v8.0.3, cross-checked units and UCDs against live ESA TAP `tap_schema.columns` and ARI Heidelberg TAP, deduplicated against live `cosmos.esa.int/web/gaia/dr4-known-issues` (through 2026 December 22 UTC), and verified numerical values on ESA TAP and cached shards. For the DR3-to-DR4 scale-shift benchmark, I queried `5,691` unique, mutually clean (`RUWE < 1.2` in DR3 and DR4) stars across all `12 / 12` HEALPix-0 pixels (`3,664` all-sky, `1,282` bright `G in [7, 13)`, `745` transition `G in [13, 14)`).

## Results

| Defect ID | Products Affected | Scope (ESA TAP) | Origin | Concrete Failure and Empirical Proof |
| :--- | :--- | ---: | :--- | :--- |
| **`T0-01`** | 7 core orbital products | `6,595,803` rows | VOParquet + TAP | `t_periastron*` bound to `J2010.0` despite `J2017.5` (`+2,739.375 d`); unbound `eclipse_time_*`; `arg_periastron2*` labeled `km.s**-1` |
| **`NEW-01`** | `NssAccelerationAstro`, `_Supp`, `GravLensInputList` | `7,956,211` rows | VOParquet XML | Hard XML parse crashes (`astropy.io.votable` & `ElementTree`): unescaped `<Fg>` (L353:10) and `&` in `2021A&A` (L82:78) |
| **`NEW-02`** | `ApEmission` | `32,708,467` vals | **TAP + XML** | `activityindex_t2_{spec,phot,espcs}_uncertainty` declare `unit="mm"` (`10^6x` typo) while storing `nm` (`0.96-0.98x` of `t1`/`t3`) |
| **`NEW-03`** | `VariMicrolensing` | `1,360 / 1,360` | XML + Origin | `paczynski*_te` durations bound to `2455197.5`; `tmax` unbound; `t0_parallax` uses undocumented `JD - 2450000.0` (`+5,197.500 d`) |
| **`NEW-04a/b`** | `ResolvedPairOrbit`, `RvConstrained*`, `GbotObservation` | `1,191` orb / `6,725` JD | VOParquet XML | Extends `t_periastron` to `10/10` orbital products (`20.25 vs 159.49 mas`); full-JD double-offset (`+6,722 yr`); `"?ISOTime'"` VOUnit error |
| **`NEW-05`** | `AllSourceRvs` | `38,692,178` rows | **TAP + XML** | `scan_angle_signal_significance` (`stat.snr`, `med = 1.180`) declares `unit="km.s**-1"`; two sibling UCD errors |
| **`NEW-06`** | `VariAgn` | `1,966,371` rows | **TAP + XML** | `linear_trend` and `max_slope` declare `unit="mag"` (`ucd="phot.mag"`), missing inverse-time denominator |
| **`NEW-07`** | `GumSn`, `SsoObservation`, `CommandedScanLaw` | `3` products | VOParquet XML | Relative post-SN `epoch`, Gaiacentric UTC `epoch_utc`, and Gaiacentric TCB `jd_time` bound to `BARYCENTER TCB J2010.0` |
| **`NEW-08`** | `ApHot`, `ApXpSupp` | `13.0M` & `999.0M` rows | **TAP + XML** | `ApHot` assigns `phys.magField` to 4 extinction (`mag`) columns; `ApXpSupp` assigns `phys.size.radius` to 9 `mass_gspphot_*` columns |

In the all-sky DR3-to-DR4 benchmark (`N = 5,691`, `RUWE < 1.2`), `ipd_gof_harmonic_amplitude` shows a sharp `3.1x` cliff across `G = 13.0`: `46.3%` of clean bright stars (`G in [7, 13)`, `N = 1,282`, median DR4/DR3 ratio `6.99x`) exceed `0.15` (vs `0.23%` in DR3), dropping to `15.2%` (`3.33x`) in `G in [13, 14)` (`N = 745`). Independent live ESA CDN77/TAP reproduction (2026-12-23 follow-up) confirmed the XML crashes, TAP unit typos, Gaia BH3 `J2017.5` phase folding, and `G = 13.0` IPD step.

## Discussion

Pipelines parsing Gaia DR4 VOParquet files should sanitize `<Fg>` and `&` on `NEW-01` headers, override mislabeled units and UCDs on `NEW-02`, `NEW-05`, `NEW-06`, and `NEW-08`, apply explicit column-level time origins (`J2017.5` for all `10` orbital products, `JD - 2450000.0` for `paczynski2_t0_parallax`, and zero shift for full-JD columns and error intervals), and replace legacy DR3 `ipd_gof_harmonic_amplitude < 0.15` cuts with empirical DR4 `(G, |beta|)` thresholds.

## Corrections

- **2026-12-25 (`v1.5.2`):** Finalized the 142-product audit classification to `23` defective products (`7` core orbital `T0-01` + `16` additional `NEW-01` through `NEW-08`, adding `NEW-08` upstream UCD swaps in `ApHot` and `ApXpSupp`), `2` ESA Known Issues products credited to ESA, `20` lower-severity advisories, and `97` residual products. Published the Draft 2020-12 JSON Schema (`dr4_metadata_rules.schema.json`), machine-readable ruleset (`dr4_metadata_rules.json`), and fail-closed reference sanitizer (`dr4_client_sanitize.py`, audited across all `142` raw XML headers / `6,076` column declarations, `46/46` epoch rules matched, `0/32` `*_error*` fields shifted) in live release `v1.5.2` (`https://doi.org/10.5281/zenodo.25633718`, Concept DOI `https://doi.org/10.5281/zenodo.25403307`, GitHub `https://github.com/AlchemistChaos/gaia-dr4-dark-companions/releases/tag/v1.5.2`). Standardized author attribution to River Tamoor Baig (ORCID `0009-0007-9272-9577`) and generalized helpdesk reporting text.
