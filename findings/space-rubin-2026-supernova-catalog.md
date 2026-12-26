---
id: space-rubin-2026-supernova-catalog
name: "89 supernova and transient candidates from Rubin, Roman, Euclid, JWST and Hubble"
batch_count: 89
short_description: "89 unclassified supernova and transient candidates from public Rubin, Roman, Euclid, JWST and Hubble images"
subtitle: "6 Rubin · 2 Roman · 68 Euclid · 8 JWST · 5 Hubble · none has a spectrum"
claim: "Public images from Rubin, Roman, Euclid, JWST and Hubble contain 89 point sources that are present at one time and absent or much fainter at another, with no earlier Transient Name Server entry within 10 arcsec: 87 supernova candidates, one nova candidate and one generic transient. None has a spectrum. Fifteen now have official AT names. The 52 single-visit Euclid sources come from a test that recovered 25 of 33 known supernovae, below its preset 90 percent requirement."
claim_type: archival survey
status: candidate
kind: archival-survey
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
  - Novae
  - Surveys
  - Space telescopes
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: figure
images:
  figure: findings/assets/space-rubin-2026-supernova-catalog/hero_supernova_gallery.webp
  figure_caption: "Comparison, event and difference images for one candidate from each telescope. JWST is shown in two filters."
  crosshair: false
  cutout_label: "One candidate from each telescope: comparison, event and difference"
  scale_label: "Scale bars are 1 or 2 arcsec, as marked"
  cutouts:
    - src: findings/assets/space-rubin-2026-supernova-catalog/hero_supernova_gallery.webp
      label: "One candidate from each of the five telescopes: comparison image, event and difference"
    - src: findings/assets/space-rubin-2026-supernova-catalog/rubin_roman_2026_plate.webp
      label: "All eight Rubin and Roman transients from 2026, with images and measured brightness"
    - src: findings/assets/space-rubin-2026-supernova-catalog/jwst_hst_gold_plate.webp
      label: "All eight JWST and five Hubble candidates. JWST differences are shown for two separate halves of the exposures"
    - src: findings/assets/space-rubin-2026-supernova-catalog/euclid_dr1_sne_mosaic.webp
      label: "Fifteen of the 52 single-visit Euclid sources, with the sky positions, brightness and host offsets of all 68"
coords: null
identifiers:
  - AT 2026apty
  - AT 2026aptx
  - AT 2024aimn
  - AT 2024aimm
  - AT 2024aims
  - AT 2024aimo
  - AT 2025anfg
  - AT 2025anff
  - AT 2024aimr
  - AT 2025anfi
  - AT 2024aimt
  - AT 2024aimq
  - AT 2024aimp
  - AT 2024aimu
  - AT 2025anfh
summary_rows:
  - label: Official names
    value: "15 of the 89 now have AT names"
    dim: "2 Roman and 13 Euclid deep-field candidates, reported to the Transient Name Server on 2026-12-24"
  - label: Rubin, 2026
    value: "6 candidates, r, g or i = 20.8 to 23.2 at first detection"
    dim: "Five are supernova candidates; RUBIN-26-02 is a generic transient"
  - label: Roman, 2026
    value: "2 candidates, F062 = 24.6 and 24.9"
    dim: "ROMAN-COS-26B2 also appears in public Rubin alerts"
  - label: Euclid DR1
    value: "16 deep-field and 52 single-visit candidates"
    dim: "The single-visit test recovered 25 of 33 known supernovae (75.8%; requirement 90%)"
  - label: JWST NIRCam
    value: "8 candidates, 24.1 to 27.2 AB"
    dim: "Five show no programme overlap; three carry an overlap flag"
  - label: Hubble ACS
    value: "4 supernova candidates and 1 nova candidate"
    dim: "Only HST-SN26-001 is detected in two filters"
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory; Nancy Grace Roman Space Telescope; ESA Euclid; NASA/ESA/CSA JWST; NASA/ESA Hubble Space Telescope"
  catalogs: "Transient Name Server; DESI Legacy Imaging Surveys DR10; SDSS and DESI redshifts; Minor Planet Center orbits"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Rubin alerts, Roman commissioning imaging, Euclid DR1, JWST NIRCam and Hubble ACS archives"
  release: "Public products available on 2026-12-24"
  usage_rules: "Public data. Please credit the observatories and the original observing programmes."
known_check:
  date: "2026-12-24"
  sources:
    - Transient Name Server public catalogue (local copy, 217,622 entries, to 2026-12-24 04:00 UTC)
    - Skydex findings and their data files
    - Minor Planet Center orbits (Euclid single-visit set)
  result: "Before our own reports, no remaining candidate was within 10 arcsec of a Transient Name Server entry; the nearest was 17.2 arcsec away. One JWST source 3.3 arcsec from AT 2023jyg was removed. One Roman source was removed because it is already on Skydex as hltds1062_86927 in roman-commissioning-tde-search-null (@pmcao, Anna Cao, Alex Cao; 2026-12-12). SIMBAD and NED checks were not completed for every object. Unpublished or privately reported discoveries would not be found."
reported_to: "Transient Name Server, 2026-12-24 (reports 302282 and 302283): 15 of the 89 candidates, named in the Results table. We have not reported the others."
reproduce:
  command: "python3 findings/code/space-rubin-2026-supernova-catalog/verify.py"
  files:
    - path: findings/code/space-rubin-2026-supernova-catalog/catalog.csv
      label: All 89 candidates with positions, times, magnitudes, comparison limits, flags, remarks and AT names
    - path: findings/code/space-rubin-2026-supernova-catalog/verify.py
      label: Checks the counts, separations and flags quoted here (standard library only)
  repo: null
  data_inputs: "Public Rubin alerts, Roman commissioning images, Euclid DR1, and JWST and Hubble images from MAST. The script checks the catalogue; it does not repeat the image search."
---

## Plain-language summary

A supernova is an exploding star that can briefly rival its galaxy. We compared public images of the same sky taken at different times and found 89 points of light that appear or fade. A supernova is the leading explanation for 87 of them, but none has a spectrum, so all remain candidates.

## Introduction

Rubin and Roman were finding new transients in late 2026, while the Euclid, JWST and Hubble archives hold older events that may never have been reported. This catalogue lists candidates from all five in one format, so others can check, classify or reject them.

## Methods

We compared images from different dates and inspected the surviving sources by eye. The evidence differs between groups:

- **Rubin:** repeated public alerts. Earlier limits are derived from neighbouring alerts for five objects and measured by forced photometry for one.
- **Roman:** detections in several filters. The earlier image of ROMAN-EDFS-26-R111 comes from Euclid, 20 months before.
- **Euclid deep fields:** 16 sources that change over repeated visits.
- **Euclid single visits:** 52 sources detected in at least two exposures, with near-infrared counterparts, and at least two magnitudes brighter than earlier ground-based images allow.
- **JWST:** detections in at least two filters and in both halves of the exposures.
- **Hubble:** repeated frames with consistent positions.

We then removed sources within 10″ of a Transient Name Server entry and searched for duplicates within 5″.

## Results

| Group | Candidates | First-detection magnitude (AB) |
|---|---:|---|
| Rubin 2026 | 6 | 20.8–23.2 |
| Roman 2026 | 2 | 24.6–24.9 |
| Euclid deep fields | 16 | 21.8–26.7 |
| Euclid single visits | 52 | 20.3–23.2 |
| JWST NIRCam | 8 | 24.1–27.2 |
| Hubble ACS | 5 | 22.9–27.3 |

There are 87 supernova candidates. HST-SN26-006 is a nova candidate in NGC 4618, and RUBIN-26-02 is a generic transient because activity in its galaxy's nucleus is not excluded.

One Roman source from our search is omitted because Cao et al. had already posted it on Skydex.

### Official names

We reported 15 candidates to the Transient Name Server on 2026-12-24. An AT name registers a transient; it does not confirm a supernova. Nine more Rubin candidates reported the same day have [their own page](https://skydex.org/rubin-nine-supernova-candidates-2026).

| Candidate | Official name |
|---|---|
| ROMAN-EDFS-26-R111 | [AT 2026apty](https://www.wis-tns.org/object/2026apty) |
| ROMAN-COS-26B2 | [AT 2026aptx](https://www.wis-tns.org/object/2026aptx) |
| EUCLID-DEEP-S12 | [AT 2024aimn](https://www.wis-tns.org/object/2024aimn) |
| EUCLID-DEEP-S03 | [AT 2024aimm](https://www.wis-tns.org/object/2024aimm) |
| EUCLID-DEEP-S20 | [AT 2024aims](https://www.wis-tns.org/object/2024aims) |
| EUCLID-DEEP-S01 | [AT 2024aimo](https://www.wis-tns.org/object/2024aimo) |
| EUCLID-DEEP-N10 | [AT 2025anfg](https://www.wis-tns.org/object/2025anfg) |
| EUCLID-DEEP-N03 | [AT 2025anff](https://www.wis-tns.org/object/2025anff) |
| EUCLID-DEEP-N14 | [AT 2024aimr](https://www.wis-tns.org/object/2024aimr) |
| EUCLID-DEEP-N06 | [AT 2025anfi](https://www.wis-tns.org/object/2025anfi) |
| EUCLID-DEEP-N20 | [AT 2024aimt](https://www.wis-tns.org/object/2024aimt) |
| EUCLID-DEEP-N15 | [AT 2024aimq](https://www.wis-tns.org/object/2024aimq) |
| EUCLID-DEEP-N16 | [AT 2024aimp](https://www.wis-tns.org/object/2024aimp) |
| EUCLID-DEEP-N04 | [AT 2024aimu](https://www.wis-tns.org/object/2024aimu) |
| EUCLID-DEEP-N05 | [AT 2025anfh](https://www.wis-tns.org/object/2025anfh) |

## Discussion

**Euclid single visits are the least certain group.** The same test recovered 25 of 33 known supernovae (75.8%), below its preset 90% requirement, so these 52 are not certified. No known asteroid matched, but an uncatalogued object moving at 0.10″ per hour or slower could pass.

**JWST:** three sources overlap other programmes that may already know them. J132511.8-051834 lies in images from a programme that targeted a supernova.

**Hubble:** the search recovered 9 of 12 known events, below its 80% goal, and four of the five candidates have one filter. HST-SN26-001 could be a nova in the halo of M104.

Active galactic nuclei and unusual variable stars also remain possible. Spectra are most urgent for the 2026 events. For the older ones, host redshifts and later images are the best tests.

## Corrections

- **2026-12-24:** Added the official AT names of 15 candidates to this page and to `catalog.csv`. Positions, first-detection times and magnitudes are unchanged. Limits in the Transient Name Server reports are 5-sigma values, so for most of these candidates they are brighter than the comparison limits listed here.
