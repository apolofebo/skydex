---
id: jwst-little-red-dots-variability-limit
name: "No large brightness change in 65 little red dots"
short_description: "JWST looked at 65 little red dots twice, months to years apart, and none changed brightness by 30%"
subtitle: "0 of 65 changed by 0.30 mag or more · at most 4.7% vary by that much (95%) · 0.74 to 4.14 years apart"
claim: "Repeat JWST/NIRCam images from 2022 to 2026 show no change of 0.30 mag or more in any of 65 bright, published little red dots where one should have been detectable. The one-sided 95% upper limit on the variable fraction is 4.733%, for changes like the simulated ones (0.30 to 1.00 mag)."
claim_type: null-result
kind: little-red-dot-variability-limit
uat:
  - Active galactic nuclei
  - High-redshift galaxies
  - Time domain astronomy
  - James Webb Space Telescope
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  figure: findings/assets/jwst-little-red-dots-variability-limit/figure.webp
  figure_caption: "Sample, precision, measured changes and exploratory limits. One filter outside the shaded band is not a detection."
coords: null
identifiers: []
summary_rows:
  - label: result
    value: "0 of 65 changed by 0.30 mag or more"
    dim: "0.30 mag is about 30% in brightness"
  - label: variable fraction
    value: "at most 4.733% (95%)"
    dim: "for changes like the simulated ones, 0.30 to 1.00 mag"
  - label: time between images
    value: "0.74 to 4.14 years, median 1.4"
    dim: "longest sensitive pair per source · 42 to 361 days in the sources' own time, median 93"
  - label: simulated changes
    value: "344 of 360 recovered (95.6%)"
    dim: "0.30 to 1.00 mag, whole source rescaled"
  - label: false detections
    value: "3 of 17,363 field sources"
    dim: "compact sources in the same image pairs"
  - label: wavelengths
    value: "mostly 2.8 to 4.4 microns"
    dim: "both best filters for 54 of the 65 · weak limits on rest-frame ultraviolet changes"
viewer_data:
  export_pill: "0 of 65 little red dots changed by 0.30 mag"
  plot:
    mode: scatter
    title: "Brightness change of 65 little red dots, most precise filter"
    x_label: Years between images
    y_label: Brightness change (mag, positive is brighter)
    x_min: 0
    x_max: 4.5
    y_min: -0.45
    y_max: 0.45
    y_ref: 0
    legend_pos: top-right
    series:
    - label: "65 little red dots"
      color: "#1d4ed8"
      style: points
      points:
      - [0.741, 0.020, 0.025]
      - [0.926, -0.008, 0.016]
      - [0.972, 0.003, 0.011]
      - [0.98, 0.012, 0.039]
      - [0.983, -0.055, 0.043]
      - [0.983, 0.014, 0.026]
      - [0.989, -0.004, 0.022]
      - [0.989, 0.034, 0.020]
      - [0.989, 0.005, 0.017]
      - [0.989, 0.010, 0.024]
      - [0.989, -0.015, 0.020]
      - [0.989, 0.013, 0.025]
      - [0.989, 0.011, 0.022]
      - [0.99, 0.050, 0.045]
      - [0.992, -0.012, 0.021]
      - [0.992, 0.029, 0.018]
      - [0.992, -0.012, 0.014]
      - [0.994, -0.004, 0.011]
      - [1.007, -0.015, 0.040]
      - [1.007, -0.044, 0.040]
      - [1.021, 0.000, 0.015]
      - [1.021, 0.007, 0.013]
      - [1.021, -0.006, 0.014]
      - [1.024, -0.050, 0.025]
      - [1.026, 0.005, 0.016]
      - [1.026, 0.030, 0.027]
      - [1.026, 0.025, 0.031]
      - [1.028, -0.003, 0.032]
      - [1.028, -0.028, 0.014]
      - [1.1, 0.046, 0.043]
      - [1.102, -0.014, 0.017]
      - [1.354, 0.007, 0.023]
      - [1.377, -0.003, 0.037]
      - [1.377, -0.023, 0.041]
      - [1.377, -0.019, 0.039]
      - [1.377, -0.005, 0.022]
      - [1.377, -0.018, 0.039]
      - [1.666, 0.000, 0.022]
      - [1.666, 0.002, 0.039]
      - [1.984, 0.036, 0.033]
      - [2.04, 0.012, 0.019]
      - [2.042, -0.026, 0.032]
      - [2.042, 0.025, 0.031]
      - [2.048, -0.109, 0.031]
      - [2.124, -0.020, 0.030]
      - [2.203, 0.016, 0.021]
      - [2.203, 0.020, 0.018]
      - [2.203, -0.007, 0.022]
      - [2.246, -0.022, 0.015]
      - [2.313, -0.008, 0.017]
      - [2.84, -0.001, 0.015]
      - [2.983, 0.013, 0.020]
      - [2.983, 0.001, 0.019]
      - [2.989, -0.070, 0.027]
      - [3.001, 0.040, 0.038]
      - [3.001, 0.001, 0.039]
      - [3.001, 0.005, 0.014]
      - [3.006, -0.006, 0.025]
      - [3.289, -0.055, 0.036]
      - [3.29, 0.009, 0.027]
      - [4.013, -0.012, 0.022]
      - [4.016, -0.013, 0.015]
      - [4.138, 0.000, 0.019]
      - [4.138, 0.007, 0.023]
      - [4.139, -0.030, 0.014]
    - label: "+0.30 mag"
      color: "#d97706"
      style: line
      points:
      - [0, 0.3]
      - [4.5, 0.3]
    - label: "-0.30 mag"
      color: "#d97706"
      style: line
      points:
      - [0, -0.3]
      - [4.5, -0.3]
reproduce:
  command: "python3 findings/code/jwst-little-red-dots-variability-limit/verify_finding.py"
  files:
    - path: findings/code/jwst-little-red-dots-variability-limit/verify_finding.py
      label: "Recomputes the sample, the null result, the time spans and the limits (standard library only)"
    - path: findings/code/jwst-little-red-dots-variability-limit/lrd_sensitive_sample_65.csv
      label: "The 65 sources: position, redshift, time span and change in the two best filters"
    - path: findings/code/jwst-little-red-dots-variability-limit/lrd_epoch_pair_photometry.csv
      label: "All 360 usable image pairs of 274 sources, one row per filter"
    - path: findings/code/jwst-little-red-dots-variability-limit/recovery_by_significance.csv
      label: Recovery of simulated changes
    - path: findings/code/jwst-little-red-dots-variability-limit/upper_limits.csv
      label: "Every limit, marked as main, planned, comparison or exploratory"
  repo: null
  data_inputs: "Note, tables and figures: https://doi.org/10.5281/zenodo.25647811. Inputs are public JWST/NIRCam mosaics from MAST. The script starts from the measured fluxes; it does not repeat the photometry."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope and the teams of the observing programs listed in the note"
  measured_by: "Brian Jordan (@bcjordan)"
  catalogs: "Kocevski et al. 2025 and 2026, Kokorev et al. 2024, Akins et al. 2024, Hviding et al. 2025, Pan et al. 2026, de Graaff et al. 2026, Ji et al. 2026, Zhang et al. 2024"
data:
  survey: "JWST/NIRCam"
  release: "Public MAST mosaics, observed June 2022 to December 2026"
  usage_rules: "Public MAST data. Please credit NASA, ESA, CSA and STScI."
known_check:
  date: "2026-12-24"
  sources:
    - "arXiv, INSPIRE and Crossref (title and abstract search)"
    - "Skydex findings"
  result: "No paper with the same sample and calculation was found. It is not the first null result: Tee et al. 2024, Kokubo & Harikane 2024, Stone et al. 2026 and Liu et al. 2026 found no change in smaller samples. Zhang et al. 2024 studied more sources (314) and reported eight variable candidates."
reported_to: "Zenodo (doi:10.5281/zenodo.25647811). Not peer reviewed."
---

## Plain-language summary

Little red dots are small, very red objects that JWST keeps finding in the early universe, and nobody is sure what powers them. We compared images of 65 of them taken months to years apart, and none changed in brightness by 30% or more.

## Introduction

If growing black holes power little red dots, their light might flicker. Earlier searches found little or no change, mostly in smaller samples.

## Methods

We matched 926 published sources to repeat NIRCam images in six filters and compared each source with field sources of similar brightness. A detection needed at least 5σ and 0.25 mag in one filter, 3σ with the same sign in a second, and a point-like shape in the difference image. These rules were fixed before the measurements were opened. The search recovered 344 of 360 simulated changes.

## Results

A change of 0.30 mag should have been detectable in 65 sources, and **none showed one**. The largest change in any source's most precise filter is 0.11 mag.

| Calculation, 0.30 mag | 95% upper limit |
|---|---:|
| **Main result, 0 of 65** | **4.733%** |
| Estimate planned before the measurements were opened | 4.728% |
| Without seven sources behind the Abell 2744 cluster, 0 of 58 | 5.29% |
| Pairs at least two years apart only, 0 of 25 (exploratory) | 11.8% |

The exact 4.733% calculation was added in review and uses the same sources and recovery rates as the planned estimate.

One fainter source outside the 65, LRD-065 in the tables, passes the brightness thresholds in all six filters. It was rejected on shape: its images show streaks that look like a diffraction spike.

## Discussion

**This does not rule out black holes.** Typical quasars change by only about 0.1 mag over similar spans, so many would pass this test too.

- **Short spans:** half of the sources were followed for 93 days or less in their own time.
- **Bright sources only:** the limit describes the brighter little red dots, mostly at 2.8 to 4.4 microns.
- **What could be missed:** changes below 0.30 mag, changes over decades, and a source that varied and returned between visits.
- **Test on real events:** 30 of 31 published transients were recovered, but only 24 could be confirmed in separate halves of the data.

Deeper repeat images over longer spans would tighten the limit most. The full note is at [doi:10.5281/zenodo.25647811](https://doi.org/10.5281/zenodo.25647811).
