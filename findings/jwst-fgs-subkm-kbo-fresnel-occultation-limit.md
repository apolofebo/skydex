---
id: jwst-fgs-subkm-kbo-fresnel-occultation-limit
name: "Full-archive JWST 64 ms FGS sub-kilometer KBO Fresnel occultation upper limits (3,106 star-hours)"
short_description: "3,106-hr JWST 64 ms FGS ecliptic search: 0 sub-km KBO occultations (0/4,080 hr null FPs), < 3.17×10⁷ deg⁻² limit"
subtitle: "18,427 valid streams (|β| < 12°) · 6.87× tighter than pilot · 2 raw triggers proved single-pixel H2RG RTS drops"
claim: "A full-archive deduplicated search of 18,427 public JWST 64 ms Fine Guidance Sensor ecliptic streams (3,106.03 valid star-hours, |beta| < 12 deg, GS_MAG <= 15.0, median noise 0.360%) using a 368-template broadband near-infrared Lommel-Fresnel matched filter finds 0 certified sub-kilometer Kuiper Belt object occultations (2 raw triggers visually proved to be repeating single-pixel H2RG RTS drops) alongside 0 false positives across 4,080.13 cumulative null star-hours, setting calibrated 95% CL upper limits of Sigma_95(r >= 300 m) < 3.17e7 deg^-2 and Sigma_95(r >= 450 m) < 3.07e7 deg^-2 at v_rel = 25 km/s (< 5.29e7 and < 5.12e7 deg^-2 at L2 quadrature v_rel = 15 km/s)."
claim_type: upper-limit
status: non-detection
kind: kbo-fresnel-occultation-limit
uat:
  - Kuiper belt
  - Occultation
  - Trans-Neptunian objects
  - Small Solar System bodies
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/jwst-fgs-subkm-kbo-fresnel-occultation-limit/figure.webp
  figure_caption: "Left: Deduplicated JWST 64 ms ecliptic exposure (3,106 hr) and 4,080 hr of zero-FP nulls. Right: Calibrated 95% CL sub-km KBO limits vs. HST FGS (Schlichting et al. 2012)."
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: ecliptic exposure
    value: "3,106.03 valid star-hours (18,427 files)"
    dim: "|β| < 12°, GS_MAG ≤ 15.0, median 64 ms σ_f = 0.360%"
  - label: null exposure
    value: "0 FPs across 4,080.13 null star-hours"
    dim: "3,601.03 hr sign-inverted (+flux) + 479.10 hr high-latitude (|β| > 45°)"
  - label: limit (25 km/s)
    value: "< 3.17×10⁷ (r ≥ 300 m) · < 3.07×10⁷ (≥ 450 m)"
    dim: "deg⁻² at 95% CL (6.87× tighter than 451-hr pilot)"
  - label: limit (15 km/s l2)
    value: "< 5.29×10⁷ (r ≥ 300 m) · < 5.12×10⁷ (≥ 450 m)"
    dim: "deg⁻² at JWST L2 quadrature relative speed"
reproduce:
  command: "python3 findings/code/jwst-fgs-subkm-kbo-fresnel-occultation-limit/verify_finding.py"
  files:
    - path: findings/code/jwst-fgs-subkm-kbo-fresnel-occultation-limit/verify_finding.py
      label: "Verifies exposure totals, zero-FP nulls, and 95% CL surface-density limits against CSVs (standard library only)"
    - path: findings/code/jwst-fgs-subkm-kbo-fresnel-occultation-limit/jwst_fgs_subkm_kbo_limits.csv
      label: "Calibrated 95% CL KBO surface-density limits across footprints, radii, and velocity conventions"
    - path: findings/code/jwst-fgs-subkm-kbo-fresnel-occultation-limit/jwst_fgs_exposure_and_nulls.csv
      label: "Deduplicated ecliptic exposure partitions and cumulative null star-hours"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25647859. Public STScI JWST Fine Guidance Sensor gs-fg_cal.fits archive."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (FGS)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "JWST FGS"
  release: "Public STScI JWST Fine Guidance Sensor archive (2,719 programs scanned)"
  usage_rules: "Public STScI JWST archival telemetry."
known_check:
  date: "2026-12-26"
  sources:
    - "Upper-limit null result; 8x8 raw pixel-cube forensics on both raw triggers"
  result: "Zero certified KBO occultations survive pixel-cube inspection (both raw triggers were repeating single-pixel H2RG RTS drops on GUIDER2)."
reported_to: "Zenodo (doi:10.5281/zenodo.25647859). Not peer reviewed."
---

## Plain-language summary

Small, football-field-sized icy bodies in the Kuiper Belt are far too faint to photograph directly, but they can briefly dim a background star for a fraction of a second as they pass in front of it. Searching 3,106 hours of James Webb's high-speed guide-star camera data near the ecliptic plane finds zero true occultations, placing the tightest near-infrared limit yet on how many sub-kilometer Kuiper Belt objects exist.

## Introduction

Because JWST's Fine Guidance Sensor continuously samples guide stars every 64 ms at ~1.5 um (`Fresnel scale 2.25 km` at 45 AU), the public archive constitutes an untapped space-based occultation survey free of atmospheric scintillation.

## Methods

Scanning all 2,719 public JWST programs (`131,233` `gs-fg_cal.fits` files), we assembled the deduplicated ecliptic union of 18,427 valid streams (`3,106.03` valid star-hours, `|beta| < 12 deg`, `GS_MAG <= 15.0`, `sigma_f <= 0.8%`, median `0.360%`) and applied a 368-template broadband Lommel-Fresnel matched filter calibrated by real-data injections (`b_eff = 4.663 km` at `r >= 300 m`, `4.819 km` at `r >= 450 m`) alongside 4,080.13 cumulative null star-hours (`3,601.03 hr` sign-inverted `+flux` + `479.10 hr` high-latitude `|beta| > 45 deg`).

## Results

Both null controls produced **0 false positives across 4,080.13 star-hours**. Exactly 2 raw science triggers survived automated cuts; 8x8 pixel-cube forensics proved both occurred in the exact same `GUIDER2` file on the exact same peak pixel `(4,4)` repeating `59.904 s` apart (a `-13%` single-pixel H2RG RTS drop while adjacent PSF pixels carrying 53% of the star's flux remained flat at `1.000`). With 0 certified occultations, 95% CL surface-density upper limits are **< 3.17 x 10⁷ deg⁻²** (`r >= 300 m`) and **< 3.07 x 10⁷ deg⁻²** (`r >= 450 m`) at `v_rel = 25 km/s`, or **< 5.29 x 10⁷** and **< 5.12 x 10⁷ deg⁻²** at JWST L2 quadrature (`15 km/s`) — **6.87x tighter** than our 451-hr pilot.

## Discussion

These limits rule out any `>= 3x` excess above the nominal HST FGS optical density of Schlichting et al. (2012, `1.1e7 deg^-2` for `r > 250 m`) while remaining consistent with their broken power law (`~0.25–1.0` expected events in 3,106 hr). Future JWST FGS searches should add a single-pixel negative-dip PSF-proportionality check to reject H2RG RTS drops automatically. Full tables are archived at https://doi.org/10.5281/zenodo.25647859.
