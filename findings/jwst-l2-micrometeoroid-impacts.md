---
id: jwst-l2-micrometeoroid-impacts
name: "Four confirmed and two provisional JWST L2 micrometeoroid impacts across 15,012 hours of FGS telemetry"
batch_count: 6
short_description: "4 confirmed and 2 provisional JWST L2 micrometeoroid impacts plus 1,472 wheel-torque impulses in FGS data"
subtitle: "JWST 2022 to 2026 · 80,123 64-ms FGS files · 2 confirmed in simultaneous science detectors"
claim: "A full-mission search of 80,123 public JWST 64-ms Fine Guidance Sensor telemetry files (15,012 valid hours, 12,842 strict mid-science-exposure hours) finds 4 confirmed L2 micrometeoroid impacts (2 with simultaneous NIRISS or MIRI science-detector signatures) and 2 provisional candidates versus 0 surviving inline time-reversed nulls (32 vs. 1 automated, binomial p = 3.96e-9), plus 1,472 out-of-exposure mechanism/wheel torque impulses. With consistent 0.65 Hz momentum scaling, the confirmed rate at 3.96 mN·s (0.0360 per 100 effective hours) closely matches NASA MEM3 and Grün et al. (1985) on JWST's 294 m² sunshield."
claim_type: "space-environment impact census and engineering torque catalog"
status: candidate
kind: micrometeoroid-impacts
uat:
  - Micrometeoroids
  - Interplanetary dust
  - Space telescopes
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: data-plot
images:
  figure: findings/assets/jwst-l2-micrometeoroid-impacts/figure.webp
  figure_caption: "Left: cumulative L2 dust flux against NASA MEM3 and Grün et al. (1985). Right: 1,472 wheel-torque events by instrument."
  crosshair: false
coords: null
identifiers:
  - "JWST programme 1349"
  - "JWST programme 8739"
  - "JWST programme 3567"
  - "JWST programme 4586"
  - "JWST programme 4866"
  - "JWST programme 2008"
summary_rows:
  - label: impacts
    value: "4 confirmed, 2 provisional"
    dim: "peak deflections 10.29 to 21.25 mas; 2 confirmed seen in simultaneous science detectors"
  - label: time-reversed null
    value: "0 surviving impacts"
    dim: "32 forward vs. 1 time-reversed automated mid-exposure triggers (binomial p = 3.96e-9)"
  - label: archive searched
    value: "80,123 FGS files (15,012 valid hr)"
    dim: "12,842 strict mid-science-exposure hr; 11,108 completeness-weighted effective hr"
  - label: calibrated L2 flux
    value: "0.0360 per 100 eff. hr (≥ 3.96 mN·s)"
    dim: "95% CI 0.0098–0.0922; matches NASA MEM3 (0.0323) and Grün et al. 1985 (0.0248)"
  - label: wheel torques
    value: "1,472 out-of-exposure impulses"
    dim: "1,176 NIRCam (79.9%), 143 NIRSpec, 121 MIRI, 29 NIRISS, 3 FGS"
  - label: calibration gates
    value: "86.5% recovery, 0 / 500 null"
    dim: "100% single-pixel cosmic-ray rejection and 99% periodic-train rejection"
viewer_data:
  export_pill: "6 JWST L2 impact events (4 confirmed, 2 provisional) · 2022 to 2026"
  plot:
    mode: scatter
    title: "Impulse momentum versus orbital ram-apex angle"
    x_label: "Angle from L2 orbital velocity ram apex (degrees)"
    y_label: "Impulse momentum Δp (mN·s)"
    legend_pos: top-right
    series:
    - label: "Confirmed L2 impacts (4)"
      color: "#257de0"
      style: points
      points:
      - [74.9, 7.16]
      - [133.4, 6.08]
      - [170.4, 4.46]
      - [61.3, 4.38]
    - label: "Provisional candidates (2)"
      color: "#f47230"
      style: points
      points:
      - [13.6, 8.42]
      - [144.1, 4.07]
reproduce:
  command: "python3 findings/code/jwst-l2-micrometeoroid-impacts/verify_finding.py"
  files:
    - path: findings/code/jwst-l2-micrometeoroid-impacts/verify_finding.py
      label: "Checks every count, range, plotted point, and table row against the released CSVs (standard library only)"
    - path: findings/code/jwst-l2-micrometeoroid-impacts/jwst_l2_micrometeoroid_impacts.csv
      label: "All 6 L2 impact events (4 confirmed, 2 provisional) with timestamps, programs, deflections, and detector checks"
    - path: findings/code/jwst-l2-micrometeoroid-impacts/jwst_fgs_wheel_torque_catalog.csv
      label: "All 1,472 out-of-exposure mechanism/wheel torque impulses (>= 10 mas)"
    - path: findings/code/jwst-l2-micrometeoroid-impacts/jwst_l2_flux_comparison.csv
      label: "Calibrated full-mission cumulative L2 dust flux versus NASA MEM3 and Grün et al. (1985)"
  repo: null
  data_inputs: "Full note and tables: https://doi.org/10.5281/zenodo.25647745. Derived from public JWST FGS gs-fg telemetry at MAST. The script checks the released tables; it does not re-download raw FITS files."
credit:
  observed_by: "NASA/ESA/CSA JWST"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "JWST Fine Guidance Sensor (gs-fg)"
  release: "Public JWST MAST archive (2022–2026)"
  usage_rules: "Public data. Please credit NASA/ESA/CSA JWST and MAST."
known_check:
  date: "2026-12-26"
  sources:
    - "Public JWST micrometeoroid reports (commissioning C3 impact excluded prior to search)"
    - "NASA MEM3 and Grün et al. (1985) L2 interplanetary dust models"
    - "Skydex existing findings"
  result: "Commissioning data prior to 2022-07-12 (including the May 2022 C3 impact) were excluded before the search. No prior public catalog of these 6 mid-exposure science-operations FGS momentum impulses or the 1,472-event wheel-torque list was found. JWST-L2-IMP-04 (2025-01-02) occurred during the month of STScI's reported January 2025 Segment B2 primary-mirror impact (exact UTC unpublished)."
reported_to: "Zenodo (doi:10.5281/zenodo.25647745). Not peer reviewed."
---

## Plain-language summary

Tiny dust grains traveling at tens of kilometers per second occasionally strike the James Webb Space Telescope at L2 and nudge the entire observatory by tens of milliarcseconds. Searching 15,012 hours of 64-ms Fine Guidance Sensor logs recovers 4 confirmed impacts and 2 provisional candidates against zero time-reversed false positives, plus 1,472 internal filter-wheel kicks.

## Methods

We analyzed 80,123 public `gs-fg` files from 1,892 programs (2022–2026), applying a pre-registered causal matched filter (peak deflection >= 10 mas), 2D rigid-PSF shift checks, sibling science-exposure masking, single-visit repeating-kick vetoes, and an inline time-reversed null stream. Prior to unblinding, 500 disjoint files verified 86.5% mid-exposure injection recovery, 100% single-pixel cosmic-ray rejection, 99% periodic-train rejection, and 0 / 500 time-reversed false detections. All momenta and equivalent masses use consistent nominal 0.65 Hz scaling (0.3960 mN·s/mas).

## Results

| Event ID | Class | UTC Time | Program | Peak (mas) | Δp (mN·s) | Mass (µg) | Apex (°) | Science Detector |
|---|---|---|---|---:|---:|---:|---:|:---:|
| JWST-L2-IMP-01 | confirmed | 2022-07-15T12:33:49Z | 1349 | 18.07 | 7.16 | 238.5 | 74.9 | yes |
| JWST-L2-IMP-02 | confirmed | 2025-10-10T20:17:02Z | 8739 | 15.36 | 6.08 | 202.8 | 133.4 | yes |
| JWST-L2-IMP-03 | confirmed | 2024-05-24T14:55:03Z | 3567 | 11.25 | 4.46 | 148.5 | 170.4 | no |
| JWST-L2-IMP-04 | confirmed | 2025-01-02T07:57:15Z | 4586 | 11.07 | 4.38 | 146.1 | 61.3 | no |
| JWST-L2-IMP-05 | provisional | 2024-08-30T04:30:14Z | 4866 | 21.25 | 8.42 | 280.5 | 13.6 | no |
| JWST-L2-IMP-06 | provisional | 2025-04-10T20:00:55Z | 2008 | 10.29 | 4.07 | 135.8 | 144.1 | no |

Two confirmed impacts (JWST-L2-IMP-01 in NIRISS AMI and JWST-L2-IMP-02 in MIRI LRS) show simultaneous detector jump signatures. Across 11,108 effective hours, the confirmed impact rate (0.0360 per 100 eff. hr at >= 3.96 mN·s) closely matches NASA MEM3 (0.0323) and Grün et al. (1985) (0.0248) on JWST's 294 m² sunshield across all four thresholds from 3.96 to 11.88 mN·s and excludes a primary-mirror-only cross-section (Poisson p = 1.1e-4 vs. Grün+85; 3.0e-4 vs. MEM3). Two of four confirmed impacts occurred in the forward ram hemisphere (1.71x rate ratio, p = 0.470).

## Discussion

- **Lever-arm uncertainty:** Momentum and mass estimates assume nominal inertia (8.0e4 kg m²), 4.0 m lever arm, 0.65 Hz structural frequency, 20 km/s impact speed, and β = 1.5.
- **Confirmed-event notes:** JWST-L2-IMP-01 occurred 41.8 s after `EXPSTART` as a 1-sided spike without 0.60 Hz ringdown during early-cycle mirror settling; JWST-L2-IMP-04 (2025-01-02) could coincide with STScI's January 2025 Segment B2 primary-mirror impact if that event occurred on Jan 2, otherwise it is an independent sunshield impact.
- **Provisional caveats and excluded ramp anomaly:** JWST-L2-IMP-05 (21.25 mas) is a downgraded non-ballistic DC-step provisional candidate (4.17 mas raw DC offset over 150 s, zero 0.60 Hz ringdown); JWST-L2-IMP-06 has an aligned 4.16 mas companion kick 30.4 min later in the same visit. A 36.0 mas NIRISS SOSS event with a 2.9 s smooth pre-onset ramp was excluded as a reaction-wheel/stiction anomaly.
- **Engineering value:** The 1,472 out-of-exposure torque events separate mechanism disturbances (79.9% NIRCam) from external L2 dust impacts.

AI tools assisted with the code, analysis, and writing. The full note and datasets are at [doi:10.5281/zenodo.25647745](https://doi.org/10.5281/zenodo.25647745).
