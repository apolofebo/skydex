---
id: rubin-nine-supernova-candidates-2026
name: "Nine supernova candidates from Rubin alerts (AT 2026aptz and 8 more)"
batch_count: 9
short_description: "Nine likely exploding stars found in public Rubin alerts, now with official names but no spectra"
subtitle: "AT 2026aptz, apua, apub, apuc, apud · AT 2025anfj, anfk, anfl, anfm · none has a spectrum"
claim: "Public Rubin alerts contain nine supernova candidates beside galaxies, first detected between 15 December 2025 and 16 January 2026 and now listed by the Transient Name Server as AT 2026aptz-apud and AT 2025anfj-anfm. None has a spectrum, so none is a confirmed supernova."
claim_type: archival survey
status: candidate
kind: supernova-candidates
uat:
  - Supernovae
  - Transient sources
  - Time domain astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-24"
viewer: figure
images:
  figure: findings/assets/rubin-nine-supernova-candidates-2026/light_curves.webp
  figure_caption: "Rubin brightness of all nine candidates, averaged by night and filter. Only detections of at least 5 sigma are shown."
  crosshair: false
  cutout_label: "Rubin alert images of all nine candidates"
  scale_label: "Each image is about 6 arcsec wide; orientations differ"
  cutouts:
    - src: findings/assets/rubin-nine-supernova-candidates-2026/images.webp
      label: "All nine: new image, reference and difference. Days count from the first detection"
coords: null
identifiers:
  - AT 2026aptz
  - Rubin diaObject 313932564866269223
  - AT 2026apua
  - Rubin diaObject 313928194288779300
  - AT 2026apub
  - Rubin diaObject 313994139403812933
  - AT 2026apuc
  - Rubin diaObject 313963357353279730
  - AT 2026apud
  - Rubin diaObject 313963357429825638
  - AT 2025anfj
  - Rubin diaObject 313853497540870166
  - AT 2025anfk
  - Rubin diaObject 313853497577046043
  - AT 2025anfl
  - Rubin diaObject 313897381909757968
  - AT 2025anfm
  - Rubin diaObject 313853497287639046
summary_rows:
  - label: candidates
    value: "9, each with an official AT name"
    dim: "reported to the Transient Name Server on 2026-12-24"
  - label: detections
    value: "580 at 5 sigma or more"
    dim: "9 to 113 per object, on 5 to 26 nights"
  - label: brightness
    value: "20.4 to 22.8 AB at brightest"
    dim: "22.1 to 23.3 AB at first detection"
  - label: search test
    value: "73 of 82 known supernovae recovered"
    dim: "89.0%, just below the preset 90% requirement · 0 of 1,726 known contaminants accepted"
  - label: earlier limits
    value: "3 dated, 6 from older image stacks"
    dim: "dated limits are 3 to 5 days before the first detection"
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory; archival images from DECam on the CTIO Blanco telescope"
  catalogs: "Rubin alerts through the Fink and ALeRCE brokers; Transient Name Server; DESI Legacy Imaging Surveys DR10; NED"
  analyzed_by: "Brian Jordan (@bcjordan)"
data:
  survey: "Rubin public alerts; DECam archive; DESI Legacy Imaging Surveys DR10"
  release: "Public alerts available on 2026-12-24"
  usage_rules: "Public data. Please credit Rubin Observatory, the alert brokers and DECam."
known_check:
  date: "2026-12-24"
  sources:
    - "Transient Name Server public catalogue (local copy, 217,670 entries, to 14:00 UTC, before these reports)"
    - "SIMBAD, NED and VSX"
    - "Gaia DR4"
    - "Milliquas, SDSS and DESI quasars"
    - "SkyBoT known asteroids"
    - "Skydex findings"
  result: "No earlier Transient Name Server entry lies within 10 arcsec; the nearest is 26.7 arcsec away. No known star, variable, quasar or asteroid matches. Unpublished discoveries would not be found."
reported_to: "Transient Name Server, 2026-12-24 (report 302283): AT 2026aptz, 2026apua, 2026apub, 2026apuc, 2026apud, 2025anfj, 2025anfk, 2025anfl, 2025anfm"
reproduce:
  command: "python3 findings/code/rubin-nine-supernova-candidates-2026/verify.py"
  files:
    - path: findings/code/rubin-nine-supernova-candidates-2026/catalog.csv
      label: "All nine candidates: names, positions, magnitudes, earlier limits, hosts and remarks"
    - path: findings/code/rubin-nine-supernova-candidates-2026/photometry.csv
      label: "All 580 Rubin detections of at least 5 sigma"
    - path: findings/code/rubin-nine-supernova-candidates-2026/verify.py
      label: Checks the catalogue against the photometry and the numbers quoted here (standard library only)
  repo: null
  data_inputs: "Public Rubin alerts from the Fink and ALeRCE brokers, archival DECam exposures and Legacy Surveys DR10 images. The script checks the tables; it does not repeat the image search."
---

## Plain-language summary

Nine points of light appeared beside distant galaxies in images from the Rubin Observatory, and most then faded over weeks. They are probably exploding stars, but nobody has yet taken the spectra needed to confirm that.

## Introduction

Rubin issues far more alerts than astronomers can inspect. We looked for likely supernovae that had not been reported to the Transient Name Server (TNS), the official registry for new transients.

## Methods

We selected Rubin sources that were seen on several nights, stayed at a fixed position beside a galaxy, and had nothing at that position in older images. We inspected each one by eye. In a test, the search recovered 73 of 82 known supernovae (89.0%), just below our preset requirement of 90%, and accepted none of 1,726 known quasars, variable stars and asteroids.

## Results

| TNS name | RA (deg) | Dec (deg) | First detection | AB magnitude | Brightest | Nights |
|---|---:|---:|---|---|---:|---:|
| [AT 2026aptz](https://www.wis-tns.org/object/2026aptz) | 8.573674 | -43.573316 | 2026-01-02 | 22.46 i | 20.4 | 14 |
| [AT 2026apua](https://www.wis-tns.org/object/2026apua) | 61.648553 | -48.223926 | 2026-01-01 | 23.14 i | 21.9 | 21 |
| [AT 2026apub](https://www.wis-tns.org/object/2026apub) | 53.436929 | -27.003757 | 2026-01-16 | 23.29 r | 22.8 | 6 |
| [AT 2026apuc](https://www.wis-tns.org/object/2026apuc) | 51.195241 | -29.108099 | 2026-01-09 | 22.14 i | 21.3 | 5 |
| [AT 2026apud](https://www.wis-tns.org/object/2026apud) | 61.869587 | -48.281435 | 2026-01-09 | 22.99 i | 22.3 | 15 |
| [AT 2025anfj](https://www.wis-tns.org/object/2025anfj) | 64.642486 | -47.716474 | 2025-12-15 | 22.45 i | 21.8 | 24 |
| [AT 2025anfk](https://www.wis-tns.org/object/2025anfk) | 62.735060 | -47.264578 | 2025-12-15 | 23.11 i | 22.1 | 21 |
| [AT 2025anfl](https://www.wis-tns.org/object/2025anfl) | 7.168646 | -44.166694 | 2025-12-25 | 23.15 g | 21.9 | 12 |
| [AT 2025anfm](https://www.wis-tns.org/object/2025anfm) | 60.243436 | -48.365554 | 2025-12-15 | 22.71 i | 21.9 | 26 |

**AT 2026aptz is the strongest case.** It brightened by about 2 magnitudes in two weeks, reached r = 20.4, then began to fade. Its host galaxy has a redshift of 0.149 in NED. The other host redshifts are photometric estimates between 0.26 and 0.58.

## Discussion

**The types are unknown.** Active galactic nuclei and unusual variable stars remain possible.

- **AT 2026apuc** has the least data: nine detections on five nights, with no decline seen.
- **AT 2026apua and AT 2026apub** have earlier limits close to their first-detection brightness, so those limits only weakly constrain when they appeared.
- **Six candidates** have limits only from 2018–2020 image stacks. These exclude a permanent source but do not date the event.
- **AT 2025anfl** also appears in an archival DECam image taken about a day before the first Rubin detection.

This page lists only the nine objects reported to TNS, not the full output of the search. The events are now about a year old, so host-galaxy spectra are the most useful next step: they would give distances and true brightnesses.
