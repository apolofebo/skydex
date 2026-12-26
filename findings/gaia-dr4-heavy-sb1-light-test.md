---
id: gaia-dr4-heavy-sb1-light-test
name: "Gaia measures less motion than a dark companion model predicts in 87 binaries"
short_description: "The center of light moves less than predicted in 87 of 204 selected binaries and 4 of 204 matched controls."
claim: "Of 204 Gaia DR4 AstroSpectroSB1 systems with f(M) ≥ 1 solar mass and selected orbit precision, 87 have a photocentre orbit smaller than the visible star's inferred orbit throughout a box of three quoted errors per parameter. Only 4 of 204 matched lower-mass-function systems fail the same check."
claim_type: audit
kind: binary-orbit-audit
moving: false
uat:
  - Astrometric binary stars
  - Spectroscopic binary stars
  - Black holes
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutouts:
    - src: findings/assets/gaia-dr4-heavy-sb1-light-test/3179591300281505664.webp
      label: "Gaia 3179591300281505664 · DR10 grz · 8.53′"
      crosshair: [0.500003, 0.500003]
    - src: findings/assets/gaia-dr4-heavy-sb1-light-test/5551991527895001728.webp
      label: "Gaia 5551991527895001728 · DR10 grz · 8.53′"
      crosshair: [0.500000, 0.500000]
  figure: findings/assets/gaia-dr4-heavy-sb1-light-test/orbit-sizes.webp
  figure_caption: "The two models compare orbital sizes at equal fractions of a period. Gold dots on the graph mark these systems among all 408."
identifiers:
  - "gaiadr4.nss_two_body_orbit, AstroSpectroSB1"
summary_rows:
  - label: Joint Gaia orbits screened
    value: "171,714"
    dim: "204 have a mass function of at least one solar mass"
  - label: Centre of light moves too little
    value: "87 / 204"
    dim: "4 / 204 matched controls, 6,509 / 65,091 in the full comparison pool"
  - label: RAVE and GALAH velocity check
    value: "8 / 9"
    dim: "Within a quarter of the orbital semi-amplitude, including 5 / 5 with short photocentre orbits"
viewer_data: {}
reproduce:
  command: "python3 findings/code/gaia-dr4-heavy-sb1-light-test/standalone.py"
  files:
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/mass-function-plot.json
      label: "Original scatter plot with all 408 points and three series"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/presentation.py
      label: "Compare two orbital models and plot all 408 systems"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/orbits.py
      label: "Draw the 408 orbit shapes and animate the RAVE example"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/standalone.py
      label: "Offline orbit-size and external velocity checks"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/orbits.csv
      label: "204 high mass functions and 204 paired controls"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/external.csv
      label: "Ten RAVE and GALAH spectra of nine stars"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/lamost11.csv
      label: "Eleven LAMOST DR11 spectra of eight additional stars"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/lamost_check.py
      label: "Crossmatch LAMOST and test velocity predictions"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/joint.adql
      label: "Full parent selection from the ESA Gaia Archive"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/choose.py
      label: "Recreate the control matches and verify the parent sample"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/ground.py
      label: "Crossmatch RAVE and GALAH measurements"
    - path: findings/code/gaia-dr4-heavy-sb1-light-test/methods.md
      label: "Survey links, formulas, selection and test limitations"
  data_inputs: "ESA Gaia DR4 NSS and source tables, RAVE DR6 III/283, GALAH DR4 allspec 240705, LAMOST DR11 LRS stellar v1.0"
credit:
  observed_by: "ESA Gaia mission and DPAC, RAVE Collaboration, GALAH Collaboration, LAMOST Collaboration and DESI Legacy Imaging Surveys"
  measured_by: "Catalog positions, orbital solutions and spectroscopy by the survey teams. Analysis by Wentao Li with AI assistance from GPT-6.3 Astra (OpenAI)."
  found_by: "Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)."
data:
  survey: "Gaia, RAVE, GALAH, LAMOST, DESI Legacy Imaging Surveys"
  release: "Gaia DR4, RAVE DR6, GALAH DR4, LAMOST DR11, Legacy Surveys DR10"
  usage_rules: "Public stellar catalogs. See the cited survey releases for acknowledgments and conditions."
known_check:
  date: "2026-12-24"
  sources: ["Skydex llms.txt and public findings", "arXiv", "OpenAlex", "Zenodo", "Crossref"]
  result: "The orbit-size comparison is established. Other Skydex audits overlap individual targets and use similar tests. See methods.md. No identical population test surfaced in successful searches. Some queries were rate-limited. Priority remains uncertain."
reported_to: "not yet"
---

## Plain-language summary

A star orbiting a dark companion should move as far across the sky as its measured speed and orbital tilt predict. In 87 of 204 selected binaries the centre of light moves too little, even after allowing generous errors.

The fields show two unresolved binaries. In the diagrams, the gold path traces the centre of light. The blue-green path shows the orbit inferred for the visible star. We give each system one full turn per loop to compare the shapes. Their actual periods differ.

The graph below the orbits plots the ratio of those sizes against the spectroscopic mass function. The dashed line marks equal sizes. Blue points represent the controls and purple points the high mass function sample. Gold highlights the examples.

## Introduction

A large spectroscopic mass function can suggest a massive companion. If both stars shine, the centre of light can follow a much smaller orbit than the star whose absorption lines dominate the spectrum. This audit applies that familiar geometric check to a broad [Gaia DR4](https://arxiv.org/abs/2612.04623) sample, complementing [earlier candidate checks](https://doi.org/10.5281/zenodo.25422450) and [LAMOST follow-up](https://arxiv.org/abs/2612.09854).

The first [Legacy Surveys DR10](https://www.legacysurvey.org/dr10/) field shows Gaia 3179591300281505664. The star saturates the detector. Its orbit is far too small to resolve here. The diagram compares two fitted sizes in the orbital plane over one 862-day cycle. The centre of light traces just **29%** of the semimajor axis inferred for the visible star. For this system RAVE measured 67.13 ± 1.56 km/s at an epoch when the Gaia orbit predicts 68.60 km/s.

![A fixed optical field and an animated orbital model for Gaia 3179591300281505664. The two semimajor axes are 0.344 and 1.201 milliarcseconds.](findings/assets/gaia-dr4-heavy-sb1-light-test/orbit.webp)

## Methods

We selected 171,714 joint orbits with periods between 5 and 4,000 days, eccentricities below 0.95, velocity amplitudes exceeding ten quoted errors and periods exceeding thirty. We compared the measured photocentre size to the stellar orbit inferred from the velocity amplitude, period, eccentricity and inclination. We maximized their ratio over three quoted errors in each input, including parallax and angular orbit size. The error box has no assigned confidence level.

For each of 204 systems with a mass function of at least one solar mass, we matched one system between 0.05 and 0.30 solar masses on period, eccentricity and three precision measures. The mass-function cut preceded inspection. Geometry and control analyses were exploratory.

## Results

![Fitted orbits aligned by centre and major axis. Gold marks systems whose light travels too little throughout the three-error box.](findings/assets/gaia-dr4-heavy-sb1-light-test/ellipses.webp)

The ellipses share a scale. In each system the white bar spans the major axis inferred from the velocity and inclination. Centring and rotating the fitted ellipses lets us compare their sizes across different stars.

The median size ratio was 0.746 against 1.104 for controls. Even the maximum ratio fell below one for 87 systems versus four controls. Widening the box to five errors left 49 versus two. Gaia BH12 and BH26 passed, as did a [known eclipsing contaminant](https://skydex.org/gaia-dr4-spectro-bh-null-and-refutations). Removing Gaia-labelled eclipsing systems left 61 of 166 flagged.

RAVE and GALAH supplied usable spectra for nine high-mass-function systems. Eight agreed with the predicted velocity to a quarter of the orbital semi-amplitude, including all five flagged systems. Randomizing orbital phase predicts 2.09 agreements. Stricter spectral flags leave six agreements in seven. In a separate LAMOST check, six of eight additional systems agreed versus 1.40 expected, including one of two flagged systems.

## Discussion

The short orbits challenge a simple dark binary interpretation. Light from a second star, a third body, blended velocities or biased astrometry can all contribute. The size ratio and mass function share inputs, and matching does not control stellar type. These counts cannot measure the fraction of black holes. Repeated spectra resolving both stars would test the luminous-companion explanation.

## Corrections

2026-12-24 — Added a second star field and two orbital models. Retained the 408 plotted values and updated the AI acknowledgment. The measurements and conclusions are unchanged.

2026-12-24 — Moved the three scatter series to mass-function-plot.json so the orbital animation can occupy the right panel. All 408 data points and the original chart settings are available in the download. The analysis is unchanged.

2026-12-26 — Identified the measured orbit as that of the center of light and added the control count.
