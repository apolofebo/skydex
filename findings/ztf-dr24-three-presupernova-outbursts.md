---
id: ztf-dr24-three-presupernova-outbursts
name: "Three unannounced pre-supernova outbursts in ZTF DR24 interacting core-collapse supernovae"
batch_count: 3
short_description: "3 unannounced Type IIn pre-supernova outbursts (including a detached double eruption) and rates in ZTF DR24"
subtitle: "ZTF DR24 2020 to 2026 · 149 of 168 interacting CCSNe scored · 0 / 291 Type Ia false positives"
claim: "A frozen difference-imaging search of 168 interacting core-collapse supernovae (149 scored, z < 0.05, 2020–2026) in ZTF DR24 recovers 4 previously announced pre-supernova outbursts and identifies 3 unannounced Type IIn pre-supernova outbursts (1 confirmed detached double eruption at −148 d and −63 d in SN 2024advj, 1 early sustained precursor in SN 2025agii active through −72 d before a 72-d gap, and 1 continuous precursor-shelf candidate in SN 2024jvz) with 0 / 291 Type Ia control and 0 / 149 inverted-flux false positives, yielding an efficiency-corrected intrinsic rate of 10.68% (95% CI 3.47–24.93%) for window-mean M_abs in [−15, −14]."
claim_type: "new pre-supernova outbursts and calibrated eruption rates"
status: candidate
kind: presupernova-outbursts
uat:
  - Core-collapse supernovae
  - Supernovae
  - Circumstellar matter
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  figure: findings/assets/ztf-dr24-three-presupernova-outbursts/figure.webp
  figure_caption: "Left: timing and peak M_r of the 3 unannounced pre-SN outbursts (with SN 2024advj's −148 d eruption). Right: intrinsic rates."
  crosshair: false
coords: null
identifiers:
  - "SN 2024advj"
  - "SN 2025agii"
  - "SN 2024jvz"
  - "ZTF24abxpkhb"
  - "ZTF25acggpbd"
  - "ZTF24aaueqwl"
summary_rows:
  - label: new outbursts
    value: "3 Type IIn supernovae"
    dim: "1 confirmed detached double eruption (SN 2024advj), 1 early sustained precursor (SN 2025agii), 1 candidate (SN 2024jvz)"
  - label: sample scored
    value: "149 of 168 interacting CCSNe"
    dim: "122 SN IIn, 13 Ibn, 5 Ia-CSM, 5 Icn, 2 Ibn/Icn, 1 IIn-pec, 1 SLSN-II; 0 / 26 non-IIn"
  - label: controls and nulls
    value: "0 / 291 Type Ia, 0 / 149 inverted"
    dim: "85.6% (555/648) control injection recovery; 82.3% (292/355) science injection recovery"
  - label: blind recoveries
    value: "4 announced outbursts recovered"
    dim: "SN 2021qqp, SN 2022prr, SN 2024hpj, and SN 2026airg; 4 non-precursor/artifact hits vetted out"
  - label: observed rate
    value: "4.70% all CCSNe (5.69% SN IIn)"
    dim: "7 / 149 overall (95% CI 1.91–9.44%); 5 / 149 (3.36%) detected prior to −30 d"
  - label: intrinsic rate
    value: "10.68% in window-mean [−15, −14]"
    dim: "95% CI 3.47–24.93% (6.41% pre-30 d); 7.63% in [−14, −13]; <39.2% in [−13, −12]"
viewer_data:
  export_pill: "3 unannounced ZTF DR24 pre-SN outbursts · 2020 to 2026"
  plot:
    mode: scatter
    title: "Outburst timing before discovery versus peak absolute magnitude"
    x_label: "Window midpoint before TNS discovery (days)"
    y_label: "Peak outburst absolute magnitude (M_r)"
    legend_pos: bottom-left
    series:
    - label: "High-confidence pre-30 d outbursts (2)"
      color: "#257de0"
      style: points
      points:
      - [-62.0, -14.10]
      - [-112.5, -15.84]
    - label: "Continuous precursor candidate (1)"
      color: "#f47230"
      style: points
      points:
      - [-20.7, -15.10]
reproduce:
  command: "python3 findings/code/ztf-dr24-three-presupernova-outbursts/verify_finding.py"
  files:
    - path: findings/code/ztf-dr24-three-presupernova-outbursts/verify_finding.py
      label: "Checks every count, range, plotted point, and table row against the released CSVs (standard library only)"
    - path: findings/code/ztf-dr24-three-presupernova-outbursts/ztf_dr24_presn_outbursts.csv
      label: "All 3 unannounced pre-supernova outbursts with coordinates, windows, window-mean and peak M_r, S/N, and caveats"
    - path: findings/code/ztf-dr24-three-presupernova-outbursts/ztf_dr24_presn_intrinsic_rates.csv
      label: "Efficiency-corrected intrinsic pre-supernova outburst rates from 1,490 pixel-level injections"
  repo: null
  data_inputs: "Full note and tables: https://doi.org/10.5281/zenodo.25647765. Derived from public ZTF DR24 difference imaging. The script checks the released tables; it does not re-run image subtraction."
credit:
  observed_by: "Zwicky Transient Facility (ZTF)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Zwicky Transient Facility (ZTF)"
  release: "ZTF DR24 (2020–2026)"
  usage_rules: "Public data. Please credit ZTF and IRSA."
known_check:
  date: "2026-12-26"
  sources:
    - "arXiv, OpenAlex, and Crossref"
    - "NED, ALeRCE, and Transient Name Server (TNS) AstroNotes"
    - "Skydex existing findings"
  result: "All three supernovae are known TNS discoveries, but zero prior reports of pre-supernova outbursts were found in arXiv, OpenAlex, Crossref, or TNS AstroNotes. Four previously announced outbursts (SN 2021qqp, SN 2022prr, SN 2024hpj, SN 2026airg) were recovered blind."
reported_to: "Zenodo (doi:10.5281/zenodo.25647765). Not peer reviewed."
---

## Plain-language summary

Some massive stars eject shells of gas months before exploding as Type IIn supernovae, briefly brightening to absolute magnitude −14 to −16. Re-inspecting ZTF DR24 difference images before 149 interacting supernovae uncovers 3 previously unannounced eruptions, including a confirmed detached double eruption 148 and 63 days before SN 2024advj.

## Methods

We applied a pre-registered multi-window dual-band difference-imaging detector to 168 interacting core-collapse supernovae (`z < 0.05`, Dec > −28 deg, 2020–2026), scoring 149 targets with at least 12 clean pre-window epochs (median 127 images/SN). Frozen gates passed on 291 normal Type Ia controls (0 / 291 false positives, 0 / 291 inverted flux, 85.6% recovery of 648 synthetic outbursts) and 0 / 149 science inverted-flux false positives. All reference images predated explosion by 3–8 years. One near-nuclear raw candidate (`SN 2025xhp`, 0.325 arcsec offset from a host-core subtraction dipole with bad-seeing epochs) was excluded.

## Results

| Supernova | ZTF ID | Class | Morphology | z | Window (d) | Mean M_abs | Peak M_r | S/N | Pre-30 d |
|---|---|---|---|---:|---|---:|---:|---:|:---:|
| SN 2024advj | ZTF24abxpkhb | high_confidence | detached_double_eruption | 0.0170 | -69.5 to -54.5 | -13.92 | -14.10 | 16.68 | yes |
| SN 2025agii | ZTF25acggpbd | high_confidence | early_sustained_precursor | 0.0417 | -120.0 to -105.0 | -15.30 | -15.84 | 8.44 | yes |
| SN 2024jvz | ZTF24aaueqwl | candidate | continuous_precursor_shelf | 0.0350 | -24.2 to -17.2 | -14.70 | -15.10 | 14.66 | no |

SN 2024advj also exhibits a visually verified 2-epoch earlier eruption at −147.8 d (7.6σ in r, M_r = −13.44; 3.9σ in g), separated from the −63 d outburst by ~80 days of quiescence. Binning all 7 verified events by detection-window mean M_abs against 1,490 pixel-level injections gives an efficiency-corrected intrinsic rate of 10.68% (95% CI 3.47–24.93%) for M̄ ∈ [−15, −14] and 7.63% (0.92–27.56%) for M̄ ∈ [−14, −13].

## Discussion

- **Sampling gap in SN 2025agii:** ZTF DR24 lacks public epochs between −71.8 d (when the precursor was still +5.4σ bright) and discovery (0 d), so SN 2025agii is classified as an `early_sustained_precursor` rather than a proven detached eruption (`detected_pre_30d` tests detection before −30 d only).
- **Window-mean versus peak magnitude binning:** The intrinsic rate table bins detections by window-mean M_abs (placing SN 2024advj, window mean −13.92 vs. single-epoch peak −14.10, in [−14, −13]), whereas synthetic injections span 30–90 d durations.
- **Faint sensitivity floor:** Total efficiency drops to 6.31% in M̄ ∈ [−13, −12], leaving fainter eruptions largely unconstrained.

AI tools assisted with the code, analysis, and writing. The full note and tables are at [doi:10.5281/zenodo.25647765](https://doi.org/10.5281/zenodo.25647765).
