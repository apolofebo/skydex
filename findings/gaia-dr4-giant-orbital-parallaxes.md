---
id: gaia-dr4-giant-orbital-parallaxes
name: "Testing Gaia DR4 distances with the orbits of 8,101 red giant binaries"
short_description: "In a separate sample of 11 apparently fast binaries, revised distances bring all inferred speeds below 500 km/s."
claim: "In 8,101 held-out giant binaries the Gaia DR4 tentative parallax correction reduces median absolute disagreement with orbital parallaxes from 53.5 to 17.8 µas. All eleven selected joint orbits above 500 km/s fall below that threshold using either corrected or orbital distances."
claim_type: audit
kind: binary-distance-audit
moving: false
uat:
  - Astrometric binary stars
  - Red giant stars
  - Trigonometric parallax
  - Dynamical parallax
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: findings/assets/gaia-dr4-giant-orbital-parallaxes/field.jpg
  cutout_label: "Gaia 4548481661958116224 · Legacy Surveys DR10 · 6.83′"
  crosshair: [0.5, 0.5]
  fov_arcsec: 409.6
  figure: findings/assets/gaia-dr4-giant-orbital-parallaxes/scale.webp
  figure_caption: "The left panel compares two estimates of parallax. At right, each row shows how the same binary's inferred speed changes with distance."
identifiers:
  - "Gaia DR4 AstroSpectroSB1, 8101 giant binaries"
summary_rows:
  - label: Orbital minus raw parallax
    value: "+53.3 µas"
    dim: "Median in 8,101 giants. Sky bootstrap interval +51.9 to +54.6 µas."
  - label: Independent infrared spectra
    value: "554 visits"
    dim: "109 of 109 binaries with predicted changes ≥1 km/s move in the expected direction."
  - label: Fastest before correction
    value: "618 → 403 km/s"
    dim: "Gaia 4548481661958116224. Its orbital distance gives 349 km/s."
viewer_data: {}
reproduce:
  command: "python3 -B findings/code/gaia-dr4-giant-orbital-parallaxes/run.py"
  files:
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/README.md
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/run.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/study.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/dynamics.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/catalog.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/scale.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/blocks.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/speeds.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/infrared.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/plots.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/design.md
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/apo.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/visits.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/gaia.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/orbits.adql
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/stars.adql
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/fetch.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/match.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/download.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/RvsEpochParametersSingle.keys
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/rv_fetch.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/remoteparq.py
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample0.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample1.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample2.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample3.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample4.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample5.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample6.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample7.csv
    - path: findings/code/gaia-dr4-giant-orbital-parallaxes/sample8.csv
  data_inputs: "ESA Gaia DR4 AstroSpectroSB1 and gaia_source, RVS epochs, SDSS DR17 APOGEE, VizieR III/286"
credit:
  observed_by: "ESA Gaia mission and DPAC, SDSS/APOGEE, DESI Legacy Imaging Surveys"
  measured_by: "Survey teams for astrometry, stellar parameters, velocities and orbital fits. Analysis by Wentao Li with AI assistance from GPT-6.3 Astra (OpenAI)."
  found_by: "Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)"
data:
  survey: "Gaia, SDSS/APOGEE, DESI Legacy Imaging Surveys"
  release: "Gaia DR4, SDSS DR17, Legacy Surveys DR10"
  usage_rules: "Public survey releases. See the linked survey data and acknowledgements in README.md."
known_check:
  date: "2026-12-25"
  sources: ["Skydex llms.txt, hunts and related findings", "Crossref", "OpenAlex", "arXiv", "Zenodo"]
  result: "Orbital parallaxes and the effect of Gaia corrections on extreme speeds are established. The comparison here uses giant binaries with an independent infrared velocity check. Literature coverage was incomplete because some services rate-limited requests. No priority claim."
reported_to: "not yet"
---

## Plain-language summary

Eleven binaries appeared to race through the Galaxy at more than 500 km/s. Measuring distance from the size of each orbit brought every one below that speed, as did applying Gaia's suggested distance correction. The bright star at the centre of the image went from 618 to 403 km/s with the correction.

## Introduction

[Earlier work](https://doi.org/10.1051/0004-6361/202244479) compared orbital and trigonometric parallaxes. On Skydex, [Ricardo Pinho](https://skydex.org/gaia-dr4-unbound-halo-runaway-stars) showed how sensitively the fastest stars depend on the Gaia DR4 correction, and [Joshua Wolk](https://skydex.org/gaia-dr4-bright-zp-shoes-cepheid-h0) tested it with several calibrators. Here I use the motions of giant binaries to check the distance scale.

## Methods

From [171,714 selected Gaia joint orbits](https://skydex.org/gaia-dr4-heavy-sb1-light-test), I set aside 2,844 exploratory systems, including the eleven fastest. I tested another 8,101 giants with surface gravity log g below 2, temperatures of 3600–5300 K and fitted parallax below 0.30 milliarcseconds. Comparing the angular orbit to the size inferred from velocity, period, eccentricity and tilt gives an orbital parallax if the giant dominates the light.

## Results

The median orbital parallax exceeded the raw value by **53.3 microarcseconds** (95% sky bootstrap interval 51.9–54.6). Subtracting Gaia's tentative bias improved agreement in 6,725 of 8,101 cases, reducing the median absolute difference from 53.5 to 17.8 microarcseconds. A fixed addition of 60 gave 18.0, nearly as good.

![Velocity changes measured by APOGEE and the parallax check using infrared velocities](findings/assets/gaia-dr4-giant-orbital-parallaxes/infrared.webp)

In a separate selection of 158 giants, 554 APOGEE visits tested Gaia's velocity predictions. Replacing Gaia's velocity scale with the infrared measurement in 53 binaries spanning at least 5 km/s in the prediction gave a median parallax excess of **56.1 microarcseconds** (95% bootstrap interval 47.2–61.0).

## Discussion

The eleven corrected speeds range from 334 to 436 km/s. The 500 km/s selection does not establish escape, and reducing corrected parallaxes by three formal errors brings one system back above it. Gaia supplies the orbital geometry and trigonometric parallax together, and companion light can shrink the apparent orbit. The residual difference therefore cannot isolate a calibration error.

## Corrections

2026-12-26 — Separated the 8,101-binary distance test from the eleven high-speed candidates.
