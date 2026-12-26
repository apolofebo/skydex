---
id: desi-inverse-ladder-survey-test
name: 431 Type Ia supernovae test two estimates of the Hubble constant
short_description: The lower expansion rate fits better, largely because of 75 supernovae below redshift 0.15.
claim: With independent survey zero points, 431 SDSS and Pan-STARRS1 supernovae favor the DES + legacy quartic distance curve over DES alone by Δχ² = 16.25. Removing 75 events below redshift 0.15 reduces the difference to 1.04.
claim_type: catalog audit
kind: catalog audit
uat:
- Type Ia supernovae
- Hubble constant
moving: false
hunt: resolve-hubble-tension
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-25'
viewer: figure
images:
  cutouts:
  - src: findings/assets/desi-inverse-ladder-survey-test/370098.webp
    label: PS1 370098 site · JWST COSMOS-Web · 21.6″
    crosshair: [0.5, 0.5]
  - src: findings/assets/desi-inverse-ladder-survey-test/000011.webp
    label: PS1 000011 site · JWST COSMOS-Web · 21.6″
    crosshair: [0.5, 0.5]
  fov_arcsec: 21.6
  figure: findings/assets/desi-inverse-ladder-survey-test/ladder.webp
  figure_caption: The dashed line marks the observed shape contrast. Curves predict its distribution. The rate fits below use the same DESI ruler.
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
viewer_data: {}
reproduce:
  command: python3 -B findings/code/desi-inverse-ladder-survey-test/replay.py
  data_inputs: DES-Dovekie 442c248, Unite 432f1df, DESI DR2 BAO bb0c1c9 and Nájera et al. chains 6abfbdf. Rebuild with build.py. JWST COSMOS-Web for context.
  files:
  - path: findings/code/desi-inverse-ladder-survey-test/README.md
    label: README.md
  - path: findings/code/desi-inverse-ladder-survey-test/basis.csv
    label: basis.csv
  - path: findings/code/desi-inverse-ladder-survey-test/bins.csv
    label: bins.csv
  - path: findings/code/desi-inverse-ladder-survey-test/build.py
    label: build.py
  - path: findings/code/desi-inverse-ladder-survey-test/comparison.csv
    label: comparison.csv
  - path: findings/code/desi-inverse-ladder-survey-test/desi_gaussian_bao_ALL_GCcomb_cov.txt
    label: desi_gaussian_bao_ALL_GCcomb_cov.txt
  - path: findings/code/desi-inverse-ladder-survey-test/desi_gaussian_bao_ALL_GCcomb_mean.txt
    label: desi_gaussian_bao_ALL_GCcomb_mean.txt
  - path: findings/code/desi-inverse-ladder-survey-test/draws.csv
    label: draws.csv
  - path: findings/code/desi-inverse-ladder-survey-test/figures.py
    label: figures.py
  - path: findings/code/desi-inverse-ladder-survey-test/fits.csv
    label: fits.csv
  - path: findings/code/desi-inverse-ladder-survey-test/model.py
    label: model.py
  - path: findings/code/desi-inverse-ladder-survey-test/replay.py
    label: replay.py
  - path: findings/code/desi-inverse-ladder-survey-test/requirements.txt
    label: requirements.txt
  - path: findings/code/desi-inverse-ladder-survey-test/sample.csv
    label: sample.csv
  - path: findings/code/desi-inverse-ladder-survey-test/sources.csv
    label: sources.csv
  repo: null
credit:
  observed_by: Sloan Digital Sky Survey, Pan-STARRS1, Dark Energy Survey, nearby supernova surveys, DESI and NASA/ESA/CSA JWST
  measured_by: Unite and DES-Dovekie teams, DESI Collaboration, Nájera, Banik and Desmond. COSMOS-Web DR1 images via CDS HiPS2FITS.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Unite, DES-Dovekie, DESI DR2 and COSMOS-Web
  release: Public distance and covariance products, 13 DESI BAO measurements, configuration A quartic chains and COSMOS-Web DR1 NIRCam imagery
  usage_rules: Public research data. The supplied likelihood reductions and projected chains are derived products. See sources.csv for the original files.
known_check:
  date: '2026-12-25'
  sources:
  - Nájera, Banik and Desmond, arXiv:2610.23657v2 and public chains
  - Camilleri et al., arXiv:2609.05053v2
  - Efstathiou, arXiv:2611.37391
  - arXiv:2606.18374 and arXiv:2509.13220
  - Zenodo 25534584 on matched legacy distances
  - Skydex Hubble tension hunt, arXiv, Zenodo and Crossref
  result: Prior work identified the expansion-rate split and investigated legacy offsets. No earlier test of both quartic predictions on these 431 pre-DES events with separate survey zero points was located. Some searches including OpenAlex were rate limited. Priority remains open.
reported_to: not yet
---

## Plain-language summary

Two attempts to measure how fast the Universe expands gave very different answers depending on whether nearby supernovae were included. We tested both predictions on 431 other explosions, all farther out than that nearby sample. Their relative brightness favors the lower expansion rate.

## Introduction

[Nájera, Banik and Desmond](https://arxiv.org/abs/2610.23657v2) combined Dark Energy Survey (DES) supernovae with the [DESI standard ruler](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2). Their fourth-order expansion history gave H₀ = 76.25 ± 2.87 km s⁻¹ Mpc⁻¹. Adding 197 nearby “legacy” supernovae lowered it to 67.98 ± 0.69. Do other surveys see the bend in the distance curve that produces the higher value?

## Methods

We independently refitted the two curves and tested them on 241 SDSS and 190 Pan-STARRS1 supernovae in [Unite](https://arxiv.org/abs/2609.05053v2). Each peaked before the first DES five-year supernova season and lies above the legacy redshift ceiling of 0.08704. We gave each survey its own brightness zero point, retained the full covariance and propagated curve uncertainty through 8,000 [posterior draws](https://github.com/antonionajeraq/inverse_distance_ladder_DES_DESI_Hubble/tree/6abfbdfdb4ec42b2d6c83708bb51f972cd6fad06/chains/ladder) per fit.

## Results

On the test sample alone, the two fixed curves give χ² = 407.90 for DES and 391.65 for DES plus legacy. Both surveys favor the latter, and removing any one explosion leaves Δχ² between 14.33 and 17.96. The two JWST images mark past explosion sites in the Pan-STARRS1 sample.

![Distance residuals in each survey against the two quartic predictions](findings/assets/desi-inverse-ladder-survey-test/redshift.webp)

Assuming independent errors across releases, only 0.88% of DES-only predictions fall as low as the observed distance contrast, compared with 39% for DES plus legacy. Fitting the 431 events directly with DESI gives H₀ = 69.69 ± 2.17 km s⁻¹ Mpc⁻¹ assuming a quartic expansion history and a 147.05 ± 0.30 Mpc sound horizon.

## Discussion

The distinction rests largely on 75 supernovae below redshift 0.15. Removing them leaves Δχ² = 1.04. Lowering their distance moduli by 0.045 mag would equalize the fixed-curve fits. Allowing an extra 0.035 mag uncertainty shared by those 75 events raises the DES-only lower tail to about 5%. Neither test establishes a calibration error.

Shared calibration and exploratory cuts limit the interpretation. A fifth-order fit to the test sample and DESI gives 62.32 ± 3.90, illustrating how the model affects extrapolation to the present. An independent survey spanning redshift 0.09 to 0.3 with a stable brightness scale could test this bend directly.

## Corrections

2026-12-26 — Identified the model comparison and its sensitivity to the low-redshift subsample.
