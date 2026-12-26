---
id: achlys-hubble-prism
name: Two Hubble prism exposures support the reported moon of Achlys
short_description: A faint signal appears in a second observing mode on the night astronomers spotted the possible moon.
claim: In both 2005 PR200L exposures of Achlys, a shifted copy of the primary at the reported offset gives a larger fitted amplitude than in 14 comparison fields. Thirty later Hubble images give no secure recovery and have poor sensitivity at the reported separation.
claim_type: recovery
kind: natural-satellite-search
uat:
- Trans-Neptunian objects
- Natural satellite dynamics
- Photometry
moving: true
discoverer: Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)
github:
- VictorLiwentao
- eidolon3
- mithils3
discovered_date: '2026-12-26'
viewer: figure
coords:
  ra_deg: 111.2745149
  dec_deg: 13.3004868
  epoch_mjd: 53706.97183104
identifiers:
- (208996) Achlys
- 2003 AZ84
summary_rows:
- label: Reported position
  value: 0.22″ at 321°
  dim: Brown and Suer, IAU Circular 8812
- label: Prism signal
  value: 0.48% and 0.36%
  dim: Amplitudes relative to the primary after masking flagged pixels
- label: Simulated moons recovered
  value: 2 of 120 at 0.22″
  dim: Five later optical visits at a contrast of five magnitudes
images:
  cutout: findings/assets/achlys-hubble-prism/achlys.webp
  cutout_label: Two Hubble F606W exposures combined, before and after subtracting the primary’s glare. The ring marks the reported position. North is up and east is left. The two frames use different brightness scales. The structures near the centre are subtraction artifacts. This animation shows processing of one visit.
  fov_arcsec: 0.8
  crosshair: false
  figure: findings/assets/achlys-hubble-prism/controls.webp
  figure_caption: At top, the same detector displacement is tested in 15 Hubble fields after masking flagged pixels. Each axis gives the weaker of two fitted amplitudes. Below, copies of the primary added to the five later optical visits at 24 angles test sensitivity. The gold bar marks the 2005 separation.
credit:
  observed_by: NASA and ESA Hubble Space Telescope, programs 10545 and 11169, led by Michael E. Brown.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe. Brown and Suer reported the satellite and the comparison positions in IAU Circular 8812.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Hubble ACS/HRC, WFPC2 and NICMOS with JPL Horizons
  release: Public MAST calibrated FLT, C0M and CAL products and Hubble-relative vectors.
  usage_rules: Processed numerical cutouts, fitted measurements and public product identifiers.
known_check:
  date: '2026-12-26'
  sources: [IAU Circular 8812, Johnston’s Archive, JPL Horizons, MPC, MAST, ESA Hubble Science Archive, Skydex, arXiv, OpenAlex, Zenodo, Crossref]
  result: Brown and Suer reported the satellite in 2007. This is a check with two intervening prism exposures from the same visit. We have not established priority for this analysis. Catalog and literature coverage was incomplete. The checker flagged an unrelated exoplanet 110.51 arcminutes away (TOI-4761 b). The README lists access failures.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/achlys-hubble-prism/replay.py
  data_inputs: Offline with NumPy, SciPy and pandas. Add --full to repeat the 864 later injections and the full rotation test. The README covers Hubble, Horizons and figure regeneration.
  files:
  - path: findings/code/achlys-hubble-prism/README.md
    label: README.md
  - path: findings/code/achlys-hubble-prism/angles.csv
    label: angles.csv
  - path: findings/code/achlys-hubble-prism/benchmark.py
    label: benchmark.py
  - path: findings/code/achlys-hubble-prism/controls.csv
    label: controls.csv
  - path: findings/code/achlys-hubble-prism/donors.csv
    label: donors.csv
  - path: findings/code/achlys-hubble-prism/exposures.csv
    label: exposures.csv
  - path: findings/code/achlys-hubble-prism/figures.py
    label: figures.py
  - path: findings/code/achlys-hubble-prism/fixed.csv
    label: fixed.csv
  - path: findings/code/achlys-hubble-prism/flags.csv
    label: flags.csv
  - path: findings/code/achlys-hubble-prism/h-48.csv
    label: h-48.csv
  - path: findings/code/achlys-hubble-prism/inject.csv
    label: inject.csv
  - path: findings/code/achlys-hubble-prism/later.py
    label: later.py
  - path: findings/code/achlys-hubble-prism/literature.csv
    label: literature.csv
  - path: findings/code/achlys-hubble-prism/mismatch.csv
    label: mismatch.csv
  - path: findings/code/achlys-hubble-prism/negative.py
    label: negative.py
  - path: findings/code/achlys-hubble-prism/omit.csv
    label: omit.csv
  - path: findings/code/achlys-hubble-prism/plan.md
    label: plan.md
  - path: findings/code/achlys-hubble-prism/position.csv
    label: position.csv
  - path: findings/code/achlys-hubble-prism/prism.py
    label: prism.py
  - path: findings/code/achlys-hubble-prism/prisms.csv
    label: prisms.csv
  - path: findings/code/achlys-hubble-prism/replay.py
    label: replay.py
  - path: findings/code/achlys-hubble-prism/retrieve.py
    label: retrieve.py
  - path: findings/code/achlys-hubble-prism/rings.csv
    label: rings.csv
  - path: findings/code/achlys-hubble-prism/samples01.csv
    label: samples01.csv
  - path: findings/code/achlys-hubble-prism/samples02.csv
    label: samples02.csv
  - path: findings/code/achlys-hubble-prism/samples03.csv
    label: samples03.csv
  - path: findings/code/achlys-hubble-prism/samples04.csv
    label: samples04.csv
  - path: findings/code/achlys-hubble-prism/samples05.csv
    label: samples05.csv
  - path: findings/code/achlys-hubble-prism/samples06.csv
    label: samples06.csv
  - path: findings/code/achlys-hubble-prism/samples07.csv
    label: samples07.csv
  - path: findings/code/achlys-hubble-prism/samples08.csv
    label: samples08.csv
  - path: findings/code/achlys-hubble-prism/samples09.csv
    label: samples09.csv
  - path: findings/code/achlys-hubble-prism/samples10.csv
    label: samples10.csv
  - path: findings/code/achlys-hubble-prism/samples11.csv
    label: samples11.csv
  - path: findings/code/achlys-hubble-prism/samples12.csv
    label: samples12.csv
  - path: findings/code/achlys-hubble-prism/screens.csv
    label: screens.csv
  - path: findings/code/achlys-hubble-prism/sensitivity.csv
    label: sensitivity.csv
  - path: findings/code/achlys-hubble-prism/sensitivity.py
    label: sensitivity.py
  - path: findings/code/achlys-hubble-prism/singles.csv
    label: singles.csv
  - path: findings/code/achlys-hubble-prism/singles.py
    label: singles.py
  - path: findings/code/achlys-hubble-prism/stat1.py
    label: stat1.py
---

## Plain-language summary

Astronomers reported a possible moon beside Achlys, a large icy body beyond Neptune, in two Hubble images from December 2005. Between those images, Hubble spread the light through a prism twice. Both exposures show a faint signal where the moon should have been.

## Introduction

[Brown and Suer](https://www.cbat.eps.harvard.edu/iauc/08800/08812.html#Item1) reported a companion five magnitudes fainter than 2003 AZ84, now named Achlys. An orbit would help [measure the system’s mass](https://doi.org/10.3847/1538-3881/aa74e9). We asked whether a different observing mode supported the original sighting and whether later images could test it.

## Methods

At the published position we fitted a faint, shifted copy of Achlys using the other 14 fields as a reference for how Hubble spreads light. We applied the same detector displacement to each comparison field, then repeated the test at the published position of Quaoar’s moon Weywot. We also searched 20 optical and ten infrared images from 2007 and inserted simulated moons.

## Results

The prism fits gave 0.48% and 0.36% of the primary’s signal after masking flagged pixels. Fitting each exposure separately gave 0.49% and 0.37%. Achlys led the 15 fields in both observing modes at its reported displacement. Weywot led both at its own displacement.

One of 37 rotated positions on the Achlys field matched or beat the weaker prism signal, and none beat the weaker direct image signal. In 784 rotated tests on the other fields, only seven adjacent positions matched or exceeded both thresholds. All seven lay in the field of Orcus, close to the direction of its known moon Vanth.

## Discussion

The 2005 exposures share a camera and orientation. Changes in how the instrument spreads light could still mimic a companion. No later visit passed our search, but we recovered only two of 120 simulated moons at the reported separation in the later optical images. A new resolved observation that shows the companion in a different direction would be much stronger evidence for an orbit.
