---
id: css-j211550-loud-and-quiet-beats
name: "CSS J211550.4+105257: an RR Lyrae star with a loud and a quiet state"
short_description: "ZTF and ATLAS independently saw an old star turn from a quiet beat to a loud one in 2019, as it had ten years before"
claim: "ZTF and ATLAS independently show the RR Lyrae star CSS J211550.4+105257 changing its leading period in 2019. In 2018 both find 0.5197 days in the lead with a swing of 0.4 mag, and 0.5228 days at 0.1 mag; in 2020 both find 0.5228 days in the lead with 0.9 mag, and the other at 0.2 mag. Catalina alone saw the same turn around 2009; PTF and Pan-STARRS confirm the loud state that followed it, Gaia the quiet one before 2019. Probably this is one strongly modulated (Blazhko) pulsation whose side wave led in the quiet years; two separate beats are not excluded."
claim_type: measurement
kind: RR Lyrae star that alternates between two states with different leading periods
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
  figure: "findings/assets/css-j211550-loud-and-quiet-beats/figure.webp"
  figure_caption: "Top: strength of the loud and of the quiet beat, each telescope fitted by itself; bars are 1-sigma errors. Points of ATLAS and ZTF are single seasons (one of ZTF: two), those of the other telescopes average over one to five years. Lines join the ATLAS points. No shading: too few data. Middle: ZTF light of one season in each state, folded at the leading period, two beats shown. Bottom: the three waves near two per day, 2016 to 2018 (ATLAS) and 2020 (ATLAS and ZTF together). In both states a weak third wave (grey) stands on the far side of the loud beat."
coords:
  ra_deg: 318.960331
  dec_deg: 10.882539
  epoch_mjd: null
identifiers:
  - "CSS J211550.4+105257"
  - "TIC 262227705"
  - "Gaia DR4 1744774663786432640"
  - "Gaia DR3 1744774663786432640"
  - "2MASS J21155046+1052571"
  - "AllWISE J211550.49+105257.3"
  - "UCAC4 505-139644"
  - "USNO-B1.0 1008-0596897"
  - "GSC2.3 N2LA009197"
  - "ASASSN-V J211550.46+105256.4"
  - "ZTFJ211550.47+105257.2"
  - "ATO J318.9603+10.8825"
summary_rows:
  - label: Loud beat
    value: "0.5228 days; 0.93 ± 0.02 mag in 2020"
    dim: "ZTF; ATLAS independently 0.90 ± 0.01 mag. In 2018 only 0.12 ± 0.03 and 0.13 ± 0.03 mag"
  - label: Quiet beat
    value: "0.5197 days; 0.41 ± 0.03 mag in 2018"
    dim: "ZTF; ATLAS independently 0.40 ± 0.03 mag. In 2020 both 0.20 mag"
  - label: Quiet years
    value: "2005 to 2008, 2016 to 2018"
    dim: "Catalina; then ATLAS, ZTF and Gaia. The period is 0.51973 days both times"
  - label: Loud years
    value: "2009 to 2013, since 2019"
    dim: "Catalina, PTF and Pan-STARRS; then ATLAS and ZTF"
  - label: Third wave
    value: "0.5253 days, 0.1 to 0.2 mag"
    dim: "In both quiet phases, about as far from the loud beat as the quiet one, on the other side: a sign of the Blazhko effect"
  - label: Known before
    value: "RR Lyrae star with one beat"
    dim: "0.5225 to 0.5227 days in Catalina, Pan-STARRS and ASAS-SN; 0.5197 in the ZTF catalogue of 2020"
reproduce:
  command: "python3 findings/code/css-j211550-loud-and-quiet-beats/verify.py"
  files:
    - path: findings/code/css-j211550-loud-and-quiet-beats/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/css-j211550-loud-and-quiet-beats/verify.py
      label: "Recomputes the quoted numbers in under a minute (standard library)"
    - path: findings/code/css-j211550-loud-and-quiet-beats/seasons.csv
      label: "Period and strength of both beats per telescope and season"
    - path: findings/code/css-j211550-loud-and-quiet-beats/trio.csv
      label: "The three waves near two per day and their distances"
    - path: findings/code/css-j211550-loud-and-quiet-beats/steady.csv
      label: "Artificial stars that stay loud or quiet, on the real dates"
    - path: findings/code/css-j211550-loud-and-quiet-beats/gap.csv
      label: "Which beat fits the few data of 2013 to early 2016?"
    - path: findings/code/css-j211550-loud-and-quiet-beats/neighbours_fit.csv
      label: "The same fit for two steady neighbours"
    - path: findings/code/css-j211550-loud-and-quiet-beats/atlas.csv
      label: "Our photometry of 5,518 ATLAS images, 2015 to 2026"
    - path: findings/code/css-j211550-loud-and-quiet-beats/atlas_neighbours.csv
      label: "Our photometry of the two neighbours"
    - path: findings/code/css-j211550-loud-and-quiet-beats/ztf.csv
      label: "ZTF light in three colours, 2018 to 2025"
    - path: findings/code/css-j211550-loud-and-quiet-beats/gaia_dr4.csv
      label: "Gaia DR4 light, 62 visits, 2014 to 2019"
    - path: findings/code/css-j211550-loud-and-quiet-beats/catalina.csv
      label: "Catalina light, 2005 to 2013"
    - path: findings/code/css-j211550-loud-and-quiet-beats/ps1.csv
      label: "Pan-STARRS light in five colours, 2009 to 2014"
    - path: findings/code/css-j211550-loud-and-quiet-beats/ptf.csv
      label: "PTF light, 2010 and 2011"
    - path: findings/code/css-j211550-loud-and-quiet-beats/measure.py
      label: "Makes the tables above (needs numpy, about a minute)"
    - path: findings/code/css-j211550-loud-and-quiet-beats/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/css-j211550-loud-and-quiet-beats/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF light curves (SNAD copy); ATLAS images from Hawaii, Chile and South Africa (NASA PDS Small Bodies Node, CATCH); Gaia DR4 epoch photometry; Catalina Surveys light curve; Pan-STARRS DR2 detections (MAST); PTF light curves (IRSA)"
credit:
  observed_by: "Zwicky Transient Facility; ATLAS (University of Hawaii); ESA Gaia; Catalina Sky Survey; Pan-STARRS1; Palomar Transient Factory"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "RR Lyrae star of 0.52265 days: Catalina Surveys (Drake et al. 2014). Period of 0.51972 days: ZTF catalogue (Chen et al. 2020). Alternation of the two: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; Catalina; Pan-STARRS; PTF; Gaia"
  release: "ZTF light curves, 2018 to 2025; ATLAS images in the NASA PDS, 2015 to 2026; Catalina Surveys, 2005 to 2013; Pan-STARRS DR2; PTF light curve table; Gaia DR4"
  usage_rules: "Public data. Credit ZTF and SNAD, ATLAS and the NASA PDS Small Bodies Node, ESA/Gaia/DPAC, the Catalina Surveys, Pan-STARRS1 and MAST, PTF and IRSA"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Known RR Lyrae star, listed everywhere with one beat. Catalina (J/ApJS/213/9) and VSX (VizieR copy) give 0.522654 d, Pan-STARRS (J/AJ/153/204) 0.52260 d, ASAS-SN (II/366) 0.52253 d; the ZTF catalogue of 2020 (J/ApJS/249/18) gives 0.51972 d, Gaia DR3 0.51950 d, the ZTF list of 2025 (J/ApJS/281/38, table 1, not among its two-beat stars) 0.52280 d. ATLAS (J/AJ/156/241) calls it a slow variable, but its first period search gives 0.51967 d. We found no earlier report of two periods, a Blazhko effect or a change: nothing under its names on arXiv, Zenodo and the web, nor by position on Skydex or in the lists of two-beat and beat-changing stars in Peremennye Zvezdy of 2012 to 2026. The search for Blazhko stars in LINEAR and ZTF data (arXiv:2504.05434) does not cover this part of the sky. NASA ADS full text (23 December 2026): no paper names the star. Not reached: SIMBAD. Full log: findings/code/css-j211550-loud-and-quiet-beats/searches.json."
reported_to: "not yet"
---

## Plain-language summary

CSS J211550.4+105257 is an old star that swells and shrinks about twice a day. It has two states: a loud one, with strong pulses every 12 hours 33 minutes, and a quiet one, with pulses less than half as strong every 12 hours 28 minutes. In 21 years it turned from quiet to loud twice.

## Introduction

The period of an RR Lyrae star follows from its size and mass and normally stays put for decades. For this star the catalogues disagree: Catalina, Pan-STARRS and ASAS-SN list 0.5225 to 0.5227 days, the ZTF catalogue of 2020 lists 0.5197. Each value belongs to one of its two states.

## Methods

We fitted both beats together, for each season and telescope, to light curves of Catalina, PTF, Pan-STARRS, ZTF and Gaia and to our own photometry of 5,518 ATLAS images. "Swing" is the full height of a beat's main wave, scaled to green light (Catalina and Gaia: as measured). Errors and noise levels come from artificial stars on the same dates.

## Results

**Two surveys saw the latest turn.** In blind searches ZTF and ATLAS each find 0.520 days as the strongest period of 2018 and 0.523 days as that of 2020.

| Season | Telescope | Loud beat, 0.5228 days (mag) | Quiet beat, 0.5197 days (mag) |
|---|---|---|---|
| 2005-2008 | Catalina | 0.07 ± 0.03 * | 0.36 ± 0.03 |
| 2009 | Catalina | 0.63 ± 0.06 | 0.41 ± 0.05 |
| 2010-2011 | PTF | 0.82 ± 0.05 | 0.25 ± 0.04 |
| 2017 | ATLAS | 0.02 ± 0.01 * | 0.45 ± 0.02 |
| 2018 | ZTF | 0.12 ± 0.03 | 0.41 ± 0.03 |
| 2018 | ATLAS | 0.13 ± 0.03 | 0.40 ± 0.03 |
| 2019 | ZTF | 0.52 ± 0.04 | 0.30 ± 0.04 |
| 2019 | ATLAS | 0.48 ± 0.03 | 0.32 ± 0.03 |
| 2020 | ZTF | 0.93 ± 0.02 | 0.20 ± 0.02 |
| 2020 | ATLAS | 0.90 ± 0.01 | 0.20 ± 0.01 |

\* not above the noise. Seasons of ZTF and ATLAS run from March to February; Catalina's 2009 covers August 2008 to February 2010.

The whole pulse grew from 0.4 to at least 1.1 mag. The observing dates do not fake this: on the dates of ZTF and ATLAS, 3,200 artificial stars that stay loud or quiet, side waves included, never change sides. Two neighbours of similar brightness stay steady to 0.02 mag at both periods since 2017.

**The states come back.** Catalina alone saw the first turn, around 2009. Blind searches in PTF and Pan-STARRS confirm the loud state after it, one in Gaia the quiet state of 2016 to 2018. The quiet beat had the same period both times, 0.51973 days. The return to quiet, between late 2013 and autumn 2015, went unseen.

## Discussion

**Two beats, or one that is modulated?** Many RR Lyrae stars slowly wax and wane (Blazhko effect). This adds side waves at equal distances on both sides of the main wave. Both quiet phases show such a third wave, at 0.5253 days, about as far from the loud beat as the quiet one, on the other side. So this is probably one beat, modulated about every 98 days in the quiet years, when its main wave sank into the noise and a side wave led. That is extreme: in 731 Blazhko stars of the Large Magellanic Cloud the side wave typically has 0.15 of the main wave's strength, in an extreme case 0.55 (arXiv:astro-ph/0308019). Two separate beats are not excluded; the change of the leading period stands either way.

**Two stars in one pixel** would have to trade strength at the same time, twice. The Gaia neighbours within 15 arcseconds are at least 20 times fainter.

**Similar stars.** RR Lyrae itself alternates between two states every 13 to 16 years, but their periods differ by 0.01%, not 0.6% (arXiv:1405.3854).

**What next?** In ATLAS the loud beat has weakened from 0.95 mag in 2023 to 0.80 mag in 2026. Its next seasons will show whether the star turns quiet again.
