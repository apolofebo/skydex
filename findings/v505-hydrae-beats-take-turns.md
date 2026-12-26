---
id: v505-hydrae-beats-take-turns
name: "V505 Hydrae: an RR Lyrae star whose beats take turns in the lead"
short_description: "ZTF and TESS independently saw an old star's long-time main beat fade behind a second, while a third drew level"
claim: "ZTF and TESS independently show the old main beat of the RR Lyrae star V505 Hydrae, 0.362 days, falling behind another of 0.368 days: it led in ZTF's 2018/19 season, the two were about level in TESS in February 2019, and by early 2023 the second was more than twice as strong in both. In both surveys a third beat of 0.346 days grew from about a third of the second beat's strength or less in early 2023 to about equal strength in early 2025. Catalina, Pan-STARRS and Gaia each find the first beat strongest between 2005 and 2016; the leading period went from 0.3624 to 0.3614 days around 2014."
claim_type: measurement
kind: RR Lyrae star in which the strongest of three pulsation periods changed
uat:
  - RR Lyrae variable stars
  - Stellar pulsations
  - Horizontal branch stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/v505-hydrae-beats-take-turns/figure.webp"
  figure_caption: "Top: strength of the three beats in ZTF, in groups of 31 to 46 images, red light scaled to green. Middle: the same in four TESS sectors of three to four weeks. Bars are 1-sigma errors; thin lines bridge gaps. Bottom: strength of all waves near three per day in TESS, each panel on the same scale; the small side peaks come from the short time span. In February 2019 the first two beats merge in this view; only a joint fit separates them, and they come out level once a weak side wave is fitted too."
coords:
  ra_deg: 132.519755
  dec_deg: -1.502425
  epoch_mjd: null
identifiers:
  - "V505 Hya"
  - "V0505 Hya"
  - "CSS J085004.7-013008"
  - "TIC 62531760"
  - "Gaia DR4 3073823985403282176"
  - "Gaia DR3 3073823985403282176"
  - "2MASS J08500473-0130087"
  - "AllWISE J085004.75-013008.4"
  - "USNO-B1.0 0884-0186725"
  - "ASASSN-V J085004.74-013008.7"
  - "ZTFJ085004.74-013008.6"
  - "ATO J132.5197-01.5024"
summary_rows:
  - label: First beat, about 0.362 days
    value: "strongest until the 2018/19 season; 0.26 ± 0.02 mag in 2018/19, 0.06 ± 0.01 mag in 2024/25"
    dim: "ZTF; in TESS about level with the second beat in February 2019, at about half its strength since 2023"
  - label: Second beat, 0.368 days
    value: "strongest in 2021 to 2024; 0.24 ± 0.02 mag in 2022/23"
    dim: "ZTF and TESS alike"
  - label: Third beat, 0.346 days
    value: "0.03 mag (noise) in 2018/19, 0.19 ± 0.01 mag in 2024/25"
    dim: "ZTF; in TESS from 0.26 to 0.92 of the second beat between early 2023 and early 2025"
  - label: Period of the first beat
    value: "0.3624 days until early 2014, 0.3614 days from late 2014 to 2016"
    dim: "Catalina and Pan-STARRS, then Gaia; 0.3614 to 0.3619 days in ZTF"
  - label: One star
    value: "TESS shows sum waves of the beats"
    dim: "Two separate stars in one pixel would give none"
  - label: Known before
    value: "RR Lyrae star with one beat"
    dim: "0.3613 to 0.3624 days in seven catalogues; 0.36789 days in a ZTF catalogue of 2025"
reproduce:
  command: "python3 findings/code/v505-hydrae-beats-take-turns/verify.py"
  files:
    - path: findings/code/v505-hydrae-beats-take-turns/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/v505-hydrae-beats-take-turns/verify.py
      label: "Recomputes the quoted numbers in under a minute (standard library)"
    - path: findings/code/v505-hydrae-beats-take-turns/swings.csv
      label: "Period and strength of the three beats per telescope and season"
    - path: findings/code/v505-hydrae-beats-take-turns/months.csv
      label: "The same for groups of 31 to 46 ZTF images"
    - path: findings/code/v505-hydrae-beats-take-turns/tests.csv
      label: "Blind searches, artificial stars, sum waves and side waves"
    - path: findings/code/v505-hydrae-beats-take-turns/ztf.csv
      label: "ZTF light in two colours, 2018 to 2025"
    - path: findings/code/v505-hydrae-beats-take-turns/tess.csv
      label: "Our photometry of four TESS sectors, half-hour averages"
    - path: findings/code/v505-hydrae-beats-take-turns/tess_position.csv
      label: "Where in the TESS image each beat comes from"
    - path: findings/code/v505-hydrae-beats-take-turns/catalina.csv
      label: "Catalina light, 2005 to 2013"
    - path: findings/code/v505-hydrae-beats-take-turns/panstarrs.csv
      label: "Pan-STARRS light in five colours, 2010 to 2014"
    - path: findings/code/v505-hydrae-beats-take-turns/gaia_dr4.csv
      label: "Gaia DR4 light, 2014 to 2019"
    - path: findings/code/v505-hydrae-beats-take-turns/measure.py
      label: "Makes swings.csv and months.csv (needs numpy)"
    - path: findings/code/v505-hydrae-beats-take-turns/tests.py
      label: "Makes tests.csv (needs numpy)"
    - path: findings/code/v505-hydrae-beats-take-turns/tess_photometry.py
      label: "Makes tess.csv from the public TESS images (needs numpy, astropy, requests)"
    - path: findings/code/v505-hydrae-beats-take-turns/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/v505-hydrae-beats-take-turns/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF light curves (SNAD copy); TESS full-frame images, sectors 8, 34, 61 and 88 (MAST TESScut); Catalina Surveys light curve; Pan-STARRS1 DR2 detections (MAST); Gaia DR4 epoch photometry"
credit:
  observed_by: "Zwicky Transient Facility; NASA TESS; Catalina Sky Survey; Pan-STARRS1; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "Star and first beat: QUEST survey (Vivas et al. 2004) and Catalina Surveys (Drake et al. 2014). Period of 0.36789 days: ZTF catalogue (Zhang et al. 2025). Change of the strongest beat and third beat: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; TESS; Catalina; Pan-STARRS; Gaia"
  release: "ZTF light curves, 2018 to 2025; TESS sectors 8, 34, 61 and 88; Catalina Surveys, 2005 to 2013; Pan-STARRS1 DR2; Gaia DR4"
  usage_rules: "Public data. Credit ZTF and SNAD, NASA/MIT/TESS and MAST, the Catalina Surveys, Pan-STARRS1 and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "GCVS", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known RR Lyrae star of the fast kind (RRc). Catalogues list one period each. The first beat: QUEST (J/AJ/127/1158) and GCVS 0.361262 d, Catalina (J/ApJS/213/9) 0.3624015 d, VSX (VizieR copy) 0.3624 d, Gaia DR3 0.361398 d, ASAS-SN (II/366) 0.36145 d, ZTF (J/ApJS/249/18) 0.361461 d; ATLAS (J/AJ/156/241) lists twice that and calls the star irregular. The second beat: the ZTF catalogue of 2025 (J/ApJS/281/38, arXiv:2510.07705) gives 0.3678876 d, not marked as a two-beat star. Pan-STARRS (J/AJ/153/204) lists 0.2098 d, an echo of the first beat with the day. Gaia DR4 has no entry in its RR Lyrae table. We found no earlier report of several beats or of a change: nothing under its names on arXiv, Zenodo or the web, nor by position on Skydex; the star is not in the lists of two-beat and beat-changing stars in Peremennye Zvezdy. NASA ADS full text (23 December 2026): no paper names the star. Not reached: SIMBAD. Full log: findings/code/v505-hydrae-beats-take-turns/searches.json."
reported_to: "not yet"
---

## Plain-language summary

V505 Hydrae is a known RR Lyrae star, an old star that swells and shrinks every few hours. For years its strongest beat came every 8.7 hours. By 2021 a second one, every 8.8 hours, had taken over, and by early 2025 a third, every 8.3 hours, was just as strong. Such changes are rarely documented and tell us about a star's inside.

## Introduction

By 2016 only six RR Lyrae stars were known to have switched between one beat and two (arXiv:1605.01577). There a beat about a quarter shorter joins or leaves. In V505 Hydrae three beats lie within 6 per cent of each other.

## Methods

We fitted the three beats together, season by season, to light curves from ZTF, Catalina, Pan-STARRS and Gaia and to our own photometry of four TESS sectors. "Swing" is the full height of a beat's wave; red ZTF light is scaled to green. TESS looked for less than four weeks each time, so there we hold the periods at ZTF's. Artificial stars on the same dates give the errors.

## Results

**Two surveys saw the same changes.**

| Season | Telescope | 0.362 days | 0.368 days | 0.346 days |
|---|---|---|---|---|
| 2005-2008 | Catalina | 0.37 ± 0.02 | 0.09 ± 0.02 | 0.07 ± 0.02 |
| 2014-2016 | Gaia | 0.30 ± 0.02 | 0.07 ± 0.03 * | 0.07 ± 0.02 * |
| 2018/19 | ZTF | 0.26 ± 0.02 | 0.19 ± 0.02 | 0.03 ± 0.01 * |
| Feb 2019 | TESS | 4.1 ± 0.2 | 3.5 ± 0.2 | 0.8 ± 0.2 |
| 2020/21 | ZTF | 0.21 ± 0.01 | 0.23 ± 0.01 | 0.05 ± 0.01 |
| Jan-Feb 2021 | TESS | 3.6 ± 0.2 | 4.7 ± 0.2 | 0.9 ± 0.2 |
| 2022/23 | ZTF | 0.10 ± 0.02 | 0.24 ± 0.02 | 0.08 ± 0.01 |
| Jan-Feb 2023 | TESS | 1.8 ± 0.2 | 4.4 ± 0.2 | 1.2 ± 0.1 |
| 2024/25 | ZTF | 0.06 ± 0.01 | 0.17 ± 0.01 | 0.19 ± 0.01 |
| Jan-Feb 2025 | TESS | 1.9 ± 0.2 | 3.3 ± 0.2 | 3.0 ± 0.2 |

Magnitudes; TESS in electrons per second, so compare within a row. \* not above the noise. Catalina's two weak waves barely are. In TESS the first two are level (3.6 each) in February 2019 with the weak side wave below fitted; later rows keep their order.

Blind searches agree: ZTF's strongest wave lies at 0.3614 days in 2018/19, at 0.368 in the next five seasons and at 0.3457 in 2024/25. The two strongest in TESS lie at 0.3615 and 0.3674 days in February 2019, at 0.3455 and 0.3668 in early 2025. None of 300 artificial stars with steady beats fakes either change in ZTF or TESS.

**The first beat is unsteady.** In ZTF it sank to 0.01 ± 0.02 mag in late 2019, returned to 0.29 ± 0.02 mag a year later and then faded. Its period moves too: 0.3624 days in Catalina and Pan-STARRS (until early 2014), 0.3614 in Gaia (late 2014 to 2016), 0.3614 to 0.3619 in ZTF. We count one beat; two are possible.

**One star.** TESS shows waves at the sums of the beats' frequencies: first plus second in 2019 and 2021, second plus third in 2023 and 2025. Two separate stars would give none. The only Gaia neighbour within 50 arcseconds is 22 times fainter.

## Discussion

**Side waves?** A beat that waxes and wanes regularly (Blazhko effect) gains side waves. The second beat may be one, for a cycle of 21 days: a weak wave (0.04 mag) sits on the other side of the first. But the second has outshone the first for years, and the third has no such partner. Either way the strongest wave changed.

**Different modes?** Simple in-and-out modes have periods much further apart, so at most one of these can be one. V37 in the cluster NGC 6362 (arXiv:1702.02172) and two OGLE stars (arXiv:1908.07251) have two strong beats this close; their nature is open too.

**Limits.** TESS alone does not show the first ahead. In 2024/25 the third is just ahead in ZTF, just behind in TESS. ATLAS images since 2015 are not used.

A month of nightly photometry good to 0.02 mag would show whether the third beat now leads.
