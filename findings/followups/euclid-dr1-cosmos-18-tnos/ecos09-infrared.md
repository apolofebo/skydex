---
parent: euclid-dr1-cosmos-18-tnos
id: ecos09-infrared
title: Euclid finds infrared light along the path of trans-Neptunian candidate ECOS09
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Across 13 Euclid visits, the predicted path of ECOS09 gives a stronger infrared signal than all 1,572 shifted tracks in each of three bands. The ground-based evidence remains inconclusive.
evidence:
- label: Infrared images
  value: 39 NISP images across 13 visits
- label: Positive flux
  value: 34 of 39 images in a 0.30″ aperture
- label: Aperture check
  value: 8.10 times local scatter at 0.30″ and 4.79 at 0.60″
- label: Independent ground check
  value: 102 usable DECam exposures on 18 nights
images:
  cutout: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-infrared/vis.webp
  cutout_label: Three Euclid VIS images from November 22–23, 2024, registered on the same sky. The gold marks follow the prediction. The bright source on the left stays fixed. Credit ESA/Euclid/Euclid Consortium/NASA.
  crosshair: false
  figure: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-infrared/signal.webp
  figure_caption: Median aperture flux on shifted paths in Euclid NISP Y, J and H. The center uses the orbit prediction in each image. Bars show how the combined response changes with aperture radius. These ratios use local scatter and have no formal probability interpretation.
reproduce:
  command: python3 -B findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/replay.py
  data_inputs: Euclid DR1 Foundation COSMOS VIS and NISP images, Subaru and Euclid astrometry, CTIO DECam InstCal images and Gaia DR3. Offline replay uses Python, NumPy and pandas.
  files:
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/README.md
    label: Methods, source credits, sensitivity tests and limitations
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/replay.py
    label: Offline replay of all apertures and ground controls
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/summary.csv
    label: All 100 aperture, filter, split and omission tests
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/omissions.csv
    label: Fully rebuilt reference images after removing each visit
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/nirm.csv
    label: NISP image manifest, positions, times, hashes and diagnostics
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/vis-measures.csv
    label: VIS image manifest, hashes, coverage and local measurements
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/nisp-ephemeris.csv
    label: Predictions at the 22 published VIS epochs
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/extra.csv
    label: Additional predicted VIS epochs including 4948
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/nisp.py
    label: Retrieve NISP science pixels by public byte ranges
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/vis.py
    label: Retrieve visible-light science pixels by public byte ranges
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/nanalysis.py
    label: Register infrared images and subtract stationary sky
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/visual.py
    label: Register and measure the VIS images
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/fetch.py
    label: Full reconstruction from IRSA or NOIRLab
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/publish_data.py
    label: Rebuild the same grid of aperture measurements
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/drop.py
    label: Exclude entire visits from sources and reference skies
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/art.py
    label: Render the telescope animation and signal maps
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/framepos.py
    label: Propagate the orbit to Euclid and estimate rates
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/eph.py
    label: Observer geometry and orbit propagation
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/arc.py
    label: Original eight-planet orbit functions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/positions.csv
    label: Euclid and Subaru astrometry and observer vectors
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/fits.csv
    label: Original orbit solutions and sensitivity variants
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/planets.csv
    label: Planetary interpolation table for the original fit
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/covariance.csv
    label: Conditional covariance of the nominal orbit
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/obscodes.txt
    label: MPC observatory positions including W84
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/stars.csv
    label: Gaia DR3 reference stars for DECam
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/w84-files.csv
    label: DECam exposure list, exclusions, weights and hashes
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/measure.py
    label: Measure the DECam signal at fixed coordinates
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/psf.py
    label: Register DECam to Gaia and estimate the stellar image profile
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/ap30.csv
    label: Infrared flux grid for radius 0.30 arcsec
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/ap45.csv
    label: Infrared flux grid for radius 0.45 arcsec
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/ap60.csv
    label: Infrared flux grid for radius 0.60 arcsec
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/ap75.csv
    label: Infrared flux grid for radius 0.75 arcsec
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/ap90.csv
    label: Infrared flux grid for radius 0.90 arcsec
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/w84-20240.csv
    label: DECam track responses for 2024, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/w84-20241.csv
    label: DECam track responses for 2024, part 2
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/w84-jan0.csv
    label: DECam track responses for January 2025
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-infrared/w84-late0.csv
    label: DECam track responses for late 2025
---

David Jiménez Alba found ECOS09 in visible light. I tested a prediction from [the proposed link to the 2016 Subaru track H364715](https://skydex.org/euclid-dr1-cosmos-18-tnos/followups/ecos09-subaru-2016) against a different camera on Euclid. Its infrared measurements played no part in the orbit fit.

## Light on the predicted path

In each infrared image, I subtracted the stationary sky using nearby visits in the same filter. I then measured the light at the predicted position and repeated the calculation after shifting the entire path by 2–7 arcseconds. The center stayed fixed throughout.

In a 0.30″ radius, **34 of 39 measurements were positive**. The median response was 0.139 µJy inside that aperture. In each of Y, J and H the predicted path outscored every one of the 1,572 comparison paths. The brightest point on the combined grid fell at the prediction. Alternate visits gave responses of 5.15 and 6.99 times local scatter. Rebuilding the reference skies after removing each visit in turn gave a range of 7.06–8.18.

## How much depends on the aperture?

I started with a 0.60″ radius, then tried five sizes. The smaller 0.30″ aperture gave the strongest contrast. The score divides the excess by the scaled median absolute deviation across shifted tracks.

| Radius | Signal relative to scatter | Controls at least as high |
|---|---:|---:|
| 0.30″ | 8.10 | 0 |
| 0.45″ | 6.52 | 0 |
| 0.60″ | 4.79 | 0 |
| 0.75″ | 3.41 | 0 |
| 0.90″ | 2.28 | 14 |

The control positions overlap, the visits share reference images and I inspected multiple apertures. The ratios therefore cannot be interpreted as Gaussian detection significances. Bright residuals, detector gaps and motion during a visit also complicate any inference about the object's color.

## What this adds

The infrared camera independently supports a moving source on the optical track in November 2024. Both instruments shared the spacecraft and observing season. I recovered signal in the 22 published VIS frames and found partial coverage in additional frames, which I excluded from astrometry.

A separate check with DECam in Chile gave a weak positive result in 71 images from November–December 2024. Twenty-one of 1,608 controls scored at least as highly. Ten usable January 2025 images and 21 in late 2025 gave weaker results. Those data leave the 2016 association open. No third season, longer arc or new object is claimed.

Credit for the original discovery belongs to [David Jiménez Alba](https://doi.org/10.5281/zenodo.25100526). The analysis uses ESA/Euclid/Euclid Consortium/NASA data via IRSA and CTIO DECam images via NSF NOIRLab. Full acknowledgments and data checks are in the README.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Specified the object class and the signal measured at the predicted positions.
