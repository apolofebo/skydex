---
id: ps1-galactic-plane-dwarf-planet-census
name: "Full Pan-STARRS1 Galactic Plane (7,653.6 deg², 100%) bright dwarf-planet census and upper limits"
short_description: "100% Pan-STARRS1 Milky Way plane (7,654 deg²): 0 new H_V ≤ 5.5 worlds, < 3.15–3.62 limit, blind Máni & Quaoar recovery"
subtitle: "307/307 tiles · 97.92% Gaia DR4 static purge · 82.65% completeness (340 injections) · 0 inline physical-null survivors"
claim: "A 100% census of the Pan-STARRS1 DR2 Milky Way Galactic Plane (307 of 307 disjoint tiles, 7,653.61 deg^2, |b| <= 15.45 deg, Dec > -30 deg) using Gaia DR4 static purging (15.06B to 312.8M detections), GPU HelioLinC3D linking, inline anti-parallax physical nulls (0 survivors), dual-engine DE440 orbit fitting, and visual cutout checks blindly recovers (307261) Mani and (50000) Quaoar while finding 0 uncataloged H_V <= 5.5, r <= 22.5 outer Solar System worlds, placing a 95% CL upper limit of < 3.62 hidden worlds (< 3.15–3.28 at 65–95 AU; 82.65% completeness across 340 injections)."
claim_type: null-result
status: non-detection
kind: galactic-plane-tno-upper-limit
uat:
  - Trans-Neptunian objects
  - Kuiper belt
  - Dwarf planets
  - Milky Way disk
  - Sky surveys
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/ps1-galactic-plane-dwarf-planet-census/figure.webp
  figure_caption: "Left: Science vs. inline physical-null orbit funnel across all 307 tiles. Center: Completeness vs. distance (340 synthetic worlds). Right: 95% CL upper limits by H_V and distance."
  crosshair: false
coords: null
identifiers: []
summary_rows:
  - label: galactic plane
    value: "7,653.61 deg² (307 / 307 tiles = 100%)"
    dim: "|b| ≤ 15.45°, Dec > −30°; 15.06B → 312.8M detections (97.923% purge)"
  - label: blind recoveries
    value: "(307261) Máni & (50000) Quaoar (0 new)"
    dim: "Dual-engine DE440 RMS 0.064″ & 0.172″ · 0 inline s = −1 null survivors"
  - label: completeness
    value: "82.65% (281 / 340 synthetic worlds)"
    dim: "81.8% (|b|<5°), 86.9% (5–10°), 78.0% (10–15.45°); r ≤ 22.5"
  - label: 95% cl limit
    value: "< 3.62 worlds (< 3.15–3.28 at 65–95 AU)"
    dim: "< 0.473 hidden H_V ≤ 5.5 worlds per 1,000 deg²"
reproduce:
  command: "python3 findings/code/ps1-galactic-plane-dwarf-planet-census/verify_finding.py"
  files:
    - path: findings/code/ps1-galactic-plane-dwarf-planet-census/verify_finding.py
      label: "Checks completeness, 95% CL upper limits, and blind controls against released CSVs (standard library only)"
    - path: findings/code/ps1-galactic-plane-dwarf-planet-census/ps1_galactic_plane_limits.csv
      label: "Calibrated 340-injection completeness and 95% CL upper limits by H_V and heliocentric distance"
    - path: findings/code/ps1-galactic-plane-dwarf-planet-census/ps1_blind_control_recoveries.csv
      label: "Blindly recovered known outer Solar System controls (Máni, Quaoar, and Sedna anchor)"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25647827. Public Pan-STARRS1 DR2 single-epoch detections and ESA Gaia DR4 static-star catalog."
credit:
  observed_by: "Pan-STARRS1 Survey and ESA Gaia DR4"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Pan-STARRS1 DR2"
  release: "Pan-STARRS1 DR2 + Gaia DR4 static purge"
  usage_rules: "Public MAST Pan-STARRS1 DR2 and ESA Gaia DR4 catalogs."
known_check:
  date: "2026-12-26"
  sources:
    - "MPCORB, Distant.txt, CometEls.txt, live IMCCE SkyBoT, and Skydex (positive-control verified on Sedna and Quaoar)"
  result: "Zero uncataloged H_V <= 5.5 outer Solar System worlds survive; the 2 Galactic Plane survivors match known dwarf planets (307261) Máni (0.096″ SkyBoT) and (50000) Quaoar (0.133″ SkyBoT)."
reported_to: "Zenodo (doi:10.5281/zenodo.25647827). Not peer reviewed."
---

## Plain-language summary

The crowded star fields of the Milky Way have long been the easiest place for a bright, distant dwarf planet to hide from sky surveys. Purging 97.9% of static stars with Gaia DR4 across every Pan-STARRS1 Galactic Plane tile (7,654 square degrees) blindly recovers known dwarf planets Máni and Quaoar while ruling out more than 3.6 hidden bright worlds across the northern and equatorial Milky Way.

## Introduction

Wide-field optical surveys historically avoided low Galactic latitudes (`|b| <= 15 deg`) because stellar confusion overwhelms moving-object linkers. Combining Pan-STARRS1 DR2 multi-year detections with Gaia DR4 astrometry clears away background stars cleanly enough to complete a calibrated bright dwarf-planet census across the entire Pan-STARRS Galactic Plane.

## Methods

Across all 307 disjoint Galactic Plane tiles (`164` Southern/Equatorial + `143` Northern, `7,653.61 deg²`, `|b| <= 15.45 deg`, `Dec > -30 deg`), we purged static stars (`15,055,130,320 -> 312,762,239` detections, `97.923%` reduction) and ran GPU `HelioLinC3D` linking (`r_h = 35–250 AU`) in parallel with an inline anti-parallax physical null (`s = -1`). All linked orbits were vetted by dual-engine DE440 fitting (`ASSIST/REBOUND` + `Find_Orb <= 0.50"`), zero-leakage leave-one-night-out consistency (`<= 3.0 sigma`, `>= 5` unique UTC nights), and visual inspection of single-epoch warps and static stacks.

## Results

Across all 307 tiles, the science pass produced 93 raw (70 unique) links vs. 76 raw (66 unique) inline physical-null links; dual-engine + LOO vetting left **2 science orbits and 0 null orbits**. Both survivors are blindly recovered known Galactic-Bulge dwarf planets: `(307261) Máni` (`b = +6.76 deg`, 16 detections, 7 nights, Find_Orb RMS `0.0635"`) and `(50000) Quaoar` (`b = +8.31 deg`, 13 detections, 6 nights, Find_Orb RMS `0.1720"`). Across 340 synthetic worlds (`H_V = 2.03–5.49`, `r_h = 45–107 AU`, `r <= 22.5`), blind recovery is **281/340 (82.65%)**, setting a 95% CL upper limit of **< 3.62 hidden worlds** across `7,653.61 deg²` (`< 0.473` per `1,000 deg²`), tightening to **< 3.15–3.28 worlds** at `65–95 AU`.

## Discussion

Pan-STARRS1 single-epoch `r <= 22.5` depth restricts sensitivity for `H_V >= 2.5` worlds to `r_h <= 100 AU` (brighter `H_V < 2.5` worlds remain linkable to 250 AU), and the southern Galactic Plane south of `Dec = -30 deg` awaits Vera Rubin LSST. Full tables and completeness grids are archived at https://doi.org/10.5281/zenodo.25647827.
