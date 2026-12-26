---
id: hot-jupiter-tilted-orbits-companion-stars
name: "Tilted hot-Jupiter orbits and companion stars across the whole sky"
short_description: "Hot Jupiters with a nearby companion star have tilted orbits more often than others around equally hot stars"
claim: "Among 183 hot Jupiters with a measured orbit tilt, 21 of the 48 with a Gaia companion star at 50-2,000 au are tilted, against 40 of the 135 without one. The raw difference could be chance (p = 0.11). Among equally hot stars, the odds of a tilted orbit are about 2.7 times higher with a companion (95 % range 1.2-6.0). The 42 planets south of declination -30 degrees, not covered by the recent northern study, are too few to confirm the link."
claim_type: measurement
kind: hot Jupiter population test
hunt: hot-jupiter-outer-giant-companions
uat:
  - Hot Jupiters
  - Wide binary stars
  - Exoplanet migration
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-26"
viewer: data-plot
coords:
  ra_deg: 319.6996
  dec_deg: -26.6164
  epoch_mjd: null
identifiers:
  - "HD 202772 A"
summary_rows:
  - label: With a companion star
    value: "21 of 48 orbits tilted (44 %)"
    dim: "companion at 50-2,000 au, found with Gaia"
  - label: Without one
    value: "40 of 135 orbits tilted (30 %)"
    dim: "raw difference: p = 0.11"
  - label: Equally hot stars
    value: "2.7 times higher odds of a tilted orbit"
    dim: "95 % range 1.2-6.0, p = 0.015"
  - label: Far southern sky alone
    value: "5 of 10 with a companion, 14 of 32 without"
    dim: "too few planets to decide"
  - label: Next targets
    value: "49 hot Jupiters with a companion but no catalogued tilt"
    dim: "32 have host stars brighter than magnitude 12.5"
viewer_data:
  plot:
    mode: scatter
    title: "Tilted orbits among hot Jupiters, by temperature of the host star"
    x_label: "Temperature group of the host star (1 = below 5,700 K, 5 = above 6,800 K)"
    y_label: "Share of tilted orbits (%)"
    series:
      - label: "With a companion star at 50-2,000 au"
        points: [[1, 13], [2, 44], [3, 50], [4, 60], [5, 100]]
      - label: "Without such a companion"
        points: [[1, 9], [2, 10], [3, 30], [4, 48], [5, 81]]
reproduce:
  command: "python findings/code/hot-jupiter-tilted-orbits-companion-stars/analyze.py"
  files:
    - path: findings/code/hot-jupiter-tilted-orbits-companion-stars/analyze.py
      label: "Repeats the counts and statistical tests"
    - path: findings/code/hot-jupiter-tilted-orbits-companion-stars/sample.csv
      label: "187 hot Jupiters with measured orbit tilt and their Gaia companions"
    - path: findings/code/hot-jupiter-tilted-orbits-companion-stars/targets.csv
      label: "49 hot Jupiters with a companion star but no catalogued tilt"
  data_inputs: "TEPCat table of measured orbit tilts (copy of October 2026); NASA Exoplanet Archive; Gaia DR3 and DR4 source catalogues (ESA archive)"
credit:
  observed_by: "ESA Gaia and the teams that measured the orbit tilts"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "The link was reported for the northern sky in arXiv:2609.19249; this check is by SputnikKaputtnik"
data:
  survey: "Gaia, TEPCat, NASA Exoplanet Archive"
  release: "Gaia DR3 and DR4"
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC, TEPCat and the NASA Exoplanet Archive."
known_check:
  date: "2026-12-26"
  sources: ["Skydex", "arXiv"]
  result: "The link is known: arXiv:2609.19249 reported it for 147 hot Jupiters north of declination -30 degrees. No Skydex entry cites that study. An earlier entry reported more wide companions around tilted hot Jupiters than around field stars. New here are the whole-sky Gaia test, the southern planets and the target list."
reported_to: "not yet"
---

## Plain-language summary

Hot Jupiters are giant planets very close to their stars. Some circle on strongly tilted orbits. A second star nearby may have pushed them there. We checked this with Gaia over the whole sky. Among equally hot stars, planets with a companion star do have tilted orbits more often. The evidence is moderate, not final.

## Introduction

A [recent study](https://arxiv.org/abs/2609.19249) examined 147 hot Jupiters in the northern sky. Orbits were tilted in 46 % of systems with a companion star at 50-2,000 times the Earth-Sun distance (au), against 24 % of the others. That result relied partly on new sharp images. An [earlier Skydex entry](https://skydex.org/gaia-dr4-misaligned-usp-hj-outer-giants) found twice as many wide companions around tilted systems as around field stars. We ask whether Gaia alone shows the link, and whether it holds in the far south.

## Methods

We took measured tilts from the [TEPCat catalogue](https://web.archive.org/web/20261008023132/https://astro.keele.ac.uk/jkt/tepcat/obliquity.csv) and planet data from the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu). We kept planets of 0.3-13 Jupiter masses with periods below 10 days and tilt errors below 50 degrees. Planets missing from the archive table were left out. As in the northern study, an orbit counts as tilted above 10 degrees if it also differs from zero by twice its error.

A companion must share its host's distance and motion in Gaia DR3 or DR4. Both releases are needed because DR4 gives no motion for some hosts. The same search at shifted sky positions found no false companion.

Hotter stars have tilted planets more often. We therefore compared hosts within five temperature groups, and separately used a regression that corrects for temperature.

## Results

| Sample | Tilted with companion | Tilted without | p |
|---|---|---|---|
| Whole sky | 21 of 48 | 40 of 135 | 0.11 |
| North of -30 degrees | 16 of 38 | 26 of 103 | 0.06 |
| South of -30 degrees | 5 of 10 | 14 of 32 | 1.0 |

**Equally hot stars.** The share of tilted orbits is higher with a companion in all five temperature groups. The odds are 2.7 times higher (95 % range 1.2-6.0, p = 0.015). Correcting also for distance and brightness gives almost the same value.

**Distance of the companion.** The link appears only for companions within 2,000 au. Of the 13 systems with only wider companions, 3 are tilted, no more than among systems without any.

**Far south.** These planets are new compared with the northern study. They fit both a link and no link.

## Discussion

The whole-sky result supports the northern study, but it is not independent: most planets are in both samples. The distance range of 50-2,000 au was also taken from that study. If we allow for the choice among 14 possible ranges, the chance probability rises to 8 %.

The result depends somewhat on the tilt catalogue. With the 148 planets listed in the NASA archive instead, the raw difference is larger (20 of 39 against 34 of 109, p = 0.03). Gaia also misses very close or faint companions, which weakens any real link. A link does not prove that the companion caused the tilt.

More tilt measurements would settle the question. We list 49 hot Jupiters with a companion at 50-2,000 au and no tilt in either catalogue; recent measurements may be missing. Among the brightest is HD 202772 A, whose companion is about 210 au away.
