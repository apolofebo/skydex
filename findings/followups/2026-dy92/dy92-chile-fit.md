---
parent: 2026-dy92
id: dy92-chile-fit
title: A DECam orbit fit predicts 17 Subaru positions of 2026 DY92
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Five DECam positions from 2014–2024 predict where Subaru saw this trans-Neptunian object in 2026 with a radial RMS error of 0.092″. Subaru data guided the image search. The orbit fit used only DECam positions.
evidence:
  - label: Earlier Subaru checks
    value: 0.415″ RMS in 2016 and 0.205″ in 2019
  - label: March 2014 and March 2022
    value: One position from 16 images and one from four
  - label: Sensitivity of the 2026 prediction
    value: 0.565″ RMS shift in 256 refits with 0.20″ errors
images:
  cutout: findings/followups/2026-dy92/assets/dy92-chile-fit/motion.webp
  cutout_label: Four 600-second DECam exposures of the same sky on 8 March 2022. Each upper panel spans 7.6″. The left marks follow the expected track. The right marks stay on a Gaia star shown at a different brightness scale. Below, teal and orange show positive and negative responses after removing the fixed sky.
  crosshair: false
  figure: findings/followups/2026-dy92/assets/dy92-chile-fit/forecast.webp
  figure_caption: Top, combined DECam signals after removing the fixed sky, with crosses marking predictions from a separate fit to later dates. Bottom, the distance between each Subaru measurement and the orbit fitted to the Chilean positions. Dots are staggered vertically for readability.
reproduce:
  command: python3 -B findings/followups/2026-dy92/code/dy92-chile-fit/replay.py
  data_inputs: Bundled measurements, score maps and orbit geometry. Python with NumPy, pandas, SciPy and a C++17 compiler. See README.md for the full image rebuild.
  files:
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/DE440.csv
      label: DE440.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/README.md
      label: README.md
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/benchmark.csv
      label: benchmark.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/benchmark_pixels.csv
      label: benchmark_pixels.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/broad.py
      label: broad.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/camera.csv
      label: camera.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/camera.py
      label: camera.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/camera_vr.csv
      label: camera_vr.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/compact.py
      label: compact.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/comparisons.csv
      label: comparisons.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/controls.csv
      label: controls.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/current_jpl.json
      label: current_jpl.json
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/current_mpc.json
      label: current_mpc.json
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/direct.csv
      label: direct.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/direct_psf.csv
      label: direct_psf.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/dropfields.csv
      label: dropfields.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/elements.csv
      label: elements.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/engine.cpp
      label: engine.cpp
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/fits.csv
      label: fits.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/fitting.py
      label: fitting.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/fixedstar.py
      label: fixedstar.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/frames22.csv
      label: frames22.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/g0.csv
      label: g0.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/g1.csv
      label: g1.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/g2.csv
      label: g2.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/g3.csv
      label: g3.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/geometry.py
      label: geometry.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/images.csv
      label: images.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/images_vr.csv
      label: images_vr.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/injection.py
      label: injection.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/injections.csv
      label: injections.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/input.csv
      label: input.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/joint17.csv
      label: joint17.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/joint22.csv
      label: joint22.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/joint25.csv
      label: joint25.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/kernels.csv
      label: kernels.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/measures.csv
      label: measures.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/motion.py
      label: motion.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/motion22.csv
      label: motion22.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/obscodes.txt
      label: obscodes.txt
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/observations.csv
      label: observations.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/orbit.py
      label: orbit.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/patches.csv
      label: patches.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/peaks.csv
      label: peaks.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/perturbations.csv
      label: perturbations.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/planets0.csv
      label: planets0.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/planets1.csv
      label: planets1.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/poster.py
      label: poster.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/predictions.csv
      label: predictions.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/predictions.py
      label: predictions.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/raw0.csv
      label: raw0.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/raw1.csv
      label: raw1.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/raw2.csv
      label: raw2.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/rebuild.py
      label: rebuild.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/reduction_vr.csv
      label: reduction_vr.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_140301.tsv
      label: refs/c4d_140301.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_140302.tsv
      label: refs/c4d_140302.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_140303.tsv
      label: refs/c4d_140303.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_140304.tsv
      label: refs/c4d_140304.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_140305.tsv
      label: refs/c4d_140305.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_140429.tsv
      label: refs/c4d_140429.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_170323.tsv
      label: refs/c4d_170323.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_170324.tsv
      label: refs/c4d_170324.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_220302.tsv
      label: refs/c4d_220302.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_220308.tsv
      label: refs/c4d_220308.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_240318.tsv
      label: refs/c4d_240318.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/refs/c4d_240319.tsv
      label: refs/c4d_240319.tsv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/remove.py
      label: remove.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/remove14.csv
      label: remove14.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/remove14.py
      label: remove14.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/remove14_fields.csv
      label: remove14_fields.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/remove14_weights.csv
      label: remove14_weights.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/remove22.csv
      label: remove22.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/replay.py
      label: replay.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/seed.py
      label: seed.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/stacks.py
      label: stacks.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/stars.csv
      label: stars.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/stars_vr.csv
      label: stars_vr.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/starts.csv
      label: starts.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/states.json
      label: states.json
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/trail.csv
      label: trail.csv
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/trail.py
      label: trail.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/uncertainty.py
      label: uncertainty.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/velocity.py
      label: velocity.py
    - path: findings/followups/2026-dy92/code/dy92-chile-fit/vr.py
      label: vr.py
---

Can the photographs from Chile recover the path that Subaru saw from Hawaiʻi? I fitted an orbit to five measurements from the Dark Energy Camera on the Blanco 4 m telescope. Two come from combining faint signals in 2014 and 2022. The other three are the isolated positions from 2017 and 2024 in the [earlier analysis](https://github.com/macrogrants/skydex/blob/main/findings/followups/2026-dy92/dy92-decam-2014.md).

## A test across two telescopes

I left every Subaru measurement out of the orbit fit. The resulting path passes within 0.17 arcsecond of each of the 17 published 2026 positions. Those measurements span three nights. The earlier proposed Subaru groups agree less closely.

| Subaru observations withheld | Positions | Radial RMS error |
| --- | ---: | ---: |
| March 2016 | 5 | 0.415″ |
| February 2019 | 3 | 0.205″ |
| February to April 2026 | 17 | 0.092″ |

The original Subaru solution guided the choice of images, neighborhoods and motion to test. The measurements come from a separate telescope, but the selection is shared. To check that the fit was free to move away from the catalog orbit, I repeated it from 24 starting guesses built from Chilean directions alone. All reached the same prediction.

I also dropped the 2024 measurement, so the last images in the fit came from 2022. That orbit missed the 2024 position by 0.110″ and the 2026 observations by 0.163″ RMS.

## Finding the moving light

For March 2014 I aligned the fields with Gaia stars, measured the shape of starlight in each exposure and subtracted the stationary sky. Sixteen of the 17 exposures had suitable comparisons. Their combined peak lies 0.081″ from the prediction based on 2017, 2024 and 2026 alone. All 16 responses at that prediction are positive. None of 32,768 displaced paths matched the median. Bright residuals matter. With an unclipped weighted average, 113 paths scored at least as high.

On 8 March 2022 I recovered a fourth exposure too close to a detector edge for the earlier search. Over 31 minutes the fitted motion spans 2.10″, compared with 1.74″ expected. The nearby reference star stays within 0.016″ of its Gaia position. Six of 103 comparison fields contain stronger peaks somewhere. After removing one exposure at a time, the target field has the strongest surviving peak. The trials overlap, so these ranks do not give a false-alarm probability.

I excluded two other sequences. Five short exposures in April 2014 gave too little apparent motion to separate the candidate from a fixed source. The 2 March 2022 field has a bright contaminant nearby.

## How much precision is justified?

Omitting one March 2014 night or one March 2022 exposure at a time gives 2026 errors of 0.102–0.183″. Adding random errors of 0.20″ per coordinate to the five Chilean positions in 256 refits moved the forecast by 0.565″ RMS. The observed agreement of 0.092″ is unusually close for that error model.

This supports a possible 12.14-year record. The [JPL listing](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20DY92) still spans 60 days. I have treated each combined signal as a single constraint. No official orbit change or discovery priority is claimed.

DECam images from NOIRLab, Gaia DR3 via VizieR and Subaru observations via the Minor Planet Center. Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Specified which telescope supplied the fitted positions and which supplied the prediction test.
