---
id: gaia-dr4-mw-lmc-dark-subhalo-wake-limits
name: "Gaia DR4 Milky Way (41.9M 6D) and LMC (11.9M) Helmholtz-Hodge dark-subhalo wake upper limits"
short_description: "Gaia DR4 41.9M MW + 11.9M LMC dark-subhalo wake limits: 0 detections, < 4.12 kpc⁻³ Gyr⁻¹ MW & < 2.88 kpc⁻² Gyr⁻¹"
subtitle: "51.96 kpc³ MW + 96.19 kpc² LMC · 200 real-star injections · 0/240 LOO null false wakes · honest IPD & baryonic caveats"
claim: "Helmholtz-Hodge kinematic divergence/curl tomography of 41,917,023 Milky Way 6D stars (51.96 kpc^3) and 10,735,127 gridded box stars (from 11,869,176 clean LMC stars; 96.19 kpc^2) in Gaia DR4 finds 0 uncataloged dark-subhalo wakes above symmetric baryonic converging/expanding structure (0/240 leave-one-out null false wakes). Calibrated with 200 real-data star-level wake injections (1e7–1e8 Msun), we place 95% CL active-wake upper limits for M >= 3e7 Msun of < 0.0577–0.0655 kpc^-3 (< 4.12 kpc^-3 Gyr^-1 crossing rate for 15 Myr coherence) in the Milky Way and < 0.0354–0.0519 kpc^-2 (< 2.88 kpc^-2 Gyr^-1) in the LMC."
claim_type: upper-limit
status: non-detection
kind: galactic-dark-subhalo-wake-limit
uat:
  - Dark matter
  - Milky Way dynamics
  - Large Magellanic Cloud
  - Stellar kinematics
  - Milky Way dark matter halo
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/gaia-dr4-mw-lmc-dark-subhalo-wake-limits/figure.webp
  figure_caption: "Left: 200 real-star dark-subhalo wake injection recovery curves. Center: Calibrated 95% CL active wake limits. Right: 0/240 LOO null false wakes and real vs. sign-flipped symmetry."
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: gaia dr4 sample
    value: "41.92M MW 6D + 11.87M clean LMC"
    dim: "51.96 kpc³ solar neighborhood + 96.19 kpc² LMC disk (10.74M box stars)"
  - label: injections & nulls
    value: "93.3% MW / 72.0% LMC blind · 0/240 FPs"
    dim: "200 real-star injections (M ≥ 3×10⁷ M☉: 100% / 90.7% diff); 240 LOO nulls"
  - label: mw 95% cl limit
    value: "< 0.0577–0.0655 kpc⁻³ (< 4.12 kpc⁻³ Gyr⁻¹)"
    dim: "M ≥ 3×10⁷ M☉ active wake density & crossing rate (15 Myr coherence)"
  - label: lmc 95% cl limit
    value: "< 0.0354–0.0519 kpc⁻² (< 2.88 kpc⁻² Gyr⁻¹)"
    dim: "M ≥ 3×10⁷ M☉; passes LMC systematics (max |r| = 0.146)"
reproduce:
  command: "python3 findings/code/gaia-dr4-mw-lmc-dark-subhalo-wake-limits/verify_finding.py"
  files:
    - path: findings/code/gaia-dr4-mw-lmc-dark-subhalo-wake-limits/verify_finding.py
      label: "Checks injection recovery and calibrated 95% CL wake limits against released CSV (standard library only)"
    - path: findings/code/gaia-dr4-mw-lmc-dark-subhalo-wake-limits/gaia_dr4_dark_subhalo_wake_limits.csv
      label: "Mass-binned MW and LMC completeness and 95% CL active dark-subhalo wake limits (1e7–1e8 Msun)"
  repo: null
  data_inputs: "Research note and table: https://doi.org/10.5281/zenodo.25647854. Public ESA Gaia DR4 GaiaSourceWithRv and LMC GaiaSource astrometry."
credit:
  observed_by: "ESA Gaia Mission (DR4)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4"
  release: "ESA Gaia Data Release 4"
  usage_rules: "Public ESA Gaia DR4 archive."
known_check:
  date: "2026-12-26"
  sources:
    - "Upper-limit null result; zero uncataloged dark-subhalo wake claims"
  result: "Baryonic converging and sign-flipped expanding peaks occur at comparable rates (3 vs. 5 MW; 12 vs. 19 LMC), so zero uncataloged dark-subhalo detections are claimed."
reported_to: "Zenodo (doi:10.5281/zenodo.25647854). Not peer reviewed."
---

## Plain-language summary

A heavy dark-matter clump plunging through a galaxy leaves a temporary gravitational wake where nearby stars converge toward its path. Mapping stellar velocities across 42 million Milky Way stars and nearly 12 million LMC stars in Gaia DR4 reveals strong normal spiral-arm and bar motions but no stand-out dark-matter wake, bounding how often massive dark clumps cross either disk.

## Introduction

Direct kinematic searches for dark-matter subhalos (`10⁷–10⁸ M☉`) in disk galaxies must separate compressive gravitational wakes from rotational shear and spiral-arm/bar perturbations. Helmholtz-Hodge decomposition cleanly isolates curl-free velocity convergence from solenoidal shear across gridded 3D and 2D stellar velocity fields.

## Methods

We constructed background-subtracted velocity cubes from 41,917,023 Milky Way 6D stars (`51.96 kpc³`, `d < 4.2 kpc`) and 10,735,127 gridded box stars (from 11,869,176 clean LMC stars; `96.19 kpc²`) in Gaia DR4, verifying discrete Hodge divergence against FFT maps (`r = 0.9748` MW, `0.8459` LMC). Sensitivity was calibrated with 200 real-data star-level impulsive-wake injections (`10⁷–10⁸ M☉`) and 240 leave-one-out permutation nulls.

## Results

Leave-one-out nulls yielded **0 of 240 false wakes** above `Z = 5.5` (`max Z = 4.49` MW, `4.51` LMC). Known baryonic controls — including the Radcliffe Wave vertical gradient (`r = 0.630, p = 5.1e-9`) and LMC bar `m = 2` divergence (`6.713 km/s/kpc`) — were recovered, and sign-flipped expanding peaks (`5` MW, `19` LMC) matched or outnumbered converging peaks (`3` MW, `12` LMC), confirming zero uncataloged dark-subhalo detections. For `M_sub >= 3 x 10⁷ M☉` (blind recovery `88–100%` MW, `60–88%` LMC; differential `100%` MW, `80–100%` LMC), calibrated 95% CL active-wake upper limits are **< 0.0577–0.0655 kpc⁻³** (`< 4.12 kpc⁻³ Gyr⁻¹` for 15 Myr coherence) in the Milky Way and **< 0.0354–0.0519 kpc⁻²** (`< 2.88 kpc⁻² Gyr⁻¹`) in the LMC.

## Discussion

Two pre-registered diagnostic checks flagged real limitations that we report transparently: Milky Way matched-filter convergence correlates with Gaia IPD amplitude (`r = -0.326`) and scan-law phase (`r = +0.266`, though restricting to 31.77M clean-IPD stars preserves the map to `r = 0.994`), whereas the LMC passes (`max |r| = 0.146`), and strong baryonic disk waves limit blind LMC completeness to 72% at `>= 3 x 10⁷ M☉`. Full tables are archived at https://doi.org/10.5281/zenodo.25647854.
