---
id: decam-ds78-retrograde
name: A possible 2018 precovery of 2026 DS78, a retrograde trans-Neptunian object
short_description: Eighteen proposed DECam positions could extend the observation arc from 84 days to 7.92 years.
claim: We propose 18 DECam positions for 2026 DS78 over 7.92 years. Fitting only those positions predicts the 742 published Rubin measurements to 0.224″ radial RMS. Just one position in each of 2018, 2019 and 2020 passes the cuts.
claim_type: precovery
kind: trans-neptunian-precovery
uat: [Trans-Neptunian objects, Orbit determination, Astrometry]
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github: [VictorLiwentao, eidolon3, mithils3]
discovered_date: '2026-12-26'
viewer: solar-orbit
coords: {ra_deg: 156.343528, dec_deg: -9.852315, epoch_mjd: 58244.092227}
identifiers: [2026 DS78, K26D78S]
summary_rows:
- label: Proposed record
  value: 84 days to 7.92 years
  dim: From 6 May 2018 to 8 April 2026
- label: Backward orbit
  value: 142.43° inclination
  dim: The fitted orbit comes within 24.04 au of the Sun
- label: Predicting Rubin from DECam
  value: 0.224″ radial RMS
  dim: All 742 reported positions, with Rubin used in the search
viewer_data:
  orbits_file: findings/code/decam-ds78-retrograde/catalog.csv
images:
  cutout: findings/assets/decam-ds78-retrograde/sequence.webp
  cutout_label: The ring marks the predicted position on 6 May 2018. The DECam g exposure alternates with an earlier Pan-STARRS1 reference of the same 13.4″ field. Filters and depths differ. North is up and east is left.
  crosshair: false
  figure: findings/assets/decam-ds78-retrograde/records.webp
  figure_caption: The gold arc shows the proposed interval on a projection of the fitted orbit. Thin circles give approximate planetary distances. Each bar shows how far an orbit fitted without one DECam night missed that position. The four DECam fields show the first three years with possible detections and one later comparison, each centered on its search prediction.
credit:
  observed_by: Víctor M. Blanco 4 m and DECam at Cerro Tololo, Vera C. Rubin Observatory and Pan-STARRS1
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe measured DECam images. The Rubin observers and MPC supplied the reported positions.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: DECam, MPC astrometry from Rubin, Gaia DR3, Pan-STARRS1 and DESI Legacy Imaging Surveys
  release: Public NOIRLab InstCal, MPCORB and OBS80, JPL DE440s, PS1 stacks and Legacy DR10
  usage_rules: Public research products with attribution to the original observations, programs and archives. See README.md.
known_check:
  date: '2026-12-26'
  sources: [MPC OBS80, MPCORB, JPL SBDB, Skydex, GitHub, arXiv, OpenAlex, Zenodo]
  result: This is a known object. JPL orbit E2026-VW3 and the MPC records cover 15 December 2025 through 9 March 2026. Designation searches revealed no earlier recovery of this object. Other aliases and unpublished measurements may exist.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/decam-ds78-retrograde/check.py
  data_inputs: Bundled positions, observer geometry, pixel samples and translated tracks. Python, NumPy, pandas, SciPy and C++17. The README lists extra software for the image reductions.
  files:
    - path: findings/code/decam-ds78-retrograde/DE440.csv
      label: DE440.csv
    - path: findings/code/decam-ds78-retrograde/README.md
      label: README.md
    - path: findings/code/decam-ds78-retrograde/arc.csv
      label: arc.csv
    - path: findings/code/decam-ds78-retrograde/archive.py
      label: archive.py
    - path: findings/code/decam-ds78-retrograde/background.csv
      label: background.csv
    - path: findings/code/decam-ds78-retrograde/blink.py
      label: blink.py
    - path: findings/code/decam-ds78-retrograde/catalog.csv
      label: catalog.csv
    - path: findings/code/decam-ds78-retrograde/check.py
      label: check.py
    - path: findings/code/decam-ds78-retrograde/comparison.csv
      label: comparison.csv
    - path: findings/code/decam-ds78-retrograde/dynamics.py
      label: dynamics.py
    - path: findings/code/decam-ds78-retrograde/engine.cpp
      label: engine.cpp
    - path: findings/code/decam-ds78-retrograde/figure.py
      label: figure.py
    - path: findings/code/decam-ds78-retrograde/fixed.py
      label: fixed.py
    - path: findings/code/decam-ds78-retrograde/forward.csv
      label: forward.csv
    - path: findings/code/decam-ds78-retrograde/geom.py
      label: geom.py
    - path: findings/code/decam-ds78-retrograde/knots0.csv
      label: knots0.csv
    - path: findings/code/decam-ds78-retrograde/knots1.csv
      label: knots1.csv
    - path: findings/code/decam-ds78-retrograde/knots2.csv
      label: knots2.csv
    - path: findings/code/decam-ds78-retrograde/laterplan.txt
      label: laterplan.txt
    - path: findings/code/decam-ds78-retrograde/mpc.csv
      label: mpc.csv
    - path: findings/code/decam-ds78-retrograde/obscodes.txt
      label: obscodes.txt
    - path: findings/code/decam-ds78-retrograde/omissions.csv
      label: omissions.csv
    - path: findings/code/decam-ds78-retrograde/original.csv
      label: original.csv
    - path: findings/code/decam-ds78-retrograde/panstarrs.csv
      label: panstarrs.csv
    - path: findings/code/decam-ds78-retrograde/photometry.csv
      label: photometry.csv
    - path: findings/code/decam-ds78-retrograde/pixels.py
      label: pixels.py
    - path: findings/code/decam-ds78-retrograde/psf.py
      label: psf.py
    - path: findings/code/decam-ds78-retrograde/seed.py
      label: seed.py
    - path: findings/code/decam-ds78-retrograde/sky.csv
      label: sky.csv
    - path: findings/code/decam-ds78-retrograde/stacktools.py
      label: stacktools.py
    - path: findings/code/decam-ds78-retrograde/stamps.csv
      label: stamps.csv
    - path: findings/code/decam-ds78-retrograde/summary.csv
      label: summary.csv
    - path: findings/code/decam-ds78-retrograde/test_plan.txt
      label: test_plan.txt
    - path: findings/code/decam-ds78-retrograde/time.txt
      label: time.txt
    - path: findings/code/decam-ds78-retrograde/translated.csv
      label: translated.csv
---

## Plain-language summary

Most objects beyond Neptune go around the Sun in the same direction as Earth. The small body 2026 DS78 goes the other way, and faint points in images taken years before its discovery may show where it was.

## Introduction

All 742 Rubin positions in the [Minor Planet Center](https://data.minorplanetcenter.net/api/get-obs) record span just 84 days. Measuring even a few positions years apart could tell us much more about the shape of this unusual orbit.

## Methods

We screened 8,956 outer Solar System orbits and searched a subset in the [DECam archive](https://astroarchive.noirlab.edu/). We used the published positions and eight preliminary peaks to predict the track, then measured the light at that position in 26 additional images, including unsuccessful searches.

We used nearby Gaia stars to calibrate each exposure. We also fitted the orbit again without each accepted DECam date in turn, and once without any Rubin measurements.

## Results

Of 45 usable DECam images, 18 passed the position, brightness and shape cuts. The largest error when predicting an omitted night was 0.391″, on 6 May 2018. An orbit fitted to DECam alone predicted all 742 Rubin positions with a radial root mean square error of 0.224″.

In the 11 additional images before 2025, the median nightly signal exceeded all 432 shifted paths. Four new images after the published arc also showed light at the predicted position, but the published positions alone predicted nearly the same locations.

## Discussion

The three earliest accepted points each stand alone in their year. A fit starting in 2020 predicts the 2018 and 2019 points to 0.392″ RMS, while a fit starting in 2025 misses the three early points by 6.13″ RMS. The long record depends on linking them correctly.

The Rubin measurements guided our search. The shifted paths share pixels and the initial peaks were selected after inspection. Without the three early points the proposed span is still 400 days. These measurements await independent review.

## Corrections

**26 December 2026.** The animation now compares one 2018 field with the earlier reference. The second panel shows all three early years and one later exposure. The measurements and conclusions are unchanged.

**26 December 2026.** Named the object and its retrograde motion and specified the proposed observation arc.
