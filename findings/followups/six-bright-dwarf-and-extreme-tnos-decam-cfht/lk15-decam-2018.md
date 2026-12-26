---
parent: six-bright-dwarf-and-extreme-tnos-decam-cfht
id: lk15-decam-2018
title: Seven earlier nights could extend the observation arc of 2025 LK15 to 7.96 years
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-24'
summary: Twelve candidate DECam positions from 2018–2021 could extend this trans-Neptunian object’s original 4.02-year arc. When each earlier night is omitted in turn, the largest prediction error is 0.221″.
evidence:
- label: Time span
  value: 4.02 years with the published 2022 positions and 7.96 years including the earlier images.
- label: Prediction check
  value: After adding 2018, the four 2019–21 positions lie within 0.099″.
- label: Local controls
  value: No shifted track among 1,023 reached the same seven-night score.
images:
  cutout: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/assets/lk15-decam-2018/motion.webp
  crosshair: false
  cutout_label: DECam, 23 July 2018. Circles mark predictions from Rubin and two 2022 positions.
  fov_arcsec: 32
  figure: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/assets/lk15-decam-2018/evidence.webp
  figure_caption: Three Gaia-registered exposures of the same field. North is up and east is left.
reproduce:
  command: python3 findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/replay.py
  data_inputs: MPC OBS80, JPL DE440s, Gaia DR3 and NOIRLab DECam images indexed in decam.csv. Two 2022 DECam positions from the parent finding.
  files:
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/2025LK15-measure.csv
    label: 2025LK15-measure.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/2025LK15.mpc
    label: 2025LK15.mpc
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/README.md
    label: README.md
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/controls.csv
    label: controls.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/decam.csv
    label: decam.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/initial.json
    label: initial.json
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/lk-later.csv
    label: lk-later.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/lkhold.csv
    label: lkhold.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/lknights.csv
    label: lknights.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/lkstats.csv
    label: lkstats.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/measure.py
    label: measure.py
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/orbit.py
    label: orbit.py
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/prediction.json
    label: prediction.json
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/published.csv
    label: published.csv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_180721.tsv
    label: refs/c4d_180721.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_180722.tsv
    label: refs/c4d_180722.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_180723.tsv
    label: refs/c4d_180723.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_180724.tsv
    label: refs/c4d_180724.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_190517.tsv
    label: refs/c4d_190517.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_210401.tsv
    label: refs/c4d_210401.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_210426.tsv
    label: refs/c4d_210426.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_220629.tsv
    label: refs/c4d_220629.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_220729.tsv
    label: refs/c4d_220729.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/refs/c4d_220916.tsv
    label: refs/c4d_220916.tsv
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/replay.py
    label: replay.py
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/requirements.txt
    label: requirements.txt
  - path: findings/followups/six-bright-dwarf-and-extreme-tnos-decam-cfht/code/lk15-decam-2018/sites.txt
    label: sites.txt
---

## Earlier observations of 2025 LK15

Nikhil Vinay Sharma reported two 2022 DECam positions in the original finding. The published Rubin arc is recorded in [MPEC 2026-Y42](https://doi.org/10.48377/mpec/2026-y42). I used them with 13 published Rubin positions to predict where 2025 LK15 would have appeared in earlier images. Both 2022 measurements served as positive controls and are excluded from the twelve candidate precoveries.

## Measurements

Twelve images from July 2018, May 2019 and April 2021 passed the centroid, width, signal and Gaia registration cuts. Two other images failed, one in 2018 and one in 2022. An older 2014 prediction fell beyond the detector edge. The mean clipped response across the seven earlier nights was 5.47, compared with 1.79 for the strongest of 1,023 local translations. Those translations overlap, so this is a local diagnostic.

## Orbit test

The combined 27 positions give a semimajor axis of 43.710 au and a perihelion distance of 38.727 au. The largest miss when fitting without each new night in turn was 0.221″. The formal perihelion uncertainty fell from 0.00369 to 0.00125 au under the same weighting assumptions. That comparison depends on the assumed per-coordinate errors. The earlier arc provides no direct diameter measurement or determination of dwarf planet status.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Made the proposed extension conditional and specified the observation spans.
