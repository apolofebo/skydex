---
id: the-long-arc-rdc0001
name: RDC0001 — Euclid precovery candidate for a retrograde Rubin object
short_description: The Long Arc I — A Retrograde Solar System Object Traced Through Rubin and Euclid
claim: Thirteen positions in a single Euclid visit may extend the 16-day Rubin arc of RDC0001 to 520 days. A possible 2019 DECam pair is treated separately.
claim_type: precovery
status: candidate
kind: Distant retrograde Solar System object
moving: true
uat:
- Orbit determination
- Astrometry
discoverer: Anton Sibilev (@Recoil77)
discovered_date: '2026-12-24'
viewer: solar-orbit
viewer_data:
  el:
    a: 133.69422128044124
    e: 0.9105273999961689
    i: 112.74972719315208
    node: 287.581827730857
    peri: 293.19586248049177
    M0: 359.479536666601
    epoch: 2461219.920159299
    n: 0.0006375806379388926
  obs_jd:
  - 2460715.634401678
  - 2460715.638797766
  - 2460715.64034794
  - 2460715.641895903
  - 2460715.6418987964
  - 2460715.6467396645
  - 2460715.651134942
  - 2460715.6526863077
  - 2460715.6542377085
  - 2460715.6590776504
  - 2460715.6634734026
  - 2460715.6650239006
  - 2460715.6665747687
  - 2461219.919358556
  - 2461219.9198392224
  - 2461219.928274902
  - 2461222.915395974
  - 2461227.918080152
  - 2461227.918521725
  - 2461227.9191976734
  - 2461230.9175014812
  - 2461230.9207414603
  - 2461230.921181646
  - 2461230.921632092
  - 2461230.923964056
  - 2461233.9117137846
  - 2461235.91231123
  - 2461235.9127525617
  - 2461235.9131941306
  - 2461235.9173815637
  - 2461235.917818144
coords:
  ra_deg: 59.724936566651
  dec_deg: -47.59878261227
  epoch_mjd: 61219.41935855616
identifiers:
- RDC0001
- Rubin Finds 498
summary_rows:
- label: Reference fit
  value: 31 positions on 7 UTC dates
- label: Perihelion
  value: 11.96 au
- label: Inclination
  value: 112.75°
- label: 2019 extension
  value: Provisional
- label: Activity
  value: No secure detection
reproduce:
  files:
  - path: findings/code/the-long-arc-rdc0001/measurements.csv
    label: Positions, native photometry, spacecraft vectors, image identifiers and residuals
  - path: findings/code/the-long-arc-rdc0001/orbits.csv
    label: Reference solution and sensitivity to two masked DECam measurements
  - path: findings/code/the-long-arc-rdc0001/measurement-notes.md
    label: Weighting, astrometry, selection, light distribution and caveats
  - path: findings/code/the-long-arc-rdc0001/coma-tests.csv
    label: Recovery of simulated coma light in Euclid VIS images
  - path: findings/code/the-long-arc-rdc0001/rubin-contrast.csv
    label: Sky sensitivity of the antisolar contrast in Rubin difference images
  data_inputs: Rubin public alerts by DIA ID, Euclid DR1 observation 6287 via IRSA, NOIRLab DECam exposures 818050 and 818051, Legacy Surveys DR11.
credit:
  observed_by: NSF–DOE Vera C. Rubin Observatory, ESA Euclid, Blanco 4 m DECam at CTIO
  measured_by: Rubin data processing, A. Sibilev using Euclid Consortium and NOIRLab products
  found_by: A. Sibilev, extending Rubin Finds 498 with analysis assisted by OpenAI Codex
data:
  survey: Rubin, Euclid, DECam
  release: Rubin alerts, Euclid DR1, DECam InstCal and Legacy Surveys DR11
  usage_rules: The tables contain derived measurements and public archive identifiers. The three sky cutouts are derived from ESA Euclid DR1 images processed by the Euclid Consortium. See the measurement notes for credits.
known_check:
  date: '2026-12-24'
  sources:
  - Rubin Finds 498
  - MPC observation windows, MPCORB and a search of the MPC Isolated Tracklet File
  - JPL SBDB selected retrograde orbits
  - SkyDex entries and open PRs
  result: The Rubin linkage is already public under RDC0001. No competing identification was found in these checks. The nominal paths of 98 retrograde JPL objects with q > 6 au were tested. SkyBoT returned a service error. These checks could miss uncertain, unpublished or differently named objects.
reported_to: Rubin-only linkage published as Rubin Finds 498 on 2026-12-16. No MPC submission of the proposed archival extension by the author.
images:
  cutouts:
  - src: findings/assets/the-long-arc-rdc0001/euclid-y-1.webp
    label: Euclid NISP Y · 9 Feb 2025 · 03:24:20 UTC
    crosshair:
    - 0.385948
    - 0.627073
  - src: findings/assets/the-long-arc-rdc0001/euclid-y-2.webp
    label: Euclid NISP Y · 9 Feb 2025 · 03:42:06 UTC
    crosshair:
    - 0.500319
    - 0.499936
  - src: findings/assets/the-long-arc-rdc0001/euclid-y-3.webp
    label: Euclid NISP Y · 9 Feb 2025 · 03:59:52 UTC
    crosshair:
    - 0.614054
    - 0.372928
  fov_arcsec: 15
---

## Plain-language summary

Rubin spotted a faint object that appears to orbit the Sun in the opposite direction to the planets. In images taken 17 months earlier, the Euclid space telescope recorded a moving point of light that matches its predicted speed and direction.

## Introduction

For this first study in *The Long Arc*, I used 18 of the 19 positions in my earlier Rubin Finds entry 498 to test whether Euclid could extend the 16-day arc of RDC0001. The June 26 measurement stays outside both fits.

[Fit the 31 Rubin and Euclid positions in PyRoOrb](https://sso.fullnode.pro/orbit-fit/tno-s/rdc0001) · [Inspect the images and the separate DECam trial](https://sso.fullnode.pro/tno-s/rdc0001/)

## Methods

Two Euclid infrared images revealed a source 57″ from the nominal Rubin prediction, inside the search area allowed by the short arc. I measured the positions and trails freely, used Euclid’s location at each exposure and checked the original detector images because quality flags overlap the source in 12 frames. I compared the light around the object with stars blurred by the same motion and tested how readily simulated dust clouds would show up.

## Results

On February 9, 2025, the source moved 6.68″ in 46 minutes at 0.14447″ per minute and position angle 318.19°, close to the predicted 0.14477″ per minute and 318.10°. The three infrared frames shown here cover 35 minutes of that single visit. The joint orbit is inclined by 112.75° to the ecliptic and comes within about 12 au of the Sun.

| Gravitational fit | Positions | UTC dates | Arc in days | RMS per coordinate |
|---|---:|---:|---:|---:|
| Rubin and Euclid | 31 | 7 | 520 | 0.067″ |
| Including tentative DECam pair | 33 | 8 | 2,721 | 0.066″ |

## Discussion

Two partly masked DECam images from January 2019 could extend the arc to 7.45 years, but earlier searches informed their selection and a nearby source complicates the measurement. The apparent excess of light away from the Sun in Rubin images depends on the sky estimate and weakens sharply without July 9, leaving both a coma and a tail unconfirmed. A new observing night could test the predicted position and show whether any excess moves with the object.
