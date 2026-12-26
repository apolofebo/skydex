---
id: ngc-1851e-atnf-position
name: A search at NGC 1851E’s position misses the pulsar
short_description: ATNF v2.9.0 puts it over two degrees from its radio timing position.
claim: A one-arcminute search around Barr et al.’s timing position finds 13 other records in ATNF v2.9.0 and misses PSR J0514−4002E, whose entry lies 2.70466° away.
claim_type: catalog audit
kind: Binary millisecond pulsar
uat: [Millisecond pulsars, Globular star clusters]
moving: false
discoverer: Aaron Ng (@aaronn)
discovered_date: "2026-12-22"
viewer: data-plot
images:
  cutout: null
  cutout_label: NGC 1851 at the radio timing position · field context
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 78.5280712083
  dec_deg: -40.0466821111
  epoch_mjd: null
identifiers: ["PSR J0514-4002E", "NGC 1851E"]
summary_rows:
  - label: ATNF v2.4.0 offset
    value: "0.75″"
  - label: ATNF v2.9.0 offset
    value: "2.70466°"
viewer_data:
  plot:
    mode: scatter
    x_label: "ATNF release in order (1 = v2.4.0, 12 = v2.9.0)"
    y_label: "Offset from timing position (degrees)"
    series:
      - label: NGC 1851E
        points: [[1, 0.000207], [2, 2.704662], [3, 2.704662], [4, 2.704662], [5, 2.704662], [6, 2.704662], [7, 2.704662], [8, 2.704662], [9, 2.704662], [10, 2.704662], [11, 2.704662], [12, 2.704662]]
reproduce:
  command: python3 findings/code/ngc-1851e-atnf-position/check.py
  files:
    - path: findings/code/ngc-1851e-atnf-position/check.py
      label: Download the catalogs and timing model, compare releases and repeat both searches
  data_inputs: "ATNF psrcat_pkg v2.4.0 through v2.9.0, Barr et al. Table 1 and NGC1851E_T1_DDH.par (links below)."
credit:
  observed_by: TRAPUM with MeerKAT and the teams using MeerKAT and the Green Bank Telescope for timing
  measured_by: Ridolfi et al. (discovery and localization), Barr et al. (timing), ATNF Pulsar Catalogue team (compilation)
  found_by: Aaron Ng (@aaronn), Astral Research, with AI assistance in the catalog comparison, code and writing
data:
  survey: ATNF Pulsar Catalogue and published radio timing
  release: ATNF v2.4.0 through v2.9.0, Barr et al. (2024)
  usage_rules: "Original analysis and script. Retrieve the inputs separately under source terms. ATNF/CSIRO, Manchester et al. (2005), doi:10.1086/428488, https://www.atnf.csiro.au/research/pulsar/psrcat/"
known_check:
  date: "2026-12-25"
  sources: ["ATNF release history and 12 databases", "Ridolfi et al. Table 2", "Barr et al. Table 1 and timing model", "arXiv J0514-4002E search", "Skydex findings, follow-ups and open PRs"]
  result: "Known pulsar. No earlier report of this search mismatch identified in the eight arXiv papers checked or the public release notes. The searches cover a subset of issues and papers. No priority claim."
reported_to: "not yet"
---

## Plain-language summary

We searched the ATNF Pulsar Catalogue within one arcminute of the radio position of NGC 1851E and found 13 neighboring pulsar entries but missed E itself. Searching by name still finds E, so anyone building a list of pulsars in this star cluster can use its name to check for the omission.

## Introduction

[Ridolfi et al.](https://arxiv.org/abs/2203.12302) discovered E with MeerKAT, and [Barr et al.](https://doi.org/10.1126/science.adg3005) measured its position by timing the pulses. A search by position and a search by name should recover the same pulsar. We tested that expectation across catalog releases.

## Methods

We used [Barr et al.’s Table 1](https://arxiv.org/abs/2401.09872) as the center and checked it against the [released model](https://github.com/ewanbarr/NGC1851E_Additional_Materials/blob/7d0a848e4f22d5cee6a904c7fd9dce90ca197130/data/NGC1851E_T1_DDH.par) from the same fit. We calculated angular distances for all 4,503 records in [ATNF v2.9.0](https://www.atnf.csiro.au/research/pulsar/psrcat/download.html), converting 241 ecliptic positions to equatorial coordinates and leaving positions at their listed epochs. We repeated the search around E’s catalog position and traced E by name across 12 [releases](https://www.atnf.csiro.au/research/pulsar/psrcat/catalogueHistory.html).

## Results

The catalog-centered search returned E alone. Its v2.4.0 position falls 0.75″ from the timing position, but all 11 releases from v2.5.1 through v2.9.0 put it 2.70466° away. At the same reference epoch (MJD 59400), v2.9.0 and Table 1 agree in declination but differ in right ascension.

| Quantity | Barr et al. | ATNF v2.9.0 |
| --- | --- | --- |
| Right ascension | 05h14m06.73709s ± 0.00017s | 05h28m14.73709s |

## Discussion

For this cluster, check the pulsar names as well as the positions in a cone search. For E, the radio timing solution supplies a position consistent with the earlier localization. These measurements do not establish how the discrepancy arose or whether it changed any published result. Repeat the search when the catalog changes.
