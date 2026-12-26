---
id: euclid-desi-thirteen-obscured-quasars
name: "Thirteen independently verified obscured broad-line quasars in Euclid DR1 NISP × DESI DR1"
batch_count: 13
short_description: "13 obscured broad-line quasars (12 broad Hα, 1 broad He I) found in Euclid DR1 slitless spectra of DESI narrow-line AGN"
subtitle: "Euclid DR1 NISP 1.21–1.89 µm × DESI DR1 · z = 0.64 to 1.42 · 13 survivors of independent review"
claim: "A blind Euclid DR1 NISP red-grism search of 20,172 optically narrow-line AGN (16,466 testable) followed by an independent spectral and literature verification yields 13 verified obscured broad-line quasars — 12 broad Hα quasars at z = 0.9045–1.4193 and 1 broad He I 1.083 µm AGN at z = 0.6399 — all classified as non-broad galaxies in DESI DR1 and preferred by ΔBIC >= 18.9 over narrow-outflow models."
claim_type: "new obscured broad-line quasars (12 broad Hα, 1 broad He I; one known X-ray AGN pending Zou+2019 check)"
status: candidate
kind: obscured-quasars
uat:
  - Quasars
  - Active galactic nuclei
  - Infrared spectroscopy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  figure: findings/assets/euclid-desi-thirteen-obscured-quasars/figure.webp
  figure_caption: "Left: DESI redshift vs. Euclid NISP broad-line FWHM for all 13 objects. Right: ΔBIC preference over narrow-outflow fits."
  crosshair: false
coords: null
identifiers:
  - "DESI J152344.02+430119.6"
  - "DESI J181420.41+655713.0"
  - "DESI J141238.37+442040.9"
  - "DESI J093204.47+674432.0"
  - "DESI J175357.98+624504.2"
  - "DESI J100253.67+024118.9"
  - "DESI J181031.61+665024.6"
  - "DESI J152922.22+433754.4"
  - "DESI J175349.18+651343.1"
  - "DESI J174515.52+621041.2"
  - "DESI J181257.77+653119.6"
  - "DESI J093925.25+641247.7"
  - "DESI J175338.94+651904.8"
summary_rows:
  - label: verified quasars
    value: "13 (12 broad Hα, 1 broad He I)"
    dim: "retained from 23 initial visual selections after rejecting 4 known/artifacts and downgrading 6"
  - label: redshift and FWHM
    value: "z = 0.64–1.42, FWHM 3,200–7,200 km/s"
    dim: "ΔBIC vs. narrow 34–807; ΔBIC vs. <=1,800 km/s outflow 18.9–526.1"
  - label: parent sample
    value: "20,172 narrow-line AGN (16,466 testable)"
    dim: "84 automated survivors vs. 11 / 16,466 (0.067%) inverted-flux null"
  - label: optical obscuration
    value: "11 / 12 Hα below 5th-pct Type-1 Mg II/Hα"
    dim: "3σ optical Mg II/Hα limits below 0.25 (all Hα except C018); no changing-look claim"
  - label: calibration gates
    value: "94.0% Paβ/He I, 91.2% Hα, 0.00% inv. null"
    dim: "95.4% synthetic injection recovery; independent review passes 0 / 147 random nulls"
  - label: caveats
    value: "C007 known X-ray AGN; C018/C053 weakest"
    dim: "check Zou+2019 type for C007; NIR follow-up spectra recommended for C018 and C053"
viewer_data:
  export_pill: "13 Euclid DR1 × DESI DR1 obscured broad-line quasars · z = 0.64 to 1.42"
  plot:
    mode: scatter
    title: "DESI redshift versus Euclid NISP broad-line FWHM"
    x_label: "Optical spectroscopic redshift (DESI DR1)"
    y_label: "Broad-line FWHM (km/s)"
    legend_pos: top-left
    series:
    - label: "Broad H-alpha quasars (12)"
      color: "#257de0"
      style: points
      points:
      - [0.9931, 7200]
      - [1.0944, 4200]
      - [0.9790, 4200]
      - [1.1000, 3200]
      - [1.0056, 5500]
      - [1.2086, 5500]
      - [0.9230, 4200]
      - [1.0198, 5500]
      - [1.4193, 4200]
      - [1.2430, 5500]
      - [1.0889, 3200]
      - [0.9045, 4200]
    - label: "Broad He I 1.083 um AGN (1)"
      color: "#f47230"
      style: points
      points:
      - [0.6399, 4200]
reproduce:
  command: "python3 findings/code/euclid-desi-thirteen-obscured-quasars/verify_finding.py"
  files:
    - path: findings/code/euclid-desi-thirteen-obscured-quasars/verify_finding.py
      label: "Checks every count, range, plotted point, and table row against the released CSV (standard library only)"
    - path: findings/code/euclid-desi-thirteen-obscured-quasars/euclid_desi_obscured_quasars.csv
      label: "All 13 verified obscured broad-line quasars with positions, IDs, redshifts, FWHM, ΔBIC values, and caveats"
  repo: null
  data_inputs: "Full note and catalog: https://doi.org/10.5281/zenodo.25647781. Derived from public Euclid DR1 NISP slitless spectra and DESI DR1 optical spectra. The script checks the released table; it does not refit raw spectra."
credit:
  observed_by: "ESA Euclid; DESI Collaboration"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Euclid; DESI"
  release: "Euclid DR1 NISP; DESI DR1"
  usage_rules: "Public data. Please credit ESA Euclid and the DESI Collaboration."
known_check:
  date: "2026-12-26"
  sources:
    - "SIMBAD (IDIA mirror to April 2026), Milliquas v8 (VII/294), SDSS DR16Q (VII/289)"
    - "Liu et al. (2019), Véron-Cetty & Véron (2010), Marchesi et al. (2016), DESI DR1 AGN catalog"
    - "Euclid broad-Hα catalog (arXiv:2611.29615) and Skydex existing findings"
  result: "All 13 are classified as GALAXY without a broad-line flag in DESI DR1 and are absent from SDSS DR16Q, Milliquas v8, Liu+2019, and arXiv:2611.29615. C007 is an already known Chandra COSMOS Legacy X-ray AGN (lid_497, prior photo-z 1.83); verify Zou+2019 before claiming its broad Hα line as unreported."
reported_to: "Zenodo (doi:10.5281/zenodo.25647781). Not peer reviewed."
---

## Plain-language summary

Thick nuclear dust can hide a quasar's optical broad emission lines while letting near-infrared broad lines shine through. By matching 20,172 optically narrow-line active galaxies from DESI and SDSS to Euclid DR1 near-infrared slitless spectra and applying a strict independent spectral review, we isolate 13 dust-obscured broad-line quasars.

## Methods

We modeled Euclid DR1 NISP red-grism spectra (1.21–1.89 µm) at each object's optical redshift using per-object morphological slitless line-spread functions and multi-roll consistency (`RGS000` and `RGS180`). Of 84 automated survivors (vs. 11 / 16,466 inverted-flux nulls), 23 passed initial visual grading. An independent spectral verification — enforcing non-negative lines, a free inter-roll wavelength offset, an empirical passive-galaxy CN 1.1 µm template, and a narrow-outflow alternative (FWHM <= 1,800 km/s, requiring ΔBIC >= 10) — rejected 4 known Type-1 AGN or offset artifacts, downgraded 6 borderline/outflow cases, and retained 13 verified obscured quasars.

## Results

| ID | Designation | z | Line | FWHM (km/s) | EW_rest (Å) | S/N | ΔBIC (vs outflow) | Rolls |
|---|---|---:|---|---:|---:|---:|---:|:---:|
| C001 | DESI J152344.02+430119.6 | 0.9931 | H-alpha | 7200 | 371.0 | 27.1 | 526.1 | 4/4 |
| C002 | DESI J181420.41+655713.0 | 1.0944 | H-alpha | 4200 | 156.9 | 27.6 | 159.6 | 4/4 |
| C003 | DESI J141238.37+442040.9 | 0.9790 | H-alpha | 4200 | 160.2 | 26.2 | 197.4 | 4/4 |
| C004 | DESI J093204.47+674432.0 | 1.1000 | H-alpha | 3200 | 152.2 | 23.6 | 37.2 | 3/3 |
| C006 | DESI J175357.98+624504.2 | 1.0056 | H-alpha | 5500 | 159.5 | 18.0 | 128.4 | 3/3 |
| C007 | DESI J100253.67+024118.9 | 1.2086 | H-alpha | 5500 | 153.1 | 16.2 | 119.0 | 3/4 |
| C008 | DESI J181031.61+665024.6 | 0.9230 | H-alpha | 4200 | 80.4 | 17.8 | 100.1 | 4/4 |
| C009 | DESI J152922.22+433754.4 | 1.0198 | H-alpha | 5500 | 81.3 | 14.1 | 75.1 | 4/4 |
| C011 | DESI J175349.18+651343.1 | 1.4193 | H-alpha | 4200 | 99.9 | 15.5 | 46.1 | 4/4 |
| C015 | DESI J174515.52+621041.2 | 1.2430 | H-alpha | 5500 | 178.9 | 12.4 | 66.0 | 3/4 |
| C018 | DESI J181257.77+653119.6 | 1.0889 | H-alpha | 3200 | 118.8 | 11.7 | 29.2 | 4/4 |
| C021 | DESI J093925.25+641247.7 | 0.9045 | H-alpha | 4200 | 110.0 | 11.7 | 23.4 | 4/4 |
| C053 | DESI J175338.94+651904.8 | 0.6399 | He I 1.083 um | 4200 | 48.5 | 12.0 | 18.9 | 4/4 |

Eleven of the 12 Hα quasars have 3σ DESI Mg II / Euclid Hα upper limits below 0.25 (the 5th percentile of 264 Type-1 controls, median 0.55).

## Discussion

- **C007 novelty hold:** Already a known Chandra COSMOS X-ray AGN (`lid_497`); check Zou et al. (2019) and Suh et al. (2020) type labels before claiming broad Hα as new.
- **No changing-look claim:** Optical spectra precede Euclid by 2–4 years, so variability cannot be excluded without contemporaneous optical spectroscopy.
- **Weakest survivors:** C018 (reduced χ² ~ 1.8–2.2, unconstraining Mg II limit) and C053 (single He I line in range) warrant follow-up near-infrared spectra.
- **Post-unblinding verification rule:** The outflow and CN-template checks were defined after unblinding and serve as a verification filter rather than a pre-registered gate.

AI tools assisted with the code, analysis, and writing. The full note and table are at [doi:10.5281/zenodo.25647781](https://doi.org/10.5281/zenodo.25647781).
