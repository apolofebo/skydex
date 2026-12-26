---
parent: decam-four-bright-tnos
id: dc93-neptune
title: Six earlier positions put 2026 DC93 in a possible 4:1 resonance with Neptune
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Adding six proposed DECam positions to 16 Rubin measurements changes how reliably 2026 DC93 keeps time with Neptune. In a million-year test the angle stayed bounded in 64 of 64 perturbed fits, up from 12 of 64 with Rubin alone.
evidence:
- label: Length of the record
  value: 145 days with Rubin and a proposed 11.29 years together
- label: Orbital size
  value: 75.562 au in the joint fit
- label: Testing the two earliest dates
  value: Removing 2015 and 2016 together preserves the 4:1 result
images:
  cutout: findings/followups/decam-four-bright-tnos/assets/dc93-neptune/fields.webp
  cutout_label: Six DECam fields from the original study. The ring marks the prediction made without each date. These are different 10.8″ fields. North is up and east is left. Colors show smoothed brightness.
  crosshair: false
  figure: findings/followups/decam-four-bright-tnos/assets/dc93-neptune/resonance.webp
  figure_caption: The yellow angle passes through every direction. The teal angle reverses before completing a turn. Each dot below summarizes a fit with small changes to the measured positions.
reproduce:
  command: python3 -B findings/followups/decam-four-bright-tnos/code/dc93-neptune/replay.py
  data_inputs: Bundled observations and simulation summaries. Use Python, NumPy and pandas for checks. Full integration instructions and dependencies are in README.md.
  files:
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/arc.csv
    label: arc.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/bench.csv
    label: bench.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/catalog.csv
    label: catalog.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/DE440.csv
    label: DE440.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/fields.csv
    label: fields.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/knots0.csv
    label: knots0.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/knots1.csv
    label: knots1.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/knots2.csv
    label: knots2.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/engine.cpp
    label: engine.cpp
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/seed.py
    label: seed.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/dynamics.py
    label: dynamics.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/sim.py
    label: sim.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/independent.py
    label: independent.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/alternate.py
    label: alternate.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/draws.py
    label: draws.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/render.py
    label: render.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/extend.py
    label: extend.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/README.md
    label: README.md
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/replay.py
    label: replay.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/verify_sources.py
    label: verify_sources.py
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/protocol.txt
    label: protocol.txt
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/integrators.csv
    label: integrators.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/prior/2025MB349_MPC.txt
    label: 2025MB349_MPC.txt
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/prior/2025NY190_MPC.txt
    label: 2025NY190_MPC.txt
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/prior/2026DC93_MPC.txt
    label: 2026DC93_MPC.txt
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/prior/2026HT28_MPC.txt
    label: 2026HT28_MPC.txt
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/series_0.25_0_1000000.csv
    label: series_0.25_0_1000000.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/series_0.5_0_1000000.csv
    label: series_0.5_0_1000000.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/series_0.5_16_1000000.csv
    label: series_0.5_16_1000000.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/series_0.5_2_10000000.csv
    label: series_0.5_2_10000000.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/series_0.5_3_1000000.csv
    label: series_0.5_3_1000000.csv
  - path: findings/followups/decam-four-bright-tnos/code/dc93-neptune/series_0.5_64_500000.csv
    label: series_0.5_64_500000.csv
---

## Why six positions matter

Neptune appears to circle the Sun four times while 2026 DC93 goes around once. A near-integer ratio alone can be misleading. I tested whether the angle describing this rhythm rocks back and forth or passes through every direction.

The [Minor Planet Center](https://data.minorplanetcenter.net/api/get-obs) lists 16 Rubin measurements spanning 145 days. My fit to those positions alone gives a circulating angle. Adding the six earlier candidate positions from the original study gives a bounded angle. The DECam data alone give the same behavior, as does removing the 2015 and 2016 dates together from the combined fit.

## How sensitive is that result?

I added simulated errors of 0.13 arcsecond per coordinate and refitted the orbit 64 times, using the same Rubin perturbations in both tests. Across half a million years each way, the angle stayed within one turn in 12 fits using Rubin alone and all 64 using both surveys. These counts measure sensitivity under one error model.

I tested all four original objects. The table gives the total angle range for each combined orbit over ten million simulated years in each direction.

| Object | Neptune orbits per object orbit | Angle range |
| --- | --- | --- |
| 2026 DC93 | 4:1 | 321° |
| 2025 MB349 | 2:1 | 301° |
| 2025 NY190 | 2:1 | 114° |
| 2026 HT28 | 8:3 | More than 1,800 turns |

Two additional orbits for each body, displaced by three formal standard deviations in orbital size, gave the same bounded or circulating classification. The shorter tests recovered Pluto and two known 2:1 objects. All eight controls displaced by two astronomical units circulated. Two numerical integrators agreed to within 0.016° over 100,000 years for all four DC93 fits.

## What remains open

This test reuses the original astrometry. A wrong association or shared position error could change the conclusion. The simulation tests one angle per object and cannot establish indefinite stability. An independent position on the early DC93 path would be especially valuable.

Based on the original study by Wentao Li, Samir Mohammad and Mithil Salunkhe. Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
