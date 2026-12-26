---
id: sunside-impactor-defense-benchmark-suite
name: "Sun-side city-killer planetary defense suite: 10,000-impactor Pareto benchmark, 9-year GOES stereo bolides, and twilight Quad-Radon"
short_description: "Sun-side impactor defense suite: 10k Pareto benchmark, 9-yr GOES stereo (3.71 km RMS, 0 FA/hr), +1.28 mag Quad-Radon"
subtitle: "15 architectures vs. 363 CNEOS impactors · GOES-16/17/18/19 AUC 0.9877 · ZTF/Rubin 14.0× Chelyabinsk volume gain"
claim: "A three-layer Sun-side (< 45 deg solar elongation) planetary defense benchmark quantifies: (1) a 10,000-impactor three-body Pareto frontier across 15 architectures calibrated to 363 CNEOS impactors (cutting 20–100 m >24 h miss rates from 69.01% for Rubin+NEO Surveyor to 24.56% for L1 wide-baffle optical GPU and 2.13% for ESA NEOMIR); (2) GLM-SHOCKWARN v2 across 9 years of GOES-16/17/18/19 data (95.2% bolide recall [118/124], 0.00 FA/hr across 108.0 hr / 1.70M clusters, held-out AUC 0.9877, and 3.71 km RMS dual-GOES 3D stereo burst altitude across N=30 pairs); and (3) TWILIGHT-QUAD-RADON on real ZTF 35–58 deg twilight quads (+0.29 to +1.28 mag gain over 3/4-epoch PSF tracklets; 14.0x projected Vera Rubin Chelyabinsk warning volume gain, with the blind ZTF sweep held un-executed under our stop rule)."
claim_type: "methodology and calibrated benchmark"
status: candidate
kind: planetary-defense-benchmark-suite
uat:
  - Near-Earth objects
  - Bolides
  - Impact phenomena
  - Asteroids
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/sunside-impactor-defense-benchmark-suite/figure.webp
  figure_caption: "Left: 10,000-impactor Sun-side Pareto frontier. Center: 9-yr dual-GOES 3D stereo burst altitude (3.71 km RMS). Right: ZTF twilight Quad-Radon +mag gain."
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: 10k pareto suite
    value: "69.0% → 24.6% → 2.1% (>24 h miss)"
    dim: "15 architectures on 10,000 impactors (363 CNEOS); Venus-3 beats L1 Opt > 41.8 m"
  - label: goes 9-yr backtest
    value: "95.2% recall (118/124) · 0.00 FA/hr"
    dim: "GOES-16/17/18/19 (2018–2026), held-out AUC 0.9877 across 108.0 hr / 1.70M clusters"
  - label: stereo 3d altitude
    value: "3.71 km RMS vs. 8.24 km naive (N = 30)"
    dim: "Pearson r = 0.901; cuts 50 km acoustic arrival error from 18.2 s to 7.9 s"
  - label: twilight quad-radon
    value: "+0.29 to +1.28 mag · 14.0× Rubin vol."
    dim: "Real ZTF 35–58° quads (300–12,000 ″/hr); 320-quad blind sweep held un-executed"
reproduce:
  command: "python3 findings/code/sunside-impactor-defense-benchmark-suite/verify_finding.py"
  files:
    - path: findings/code/sunside-impactor-defense-benchmark-suite/verify_finding.py
      label: "Verifies Pareto frontier, 9-yr GOES backtest metrics, and Quad-Radon +mag curve against CSVs (standard library only)"
    - path: findings/code/sunside-impactor-defense-benchmark-suite/sunside_architecture_pareto_10k.csv
      label: "15-architecture Pareto table across 10,000 Sun-side 20–100 m impactors"
    - path: findings/code/sunside-impactor-defense-benchmark-suite/glm_shockwarn_v2_9yr_summary.csv
      label: "9-year GOES-16/17/18/19 bolide ROC, 108-hr null, and 30-pair stereo altitude metrics"
    - path: findings/code/sunside-impactor-defense-benchmark-suite/twilight_quad_radon_mag_gain.csv
      label: "Empirical ZTF 35–58 deg twilight 50% completeness gain vs. angular velocity"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25647845. Public NASA JPL CNEOS fireball database, NOAA GOES-16/17/18/19 GLM-L2-LCFA, and IPAC IRSA ZTF twilight science images."
credit:
  observed_by: "NOAA GOES-16/17/18/19 GLM, NASA CNEOS, and Zwicky Transient Facility"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "GOES GLM, CNEOS, and ZTF"
  release: "2018–2026 GOES GLM-L2-LCFA, CNEOS 3D fireballs, and 2021–2024 ZTF twilight quads"
  usage_rules: "Public NOAA, NASA JPL CNEOS, and IPAC IRSA ZTF archives."
known_check:
  date: "2026-12-26"
  sources:
    - "Benchmark/methodology release; zero uncataloged asteroid discovery claims"
  result: "Zero new asteroid discoveries claimed; the 320-quad (239.36 deg^2) ZTF blind production cohort remains strictly un-executed under our pre-unblinding stop rule."
reported_to: "Zenodo (doi:10.5281/zenodo.25647845). Not peer reviewed."
---

## Plain-language summary

Asteroids approaching Earth from the direction of the Sun — like the 2013 Chelyabinsk meteor — hide in daytime glare until impact or minutes before. Here we benchmark three complementary defenses together: which space telescopes close the Sun-side blind spot most effectively, how geostationary lightning mappers can triangulate real bolide altitudes to 3.7 km with zero false alarms, and how GPU streak-stacking unlocks 14 times more Chelyabinsk discovery volume in Vera Rubin twilight scans.

## Introduction

Even with Vera Rubin Observatory and NASA's NEO Surveyor operating together, 69% of 20–100 m Sun-side impactors approaching within 45 deg of the Sun are still missed at 24-hour warning. Closing that gap requires quantitative trade-offs across space architectures, twilight ground-based coherent streak recovery, and real-time terminal shockwave alerting.

## Methods

We simulated 10,000 debiased three-body impactors (calibrated against 363 real 3D CNEOS impactors; v_inf KS p = 0.542) across 15 ground and space architectures from 1.6 m to 100 m. For terminal airburst alerting, we backtested `GLM-SHOCKWARN v2` across 9 years (2018–2026) of GOES-16/17/18/19 GLM-L2-LCFA files (140 CNEOS bolides in FOV, 108.0 lightning-rich null hours split 60 hr dev / 48 hr held-out) with dual-satellite 3D stereo triangulation. For ground-based twilight discovery, we benchmarked a coherent 4-epoch GPU Radon kernel (`TWILIGHT-QUAD-RADON`) on real ZTF 35–58 deg twilight 4-exposure quads (`300–12,000 "/hr`).

## Results

On the 10,000-impactor Pareto frontier, adding an L1 wide-baffle (60–180 deg) uncooled optical GPU telescope cuts mean 20–100 m >24 h Sun-side misses from 69.01% to 24.56%, while ESA NEOMIR cuts misses to 2.13% (95.4% at 20 m, 98.2% at 50 m, 100% at 100 m). In 9-year GOES GLM backtesting, `GLM-SHOCKWARN v2` achieves held-out AUC 0.9877, **95.16% bolide recall (118/124) at 0.00 FA/hr across 108.0 hr (1.70M clusters)**, and **3.71 km RMS** dual-GOES 3D stereo burst altitude (N = 30 pairs, r = 0.901 vs. 8.24 km fixed-35 km assumption). On real ZTF twilight quads, `TWILIGHT-QUAD-RADON` gains **+0.29 to +1.28 mag** over 3/4-epoch PSF tracklets, projecting a **14.0x discovery-volume gain** for 20 m Chelyabinsk impactors in Vera Rubin twilight (warning 13.8 hr -> 33.2 hr).

## Discussion

In ZTF twilight calibration (25 disjoint quads), Gate 1 passed (96/101 = 95.0% real twilight asteroids), while completed v1.3 runs failed high-speed Gate 2 (75.0%), Gate 3 (4/250 leaks), and Gate 4 (21 inverted, 4 scrambled triggers); follow-up v1.4 resolved Gate 3 to 0 leaks and Gate 4 to 23/24 clean quads, but our strict pre-unblinding stop rule held the 320-quad blind sweep un-executed. Full benchmark tables are archived at https://doi.org/10.5281/zenodo.25647845.
