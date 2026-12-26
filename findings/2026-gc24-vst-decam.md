---
id: 2026-gc24-vst-decam
name: A possible 7.28-year observation arc for trans-Neptunian object 2026 GC24
short_description: Seven earlier DECam positions fit the Rubin data. VST images show faint light along the predicted path.
claim: Seven candidate DECam precoveries of 2026 GC24 give a 7.28-year arc with Rubin. At fixed predictions in independent VST ATLAS images, none of 2,390 usable shifted tracks matched the six-night mean response.
claim_type: precovery
kind: trans-Neptunian object
uat: [Trans-Neptunian objects, Astrometry, Orbital elements]
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
viewer: solar-orbit
images:
  cutout: findings/assets/2026-gc24-vst-decam/sky.webp
  cutout_label: VST ATLAS · six-night stack and individual g, r, i images
  fov_arcsec: 12.8
  crosshair: false
  figure: findings/assets/2026-gc24-vst-decam/story.webp
  figure_caption: The fitted path loops across the sky. Turquoise rings mark VST predictions, including dates before the candidate arc.
coords: {ra_deg: 178.72419921869962, dec_deg: -24.993501188146237, epoch_mjd: 58496.3239441}
identifiers: ["MPC 2026 GC24", "JPL 54643496"]
viewer_data:
  el: {a: 53.6129823, e: 0.33998048, i: 23.348144, node: 272.573541, peri: 97.561437, M0: 182.811926, n: 0.002512409, epoch: 2461200.5}
  obs_jd: 2458496.8239441
credit:
  observed_by: Rubin Observatory (discovery), DECam teams at CTIO and ESO VST ATLAS
  measured_by: Rubin via the MPC. Archival measurements by Wentao Li with AI assistance.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Rubin, DECam, VST ATLAS
  release: MPC OBS80, NOIRLab Astro Data Archive, ESO 177.A-3011, Gaia DR3 and Legacy Surveys DR10
  usage_rules: Public astrometry, small derived ESO VST cutouts and measurements. No Rubin images.
known_check:
  date: '2026-12-25'
  sources: [MPC get-obs, JPL SBDB E2026-OA4, Skydex index, Sharma, Cerati's 526-object table, arXiv, Zenodo, GitHub PR search]
  result: MPC and JPL still show 48 observations. Sharma reported a negative search. GC24 was absent from Cerati's table. Exact-name arXiv and Zenodo queries returned no records. OpenAlex rate limited the query. SkyBoT lists GC24 at 79.3″ from the January 2019 prediction. Our Rubin-only extrapolation differs by 78.5″ there. Priority and unpublished overlaps are unknown.
reported_to: not yet
reproduce:
  command: python3 findings/code/2026-gc24-vst-decam/replay.py
  data_inputs: Offline tables with an optional archive rebuild via fetch.py. See README.md for prerequisites.
  files:
    - path: findings/code/2026-gc24-vst-decam/presentation.py
      label: presentation.py
    - path: findings/code/2026-gc24-vst-decam/vst-pixels.csv
      label: vst-pixels.csv
    - path: findings/code/2026-gc24-vst-decam/2026GC24.mpc
      label: 2026GC24.mpc
    - path: findings/code/2026-gc24-vst-decam/README.md
      label: README.md
    - path: findings/code/2026-gc24-vst-decam/controls.csv
      label: controls.csv
    - path: findings/code/2026-gc24-vst-decam/decam.csv
      label: decam.csv
    - path: findings/code/2026-gc24-vst-decam/decam.py
      label: decam.py
    - path: findings/code/2026-gc24-vst-decam/engine.cpp
      label: engine.cpp
    - path: findings/code/2026-gc24-vst-decam/fetch.py
      label: fetch.py
    - path: findings/code/2026-gc24-vst-decam/figures.py
      label: figures.py
    - path: findings/code/2026-gc24-vst-decam/gaia.json
      label: gaia.json
    - path: findings/code/2026-gc24-vst-decam/maps.csv
      label: maps.csv
    - path: findings/code/2026-gc24-vst-decam/observations.csv
      label: observations.csv
    - path: findings/code/2026-gc24-vst-decam/orbit.py
      label: orbit.py
    - path: findings/code/2026-gc24-vst-decam/orbits.csv
      label: orbits.csv
    - path: findings/code/2026-gc24-vst-decam/planets.csv
      label: planets.csv
    - path: findings/code/2026-gc24-vst-decam/psf.py
      label: psf.py
    - path: findings/code/2026-gc24-vst-decam/raw-gr.csv
      label: raw-gr.csv
    - path: findings/code/2026-gc24-vst-decam/raw-results.csv
      label: raw-results.csv
    - path: findings/code/2026-gc24-vst-decam/raw.py
      label: raw.py
    - path: findings/code/2026-gc24-vst-decam/replay.py
      label: replay.py
    - path: findings/code/2026-gc24-vst-decam/requirements.txt
      label: requirements.txt
    - path: findings/code/2026-gc24-vst-decam/selection.md
      label: selection.md
    - path: findings/code/2026-gc24-vst-decam/shifts.csv
      label: shifts.csv
    - path: findings/code/2026-gc24-vst-decam/split-plan.md
      label: split-plan.md
    - path: findings/code/2026-gc24-vst-decam/splits.csv
      label: splits.csv
    - path: findings/code/2026-gc24-vst-decam/states.json
      label: states.json
    - path: findings/code/2026-gc24-vst-decam/static-check.csv
      label: static-check.csv
    - path: findings/code/2026-gc24-vst-decam/static.py
      label: static.py
    - path: findings/code/2026-gc24-vst-decam/vst-results.csv
      label: vst-results.csv
    - path: findings/code/2026-gc24-vst-decam/vst.csv
      label: vst.csv
    - path: findings/code/2026-gc24-vst-decam/vst.py
      label: vst.py
---

## Plain-language summary

Rubin Observatory tracked this distant object for just over two months. Seven earlier images from Chile may show where it was years before discovery, and a second telescope picked up faint light along the predicted path.

The first frame combines six VST images centered on the predicted position. Each night then appears separately, including the faintest frames. The turquoise brackets mark where to look. The color scale shows smoothed image intensity. We used a separate measurement to rank the candidate against nearby paths.

## Introduction

[Sharma](https://skydex.org/three-rubin-etno-highi-kbo-decam-recoveries) previously reported no clean recovery on seven DECam chips, with exact overlap unclear. We tested a candidate association from a wider search by asking where the object should appear in the VLT Survey Telescope (VST) archive.

## Methods

We fitted 48 published Rubin observations and seven retrospectively selected DECam positions from 2019, 2021 and 2023. On six VST ATLAS nights in g, r and i, we measured light at the unchanged prediction using a local stellar profile and sky gradient after Gaia registration. We scaled each response by the scatter of nearby template fits, clipped at ±4 and averaged across nights, repeating the measurement on identically translated paths.

## Results

![The white marker follows the model. The 2016 VST test predates the candidate 7.28-year arc.](findings/assets/2026-gc24-vst-decam/story.webp)

All six responses were positive, with a mean of 2.58 against a maximum of 1.30 for 2,390 usable controls. The path ranked first after omitting each night in turn, including against all 4,095 controls when we dropped the i image near a detector edge.

Counting only the weaker of two raw exposures per g or r night gave a mean of 1.69, above all 3,988 usable controls. We had already inspected the two strongest pairs when we chose this test. On the three remaining dates alone, 9 of 3,988 controls matched or exceeded the target.

![Template responses at the predicted position, first combined and then by night](findings/assets/2026-gc24-vst-decam/cutout.webp)

![VST nightly response maps and a test using the weaker of each pair](findings/assets/2026-gc24-vst-decam/pairs.webp)

| Conditional fit | Barycentric semimajor axis | RMS per coordinate |
|---|---:|---:|
| Rubin and seven DECam nights | 53.613 au | 0.105″ |
| Rubin and four 2019 VST nights | 53.618 au | 0.101″ |

## Discussion

The second fit predicts all seven DECam positions within 0.370″, though the centroid searches started near the first orbit and some profiles are unusually broad or narrow. The controls overlap, the raw pairs share photons with the stacks, and the initial DECam search barely beat its best displaced search, so these ranks cannot establish a global false-match probability. A separate reduction with detector masks and deeper images on another early night would test the candidate before extending the arc further.

## Corrections

2026-12-26 — Distinguished the proposed DECam positions from the separate VST test for light along the path.
