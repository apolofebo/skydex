---
id: four-archival-asteroid-precoveries
name: Four candidate asteroid precoveries in public images
batch_count: 4
short_description: Six Subaru images and two from Chile may take a known asteroid’s record from 82 days to more than eleven years.
claim: Thirty-four new measurements on 13 nights could extend four known asteroid arcs. Eight positions for 2024 LB13 give a candidate 4,171-day arc, compared with 81.80 days in the MPC record.
claim_type: precovery
kind: Archival asteroid astrometry
uat:
- Asteroids
- Orbit determination
- Astrometry
moving: true
discoverer: B. Tossell (@bentossell)
discovered_date: '2026-12-23'
viewer: solar-orbit
images:
  figure: findings/assets/four-archival-asteroid-precoveries/duration.svg
  figure_caption: Observed time span before and after adding the positions. Proposed extensions remain conditional.
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- 2024 LB13
- 2021 EK53
- 2026 KB3
- 2026 HT
summary_rows:
- label: 2024 LB13
  value: DECam and Subaru · 8 positions over two nights
- label: 2021 EK53
  value: DECam · 2 positions 13 days earlier
- label: 2026 KB3
  value: ZTF and ATLAS · 16 positions on seven nights
- label: 2026 HT
  value: ATLAS · 8 positions on three nights
viewer_data:
  orbits:
  - a: 2.2892808
    e: 0.1974631
    i: 6.73677
    node: 150.68757
    peri: 171.5246
    label: 2024 LB13
    color: '#47cfc8'
  - a: 2.191873
    e: 0.4560776
    i: 0.64162
    node: 321.69427
    peri: 252.67451
    label: 2021 EK53
    color: '#ffba65'
  - a: 0.9076447
    e: 0.2306823
    i: 9.54638
    node: 130.59853
    peri: 325.59924
    label: 2026 KB3
    color: '#a49bff'
  - a: 1.006841
    e: 0.0993586
    i: 3.53636
    node: 9.99767
    peri: 64.79698
    label: 2026 HT
    color: '#ed86ab'
reproduce:
  command: python3 findings/code/four-archival-asteroid-precoveries/check.py
  files:
  - path: findings/code/four-archival-asteroid-precoveries/summary.csv
    label: Arc lengths, row counts, residuals and assignment status
  - path: findings/code/four-archival-asteroid-precoveries/date-omissions.csv
    label: Prediction errors after removing each added UTC date
  - path: findings/code/four-archival-asteroid-precoveries/check.py
    label: Verify row counts, residuals and time spans offline
  - path: findings/code/four-archival-asteroid-precoveries/positions.csv
    label: Positions and signed residuals, without clipping
  - path: findings/code/four-archival-asteroid-precoveries/orbits.json
    label: Fitted states, observatory constants and omission results
  - path: findings/code/four-archival-asteroid-precoveries/orbit_check.py
    label: Compute directions and refit with JPL DE440s
  - path: findings/code/four-archival-asteroid-precoveries/archive-evidence.csv
    label: 34 public exposures and individual measurement checks
  - path: findings/code/four-archival-asteroid-precoveries/archive-controls.csv
    label: 13 observing nights with comparison counts
  - path: findings/code/four-archival-asteroid-precoveries/archive-notes.md
    label: Provenance, timestamps, calibration and image tests
  - path: findings/code/four-archival-asteroid-precoveries/verify-archive.py
    label: Verify the inventory and comparison ranks
  - path: findings/code/four-archival-asteroid-precoveries/README.md
    label: Sources, assumptions, reproducibility and credits
  data_inputs: Public survey images indexed by exposure, MPC astrometry and JPL DE440s
credit:
  observed_by: Original Blanco/DECam, Subaru/HSC, Palomar/ZTF and ATLAS observing teams
  measured_by: B. Tossell (Parallax), 34 new archival measurements. The published comparison astrometry comes from the MPC.
  found_by: B. Tossell (Parallax), proposed orbital extensions of known objects
data:
  survey: DECam, Subaru Hyper Suprime-Cam, ZTF and ATLAS
  release: Public archival images from 2013 to 2022. The exposure inventory gives original filenames, detectors and survey links.
  usage_rules: Public survey records with source attribution. Only derived results are included. See the attached source notes.
known_check:
  date: '2026-12-24'
  sources:
  - MPC observation archive and observation status
  - MPCORB
  - Survey images and ZTF public alerts
  - Skydex
  result: All targets are known. None of these 34 measurements appears in the respective public MPC list. Six other ZTF alerts may already cover much of the earlier interval for 2026 KB3.
reported_to: MPC archival observations, 23 December 2026. All 34 awaiting validation as of 24 December.
---

## Plain-language summary

An asteroid first recorded in 2024 appears to cross six Subaru images from 2016. Two earlier images from Chile would take the record back to 2013, giving us more than eleven years to test its orbit.

## Introduction

This is the longest of four proposed extensions for known asteroids. The main challenge is deciding whether faint marks years before discovery follow one moving body or come from other objects and background light.

## Methods

I measured 34 positions on 13 nights in public DECam, Subaru, ZTF and ATLAS images, using Gaia reference stars. For 2024 LB13, three Subaru frames fixed a position offset and three interleaved frames tested the predicted motion without a rate adjustment. The source travelled about 150″ in 4 hours 17 minutes. None of 2,048 translated comparison paths matched the restricted test, although 137 matched or beat the broader initial search.

## Results

Each row compares the current MPC span with the proposed span. The last column gives the largest angular error on an added date when refitting without that date, giving each position equal weight. The purpose is sensitivity testing on an already selected orbit.

| Asteroid | New positions / nights | Span in days | Worst omitted |
|---|---:|---:|---:|
| 2024 LB13 | 8 / 2 | 81.80 → 4,171.05 | 3.71″ |
| 2021 EK53 | 2 / 1 | 29.01 → 42.03 | 1.57″ |
| 2026 KB3 | 16 / 7 | 40.55 → 2,177.57 | 2.22″ |
| 2026 HT | 8 / 3 | 56.86 → 1,406.74 | 1.66″ |

The 2013 pair alone admits rivals and helped select the Subaru search. For 2021 EK53, the source moved 10.32″ against a predicted 10.48″. A wider search failed a stationary-source test. A subsequent comparison on matched pixels favored motion, and a weaker second night was excluded.

## Discussion

For 2026 KB3 and 2026 HT, all ten nightly tracks passed the comparison with shifted paths. Yet 14 of 24 individual signals had fitted signal-to-noise below five, 12 missed the individual comparison threshold and two nights lacked enough stationary controls. Six distinct ZTF alerts already cover nearly the same interval for 2026 KB3 if linked. No priority is claimed for that interval.

All four submissions await MPC validation. Independent measurement against deeper reference images, particularly at the weak ATLAS positions, would be the most useful next test. B. Tossell (Parallax) measured the archival exposures with AI assistance including Codex. Observational credit belongs to the original teams.
