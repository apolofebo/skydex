---
id: chiminigagua-moon
name: Six Hubble positions favor a 15-day orbital period for Chiminigagua’s moon
short_description: The system appeared 3.15% fainter near a predicted alignment. The cause of the dip remains uncertain.
claim: Six measurements of the known moon of 2013 FY27 favor circular orbit solutions near 15 days. The system appeared 3.15% fainter on December 10, 2025 in a nine-pixel aperture. A disk crossing remains uncertain.
claim_type: recovery
kind: natural-satellite-orbit
uat:
- Trans-Neptunian objects
- Natural satellite dynamics
- Orbit determination
- Astrometry
moving: true
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-26'
viewer: figure
coords:
  ra_deg: 165.2769638841
  dec_deg: -6.549735311278
  epoch_mjd: 61016.87119
identifiers:
- (532037) Chiminigagua
- 2013 FY27
summary_rows:
- label: Candidate periods
  value: 14.854 to 15.016 days
  dim: Six leading circular fits with different tilts and cycle counts
- label: System mass
  value: 3.46 to 3.75 × 10²⁰ kg
  dim: Range of those six best fits, conditional on circular motion
- label: December 10, 2025
  value: 205 to 545 km
  dim: Predicted separation at 03:41 UTC with that visit removed
images:
  cutout: findings/assets/chiminigagua-moon/moon.webp
  cutout_label: Six Hubble views of the known moon, marked in gold. I subtracted the primary’s light and masked the central 84 milliarcseconds. North is up. The dates are unevenly spaced.
  fov_arcsec: 0.68
  crosshair: false
  figure: findings/assets/chiminigagua-moon/passage.webp
  figure_caption: The dimmest visit falls near conjunction. White dots mark fits A through F with that visit removed. Bars span the 16th to 84th percentiles under assumed measurement errors. The gold line marks the illustrative sum of the radii.
credit:
  observed_by: NASA/ESA Hubble Space Telescope programs 15248 and 15460 led by Scott Sheppard and 18133 led by Darin Ragozzine.
  measured_by: Wentao Li, archival reduction and orbit fitting. Sheppard, Fernández and Moullet reported the satellite in 2018.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: HST WFC3/UVIS and JPL Horizons
  release: Public calibrated FLC images from MAST, 2018 to 2026. Observations listed by ESA Hubble Science Archive.
  usage_rules: Public archive data. This package distributes derived measurements and processed cutouts.
known_check:
  date: '2026-12-26'
  sources:
  - Skydex
  - STScI
  - ESA Hubble Science Archive
  - JPL Horizons
  - OpenAlex
  - arXiv
  - Zenodo
  - EPSC-DPS 2019
  result: The satellite was known in 2018. Sheppard and Ragozzine discussed possible mutual events in 2019. Program 18133 specifically sought the orbit. Searches under 2013 FY27 and its number did not establish priority. Crossref access was incomplete.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/chiminigagua-moon/replay.py
  data_inputs: Offline with Python, NumPy, SciPy and pandas. README.md gives the full Hubble and Horizons reduction and conditional uncertainty test.
  files:
  - path: findings/code/chiminigagua-moon/README.md
    label: Methods, limitations and reconstruction instructions
  - path: findings/code/chiminigagua-moon/angles.csv
    label: angles.csv
  - path: findings/code/chiminigagua-moon/apertures.csv
    label: apertures.csv
  - path: findings/code/chiminigagua-moon/binary.py
    label: binary.py
  - path: findings/code/chiminigagua-moon/blind.py
    label: blind.py
  - path: findings/code/chiminigagua-moon/check.csv
    label: check.csv
  - path: findings/code/chiminigagua-moon/checks.py
    label: checks.py
  - path: findings/code/chiminigagua-moon/circular.csv
    label: circular.csv
  - path: findings/code/chiminigagua-moon/coverage.py
    label: coverage.py
  - path: findings/code/chiminigagua-moon/crop.py
    label: crop.py
  - path: findings/code/chiminigagua-moon/exclude.py
    label: exclude.py
  - path: findings/code/chiminigagua-moon/excluded.csv
    label: excluded.csv
  - path: findings/code/chiminigagua-moon/forecasts.csv
    label: forecasts.csv
  - path: findings/code/chiminigagua-moon/full.csv
    label: full.csv
  - path: findings/code/chiminigagua-moon/geometry.csv
    label: geometry.csv
  - path: findings/code/chiminigagua-moon/horizon.py
    label: horizon.py
  - path: findings/code/chiminigagua-moon/light.csv
    label: light.csv
  - path: findings/code/chiminigagua-moon/masked.csv
    label: masked.csv
  - path: findings/code/chiminigagua-moon/masked.py
    label: masked.py
  - path: findings/code/chiminigagua-moon/measure.py
    label: measure.py
  - path: findings/code/chiminigagua-moon/nodip.py
    label: nodip.py
  - path: findings/code/chiminigagua-moon/passage.csv
    label: passage.csv
  - path: findings/code/chiminigagua-moon/passage.py
    label: passage.py
  - path: findings/code/chiminigagua-moon/photometry.py
    label: photometry.py
  - path: findings/code/chiminigagua-moon/plates.py
    label: plates.py
  - path: findings/code/chiminigagua-moon/reduce.py
    label: reduce.py
  - path: findings/code/chiminigagua-moon/replay.py
    label: replay.py
  - path: findings/code/chiminigagua-moon/reserve.csv
    label: reserve.csv
  - path: findings/code/chiminigagua-moon/rotate.csv
    label: rotate.csv
  - path: findings/code/chiminigagua-moon/sensitivity.csv
    label: sensitivity.csv
  - path: findings/code/chiminigagua-moon/shadow.py
    label: shadow.py
  - path: findings/code/chiminigagua-moon/shuffle.csv
    label: shuffle.csv
  - path: findings/code/chiminigagua-moon/stamps.csv
    label: stamps.csv
  - path: findings/code/chiminigagua-moon/stamps.py
    label: stamps.py
  - path: findings/code/chiminigagua-moon/sun.csv
    label: sun.csv
  - path: findings/code/chiminigagua-moon/template.csv
    label: template.csv
  - path: findings/code/chiminigagua-moon/uncertainty.csv
    label: uncertainty.csv
  - path: findings/code/chiminigagua-moon/uncertainty.py
    label: uncertainty.py
  - path: findings/code/chiminigagua-moon/used.csv
    label: used.csv
  - path: findings/code/chiminigagua-moon/variants.csv
    label: variants.csv
  - path: findings/code/chiminigagua-moon/view48.csv
    label: view48.csv
---

## Plain-language summary

Chiminigagua, a possible dwarf planet beyond Neptune, has a small moon. In six Hubble views taken almost eight years apart, the moon appears first on one side, then on the other. The best orbits take about 15 days. On December 10, 2025, when the two objects should have looked nearly lined up, Hubble also recorded less light. We cannot yet tell whether one body blocked part of the other.

## Introduction

[Sheppard, Fernández and Moullet](https://doi.org/10.3847/1538-3881/aae92a) discovered the moon of 2013 FY27. In 2019 [Sheppard and Ragozzine](https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-1537-1.pdf) suggested that we see the orbit nearly edge-on, making crossings possible. [Ragozzine’s team](https://www.stsci.edu/hst/phase2-public/18133.pro) designed five later visits to measure the orbit. A period and orbital size would give the combined mass of two unusually distant bodies.

## Methods

I aligned Hubble images on the brighter object and subtracted its glare using other visits. I selected six peaks after examining the images. Four less certain visits provided weak limits on the separation. I excluded one noisy position. I searched periods from 1.8 to 40 days and fitted circular orbits that account for the changing viewing direction. I kept one exposure from each later visit out of the orbit fit.

I then removed December 10 from both the glare template and orbit constraints and repeated the search. Separately, I measured the total light in all five later visits, comparing each exposure to its counterparts in the three visits where I resolved the moon.

## Results

The six leading fits span 14.854 to 15.016 days. The best gives 14.935 days and a relative orbital radius of 9,931 km. Together these imply a system mass of about 3.5 × 10²⁰ kg. On all three resolved dates in the later series, the predicted location in the reserved exposure was brighter than all 57 comparison points around the same ring, from 40 to 320 degrees away.

Without December 10, the six leading fits predict center separations of 205 to 545 km at 03:41 UTC that day. With similar reflectivity, the estimated radii add to roughly 465 km. Five best fits put the disks in contact or overlapping. All six allow a miss once measurement errors are included.

At a radius of nine pixels, four of five exposures were dimmer than their references. One was much brighter. Keeping all five gives a median deficit of 3.15%. The deficit ranges from 2.16% to 3.20% at radii of five to eleven pixels. It reverses at fourteen pixels, where extra light enters the aperture.

## Discussion

The precise period, mass and orientation remain uncertain. One position depends on a single exposure. Nine of 255 shuffles matched or beat the first stage of the period search. The repetitions use an axis chosen from the real images, so that count cannot establish a discovery probability.

The images do not resolve the start or end of a crossing. Rotation consistent with earlier brightness limits, detector effects or contamination could explain the dip. A continuous brightness record through another close alignment, with comparison stars and measurements of the rotation on neighboring nights, could distinguish these explanations.

## Corrections

2026-12-26 — Distinguished the estimated orbital period from the tentative interpretation of the brightness dip.
