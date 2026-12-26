---
id: two-rr-lyrae-second-beat-led-for-a-while
name: "Two RR Lyrae stars whose second beat led for a while and faded again (PS1-3PI J194314.20+014633.2, CSS J083402.0+342405)"
batch_count: 2
short_description: "ZTF and, independently, ATLAS or ASAS-SN saw a second beat lead in two old stars, then fade again"
claim: "ZTF and, independently, ATLAS or ASAS-SN show two RR Lyrae stars led for a while by a second, slightly slower beat: PS1-3PI J194314.20+014633.2 was led in 2018 by a beat of 0.3212 days (ZTF and ATLAS: swings of 0.32 ± 0.01 and 0.34 ± 0.01 mag against 0.20 mag in both for its usual beat of 0.3125 days), CSS J083402.0+342405 from 2018/19 to 2020/21 by one of 0.3523 days (ASAS-SN and ZTF: in 2018/19 with 0.25 against 0.06 mag and 0.22 against 0.09 mag for its usual beat of 0.3442 days). In both stars the usual beat has led again since 2021/22. In the first star the second beat clearly led in one season only; in both it already leads in ZTF's first season, so the takeover in the second rests on ASAS-SN alone; and either second beat may be the side wave of a strongly modulated star (Blazhko effect), most likely so in CSS J083402.0+342405."
claim_type: measurement
kind: RR Lyrae stars whose strongest pulsation period changed and changed back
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
  figure: "findings/assets/two-rr-lyrae-second-beat-led-for-a-while/figure.webp"
  figure_caption: "Strength of the usual beat (blue squares) and the second beat (orange circles) per season; every survey and season is fitted by itself, in green light. Filled symbols: ATLAS (top) and ASAS-SN (bottom); open symbols: ZTF in both. Bars are 1-sigma errors, mostly smaller than the symbols. Shaded: the time in which the second beat led. In CSS J083402.0+342405 the second beat does not stand above the noise of ASAS-SN in 2013/14, 2022/23 and 2024/25. In both stars the second beat already leads in ZTF's first season."
coords:
  ra_deg: 295.809210
  dec_deg: 1.775855
  epoch_mjd: null
identifiers:
  - "PS1-3PI J194314.20+014633.2"
  - "TIC 95578835"
  - "Gaia DR4 4240047278618571008"
  - "Gaia DR3 4240047278618571008"
  - "2MASS J19431420+0146332"
  - "AllWISE J194314.20+014633.1"
  - "UCAC4 459-103555"
  - "USNO-B1.0 0917-0514333"
  - "GSC2.3 N1VP044232"
  - "ZTFJ194314.21+014633.2"
  - "ASASSN-V J194314.22+014633.8"
  - "ATO J295.8092+01.7758"
  - "CSS J083402.0+342405"
  - "Gaia DR4 711398664715720960"
  - "Gaia DR3 711398664715720960"
  - "TIC 172899300"
  - "2MASS J08340211+3424051"
  - "AllWISE J083402.11+342405.2"
  - "UCAC4 623-043668"
  - "USNO-B1.0 1244-0163564"
  - "GSC2.3 N9FO000020"
  - "GSC 02486-01657"
  - "ASASSN-V J083402.07+342405.1"
  - "ZTFJ083402.11+342405.2"
  - "ATO J128.5088+34.4014"
summary_rows:
  - label: PS1-3PI J194314.20+014633.2
    value: "0.3212 days led over 0.3125 days in 2018"
    dim: "0.32 ± 0.01 mag (ZTF) and 0.34 ± 0.01 mag (ATLAS) against 0.20 mag in both; equal in 2019 and 2020"
  - label: The same star in 2025
    value: "0.07 and 0.08 mag against 0.48 and 0.46 mag"
    dim: "ZTF and ATLAS; the usual beat has led since 2021"
  - label: CSS J083402.0+342405
    value: "0.3523 days led over 0.3442 days from 2018/19 to 2020/21"
    dim: "2018/19: 0.25 against 0.06 mag (ASAS-SN), 0.22 against 0.09 mag (ZTF)"
  - label: The same star in 2022/23
    value: "0.04 mag against 0.49 and 0.44 mag"
    dim: "ASAS-SN and ZTF; the takeover in 2018 is seen by ASAS-SN alone"
  - label: TESS
    value: "both beats in both stars"
    dim: "July 2022 and summer 2024 in the first, January 2022 in the second: after the lead"
  - label: Spacing of the two beats
    value: "one cycle in 11.5 to 11.7 days and one in 15.0 days"
    dim: "In the order above; would be the Blazhko cycle"
  - label: Known before
    value: "RR Lyrae stars with one listed period each"
    dim: "The ZTF catalogue of 2020 lists the second beat of both, most others the usual one"
viewer_data:
  export_pill: "Two RR Lyrae stars led by a second beat for a while"
reproduce:
  command: "python3 findings/code/two-rr-lyrae-second-beat-led-for-a-while/verify.py"
  files:
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/README.md
      label: "What each file is, tests and limits in more detail, star by star"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/make_figure.py
      label: "Draws the figure from both tables of seasons"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/searches.json
      label: "Log of the catalogue and literature searches for both stars"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/seasons.csv
      label: "J194314: period and strength of both beats per telescope and season"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/mirror.csv
      label: "J194314: the same with two more waves at the mirrored distances"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/blind.csv
      label: "J194314: strongest single period per survey and season"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/sampling.csv
      label: "J194314: can the observing dates of 2018 fake the lead?"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/arrival.csv
      label: "J194314: does the second beat stand out before 2018?"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/limits.csv
      label: "J194314: limit from Pan-STARRS, from planted waves"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/scale.csv
      label: "J194314: colour factors to green light"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/comparison.csv
      label: "J194314: the same fit for two steady stars"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/tess_waves.csv
      label: "J194314: both beats, their sum wave and mirrored waves in two TESS sectors"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/tess_place.csv
      label: "J194314: on which TESS pixels the two beats swing"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/ztf.csv
      label: "J194314: ZTF light in two colours, 2018 to 2025"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/atlas.csv
      label: "J194314: our photometry of 3,915 ATLAS images, 2015 to 2026"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/atlas_comparison.csv
      label: "J194314: our photometry of the two steady stars"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/tess.csv
      label: "J194314: our photometry of two TESS sectors, half-hour averages"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/gaia_dr4.csv
      label: "J194314: Gaia DR4 light, 74 visits, 2014 to 2019"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/panstarrs.csv
      label: "J194314: Pan-STARRS single images, 2009 to 2013"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/measure.py
      label: "J194314: makes the tables of results (needs numpy, about 15 minutes)"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j194314/tess_photometry.py
      label: "J194314: light of the star in the TESS cutouts (needs astropy)"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/seasons.csv
      label: "J083402: period, strength and timing of all waves per survey and season, with and without mirror waves"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/halves.csv
      label: "J083402: the same for halves of the seasons 2017/18 to 2021/22"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/tests.csv
      label: "J083402: artificial stars with unchanging beats on the real dates"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/steady_stars.csv
      label: "J083402: the same fit for two steady neighbours"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/tess_fit.csv
      label: "J083402: the waves in TESS, January 2022"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/sum_wave.csv
      label: "J083402: search for a wave at the sum of both frequencies"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/earlier.csv
      label: "J083402: the beats in Catalina and Gaia"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/factors.csv
      label: "J083402: size of the same wave in different filters"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/asassn.csv
      label: "J083402: ASAS-SN light, 2012 to 2026"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/ztf.csv
      label: "J083402: ZTF light in green and red, 2018 to 2025"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/steady_light.csv
      label: "J083402: ASAS-SN and ZTF light of the two steady neighbours"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/tess.csv
      label: "J083402: TESS light, sector 47, from public full-frame images"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/catalina.csv
      label: "J083402: Catalina light, 2005 to 2013"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/gaia_dr4.csv
      label: "J083402: Gaia DR4 light in G, 2014 to 2019"
    - path: findings/code/two-rr-lyrae-second-beat-led-for-a-while/j083402/measure.py
      label: "J083402: makes the tables above (needs numpy, about a minute)"
  data_inputs: "ZTF light curves (SNAD copy); ATLAS images from Hawaii, Chile and South Africa (NASA PDS Small Bodies Node, CATCH); ASAS-SN Sky Patrol V3 light curve; TESS full-frame images, sectors 47, 54 and 81 (MAST TESScut); Gaia DR4 epoch photometry; Pan-STARRS DR2 single-image photometry (MAST); Catalina light curve (CSDR2)"
credit:
  observed_by: "Zwicky Transient Facility; ATLAS (University of Hawaii); ASAS-SN; NASA TESS; ESA Gaia; Pan-STARRS; Catalina Sky Survey"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and light curves"
  found_by: "PS1-3PI J194314.20+014633.2: RR Lyrae star with 0.3124 days, Pan-STARRS (Sesar et al. 2017); period of 0.3212 days, ZTF catalogue (Chen et al. 2020). CSS J083402.0+342405: RR Lyrae star of 0.34416 days, Catalina (Drake et al. 2014); period of 0.35227 days, ZTF catalogue (Chen et al. 2020). Two beats in the first star and the change of lead in both: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; ATLAS; ASAS-SN; TESS; Gaia; Pan-STARRS; Catalina"
  release: "ZTF light curves, 2018 to 2025; ATLAS images in the NASA PDS, 2015 to 2026; ASAS-SN Sky Patrol V3, 2012 to 2026; TESS sectors 47, 54 and 81; Gaia DR4; Pan-STARRS DR2; Catalina Surveys DR2"
  usage_rules: "Public data. Credit ZTF and SNAD, ATLAS and the NASA PDS Small Bodies Node, ASAS-SN, NASA/MIT/TESS and MAST, ESA/Gaia/DPAC, Pan-STARRS and the Catalina Surveys"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard mirror)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "Peremennye Zvezdy", "arXiv", "Zenodo", "web search", "Skydex", "NASA ADS"]
  result: "PS1-3PI J194314.20+014633.2: Known RR Lyrae star with one listed beat. Pan-STARRS (J/AJ/153/204) and VSX (VizieR copy) list 0.31241 d, Gaia DR3 0.31245 d, Gaia DR4 0.31247 d, a list of 39,322 RR Lyrae stars from ZTF (J/ApJS/281/38) 0.31250 d without a flag for two beats; the ZTF catalogue of 2020 (J/ApJS/249/18) lists 0.32119 d. ASAS-SN and ATLAS (II/366, J/AJ/156/241) list twice the usual beat. We found no report of two beats or of a change: nothing under its names on arXiv and Zenodo, nor by position on Skydex, and it is not in the lists of two-beat and beat-changing stars in Peremennye Zvezdy of 2012 to 2026. The list of modulated stars from ZTF and LINEAR (J/AJ/169/310) does not cover this part of the sky. NASA ADS full text (23 December 2026): no paper names the star. Not reached: SIMBAD. CSS J083402.0+342405: Known RR Lyrae star, always listed with one period. Catalina (J/ApJS/213/9) and VSX (VizieR copy) give 0.34416 d and the class double-mode (RRd) without a second period; ASAS-SN (II/366) gives 0.34409 d, Gaia DR3 0.34408 d, ATLAS (J/AJ/156/241) 0.34428 d in one of its searches, Pan-STARRS (J/AJ/153/204) 0.34234 d; the ZTF catalogue of 2020 (J/ApJS/249/18) gives 0.35227 d. We found no report of the two beats or of a change. Not among the 228 Blazhko stars from LINEAR and ZTF (J/AJ/169/310) and not in the search of RR Lyrae stars in ZTF for second beats (J/ApJS/281/38), which accepted only period ratios of 0.72 to 0.75. Not in Gaia DR4's table of RR Lyrae stars. Not in the lists of two-beat and beat-changing stars in Peremennye Zvezdy of 2012 to 2026. Nothing under its names on arXiv, Zenodo or the web, nor by position on Skydex. NASA ADS full text (23 December 2026), under its names and by position: no paper. Not reached: SIMBAD. Full log: findings/code/two-rr-lyrae-second-beat-led-for-a-while/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Two old stars swell and shrink every 7.50 and 8.26 hours, each with a second, slightly slower beat. For a while (one season in the first star, three in the second) the second beat was stronger; then it faded again. Two surveys saw this independently in each star.

## Introduction

RR Lyrae stars usually keep one beat. In some it waxes and wanes, which adds side waves of slightly different period (Blazhko effect); in 607 such stars of type c in the Galactic bulge these reach at most about the main wave's strength (arXiv:1812.05409). A second wave overtaking the main one is rarely documented. Both stars were known with one beat: PS1-3PI J194314.20+014633.2 (J194314) from Pan-STARRS (Sesar et al. 2017, arXiv:1611.08596), CSS J083402.0+342405 (J083402) from Catalina (Drake et al. 2014); ZTF's catalogue of 2020 lists the second beat instead.

## Methods

We fitted both beats together, by season and survey, to ZTF light curves, our photometry of 3,915 ATLAS images (J194314) and 2,369 ASAS-SN measurements (J083402). "Swing" is the full height of a wave in green light (until 2018 ASAS-SN's yellow light, scaled; uncertain by 17%, both beats alike). Errors come from artificial stars.

## Results

**In each star two surveys saw the same change.**

| Star (RA, Dec in °) | Usual beat | Second beat | Second beat led | Seen by | Weakest point |
|---|---|---|---|---|---|
| PS1-3PI J194314.20+014633.2 (295.8092, +1.7759; the coordinates of this entry) | 0.3125 days | 0.3212 days | 2018 | ZTF and ATLAS, each alone; TESS finds both beats in 2022 and 2024 | Clear lead in one season only; year of arrival open, since Pan-STARRS has just 22 nights |
| CSS J083402.0+342405 (128.5088, +34.4014) | 0.3442 days | 0.3523 days | 2018/19 to 2020/21 | ASAS-SN and ZTF, each alone; TESS saw both beats in January 2022, not the change | Takeover in ASAS-SN alone, from 0.21 against 0.18 mag in 2017/18; ZTF joins while the second beat already leads |

**J194314.** In 2018 the second beat swung by 0.32 ± 0.01 (ZTF) and 0.34 ± 0.01 mag (ATLAS), the usual one by 0.20 mag in both. 2017 (ATLAS alone), 2019 and 2020 are ties; by 2025 the second beat had 0.07 and 0.08 mag against 0.48 and 0.46 mag. Adding waves at the mirrored distances leaves a lead of 0.12 ± 0.01 and 0.14 ± 0.02 mag. None of 1,200 artificial stars with a strong usual beat on these dates shows such a lead. Pan-STARRS (2009 to 2013) shows only the usual beat; Gaia sees the second in late 2014 and 2015.

**J083402.** The second beat had 0.25 (ASAS-SN) and 0.22 mag (ZTF) against 0.06 and 0.09 mag in 2018/19, 0.04 mag in both (in ASAS-SN within the noise) against 0.49 and 0.44 mag in 2022/23. It took the lead in 2018.2 ± 0.1 (ASAS-SN alone) and lost it in 2021.27 ± 0.04 (ASAS-SN) and 2021.17 ± 0.02 (ZTF), errors of the interpolation only. In Catalina the usual beat had 0.37 mag in 2005 to 2007 and 0.02 mag in 2012/13, the second less than 0.06 mag. Among 8,400 artificial stars with unchanging beats the wrong one led once.

**Checks.** TESS also shows a wave at the sum of both frequencies (in J194314 clearly in 2024): each is one star, not two. Two steady stars near each show at most 0.05 mag at either period.

## Discussion

**Side waves?** J083402 is most likely one pulsation modulated every 15.0 days (Blazhko effect); a weak mirror wave stands on the other side. Two interfering modes can look the same (arXiv:2609.30881). In J194314 a cycle of 11.6 days fits as well as a second, non-radial pulsation. Such strong side waves are unusual: 1.6 to 1.7 times the usual beat in J194314 in 2018, 4.1 (ASAS-SN) and 2.6 times (ZTF) in J083402 in 2018/19. Three double-mode stars in the cluster M3 seem to have done the same (arXiv:1504.06215). The change of lead holds either way.

Coming seasons will show whether either second beat returns.
