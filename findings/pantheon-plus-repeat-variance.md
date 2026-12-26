---
id: pantheon-plus-repeat-variance
name: Repeat observations help explain the low chi-square in Pantheon+
short_description: Measurements of the same supernovae agree unusually closely, accounting for nearly half the shortfall in chi-square.
claim: In the 1,580-row Pantheon+ fit, 122 same-event contrasts account for 90.78 of 190.90 missing chi-square units. The share remains 45.8% under two proposed row alignments.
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
discovered_date: '2026-12-21'
viewer: figure
images:
  cutouts:
    - src: findings/assets/pantheon-plus-repeat-variance/sn2006ax.webp
      label: "SN 2006ax · Legacy Surveys DR10 grz · 2.90′"
      crosshair: [0.275712, 0.422454]
    - src: findings/assets/pantheon-plus-repeat-variance/sn2007bc.webp
      label: "SN 2007bc · Legacy Surveys DR10 grz · 2.90′"
      crosshair: [0.623816, 0.570258]
    - src: findings/assets/pantheon-plus-repeat-variance/sn2005ki.webp
      label: "SN 2005ki · Legacy Surveys DR10 grz · 2.90′"
      crosshair: [0.509646, 0.193365]
  figure: findings/assets/pantheon-plus-repeat-variance/light-curves.webp
  figure_caption: "Crosshairs mark past explosions. The points show how two surveys recorded the rise or decline in brightness of each event."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
viewer_data: {}
reproduce:
  command: cd findings/code/pantheon-plus-repeat-variance && python3 fetch.py && python3 audit.py && python3 followup.py && python3 photometry.py && python3 verify.py
  files:
  - path: findings/code/pantheon-plus-repeat-variance/presentation.py
    label: "Draw three host fields and replay CSP and CfA3 light curves"
  - path: findings/code/pantheon-plus-repeat-variance/audit.py
    label: audit.py
  - path: findings/code/pantheon-plus-repeat-variance/core.py
    label: core.py
  - path: findings/code/pantheon-plus-repeat-variance/fetch.py
    label: fetch.py
  - path: findings/code/pantheon-plus-repeat-variance/followup.py
    label: followup.py
  - path: findings/code/pantheon-plus-repeat-variance/phot_sources.csv
    label: phot_sources.csv
  - path: findings/code/pantheon-plus-repeat-variance/photometry.py
    label: photometry.py
  - path: findings/code/pantheon-plus-repeat-variance/posthoc.md
    label: posthoc.md
  - path: findings/code/pantheon-plus-repeat-variance/protocol.md
    label: protocol.md
  - path: findings/code/pantheon-plus-repeat-variance/requirements.txt
    label: requirements.txt
  - path: findings/code/pantheon-plus-repeat-variance/results/controls.json
    label: controls.json
  - path: findings/code/pantheon-plus-repeat-variance/results/cosmo.csv
    label: cosmo.csv
  - path: findings/code/pantheon-plus-repeat-variance/results/fits.csv
    label: fits.csv
  - path: findings/code/pantheon-plus-repeat-variance/results/followup.json
    label: followup.json
  - path: findings/code/pantheon-plus-repeat-variance/results/pairs.csv
    label: pairs.csv
  - path: findings/code/pantheon-plus-repeat-variance/results/support.csv
    label: support.csv
  - path: findings/code/pantheon-plus-repeat-variance/sources.csv
    label: sources.csv
  - path: findings/code/pantheon-plus-repeat-variance/verify.py
    label: verify.py
  repo: null
  data_inputs: Pantheon+SH0ES 82af144, public distance tables, full matrices and SNANA light curves. Input and map sources in sources.csv.
credit:
  observed_by: "The supernova surveys compiled by Pantheon+, the HST SH0ES team and DESI Legacy Imaging Surveys"
  measured_by: Pantheon+ and SH0ES teams. Repeat comparison and covariance audit by Wentao Li with AI assistance.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Pantheon+, SH0ES and DESI Legacy Imaging Surveys
  release: Pantheon+SH0ES 82af144, public distance tables, full matrices and SNANA light curves. Input and map sources in sources.csv. Legacy Surveys DR10 for context.
  usage_rules: Public archival releases. The attached tables are derived measurements.
known_check:
  date: '2026-12-22'
  sources:
  - Scolnic et al. 2112.03863 §3.2
  - Brout et al. 2202.04077 Eq. 5
  - Keeley et al. 2212.07917
  - Meyers and lantesion, PantheonPlusSH0ES/DataRelease issue 17
  - Bidenko et al. 2308.05157 and Unite 2609.05053
  - MontePython issue 414 and ayberkdt/astrostuff Hubble diagram
  - Skydex index and repository, GitHub issues and code
  - arXiv, OpenAlex, Crossref, DataCite and Zenodo
  - Zenodo 18167687 on the effect of collapsing duplicates
  result: Low chi-square, repeat comparisons and row-order concerns are prior results. No earlier numerical partition into the 122 repeat contrasts and the remainder was located in the records reviewed. Further queries returned records via arXiv, OpenAlex, DataCite and Crossref. Some services remained unavailable. Priority remains unverified.
reported_to: not yet
---

## Plain-language summary

Measurements of the same stellar explosion agree more closely than the Pantheon+ uncertainty model predicts. These repeats account for nearly half the shortfall in a widely discussed measure of scatter.

The crosshairs mark where the supernovae appeared in their host galaxies. The fields show the surroundings long after the explosions. On the right, circles and diamonds show measurements of each event by the Carnegie Supernova Project (CSP) and the CfA3 survey.

## Introduction

[Keeley et al.](https://arxiv.org/abs/2212.07917) reported low χ² in Pantheon+, and [Scolnic et al.](https://arxiv.org/abs/2112.03863) compared individual surveys. [Meyers and lantesion](https://github.com/PantheonPlusSH0ES/DataRelease/issues/17) examined row ordering, missing covariances and velocity errors. [Unite](https://arxiv.org/abs/2609.05053) revised the treatment of duplicate observations. [An earlier residual study](https://doi.org/10.5281/zenodo.18167687) tested robustness to collapsing duplicates. Here we ask how much of the χ² shortfall lies in differences that cancel cosmological distance exactly in the original release.

## Methods

A search within five arcseconds and five days of peak recovered SN 2011fe and SN 2012fr without using names, and found 201 pairs versus at most five in 10,000 date shuffles. For non-calibrators above zHD = 0.01, we fitted flat ΛCDM and an intercept, then projected the whitened residual onto within-event differences and their orthogonal complement. The primary test of repeat scatter was specified before data retrieval and the decomposition was exploratory.

For the animation, each survey’s B-band flux and uncertainty are divided by its own highest observed flux. Day zero is the CSP peak date in Pantheon+. The bright points reveal the measurements in time order. This normalization illustrates the light curves only. The covariance test uses the published distance estimates. The [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/dr10/) images combine g, r and z exposures with north up and east left. See the [survey credits](https://www.legacysurvey.org/acknowledgment/).

To regenerate the images, run `python3 presentation.py --gif` in the code directory after `fetch.py`. The script checks the six light-curve files against sources.csv and verifies each optical image by its SHA-256 digest.

## Results

![Reduced chi-square for the repeats, the remaining fit and the control using distinct events.](findings/assets/pantheon-plus-repeat-variance/figure.png)

The total χ² was 1,387.099 for 1,578 degrees of freedom. The repeated observations account for 47.55% of the deficit, or 45.83–45.84% using the two proposed row alignments in [Pantheon+ issue 17](https://github.com/PantheonPlusSH0ES/DataRelease/issues/17).

| Component | Degrees of freedom | χ² |
|---|---:|---:|
| Differences within 102 explosions | 122 | 31.218 |
| Remaining combinations | 1,456 | 1,355.881 |

Comparing just the first pair for each event gives χ² = 24.83. Substituting a different supernova matched in redshift and uncertainty gives a minimum of 53.75 in 1,000 trials.

The ratio of reduced statistics is 0.275, with an approximate 95% interval of 0.215–0.362 under a Gaussian relative-scale model.

## Discussion

A common rescaling preserves that ratio. Among 111 repeated non-calibrator events in the full release, nine fail a variance check under both proposed alignments. In these blocks, removing a shared 240 km/s motion uncertainty in the low-redshift approximation leaves a negative variance direction, in tension with the model in [Brout et al.](https://arxiv.org/abs/2202.04077), Eq. 5. Adding the printed shared term as a sensitivity test after each proposed alignment lowers H₀ by only 0.040–0.046 km/s/Mpc, so a survey-level reconstruction of the original error budget remains necessary. We found no earlier report of this specific partition in the sources checked. Priority remains uncertain.

## Corrections

2026-12-22 — Updated the AI assistance credit. The analysis and results are unchanged.

2026-12-24 — Added host fields and light curves, moved the fit comparison to Results and updated the AI acknowledgment. The measurements and conclusions are unchanged.

2026-12-26 — Clarified what was measured repeatedly and which statistic shows a shortfall.
