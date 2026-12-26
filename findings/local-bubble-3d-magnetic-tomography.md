---
id: local-bubble-3d-magnetic-tomography
name: "3D divergence-free (B = ∇ × A) Local Bubble magnetic-field and dust tomography (d ≤ 500 pc)"
short_description: "3D divergence-free Local Bubble B-field tomography beating 2D baselines with +0.464 zero-shot Heiles alignment"
subtitle: "96³ cube ([-500,+500]³ pc) · max |∇·B|/rms = 6.5×10⁻⁷ · 30.0× real/null shell energy · Gaia + Planck + RMTable + ATNF"
claim: "Differentiable 3D ray-tracing tomography of the Local Bubble ([-500, +500]^3 pc, 96^3 voxels) enforcing B = curl A (max |div B|/rms = 6.49e-7) jointly fits 412,651 Gaia DR4 FGK stars, Planck PR4 353 GHz (Q, U), 45,140 CIRADA Faraday RMs, and 78 local ATNF pulsars, beating 2D baselines on every random and 3.7-deg spatial-block holdout (Gaia r=0.866, Planck r=0.956, RM r=0.625, LoTSS r=0.854), achieving a 30.02x real/shuffled-null shell energy ratio, and achieving zero-shot optical starlight polarization alignment <cos 2Δψ> = +0.4642 (+0.4689 on the holdout model) across 1,424 unseen Heiles (2000) stars."
claim_type: "3D reconstruction and benchmark"
status: candidate
kind: ism-3d-magnetic-tomography
uat:
  - Interstellar magnetic fields
  - Interstellar dust
  - Interstellar medium
  - Solar neighborhood
  - Polarimetry
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/local-bubble-3d-magnetic-tomography/figure.webp
  figure_caption: "Left: Blind 20% and 3.7° spatial-block holdouts vs. 2D baselines. Center: Local Bubble radial |B| and dust profile. Right: 30.02× real/null energy and zero-shot Heiles alignment."
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: solenoidal 3d fit
    value: "max |∇·B|/rms = 6.49 × 10⁻⁷"
    dim: "[-500, +500]³ pc, 96³ grid; synthetic 3D recovery r(|B|) = 0.888, r(n_d) = 0.984"
  - label: blind holdouts
    value: "Gaia 0.866 · Planck 0.956 · LoTSS 0.854"
    dim: "Beats 2D baselines (−26% to −89% MSE) on random 20% and 3.7° spatial blocks"
  - label: zero-shot heiles
    value: "<cos 2Δψ> = +0.4642 (+0.4689 holdout)"
    dim: "1,424 unseen Heiles (2000) optical polarization stars (0% used in training)"
  - label: null & spherex
    value: "30.02× real/null · SPHEREx ice null"
    dim: "Shuffled-sky r ≈ 0.00; SPHEREx H₂O ice vs. |B| r_S = +0.049 (p = 0.47)"
reproduce:
  command: "python3 findings/code/local-bubble-3d-magnetic-tomography/verify_finding.py"
  files:
    - path: findings/code/local-bubble-3d-magnetic-tomography/verify_finding.py
      label: "Verifies radial profile, validation benchmarks, and known structures against CSVs (standard library only)"
    - path: findings/code/local-bubble-3d-magnetic-tomography/local_bubble_3d_radial_profile.csv
      label: "Radial profile of median and 90th-percentile |B|, current density |J|, and dust density from 37.5 to 437.5 pc"
    - path: findings/code/local-bubble-3d-magnetic-tomography/local_bubble_validation_benchmarks.csv
      label: "Synthetic, blind 20%, 3.7-deg spatial-block, shuffled-null, and zero-shot Heiles validation metrics"
    - path: findings/code/local-bubble-3d-magnetic-tomography/local_bubble_known_structures.csv
      label: "Recovered 3D magnetic field properties for 8 known Local Bubble and nearby Galactic structures"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25647848. Public Gaia DR4, Planck PR4 NPIPE 353 GHz, CIRADA RMTable v1.2.0, ATNF Pulsar Catalog, Heiles (2000), and SPHEREx DR1."
credit:
  observed_by: "ESA Gaia DR4, ESA Planck PR4, CIRADA RMTable, ATNF, Heiles (2000), and NASA SPHEREx"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Gaia DR4, Planck PR4, CIRADA RMTable, ATNF, and SPHEREx"
  release: "Public multi-survey ISM catalogs"
  usage_rules: "Public archival astronomical survey datasets."
known_check:
  date: "2026-12-26"
  sources:
    - "Green Galactic SNR Catalog (310 SNRs), ATNF Pulsar Catalog, and curated 25-structure Local ISM table"
  result: "All high-SNR magnetic peaks resolved cleanly to known structures (Local Bubble wall, Loop I, Loop II, Hoinga SNR, Sh 2-27, Gum Nebula, GSH 238+00+09) or beyond-box inner-Galaxy Faraday screens. Zero unannounced private SNR shell leads are claimed or included."
reported_to: "Zenodo (doi:10.5281/zenodo.25647848). Not peer reviewed."
---

## Plain-language summary

The Sun sits inside a 300-light-year-wide cavity called the Local Bubble carved by ancient supernovae. By combining starlight extinction, polarized dust glow, and radio Faraday rotation into a single divergence-free 3D map, we reconstruct the bubble's magnetic shell and verify its orientation against 1,424 completely unseen polarized stars.

## Introduction

Reconstructing the 3D interstellar magnetic field near the Sun is difficult because dust polarization measures the plane-of-sky component integrated along the line of sight while Faraday rotation measures the electron-weighted line-of-sight component. Parameterizing the field directly as the curl of a smooth vector potential (`B = curl A`) enforces `div B = 0` identically throughout the 3D volume.

## Methods

On a `96³` grid spanning `[-500, +500]³ pc`, we jointly optimized `A(x, y, z)`, 3D dust density `n_d`, and thermal electron density `n_e` against 412,651 clean Gaia DR4 FGK stars (`A_G`), Planck PR4 353 GHz `(Q, U)` at `|b| >= 10 deg`, 45,140 CIRADA RMTable v1.2.0 rotation measures (including 3,688 LoTSS-grade sightlines), and 78 local ATNF pulsars. Validation gates tested synthetic 3D recovery, 20% random and 3.7 deg spatial-block real-sky holdouts against 2D baselines, a coordinate-shuffled sky null, and strictly held-out Heiles (2000) optical starlight polarization.

## Results

The converged cube satisfies `max |div B|/rms = 6.49e-7`, beats smooth 2D baselines on every held-out observable (`Gaia A_G r = 0.8664`, `Planck Q,U r = 0.9557`, `all-sky RM r = 0.6248`, `LoTSS RM r = 0.8544`), collapses to `r ≈ 0.00` under sky shuffling (`30.02x` real-to-null 99.5th-percentile shell energy ratio), and achieves zero-shot Heiles alignment `<cos 2Δψ> = +0.4642` (`+0.4689` on the 20%-holdout model) across 1,424 unseen stars. Median `|B|` peaks at `1.144 uG` (90th percentile `2.449 uG`) along the Local Bubble wall (`130–210 pc`), blindly recovering Loop I, Loop II, Hoinga SNR, Sh 2-27, and the Gum Nebula rim. Across 1,877 SPHEREx DR1 sightlines, 3.05 um H₂O ice depth shows no significant direct correlation with 3D `|B|` (`r_S = +0.049, p = 0.47` for `A_G >= 2.0`).

## Discussion

Because Planck polarization and extragalactic RMs integrate beyond 500 pc, distant inner-Galaxy Faraday screens can project onto the outer box wall (demonstrated with background pulsars at 0.64–2.7 kpc); zero uncataloged SNR claims are made. Full benchmark tables and radial profiles are archived at https://doi.org/10.5281/zenodo.25647848.
