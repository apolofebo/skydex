---
id: minute-flares-rate-by-galactic-latitude-rubin-dp2
name: How often stars flare across the sky, from 499 flares in Rubin DP2
batch_count: 499
short_description: "499 star flares lasting minutes, about 8 times more frequent along the Milky Way than far from it"
claim: "In Rubin DP2, star flares lasting minutes with ultraviolet (u) peaks brighter than 21.2 happen about 3.2 times per square degree per hour within 5 degrees of the Galactic plane and 0.37 times beyond 30 degrees, a ratio of about 8 (68% range 6 to 13)."
claim_type: new measurement
kind: stellar flares
uat:
  - Stellar flares
  - M dwarf stars
  - Time domain astronomy
  - Transient detection
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: findings/assets/minute-flares-rate-by-galactic-latitude-rubin-dp2/cutout.webp
  cutout_label: "64 real flares replayed, drawn from Rubin measurements"
  crosshair: false
  figure: findings/assets/minute-flares-rate-by-galactic-latitude-rubin-dp2/figure.png
  figure_caption: "Left: flare rate by angle from the Milky Way, 68% ranges. Right: the gap with a 2021 DECam study, before and after."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: flares
    value: "499 on 481 stars"
    dim: "126 nights searched"
  - label: "u rate, 0 to 5 deg from the plane"
    value: "3.2 per deg² per hour"
    dim: "2.7 to 3.8, 205 flares"
  - label: "u rate, 30 to 90 deg"
    value: "0.37 per deg² per hour"
    dim: "0.27 to 0.53, 24 flares"
  - label: "g rate, 0 to 5 deg"
    value: "1.3 per deg² per hour"
    dim: "1.2 to 1.5, 66 flares"
  - label: "g rate, 30 to 90 deg"
    value: "0.16 per deg² per hour"
    dim: "0.10 to 0.23, 15 flares"
  - label: median time to fade by half
    value: "3.9 minutes"
viewer_data: {}
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "Rubin DP2"
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Rubin Observatory LSSTCam"
  release: "Data Preview 2 (DP2)"
  usage_rules: "DP2 is proprietary to Rubin data rights holders. This entry gives only derived results: rates and plots. Catalogue positions, fluxes and object lists are left out. The authors hold Rubin data rights."
known_check:
  date: "2026-12-23"
  sources:
    - "arXiv and web search for minute-scale flares or flare rates in Rubin DP1 and DP2"
    - "Skydex index of 2026-12-23"
    - "Kowalski et al. 2009 (arXiv:0906.2030)"
    - "Webb et al. 2021 (arXiv:2106.13026)"
    - "arXiv:2610.09394 (flashes under 30 seconds in Rubin data)"
    - "Fermi GBM and Swift burst lists for 2025"
  result: "No earlier flare rate from DP2 was found. That flares become rarer away from the plane was already known from SDSS (Kowalski et al. 2009, 23 to 64 degrees). The individual flares were not checked against SIMBAD or VSX."
reported_to: "not yet"
---

## Plain-language summary
Small red stars can brighten many times over for a few minutes. We counted 499 such flares in early Rubin Observatory data. They are about 8 times more common along the band of the Milky Way than far from it. The first version of this page said about 30 times, and that was wrong.

## Introduction
Star flares are the main false alarm for anyone hunting rare fast explosions, such as the afterglow of a gamma-ray burst whose burst was missed. An SDSS study found that flares thin out between 23 and 64 degrees from the Galactic plane, and a 2021 DECam study measured fields between 19 and 53 degrees. Here one telescope covers the plane itself through to high latitude.

## Methods
We searched Rubin DP2 for stationary sources that brighten and fade within one night, and removed asteroids, image artefacts and slower variable stars. We looked at the light curves of a random sample by eye. To turn counts into rates, we simulated flares with the real times and depths of the observations.

## Results
| Angle from the plane | Ultraviolet (u) rate | Green (g) rate | Flares |
|---|---|---|---|
| 0 to 5° | 3.2 (2.7 to 3.8) | 1.3 (1.2 to 1.5) | 271 |
| 5 to 15° | 3.1 (1.9 to 4.2) | 0.9 (0.6 to 1.3) | 16 |
| 15 to 30° | 2.7 (2.5 to 3.1) | 0.8 (0.6 to 0.9) | 173 |
| 30 to 90° | 0.37 (0.27 to 0.53) | 0.16 (0.10 to 0.23) | 39 |

Rates are per square degree per hour, with 68% ranges, for flares whose added light peaks brighter than 21.2 in u or 21.0 in g. The typical flare fades by half in 3.9 minutes. The plane to high-latitude ratio is 8.5 in u (5.7 to 12.7) and 8.3 in g (5.4 to 13.6).

For nearby red dwarfs between 19 and 54 degrees, choosing stars and brightness limits the same way in both surveys, we find 0.71 ± 0.23 in u and the DECam study found 0.38 ± 0.04 in g. The two agree within the errors. No flare matched a known gamma-ray burst in time, place and speed of fading.

## Discussion
Nearly all of the 15 to 30 degree flares come from one region toward Lupus, probably rich in young stars, so that row does not describe a typical direction at that latitude. The rates are averages over the fields observed, and dust near the plane is not corrected for. Some real flares fail our quality checks, so true rates may be somewhat higher. The u and g rates have different brightness limits and should not be compared directly.

## Acknowledgement
This entry is based in part on proprietary Rubin Observatory Legacy Survey of Space and Time (LSST) data and was prepared in accordance with the Rubin data rights and access policies. Rubin Observatory is funded by the U.S. National Science Foundation and the U.S. Department of Energy. Data release: https://rtn-115.lsst.io

## Corrections
- 2026-12-24: The analysis scripts were removed from this entry. The results are unchanged.
- 2026-12-24: The headline was wrong. The first version left out bright stars and stars that flared on more than one night. That removed most real flares, and more of them far from the Milky Way, so the rates were several times too low and the "about 30 times" contrast was too high. It is about 8 times. The unexplained tenfold gap with the 2021 DECam study came from the same omission. The object list and data table of the first version were withdrawn.
