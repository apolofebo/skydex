---
parent: euclid-dr1-cosmos-18-tnos
id: ecos09-subaru-2016
title: A 2016 Subaru track could extend the observation arc of ECOS09 to 8.74 years
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-25'
summary: One orbit fits 22 Euclid positions of David Jiménez Alba’s trans-Neptunian candidate ECOS09 and nine Subaru positions labeled H364715. With each Subaru night left out in turn, every omitted position falls within 0.372″ of its prediction.
evidence:
  - label: Candidate arc
    value: 3,190.53 days, up from 5.13
  - label: Measurements
    value: 9 Subaru and 22 Euclid positions
  - label: Joint fit
    value: 0.187″ Subaru and 0.060″ Euclid RMS on sky
  - label: Barycentric orbit
    value: Semimajor axis 45.87 au and perihelion 36.42 au
images:
  cutout: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-subaru-2016/path.webp
  cutout_label: Animated prediction from Earth’s center. The annual loops come from Earth’s motion. Observations cover only March 2016 and November 2024.
  crosshair: false
  figure: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-subaru-2016/tests.webp
  figure_caption: Each bar measures an omitted position’s error. The lower panel compares the same 18 Euclid tracks against nine possible two-night Subaru pairings with no brightness cut. ECOS09 and H364715 are in teal.
reproduce:
  command: python3 -B findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/replay.py
  data_inputs: Archived Subaru and Euclid astrometry, observer states and DE440s samples. Python, NumPy, pandas, SciPy, astropy and jplephem. README explains reconstruction and limitations.
  files:
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/README.md
      label: Methods, sources, controls and limitations
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/replay.py
      label: Offline astrometry, orbit and prediction checks
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/positions.csv
      label: 31 times, positions, observer states and assumed errors
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/fits.csv
      label: Joint orbit, omitted dates and sensitivity tests
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/held_neighbors.csv
      label: Nearest archived measurements on the withheld nights
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/alternatives.csv
      label: All 162 alternative associations
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/forecast.csv
      label: Geocentric recovery guide for December 2026 to March 2027
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/raw.csv
      label: Nine MPC Isolated Tracklet File records
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/euclid.csv
      label: Published Euclid measurements and observer vectors
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/arc.py
      label: Eight-planet orbit and uncertainty calculation
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/comparison.csv
      label: Astrometry for the alternative fits
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/contrast.py
      label: Repeat all fits without magnitude selection
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/figures.py
      label: Rebuild both figures
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/resid.csv
      label: Per-exposure residuals in arcseconds
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/state.csv
      label: Barycentric state at MJD 60638.616 TDB
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/known.py
      label: Nominal MPC and JPL comparison
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/nearest.csv
      label: Closest distant catalog predictions
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/nights.py
      label: Rebuild all two-night alternatives from the MPC archive
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/ingest.py
      label: Build ephemerides and observatory inputs
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/forecast.py
      label: Omitted-night search and predictions
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/browse.py
      label: Exploratory wide-area screen for Euclid
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/pairing.csv
      label: Nine tag-blind pairs of slow Subaru tracks
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/Euclid-license.txt
      label: Euclid-license.txt
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/basegeo.py
      label: basegeo.py
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/covariance.csv
      label: covariance.csv
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/curve.csv
      label: curve.csv
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/ec09.psv
      label: ec09.psv
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/epochs.csv
      label: epochs.csv
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/inputs.sha256
      label: inputs.sha256
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/obscodes.txt
      label: obscodes.txt
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/parse.cpp
      label: parse.cpp
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/planets.csv
      label: planets.csv
    - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-subaru-2016/prep.cpp
      label: prep.cpp
---

## A possible earlier sighting

David Jiménez Alba tracked ECOS09 in 22 Euclid observations over five days in November 2024. I found a possible match in the Minor Planet Center’s Isolated Tracklet File. Subaru recorded five positions on March 4 and four on March 7, 2016, already grouped as H364715. If they belong to ECOS09, the observed span grows by a factor of 622.

## Predicting the missing night

I fitted a trajectory under gravity from the Sun and eight planets using Euclid and only one Subaru night at a time. On both omitted nights the H364715 positions were the closest records to the prediction among all Subaru entries in that day’s file sample.

| Omitted night | Positions | RMS error | Largest error | Nearest other record |
| --- | ---: | ---: | ---: | ---: |
| March 4 | 5 of 9,177 | 0.323″ | 0.371″ | 83.05″ |
| March 7 | 4 of 19,424 | 0.260″ | 0.333″ | 50.52″ |

## Other possible links

Pairing slow Subaru tracks by sky position across those nights, without requiring the same identifier or brightness, gave nine possibilities. In a separate two-body screen of all 162 combinations with the 18 Euclid sources, ECOS09 and H364715 gave a reduced χ² of 0.79. The runner-up paired H364715 with ECOS10 and gave 8.40. These checks were designed after inspecting the match.

## Orbit and next test

The joint 31-position fit gives a barycentric semimajor axis of 45.87 au and inclination of 12.34°. Allowing shared errors within each night increases the formal semimajor-axis uncertainty from 0.11 to 0.18 au. A third observing season would test this prediction. The attached file gives geocentric search positions through March 2027.

I found no nominal match in the screened distant MPC and JPL orbits. Uncertain orbits and unpublished associations remain possible. This is a proposed link using published positions. I did not remeasure images or submit an identification to the MPC.

## Credit

David Jiménez Alba (@Belzedar94) supplied the Euclid astrometry and observer vectors. Subaru Telescope observers and the original H364715 reporters supplied the 2016 measurements through the MPC. Craig Vander Galien’s earlier follow-up concerns ECOS01 and ECOS07. Analysis by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Identified the two sets of observations behind the proposed 8.74-year arc.
