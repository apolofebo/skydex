---
id: apogee-brackett-velocity-tail
name: Hydrogen emission challenges extreme radial velocities in APOGEE DR17
short_description: For 119 of 120 stars with repeat emission, line velocities differ from APOGEE values by more than 300 km/s.
claim: Among 352 extreme APOGEE DR17 sources with hot velocity templates, 219 show coherent Brackett emission offset by over 300 km/s. On a second date 120 of 136
  show emission again, with 119 offsets over 300 km/s.
claim_type: catalog audit
kind: catalog audit
uat:
- Stellar kinematics
- Radial velocity
- Emission line stars
moving: false
hunt: galactic-centre-cluster-hvs
discoverer: Wentao Li (@VictorLiwentao)
github:
- VictorLiwentao
discovered_date: '2026-12-25'
viewer: figure
images:
  cutout: findings/assets/apogee-brackett-velocity-tail/sky.webp
  cutout_label: Carina · DECaPS DR2 optical
  fov_arcsec: 1792
  crosshair:
  - 0.5
  - 0.5
  cutouts:
  - src: findings/assets/apogee-brackett-velocity-tail/sky.webp
    label: Carina · DECaPS DR2 optical
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/apogee-brackett-velocity-tail/infrared.webp
    label: Carina · 2MASS near infrared
    crosshair:
    - 0.5
    - 0.5
  figure: findings/assets/apogee-brackett-velocity-tail/story.webp
  figure_caption: Five Brackett lines on two dates. Each trace shows continuum-normalized flux. Gold marks the reported visit velocity.
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
viewer_data: {}
reproduce:
  command: python3 -B findings/code/apogee-brackett-velocity-tail/replay.py
  data_inputs: SDSS-IV APOGEE DR17, Gaia DR4 pilot, Campbell et al. and Chojnowski et al. Catalog and visit rebuilds are described in README.md.
  files:
  - path: findings/code/apogee-brackett-velocity-tail/field.csv
    label: field.csv
  - path: findings/code/apogee-brackett-velocity-tail/presentation.py
    label: presentation.py
  - path: findings/code/apogee-brackett-velocity-tail/traces.csv
    label: traces.csv
  - path: findings/code/apogee-brackett-velocity-tail/README.md
    label: README.md
  - path: findings/code/apogee-brackett-velocity-tail/emission.py
    label: emission.py
  - path: findings/code/apogee-brackett-velocity-tail/first.csv
    label: first.csv
  - path: findings/code/apogee-brackett-velocity-tail/last.csv
    label: last.csv
  - path: findings/code/apogee-brackett-velocity-tail/lastplan.md
    label: lastplan.md
  - path: findings/code/apogee-brackett-velocity-tail/lines.py
    label: lines.py
  - path: findings/code/apogee-brackett-velocity-tail/newplan.md
    label: newplan.md
  - path: findings/code/apogee-brackett-velocity-tail/pilot.adql
    label: pilot.adql
  - path: findings/code/apogee-brackett-velocity-tail/prior.md
    label: prior.md
  - path: findings/code/apogee-brackett-velocity-tail/prior_match.py
    label: prior_match.py
  - path: findings/code/apogee-brackett-velocity-tail/prior_matches.csv
    label: prior_matches.csv
  - path: findings/code/apogee-brackett-velocity-tail/profiles.csv
    label: profiles.csv
  - path: findings/code/apogee-brackett-velocity-tail/rebuild.py
    label: rebuild.py
  - path: findings/code/apogee-brackett-velocity-tail/replay.py
    label: replay.py
  - path: findings/code/apogee-brackett-velocity-tail/sample.py
    label: sample.py
  - path: findings/code/apogee-brackett-velocity-tail/stress.csv
    label: stress.csv
  - path: findings/code/apogee-brackett-velocity-tail/stress.py
    label: stress.py
  - path: findings/code/apogee-brackett-velocity-tail/ties.csv
    label: ties.csv
credit:
  observed_by: SDSS-IV APOGEE and ESA Gaia. Field images from DECaPS DR2 and 2MASS.
  measured_by: SDSS, Gaia DPAC, Campbell et al. and Chojnowski et al. Repeated line measurements and velocity comparison by Wentao Li with AI assistance.
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)
data:
  survey: SDSS-IV APOGEE, Gaia and VizieR
  release: APOGEE DR17, Gaia DR4 and VizieR III/286, J/ApJ/942/22 and J/AJ/149/7.
  usage_rules: Public archive measurements. Survey and prior catalog credits in README.md and prior.md.
known_check:
  date: '2026-12-25'
  sources:
  - Campbell et al. 2023, Section 2.2.1 and Table 2
  - Chojnowski et al. 2015, Table 1
  - Quispe-Huaynasi et al. 2022, Section 2.2
  - Skydex, VizieR, SDSS documentation, arXiv, Zenodo, OpenAlex and Crossref results
  result: 207 of 219 positives have earlier emission catalog entries. The pipeline warning is known. The contribution is the velocity-selected audit and fixed repeat
    test. Literature access was partial and priority is unverified.
reported_to: not yet
---

## Plain-language summary

Some stellar spectra appear to give two very different speeds. A survey pipeline can fit absorption where hot gas actually produces bright hydrogen lines. We found hundreds of cases where the lines and the reported speed disagree. The difference often persists when the telescope observes the star again.

## Introduction

[Campbell et al.](https://doi.org/10.3847/1538-4357/aca324) warned that strong emission affects APOGEE velocities. After an [earlier Gaia-led comparison](https://skydex.org/gaia-dr4-high-rv-signal-audit), we reversed the selection to ask how often the problem recurs in the extreme APOGEE tail. We excluded the 21 Gaia pilot matches from the main test.

## Methods

We selected 352 APOGEE DR17 sources with absolute catalog velocity above 600 km/s, signal-to-noise above 20 and a velocity template of at least 15,000 K. We checked six infrared hydrogen transitions in the first listed visit. Only one spectrum passed our absorption test. The bright peaks prompted an exploratory emission test.

We required at least four peaks within 120 km/s of their median, each at least 2.5% above the local continuum. We fixed the same test before retrieving the last listed visit on a different date. The first panel shows the median profile across the lines for each star.

## Results

The first visit passed for 219 stars. All 219 peak medians differed from their visit velocity by over 300 km/s. Shifting alternating lines in opposite directions left zero passes.

In the Carina field, **2M10424816-5925290** has visit velocities of +744 and +763 km/s. Five hydrogen lines give a median peak at −10 km/s on both dates. The optical and infrared images show the surrounding field. The spectra alone cannot tell us whether the gas belongs to the star or the nebula.

![Median Brackett profiles for 352 APOGEE targets](findings/assets/apogee-brackett-velocity-tail/hydrogen.webp)

![Second-date hydrogen peaks and the survey velocity for all 120 recoveries](findings/assets/apogee-brackett-velocity-tail/repeat.webp)

Of 136 stars with a separate date, 120 passed again. Of those 120, 119 differed from the new visit velocity by over 300 km/s and 106 stayed within 120 km/s of the first peak median. Both conditions held for 105. Excluding every target with multiple catalog entries leaves 108 of 109 repeat cases with offsets over 300 km/s.

Among 126 comparison stars selected at 250–400 km/s, 59 passed the absorption test. All 59 agreed with the first visit velocity within 100 km/s.

## Discussion

The earlier [Be star catalog](https://doi.org/10.1088/0004-6256/149/1/7) and Campbell’s sample cover 207 of our 219 sources. For the 35 same-visit matches with Campbell’s good velocity flag, the median difference from their centers was 14 km/s for our peaks and 839 km/s for the pipeline.

The survey flags broad lines in 205 of the 219 cases. Three quality cuts used by [Quispe-Huaynasi et al.](https://doi.org/10.3847/1538-3881/ac90bc) together remove all 352 extreme targets. Gas motion and split lines prevent converting these offsets into corrected stellar velocities.

## Corrections

2026-12-26 — Specified the measured velocity and the sample of repeat emission detections.
