---
id: hess-j1731-347-neutron-star-not-light
name: The lightest neutron star may be an ordinary one
short_description: "The 0.77 Suns published for the lightest neutron star is too certain. We find 1.26, and anything from 0.75 to 1.9 fits"
claim: "The published mass of 0.77 Suns for the neutron star in HESS J1731-347 is not robust. It rests on a dust sheet that the star's own X-ray images rule out at the strength assumed, on soft light that only one camera sees, and on one assumed distance. With dust, camera errors and distance all left free, the same XMM-Newton data give 1.26 Suns (68% range 1.01 to 1.50, 95% range 0.75 to 1.89). At the 2022 distance they give 1.38 (1.13 to 1.53). A mass of 0.77 is about 2 sigma off, not excluded."
claim_type: independent test of a published result
kind: compact-object
uat:
- Neutron stars
- Compact objects
- Supernova remnants
- Interstellar dust
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: '2026-12-25'
viewer: figure
images:
  cutouts:
  - src: findings/assets/hess-j1731-347-neutron-star-not-light/glow1_observed.webp
    label: "Chandra 2008 + 2021 · the real glow"
    crosshair: null
  - src: findings/assets/hess-j1731-347-neutron-star-not-light/glow2_paper.webp
    label: "Simulated · dust as in the 2022 paper"
    crosshair: null
  - src: findings/assets/hess-j1731-347-neutron-star-not-light/glow3_even.webp
    label: "Simulated · same dust, spread evenly"
    crosshair: null
  crosshair: false
  fov_arcsec: 144
  scale_label: '30" (1.2 light-years at 2.5 kpc)'
  figure: findings/assets/hess-j1731-347-neutron-star-not-light/why.webp
  figure_caption: "Move the dust, drop the soft light only one camera sees, and the lightest neutron star weighs about 1.4 Suns at the same distance. With the distance free as well: 1.26."
coords:
  ra_deg: 263.01421
  dec_deg: -34.75461
  epoch_mjd: null
identifiers:
- XMMU J173203.3-344518
- HESS J1731-347
- G353.6-0.7
summary_rows:
- label: mass, everything free
  value: "1.26 Suns"
  dim: "68% range 1.01 to 1.50, 95% range 0.75 to 1.89"
- label: mass at the 2022 distance
  value: "1.38 Suns"
  dim: "68% range 1.13 to 1.53, at 2.5 kpc"
- label: published in 2022
  value: "0.77 Suns"
  dim: "68% range 0.60 to 0.97"
- label: radius
  value: "8.9 km"
  dim: "68% range 7.5 to 10.9"
- label: distance of the remnant
  value: "beyond about 1.85 kpc"
  dim: "95% limit: behind or touching a dust cloud at 1.96 ± 0.08 kpc"
- label: glow of scattered light
  value: "1,117 ± 41 photons"
  dim: "the 2022 dust predicts 3,581, evenly spread dust 1,129"
viewer_data: {}
reproduce:
  command: python3 findings/code/hess-j1731-347-neutron-star-not-light/reproduce.py
  files:
  - path: findings/code/hess-j1731-347-neutron-star-not-light/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce.py
    label: Glow test, masses and telescope comparison, from the tables
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce_output.txt
    label: Everything it prints
  - path: findings/code/hess-j1731-347-neutron-star-not-light/reproduce_second_round.py
    label: The mass with everything free, the dust cloud and the lamp
  - path: findings/code/hess-j1731-347-neutron-star-not-light/results_second_round.json
    label: What it prints
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/masses_free.csv
    label: All masses of the second round
  - path: findings/code/hess-j1731-347-neutron-star-not-light/second_round/PLAN2.md
    label: The second round's tests, written before they were run
  - path: findings/code/hess-j1731-347-neutron-star-not-light/PLAN.md
    label: The plan written before any mass was fitted
  - path: findings/code/hess-j1731-347-neutron-star-not-light/DEVIATIONS.md
    label: What was done differently, why, and what speaks against us
  - path: findings/code/hess-j1731-347-neutron-star-not-light/DECISION.md
    label: The second analysis, method fixed beforehand
  - path: findings/code/hess-j1731-347-neutron-star-not-light/fit_mass.py
    label: The second analysis (needs the archive data and XSPEC)
  - path: findings/code/hess-j1731-347-neutron-star-not-light/fit_xspec.py
    label: The 2022 recipe and the new dust in XSPEC
  - path: findings/code/hess-j1731-347-neutron-star-not-light/extract_xmm.sh
    label: How the spectra were taken from the public data
  - path: findings/code/hess-j1731-347-neutron-star-not-light/fit_rivals.py
    label: Rival models
  - path: findings/code/hess-j1731-347-neutron-star-not-light/rivals.csv
    label: How well the rivals fit
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/masses.csv
    label: All masses
  - path: findings/code/hess-j1731-347-neutron-star-not-light/tables/telescope_bands.csv
    label: Soft light in each telescope
  repo: null
  data_inputs: "XMM-Newton 0405680201, 0694030101, 0722090101, 0722190201; Chandra 9139, 11234, 22423, 22968, 23146; Suzaku 401099010; XMM-Newton lamp exposure 0102641701; Swift 00037740001, 00037740002, 00037740003, 00043473001, 00043474001. All public."
credit:
  observed_by: "ESA XMM-Newton, NASA Chandra, JAXA/NASA Suzaku, NASA Swift, ESA Gaia, ESO VISTA (VVV)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). The first mass is by Doroshenko et al. (2022)."
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: XMM-Newton
  release: XMM-Newton Science Archive, Chandra Data Archive, HEASARC
  usage_rules: "Public archive data. The 2022 mass and radius samples in one picture are from Zenodo 8232233 (CC BY 4.0)."
known_check:
  date: '2026-12-25'
  sources:
  - OpenAlex, the 472 works listed as citing the 2022 paper, by title and abstract, and the arXiv full text of 356 of them
  - The works citing the paper on the star's dust glow, and those citing Alford & Halpern (2023)
  - arXiv and general web searches
  - Skydex, all entries, searched by name
  result: "Nobody has published that the place of the dust, or the disagreement between the cameras, lowers this mass. Closest is Alford & Halpern (2023), who note that the effect of the dust depends on where it is, and who blame the low mass on the distance and on the uniform carbon atmosphere. Landstorfer et al. (2022) had already found that the glow does not tell a thin sheet from evenly spread dust; what is new is the test of its strength and what that does to the mass. That the dust cloud lies in front of the remnant was said before (H.E.S.S. 2011, Cui et al. 2019); its distance from Gaia DR4 stars is new. XMM-Newton's calibration notes of 2025 already mention errors in the energy response below 2 keV; we found no published lamp measurement of this one."
reported_to: not yet
---

## Plain-language summary

In 2022 a neutron star was weighed at only 0.77 Suns, lighter than standard supernova theory allows, and well over a hundred papers have since used it to discuss exotic matter. We weighed it again with the same data. The answer depends on where the dust is, on how well one X-ray camera is understood, and on the distance. With all of that left open the star weighs 1.26 Suns, give or take a quarter. It may well be an ordinary neutron star. A very light one is unlikely but not ruled out.

**Update, 25 December 2026.** The first version of this entry gave 1.42 Suns for a fixed distance and one fixed dust layout. This version frees both and adds a test of the distance and a test of the camera.

## Introduction

The mass of the neutron star in the supernova remnant HESS J1731-347 comes from the colours of its X-ray light and its distance, assuming a surface of pure carbon ([Doroshenko et al. 2022](https://doi.org/10.1038/s41550-022-01800-1)). Supernova theory makes nothing below about 1.17 Suns ([Suwa et al. 2018](https://arxiv.org/abs/1808.02328)), so 0.77 would be something new. On the way to us, dust scatters part of the soft X-rays into a faint glow around the star. How much light one thinks is lost that way changes the mass.

## Methods

We repeated the 2022 analysis on the same XMM-Newton observations (0.71 Suns, 68% range 0.56 to 0.89) and then tested its assumptions one at a time: the dust against the glow in Chandra and XMM-Newton images, and the soft light against other telescopes.

A second round fixed its tests in writing first. For the distance we compared the X-ray absorption across the remnant with the dust in front of stars that have Gaia DR4 distances. For the camera we looked at XMM-Newton's own calibration lamp. Then we fitted images and spectra together, with mass, radius, distance, dust, grain size and camera errors all free, and two atmosphere models weighted equally.

## Results

![Blue and orange rows: counting errors only. Green rows: camera errors included.](findings/assets/hess-j1731-347-neutron-star-not-light/steps.webp)

- **The dust.** Between 11 and 56 arcseconds from the star Chandra sees 1,117 ± 41 photons of glow. The 2022 paper put all dust in one sheet near the star, which predicts 3,581. The same dust spread evenly gives 1,129.
- **The camera.** Around 1 keV XMM-Newton's pn camera sees 1.37 ± 0.05 times the light its MOS cameras predict; Chandra, Suzaku and Swift side with MOS. Lamp exposures show one reason: 11 to 14% of single-pixel photons at 1.49 keV are recorded with too little energy, which the public response file lacks. If the same holds near 1 keV, it explains a quarter to a half of the extra light.

![The calibration lamp in 2000. Below: photons seen over photons expected.](findings/assets/hess-j1731-347-neutron-star-not-light/lamp.webp)

- **The distance.** In the north-west of the remnant the stars vanish behind a dust cloud at 1.96 ± 0.08 kiloparsecs (6,400 light-years). The remnant's X-rays are absorbed by that cloud, so the remnant lies behind it or touches it: beyond about 1.85 kiloparsecs (95%). A recent 1.81 ([Liu et al. 2026](https://arxiv.org/abs/2607.01886)) is unlikely, but not excluded; there the star would weigh about 1.0 Suns.

![White dots: stars in slices of distance. Orange and blue: the regions compared.](findings/assets/hess-j1731-347-neutron-star-not-light/dust-wall.webp)

- **The mass.** With everything free: 1.26 Suns (1.01 to 1.50) and 8.9 km (7.5 to 10.9). At 2.5 kiloparsecs, as in 2022: 1.38 (1.13 to 1.53). There a star of 1.4 Suns fits 7 to 15 times better than one of 0.77, and 3 to 6 times better when the distance is free.

![Mass and size in the 2022 paper (samples: Zenodo 8232233, CC BY 4.0) and with everything free.](findings/assets/hess-j1731-347-neutron-star-not-light/mass_radius.webp)

## Discussion

What speaks against us:

- **Our choices matter.** If we only repair the lamp fault and the dust, and keep all light and the small 2022 errors, the star stays light: 1.01 or 0.75 Suns, depending on the atmosphere model. The higher mass also needs camera errors and light above 1 keV only, a limit we chose after seeing the cameras disagree. With camera errors at the full size we first assumed, 1.4 Suns is only 2 to 5 times better than 0.77.
- **The size is odd.** A normal radius of 12 km would need a distance near 3 kiloparsecs, or a surface that is not uniform. A normal star with a hot spot fits as well.
- **The distance test** rests mostly on one part of the remnant and gives no upper limit. The glow alone prefers about 1.8 to 1.9 kiloparsecs, by about 2 sigma.
- **The grating spectrometer** on XMM-Newton could have decided whether the extra soft light is real. It is too faint there: it agrees with both cameras within about 1 sigma.

By our forecast, 200 ks more with XMM-Newton pointed straight at the star, plus a distance good to 5%, would separate 0.77 from 1.4 Suns at about 3 sigma. We read the 2022 paper as a preprint, because the journal page could not be opened.
