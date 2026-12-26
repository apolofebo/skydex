---
id: 2025-vn47-decam-precovery
name: Archival DECam positions for trans-Neptunian object 2025 VN47
short_description: Seventeen candidate positions from 2014 to 2024 could extend the 362-day Rubin arc to 12.36 years.
claim: Seventeen candidate DECam positions extend the 362-day Rubin arc of 2025 VN47 to 4,515 days. A joint fit gives a barycentric semimajor axis of 58.40 au and perihelion of 34.91 au.
claim_type: precovery
status: candidate
kind: trans-Neptunian object
moving: true
uat:
- Trans-Neptunian objects
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-22'
viewer: solar-orbit
coords:
  ra_deg: 348.115983769
  dec_deg: -21.2875294408
  epoch_mjd: 56841.3096123
identifiers:
- 2025 VN47
- K25V47N
- JPL 54691736
- GCT0335
- DP2-V001
images:
  cutouts:
    - src: findings/assets/2025-vn47-decam-precovery/vn47-01.webp
      label: "DECam g · 3 Jul 2014 · 07:26 UTC · 10″"
      crosshair: [0.385653, 0.352326]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-02.webp
      label: "DECam r · 3 Jul 2014 · 08:15 UTC · 10″"
      crosshair: [0.439403, 0.422102]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-03.webp
      label: "DECam r · 3 Jul 2014 · 08:40 UTC · 10″"
      crosshair: [0.466421, 0.45699]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-04.webp
      label: "DECam r · 3 Jul 2014 · 09:05 UTC · 10″"
      crosshair: [0.493442, 0.491783]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-05.webp
      label: "DECam r · 3 Jul 2014 · 09:42 UTC · 10″"
      crosshair: [0.534134, 0.544035]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-06.webp
      label: "DECam r · 3 Jul 2014 · 09:54 UTC · 10″"
      crosshair: [0.547676, 0.561396]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-07.webp
      label: "DECam r · 3 Jul 2014 · 10:06 UTC · 10″"
      crosshair: [0.561195, 0.578717]
    - src: findings/assets/2025-vn47-decam-precovery/vn47-08.webp
      label: "DECam r · 3 Jul 2014 · 10:16 UTC · 10″"
      crosshair: [0.572075, 0.592652]
  fov_arcsec: 10
  scale_label: "1″"
summary_rows:
- label: arc
  value: 362 days to 12.36 years
  dim: 17 DECam and 18 Rubin positions
- label: orbit
  value: a 58.40 au · q 34.91 au
  dim: Barycentric at JD 2461200.5 TDB
- label: prediction
  value: 0.13″ median offset
  dim: 12 DECam centroids from 2014 and 2015
viewer_data:
  el:
    a: 58.4023240650981
    e: 0.40232008141152154
    i: 14.986163133516227
    node: 80.08175389701424
    peri: 24.831918088320236
    M0: 289.5596251994825
    n: 0.0022097851908183547
    epoch: 2461200.5
  obs_jd:
  - 2456841.8096123
  - 2456841.8438646
  - 2456841.8610222
  - 2456841.8781544
  - 2456841.903925
  - 2456841.9124983
  - 2456841.9210572
  - 2456841.9279469
  - 2457253.6846446
  - 2457258.6235788
  - 2457258.6301247
  - 2457258.6323171
  - 2458643.9184975
  - 2458757.652313
  - 2459454.8494869
  - 2460156.8326941
  - 2460464.9173418
  - 2460994.624278
  - 2460995.578667
  - 2460996.599473
  - 2460996.667756
  - 2460998.671336
  - 2460999.612647
  - 2461001.626575
  - 2461029.561153
  - 2461218.885855
  - 2461218.915978
  - 2461219.855385
  - 2461231.912374
  - 2461352.625488
  - 2461352.652568
  - 2461355.632933
  - 2461355.66884
  - 2461356.536699
  - 2461356.562301
reproduce:
  command: cd findings/code/2025-vn47-decam-precovery && python3 replay.py
  files:
  - path: findings/code/2025-vn47-decam-precovery/presentation.py
    label: "Rebuild the image sequence and the measured track"
  - path: findings/code/2025-vn47-decam-precovery/2025VN47.mpc
    label: 2025VN47.mpc
  - path: findings/code/2025-vn47-decam-precovery/README.md
    label: README.md
  - path: findings/code/2025-vn47-decam-precovery/corridor.csv
    label: corridor.csv
  - path: findings/code/2025-vn47-decam-precovery/figure.py
    label: figure.py
  - path: findings/code/2025-vn47-decam-precovery/fit.csv
    label: fit.csv
  - path: findings/code/2025-vn47-decam-precovery/forced.csv
    label: forced.csv
  - path: findings/code/2025-vn47-decam-precovery/geometry.py
    label: geometry.py
  - path: findings/code/2025-vn47-decam-precovery/manifest.csv
    label: manifest.csv
  - path: findings/code/2025-vn47-decam-precovery/measure.py
    label: measure.py
  - path: findings/code/2025-vn47-decam-precovery/outer.txt
    label: outer.txt
  - path: findings/code/2025-vn47-decam-precovery/photo.py
    label: photo.py
  - path: findings/code/2025-vn47-decam-precovery/precovery.psv
    label: precovery.psv
  - path: findings/code/2025-vn47-decam-precovery/predict.py
    label: predict.py
  - path: findings/code/2025-vn47-decam-precovery/protocol-vn.md
    label: protocol-vn.md
  - path: findings/code/2025-vn47-decam-precovery/pscontrols.csv
    label: pscontrols.csv
  - path: findings/code/2025-vn47-decam-precovery/psmeasure.py
    label: psmeasure.py
  - path: findings/code/2025-vn47-decam-precovery/psrecords.csv
    label: psrecords.csv
  - path: findings/code/2025-vn47-decam-precovery/red.csv
    label: red.csv
  - path: findings/code/2025-vn47-decam-precovery/reduce.py
    label: reduce.py
  - path: findings/code/2025-vn47-decam-precovery/replay.py
    label: replay.py
  - path: findings/code/2025-vn47-decam-precovery/requirements.txt
    label: requirements.txt
  - path: findings/code/2025-vn47-decam-precovery/results.py
    label: results.py
  - path: findings/code/2025-vn47-decam-precovery/sites.txt
    label: sites.txt
  - path: findings/code/2025-vn47-decam-precovery/stamps.csv
    label: stamps.csv
  - path: findings/code/2025-vn47-decam-precovery/states.json
    label: states.json
  - path: findings/code/2025-vn47-decam-precovery/stats.json
    label: stats.json
  - path: findings/code/2025-vn47-decam-precovery/trajectory.py
    label: trajectory.py
  data_inputs: MPC 80-column observations, NOIRLab DECam InstCal CCDs, Gaia DR3, JPL DE440s and Pan-STARRS1. See README.md and the two manifests.
credit:
  observed_by: Rubin Observatory (discovery), CTIO Blanco DECam and Pan-STARRS1. Astrometry tied to Gaia DR3.
  measured_by: Rubin team for X05 and Wentao Li for archival DECam measurements
  found_by: 'Earlier finds of the same object: Gioele Cerati (GCT0335), and Joshua Wolk, Will DePue and Luke Farritor (DP2-V001). These measurements: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).'
data:
  survey: NSF–DOE Vera C. Rubin Observatory, DECam, Pan-STARRS1, Gaia
  release: MPEC 2026-Y51, NOIRLab public InstCal, PS1 DR2, Gaia DR3
  usage_rules: Public astrometry, derived measurements and DECam stamps. No Rubin pixels.
known_check:
  date: '2026-12-22'
  sources:
  - MPEC 2026-Y51, MPCORB, MPC observations, JPL SBDB and its designation aliases
  - Skydex index and Solar System files, GitHub, OpenAlex, arXiv, Zenodo
  result: Rubin discovered this object. Both public orbit records start in November 2025. A search by designation found no earlier report of these DECam positions, but the object was already on Skydex under other names, GCT0335 (posted 2026-12-10) and DP2-V001 (posted 2026-12-11). Those entries had used 12 of the 17 exposures measured here.
reported_to: not yet
---

## Plain-language summary

Rubin Observatory discovered 2025 VN47 beyond Neptune. We traced it back to 2014 in older images, giving us a much longer view of its orbit. Other Skydex contributors had already found the same object under different names, in most of these images.

The eight images show the same patch of sky over 170 minutes on 3 July 2014. The first exposure uses the g filter and the rest use r. The crosshair follows the position predicted from later observations. Changes in apparent brightness between frames can reflect the filters and observing conditions.

![Eight DECam exposures next to a map of the measured and predicted positions of 2025 VN47.](findings/assets/2025-vn47-decam-precovery/vn47-track.webp)

The brackets and open circles show the predictions. Gold points mark the measured positions. The halo identifies the current exposure. North is up and east is left in both panels.

## Introduction

[The discovery announcement](https://minorplanetcenter.net/mpec/K26/K26Y51.html) lists 18 positions from November 2025 to November 2026. We asked whether a trajectory fitted to those observations could identify the same moving source in earlier DECam images.

The object had already been found under other names. Gioele Cerati found it in archival DECam images as [GCT0335](https://skydex.org/gct0335). Joshua Wolk, Will DePue and Luke Farritor found it in Rubin's Data Preview 2 as [DP2-V001](https://skydex.org/rubin-dp2-four-large-tnos) and traced it back to 2013. Their entries had used 12 of the 17 exposures measured here, on seven of the eight nights. The night of 1 October 2019 is new. Both earlier orbits have a barycentric semimajor axis of 58.41 au, in agreement with the fit below.

## Methods

We searched nine DECam exposures from 2019–24 along the largest direction of uncertainty in the Rubin orbit. We repeated that search on 1,023 displaced paths. None scored as highly. A bright but unusually broad source in 2020 failed the width cut.

Five point sources passed the image checks. We combined their preliminary positions with Rubin’s to predict the 2014–15 locations before measuring those pixels. We then obtained seven earlier centroids and added five more by selecting additional detectors along the same predicted path. We registered the frames to Gaia DR3 and accounted for measurements taken on the same night.

## Results

![Four DECam cutouts centred on the later-data predictions and the timeline of DECam and Rubin measurements.](findings/assets/2025-vn47-decam-precovery/evidence.png)

All 12 earlier positions lie within 0.30″ of the prediction, with a median offset of 0.13″. The object moved 3.2″ across the sky during the first night. The joint orbit fits 35 positions over 4,515 days with a per-coordinate RMS of 0.052″.

| Barycentric orbit at JD 2461200.5 | Rubin only | Joint fit |
| --- | ---: | ---: |
| Semimajor axis (au) | 58.82 | 58.40 |
| Perihelion (au) | 34.74 | 34.91 |
| Formal uncertainty in semimajor axis (au) | 0.92 | 0.005 |

A separate check in 46 Pan-STARRS1 exposures from 2010–14 found more light along the predicted path than on any of 1,023 displaced paths. We used no Pan-STARRS1 positions in the orbit.

## Discussion

The short arc already placed the object near this orbit. The gain is precision. The formal errors depend on the adopted weights and exclude systematic calibration errors. The controls share pixels and test this field only. Repeating the astrometry with an independent reduction would help assess residual errors before submission to the Minor Planet Center. The orbit alone cannot determine the size or shape of 2025 VN47.

## Corrections

- 2026-12-22: Credited the earlier finders of this object (GCT0335 and DP2-V001), which the first version missed. The measurements and orbit are unchanged. The match comes from [61 archival TNOs matched to MPC designations](https://skydex.org/archival-tnos-matched-to-rubin-designations). Correction prepared with Claude Opus 5.6 (Claude Code).
- 2026-12-24 — Added a fixed-sky sequence, retained the original orbit and evidence plot, and updated the AI credit for the measurements. The prior discovery credits and astrometry are unchanged.

- 2026-12-26 — Clarified the observation span and the candidate status of the DECam positions.
