---
id: ff490-dx90-orbit
name: Could 2015 FF490 and 2026 DX90 be the same Kuiper belt object?
short_description: The proposed joint orbit fits data from four telescopes and shows a possible 4:3 resonance with Neptune.
claim: A single orbit fits both designations and predicts 15 archival positions within 0.335 arcseconds. The proposed orbit shows 4:3 libration in a 10 million year simulation.
claim_type: link
kind: trans-neptunian-linkage
uat:
- Trans-Neptunian objects
- Orbit determination
moving: true
discoverer: Wentao Li (@VictorLiwentao)
discovered_date: '2026-12-24'
viewer: solar-orbit
coords:
  ra_deg: 180.3954658812
  dec_deg: -0.029564251
  epoch_mjd: 57105.3756779083
identifiers:
- 2015 FF490
- K15Fn0F
- 2026 DX90
- K26D90X
images:
  cutout: findings/assets/ff490-dx90-orbit/motion.webp
  crosshair: false
  cutout_label: CFHT MegaCam, 24 March 2015. The circle follows the predicted position in four r exposures.
  fov_arcsec: 18
  figure: findings/assets/ff490-dx90-orbit/evidence.webp
  figure_caption: The 2013 DECam source, four-telescope timeline and the first 200,000 years of the numerical integration.
summary_rows:
- label: Proposed joint arc
  value: 51 positions on 22 nights
  dim: 13.26 years across four telescopes
- label: Position scatter
  value: 0.091″ per coordinate
  dim: Weighted fit, unweighted RMS
- label: Neptune resonance
  value: Candidate 4:3
  dim: 10 million simulated years
viewer_data:
  el:
    a: 36.42757545124932
    e: 0.04713018612545387
    i: 9.189919887055172
    node: 179.67359852080133
    peri: 58.14564158666091
    M0: 325.47563523535484
    n: 0.004485902745633345
    epoch: 2461200.5
  obs_jd:
  - 2456385.7420021067
  - 2457099.97419
  - 2457100.00126
  - 2457100.00997
  - 2457100.03616
  - 2457100.06659
  - 2457101.91961
  - 2457101.99142
  - 2457105.8756779083
  - 2457105.8784717927
  - 2457105.881320169
  - 2457105.8841803577
  - 2457105.8876628387
  - 2457105.891132148
  - 2457105.8939684015
  - 2457105.8968217266
  - 2457105.900272482
  - 2457105.903725367
  - 2457106.98707
  - 2457107.01323
  - 2457107.0433
  - 2457107.054
  - 2457110.75932
  - 2457110.77997
  - 2457110.79907
  - 2457110.81534
  - 2457110.85626
  - 2457165.76835
  - 2457165.77714
  - 2457165.83848
  - 2457165.85585
  - 2457486.6598044247
  - 2457813.7620285973
  - 2457842.653932503
  - 2458541.786277759
  - 2461090.876461
  - 2461096.880742
  - 2461096.882044
  - 2461098.877608
  - 2461129.657551
  - 2461136.731033
  - 2461136.754594
  - 2461138.774433
  - 2461141.726844
  - 2461151.68563
  - 2461151.686529
  - 2461220.478468
  - 2461222.503595
  - 2461222.506055
  - 2461222.533255
  - 2461228.540565
reproduce:
  command: python3 findings/code/ff490-dx90-orbit/replay.py
  data_inputs: MPC OBS80, JPL DE440s, Gaia DR3 and NOIRLab DECam images indexed in decam.csv. CADC CFHT cutouts in cfmanifest.csv and NSC DR2 positions.
  files:
  - path: findings/code/ff490-dx90-orbit/2015FF490.mpc
    label: 2015FF490.mpc
  - path: findings/code/ff490-dx90-orbit/2026DX90.mpc
    label: 2026DX90.mpc
  - path: findings/code/ff490-dx90-orbit/README.md
    label: README.md
  - path: findings/code/ff490-dx90-orbit/additional/2015FF490_2015-03-24.tsv
    label: additional/2015FF490_2015-03-24.tsv
  - path: findings/code/ff490-dx90-orbit/additional/2015FF490_2016-05-10.tsv
    label: additional/2015FF490_2016-05-10.tsv
  - path: findings/code/ff490-dx90-orbit/augmented.csv
    label: augmented.csv
  - path: findings/code/ff490-dx90-orbit/cfmanifest.csv
    label: cfmanifest.csv
  - path: findings/code/ff490-dx90-orbit/cfmotion.csv
    label: cfmotion.csv
  - path: findings/code/ff490-dx90-orbit/cfpeaks.csv
    label: cfpeaks.csv
  - path: findings/code/ff490-dx90-orbit/cfpeaks.py
    label: cfpeaks.py
  - path: findings/code/ff490-dx90-orbit/cftest.py
    label: cftest.py
  - path: findings/code/ff490-dx90-orbit/decam.csv
    label: decam.csv
  - path: findings/code/ff490-dx90-orbit/direct-replacement.csv
    label: direct-replacement.csv
  - path: findings/code/ff490-dx90-orbit/dynamics.py
    label: dynamics.py
  - path: findings/code/ff490-dx90-orbit/earlyfields.csv
    label: earlyfields.csv
  - path: findings/code/ff490-dx90-orbit/ext_checked.csv
    label: ext_checked.csv
  - path: findings/code/ff490-dx90-orbit/fine.csv
    label: fine.csv
  - path: findings/code/ff490-dx90-orbit/four-tests.csv
    label: four-tests.csv
  - path: findings/code/ff490-dx90-orbit/future.csv
    label: future.csv
  - path: findings/code/ff490-dx90-orbit/initial.json
    label: initial.json
  - path: findings/code/ff490-dx90-orbit/long.csv
    label: long.csv
  - path: findings/code/ff490-dx90-orbit/measure.py
    label: measure.py
  - path: findings/code/ff490-dx90-orbit/offsets.csv
    label: offsets.csv
  - path: findings/code/ff490-dx90-orbit/orbit.py
    label: orbit.py
  - path: findings/code/ff490-dx90-orbit/past.csv
    label: past.csv
  - path: findings/code/ff490-dx90-orbit/pixels.csv
    label: pixels.csv
  - path: findings/code/ff490-dx90-orbit/plate.py
    label: plate.py
  - path: findings/code/ff490-dx90-orbit/positions.csv
    label: positions.csv
  - path: findings/code/ff490-dx90-orbit/pred_errors.csv
    label: pred_errors.csv
  - path: findings/code/ff490-dx90-orbit/prediction.json
    label: prediction.json
  - path: findings/code/ff490-dx90-orbit/refs/c4d_130403.tsv
    label: refs/c4d_130403.tsv
  - path: findings/code/ff490-dx90-orbit/refs/c4d_160408.tsv
    label: refs/c4d_160408.tsv
  - path: findings/code/ff490-dx90-orbit/refs/c4d_170301.tsv
    label: refs/c4d_170301.tsv
  - path: findings/code/ff490-dx90-orbit/refs/c4d_170330.tsv
    label: refs/c4d_170330.tsv
  - path: findings/code/ff490-dx90-orbit/refs/c4d_190227.tsv
    label: refs/c4d_190227.tsv
  - path: findings/code/ff490-dx90-orbit/replay.py
    label: replay.py
  - path: findings/code/ff490-dx90-orbit/requirements.txt
    label: requirements.txt
  - path: findings/code/ff490-dx90-orbit/shifts.csv
    label: shifts.csv
  - path: findings/code/ff490-dx90-orbit/sites.txt
    label: sites.txt
credit:
  observed_by: Subaru, Rubin Observatory, CTIO DECam and the Canada–France–Hawaii Telescope
  measured_by: Original MPC contributors, NOIRLab Source Catalog team and Wentao Li for archive remeasurement
  found_by: Wentao Li for the candidate identification and dynamics
data:
  survey: MPC, NSC DR2, DECam, CFHT MegaCam and Gaia
  release: Public data checked 24 December 2026
  usage_rules: Published Rubin measurements only. Public archive subsets from NOIRLab and CADC.
known_check:
  date: '2026-12-24'
  sources:
  - MPC get-obs and MPCORB
  - JPL SBDB alternate designations
  - Skydex index, GitHub PRs and the 61 earlier links in PR 2913
  - arXiv, OpenAlex and Zenodo by designation
  result: MPC still returns 20 and 16 measurements separately. SBDB lists no cross-alias. No prior identification found by these names. Survey IDs and unpublished work could be missed.
reported_to: not yet
---

## Plain-language summary

A faint object seen by Subaru in 2015 may have appeared again under a different name at Rubin in 2026. One orbit predicts where two other telescopes recorded it, including on a night in 2013.

## Introduction

The published arcs of 2015 FF490 and 2026 DX90 cover 66 and 138 days respectively. Both are known objects in the catalog. This proposal concerns their possible identity and its dynamical consequences.

## Methods

Seven of 215 candidate pairs survived an orbital consistency screen. A low residual alone was insufficient because 27 of 36 artificial displacements of the second arc also fitted this pair. I used the Subaru and Rubin data alone to predict separate DECam and CFHT visits, then tested nearby shifted paths and recalibrated the images against Gaia DR3.

## Results

All five DECam catalog positions were within 0.335″ and all ten CFHT positions within 0.232″ of the prediction. In 40 minutes the CFHT source moved 2.51″ against 2.45″ predicted. None of 4,095 translated paths recovered all five DECam nights. Fitting only the selected DECam and CFHT measurements reproduced all 36 Subaru and Rubin positions within 0.568″.

## Discussion

The joint semimajor axis is 36.428 au with a conditional formal uncertainty of 0.001 au. The 4:3 angle oscillated between 131° and 230° over ten million simulated years. The ten perturbed joint solutions and the archive-only solution also librated. The shifted tests are local comparisons and the reverse fit reuses the selection. A new opposition would independently test the identification. The two catalog entries remain separate.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Clarified that both the identification and the resonance interpretation are provisional.
