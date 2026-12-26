---
id: rr245-companion-test
name: Hubble constrains bright moons around the dwarf planet candidate 2015 RR245
short_description: Two visits disfavor a bright moon with a nearly circular orbit and a period of 55–85 days under the tested assumptions.
claim: Neither Hubble visit shows a companion consistently in both filters around 2015 RR245. This disfavors a bright companion on a 55–85 day orbit for eccentricity ≤0.15 and total mass 0.6–3 × 10²⁰ kg, conditional on the tested contrasts and image sensitivity.
claim_type: null-result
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
  ra_deg: 7.372337579186
  dec_deg: 6.337115828412
  epoch_mjd: 59149.4091693
identifiers:
- (523794) 2015 RR245
- OSSOS o5s68
summary_rows:
- label: Hubble observations
  value: 12 exposures on two dates
  dim: Both visits used the same two filters
- label: Predicted separation
  value: 0.12 to 0.80 arcsec
  dim: At least once for every orientation in the tested orbit range
- label: Recovery test
  value: 2,048 of 2,048
  dim: Simulated orbits with a companion 1.75 magnitudes fainter
images:
  cutout: findings/assets/rr245-companion-test/hubble.webp
  cutout_label: Hubble shows RR245 at left and the comparison pair Varda and Ilmarë at right. The ring marks Varda’s known moon. Each visit alternates with residuals shared by both filters after opposite-side subtraction. Each field spans 0.8″ × 1.2″. North is up and east is left.
  fov_arcsec: 0.8
  crosshair: false
  figure: findings/assets/rr245-companion-test/geometry.webp
  figure_caption: The upper curves illustrate how close a moon could appear at both visits for different eccentricities e. The shaded region starts at 0.12 arcsec. Below, each point shows the recovered signal of a simulated moon in one Hubble visit. The orbit tests reuse the same backgrounds.
credit:
  observed_by: NASA/ESA Hubble Space Telescope programs 16167 led by Wesley Fraser and 12237 led by Will Grundy.
  measured_by: Wentao Li, Samir Mohammad and Mithil Salunkhe. OSSOS and Noyelles et al. reported the proposed companion. Fraser’s team designed the Hubble test. Grundy et al. published the comparison position.
  found_by: Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Hubble WFC3/UVIS and NASA JPL Horizons
  release: Public STScI calibrated FLC images and empirical point spread functions. JPL Horizons vectors for Hubble and Earth.
  usage_rules: The package includes processed image samples, numerical products and attributed literature values.
known_check:
  date: '2026-12-26'
  sources:
  - Skydex
  - Minor Planet Center
  - Johnston’s Archive
  - ESA Hubble Science Archive
  - MAST
  - STScI
  - JPL Horizons
  - EPSC-DPS 2019
  - arXiv
  - OpenAlex
  - Crossref
  - Zenodo
  - DataCite
  result: The binary proposal and observing strategy are prior work. A nearby Skydex entry concerns an unrelated quasar 33.94 arcminutes away. Searches under RR245, 523794 and o5s68 did not establish priority for these quantitative limits. We could not independently reduce the original CFHT images. Publication and fixed-source searches had gaps documented in the README.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/rr245-companion-test/replay.py
  data_inputs: Offline with Python, NumPy, pandas and SciPy. Add --full to repeat the injection and future cadence tests. The README gives archive and figure instructions.
  files:
  - path: findings/code/rr245-companion-test/README.md
    label: Data, methods and prior work
  - path: findings/code/rr245-companion-test/archive.py
    label: archive.py
  - path: findings/code/rr245-companion-test/audit.py
    label: audit.py
  - path: findings/code/rr245-companion-test/bad.csv
    label: Varda quality maps
  - path: findings/code/rr245-companion-test/blindspots.py
    label: blindspots.py
  - path: findings/code/rr245-companion-test/comparison.csv
    label: Varda and Ilmarë pixels
  - path: findings/code/rr245-companion-test/control.py
    label: control.py
  - path: findings/code/rr245-companion-test/detection.py
    label: detection.py
  - path: findings/code/rr245-companion-test/examples.csv
    label: Example separation curves
  - path: findings/code/rr245-companion-test/exposures.csv
    label: 2015 RR245 image manifest and hashes
  - path: findings/code/rr245-companion-test/fits.csv
    label: Primary source fits
  - path: findings/code/rr245-companion-test/flags.csv
    label: 2015 RR245 data quality maps
  - path: findings/code/rr245-companion-test/followup.py
    label: followup.py
  - path: findings/code/rr245-companion-test/future.csv
    label: Geocentric JPL vectors for October 2027
  - path: findings/code/rr245-companion-test/geometry.md
    label: Derivation of the geometric limits and blind spots
  - path: findings/code/rr245-companion-test/geometry.py
    label: geometry.py
  - path: findings/code/rr245-companion-test/hidden.csv
    label: Two orbits that evade the 2020 test
  - path: findings/code/rr245-companion-test/horizons.csv
    label: JPL Hubble sight lines
  - path: findings/code/rr245-companion-test/horizons.py
    label: horizons.py
  - path: findings/code/rr245-companion-test/inject.py
    label: inject.py
  - path: findings/code/rr245-companion-test/inject1.csv
    label: First visit injections
  - path: findings/code/rr245-companion-test/inject2.csv
    label: Second visit injections
  - path: findings/code/rr245-companion-test/library.csv
    label: STScI calibration hashes
  - path: findings/code/rr245-companion-test/limits.csv
    label: Bounds in 900 period and eccentricity cells
  - path: findings/code/rr245-companion-test/masses.csv
    label: Illustrative size and mass conversions
  - path: findings/code/rr245-companion-test/maxima.csv
    label: Contributions at single-filter and joint peaks
  - path: findings/code/rr245-companion-test/orbits.csv
    label: 2,048 simulated physical orbits
  - path: findings/code/rr245-companion-test/physical.py
    label: physical.py
  - path: findings/code/rr245-companion-test/plates.py
    label: plates.py
  - path: findings/code/rr245-companion-test/positive.csv
    label: Comparison binary recoveries
  - path: findings/code/rr245-companion-test/proposed.csv
    label: Projected limits for four future visits
  - path: findings/code/rr245-companion-test/psf.csv
    label: Interpolated Hubble image profiles
  - path: findings/code/rr245-companion-test/radial.csv
    label: radial.csv
  - path: findings/code/rr245-companion-test/ranges.csv
    label: Alternative orbit bounds
  - path: findings/code/rr245-companion-test/recovery.csv
    label: Recovery fractions by contrast and distance
  - path: findings/code/rr245-companion-test/replay.py
    label: replay.py
  - path: findings/code/rr245-companion-test/scene.py
    label: scene.py
  - path: findings/code/rr245-companion-test/search.csv
    label: Measured peak scores
  - path: findings/code/rr245-companion-test/starflags.csv
    label: Field source data quality flags
  - path: findings/code/rr245-companion-test/starpos.csv
    label: Field source detector positions
  - path: findings/code/rr245-companion-test/stars.csv
    label: Field source light profiles
  - path: findings/code/rr245-companion-test/varda.csv
    label: Varda observation manifest and hashes
  - path: findings/code/rr245-companion-test/visit1.csv
    label: October 27 image samples
  - path: findings/code/rr245-companion-test/visit2.csv
    label: November 10 image samples
---

## Plain-language summary

Two images from the ground suggested that [2015 RR245](https://doi.org/10.3847/0004-6256/152/6/212), a dwarf planet candidate beyond Neptune, might be a pair of large bodies. Hubble saw no clear second body, even though a bright companion on a nearly circular two-month orbit should have separated from the primary in at least one visit.

## Introduction

[Noyelles and colleagues](https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-601-1.pdf) listed 2015 RR245 among binary systems from the Outer Solar System Origins Survey. [Wesley Fraser’s team](https://www.stsci.edu/hst/phase2-public/16167.pro) requested Hubble visits about a quarter of an estimated orbit apart to test a possible example of a rare large binary with two comparably bright members.

## Methods

We examined all 12 exposures from October 27 and November 10, 2020. We subtracted the light at the opposite point around the primary and required a signal in two of three exposures in each filter. We then calculated how close two orbiting bodies could appear on both dates and inserted artificial companions into the images, using the contrast listed in [Johnston’s Archive](https://www.johnstonsarchive.net/astro/astmoons/am-523794.html) as a guide.

## Results

The strongest shared signals reached 3.1% and 2.7% of the central peak, below our 8% threshold. The same test recovered [Varda’s moon Ilmarë](https://arxiv.org/abs/1505.00510) within 0.008 arcsec of its published position and found all 4,104 test sources between 0.12 and 0.80 arcsec at contrasts of 0.85, 1.30 and 1.75 magnitudes. For periods of 55–85 days, eccentricities up to 0.15 and combined masses of 0.6–3 × 10²⁰ kg, every viewing angle and starting phase puts the pair in that range at least once.

## Discussion

This challenges one interpretation of the ground observations, which we could not independently remeasure. The tests reuse the same images, and a much fainter or unusually coloured companion could escape detection. A 28.47-day circular orbit or a 60-day orbit with eccentricity near 0.43 could also hide a moon on both dates. Four weekly visits in October 2027 could test these two possibilities if the mass is 1–2 × 10²⁰ kg and the new images reach comparable sensitivity.

## Corrections

**26 December 2026.** The animation now fills the frame with the Hubble fields and identifies the known moon in the comparison field. The measurements and conclusions are unchanged.

**26 December 2026.** Specified the brightness and orbital conditions of the companion test.
