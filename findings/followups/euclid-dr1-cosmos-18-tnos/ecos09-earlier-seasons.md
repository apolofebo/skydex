---
parent: euclid-dr1-cosmos-18-tnos
id: ecos09-earlier-seasons
title: Faint light along the predicted path of ECOS09 in DECam images from 2015–2024
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-26'
summary: Of 71 earlier exposures, 69 contributed to the combined signal on a path chosen for this trans-Neptunian candidate using 2025–26 data. The January–February 2024 signal persists after subtraction of the stationary sky. Individual sightings remain unconfirmed.
evidence:
- label: New images
  value: 71 earlier exposures on 24 nights
- label: Fixed positions
  value: 19 nights contribute positive signal
- label: Shifted controls
  value: 0 of 308 match the combined score
- label: Static sky removed
  value: 3.96 against 0.62 on the original path in early 2024
images:
  cutout: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-earlier-seasons/moving.webp
  cutout_label: DECam stacks aligned on the candidate path. The gold marks stay at the prediction for 26 exposures from 2015–2022, 45 from early 2024 and all 71 combined. Each field spans 12″. North is up and east is left. Masking can leave rings near bright sources.
  crosshair: false
  figure: findings/followups/euclid-dr1-cosmos-18-tnos/assets/ecos09-earlier-seasons/fixed.webp
  figure_caption: Left, a Subaru HSC DR3 color image at the January 7 prediction. The gold circle marks the original path near a fixed source. Right, 45 DECam images aligned on the candidate after removing stationary light separately for each date and filter. Both views span 12 arcseconds. The scores use the local scatter on shifted paths.
reproduce:
  command: python3 -B findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/replay.py
  data_inputs: CTIO DECam InstCal images, Subaru HSC DR3 and Legacy DR10 templates, PS1 warps, Gaia DR3, earlier Euclid and MPC astrometry and DE440s. Offline replay uses Python, NumPy and pandas.
  files:
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/nights.py
    label: Recalculate observing season splits and two foreground exclusions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/nights.csv
    label: Nightly contributions and the number of accepted placements
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/seasons.csv
    label: Individual seasons, season omissions and a test dropping both foreground dates
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/aperture.py
    label: Measure both predictions by simply summing pixels in a circle
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/aperture.csv
    label: Circular aperture at the predictions and each translated position
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/years.csv
    label: Cutting the time series short and dropping one observing year at a time
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/README.md
    label: Scope, release sources, method, limitations and full rebuild instructions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/replay.py
    label: Offline checks of positions, exposure splits, weights, controls and reported results
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/plan.txt
    label: Local note fixing the hypotheses and primary sample before measurement
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/secondary.txt
    label: Stopping note for optional exposures and the reference observations
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/solutions.csv
    label: The two previously published orbital states
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/positions.csv
    label: Prior Euclid and Subaru measurements and observer locations
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/planets.csv
    label: Planetary interpolation points for the previous dynamical model
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/obscodes.txt
    label: MPC observer geometry for CTIO and Haleakalā
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/tracks.csv
    label: Predictions, program IDs, dates and pointing selection for DECam
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/manifest.csv
    label: Exact URLs, pixel hashes and outcomes for available DECam images
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/overlap.csv
    label: Exposure keys used to check for duplication with earlier analyses
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/frames.csv
    label: Reference counts, empirical seeing, registration, noise, weights and date groups
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/bands.csv
    label: Assumed magnitudes and zeropoint shifts for the weighting model
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/offsets.csv
    label: One prediction and 308 translated positions in arcseconds
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/checks.csv
    label: Sample and filter splits, weight choices, translated controls and night draws
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/preference.csv
    label: Direct comparison of candidate and original paths against equal translations
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/omissions.csv
    label: Tests leaving out one night at a time
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/templates.csv
    label: Query coordinates, bands and hashes of deep sky images
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/background.csv
    label: Template response at both predictions in HSC and Legacy images
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/masks.csv
    label: Template screening decisions at each trial position
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/screens.csv
    label: Results for clipping, unbounded averages and position-specific foreground cuts
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/febcontrol.csv
    label: February 2023 reference exposures for the February 2024 sky position
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/patches.csv
    label: Local image measurements for the moving-source subtraction
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/paired.csv
    label: Signal and gain by night, band, path and translated position
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/differences.csv
    label: Subtraction scores before and after removing stationary light
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/contrasts.csv
    label: Paired differences in inferred amplitudes
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/panlist.csv
    label: Public Pan-STARRS1 warp list and path predictions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/pansurvey.csv
    label: MAST URLs, byte ranges, hashes and quality decisions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/panvalues.csv
    label: Pan-STARRS1 measurements on the same set of 309 offsets
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/panchecks.csv
    label: Sensitivity and shifted-path ranks in Pan-STARRS1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/maps.csv
    label: Image arrays for the animation and comparison panel
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/nearest.csv
    label: Closest entries in the MPC distant-object screen
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/rebuild.py
    label: Full reconstruction from the archived telescope images
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/predict.py
    label: Reproject both trajectories to every exposure
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/arc.py
    label: Orbital state and gravitational model
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/psf.py
    label: Gaia registration and empirical star profiles
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/measure.py
    label: DECam detector response maps
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/inspect_flux.py
    label: Projection onto the two fixed paths and translated positions
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/output.py
    label: Serialize the measured signal and foreground masks
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/diagnostics.py
    label: Scoring, date shuffles, paired checks and stability tests
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/paired_rank.py
    label: Compare the two trajectories under paired translations
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/background.py
    label: Static light using Subaru and Legacy Surveys templates
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/screens.py
    label: Position-dependent masks and clipping sensitivity
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/paired.py
    label: Project out the stationary sky in each band and observing field
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/panscan.py
    label: Read selected rows of compressed Pan-STARRS1 warp products
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/panflux.py
    label: Register and measure the Pan-STARRS1 subset
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/known.py
    label: Propagate nominal MPC distant-object orbits for an identity check
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/maps.py
    label: Form the aligned maps and render the independent static field
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/art.py
    label: Draw the animation and Subaru comparison from the supplied maps
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/gaia0.csv
    label: Gaia DR3 reference stars by field, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/gaia1.csv
    label: Gaia DR3 reference stars by field, part 2
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/gaia2.csv
    label: Gaia DR3 reference stars by field, part 3
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/nom0.csv
    label: Original path and controls, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/nom1.csv
    label: Original path and controls, part 2
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/alt0.csv
    label: Candidate path and controls, part 1
  - path: findings/followups/euclid-dr1-cosmos-18-tnos/code/ecos09-earlier-seasons/alt1.csv
    label: Candidate path and controls, part 2
---

A path selected using 2025–26 images predicts faint light in January and February 2024, months before Euclid recorded ECOS09. A separate stack from 2015–22 also shows a signal. **None of the 71 earlier images helped choose that path.**

[David Jiménez Alba](https://doi.org/10.5281/zenodo.25100526) identified ECOS09 in Euclid images from November 2024. A [possible link to Subaru in 2016](https://skydex.org/euclid-dr1-cosmos-18-tnos/followups/ecos09-subaru-2016) gave an initial orbit. An [earlier DECam study](https://skydex.org/euclid-dr1-cosmos-18-tnos/followups/ecos09-decam-season) tried 313 paths consistent with the measurement uncertainties. Here I kept both the original and selected trajectories fixed.

## Testing the prediction

I measured light at each predicted position in images from the Blanco telescope in Chile. Scores compare that light with the scatter on 308 paths shifted by a few arcseconds. I masked two extreme responses at the candidate position, leaving 69 contributing images.

| DECam images | Original | Candidate | Positive nights on candidate |
|---|---:|---:|---:|
| 26 from 2015–22 | −0.14 | 3.86 | 13 of 18 |
| 45 from January–February 2024 | 1.22 | 3.68 | 6 of 6 |
| All 71 | 0.73 | 5.37 | 19 of 24 |

The candidate ranked first in both groups and in the combined test. None of 20,000 trials that shifted the position independently each night reached the combined score. Simply summing light inside a circle gave 4.19 against 1.48. Removing any single observing year left the candidate ahead of all 308 shifted paths under both methods. The ten earliest images, through 2018, give only weak evidence on their own.

## Could a background source explain it?

In the early 2024 stack the strongest patch lies 3.5″ east of the prediction. Deep Subaru images show unrelated light near the original January 7 path and near the candidate on February 6. Dropping both nights leaves a score of 4.60 in the other 50 images combined.

I also compared all 45 early 2024 images with observations of the same fields in the same filters on other dates, including 45 reference images from February 2023.

After subtracting the stationary sky, **the strongest response lies 0.25″ from the candidate prediction**. The score at the fixed prediction is 3.96, against 0.62 on the original. Two shifted paths reach the candidate score. On January 7 alone the original path still scores higher.

## What remains uncertain

Eight shallow Pan-STARRS images and nine short December 2026 exposures give no support. Completely removing clipping and outlier rejection lowers the combined score to 1.99. Nearby controls overlap, and the earlier search tested many paths. These local scores cannot establish a discovery probability.

The evidence supports the proposed path. No individual image supplies reliable astrometry. The Subaru association remains provisional, and [other searches](https://doi.org/10.5281/zenodo.25136357) overlap the parent sample. I cannot establish priority.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

**26 December 2026.** The animation now fills the frame with the two time intervals and their combined stack. The measurements and conclusions are unchanged.

**26 December 2026.** Distinguished the number of images tested from the number contributing to the combined measurement.
