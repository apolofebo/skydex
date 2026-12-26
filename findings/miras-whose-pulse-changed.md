---
id: miras-whose-pulse-changed
name: "Four red giants whose pulse changed, led by OGLE-BLG-LPV-225280, which sped up from 258 to 198 days within 15 years (also V0646 CrA, OGLE-LMC-LPV-66916, LMC V1325)"
batch_count: 4
short_description: "OGLE and Gaia independently detected the pulse of a red giant speeding up; three others slowed down"
claim: "OGLE and Gaia independently detected the pulse of the Mira OGLE-BLG-LPV-225280 speeding up, from 258 days in 2001 to 2004 (OGLE) to 198 in 2017 to 2019 (Gaia); each survey sees the fall by itself. The Miras V0646 CrA, OGLE-LMC-LPV-66916 and LMC V1325 slowed down by 12 to 24 %."
claim_type: characterization
kind: Mira variables with changing periods
uat:
  - Mira variable stars
  - Variable star period change
  - Asymptotic giant branch stars
  - Long period variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/miras-whose-pulse-changed/figure.webp"
  figure_caption: "Left: three stretches of equal length from the light curve of OGLE-BLG-LPV-225280; the numbers count the maxima, the grey line is a wave with the period given. Right: the period of each star, measured in each survey by itself; horizontal bars show the years used, vertical bars 1 standard error. Open symbols: ASAS-SN after 2020, where the period is close to half a year and less certain."
coords:
  ra_deg: 273.008948
  dec_deg: -28.211746
  epoch_mjd: null
identifiers:
  - "OGLE-BLG-LPV-225280"
  - "Gaia DR4 4050863349471479936"
  - "Gaia DR3 4050863349471479936"
  - "2MASS J18120215-2812421"
  - "WISEA J181202.15-281242.0"
  - "V0646 CrA"
  - "Gaia DR4 6728527071939793792"
  - "Gaia DR3 6728527071939793792"
  - "2MASS J18475375-4039414"
  - "AllWISE J184753.75-403941.6"
  - "IRAS 18443-4043"
  - "TIC 253696718"
  - "OGLE-LMC-LPV-66916"
  - "Gaia DR4 4651080871558650624"
  - "Gaia DR3 4651080871558650624"
  - "2MASS J05321172-7115478"
  - "AllWISE J053211.71-711547.8"
  - "TIC 425057310"
  - "LMC V1325"
  - "OGLE-LMC-LPV-23431"
  - "SHV 0510259-692107"
  - "Gaia DR4 4658230647939694976"
  - "Gaia DR3 4658230647939694976"
  - "2MASS J05100689-6917320"
  - "TIC 40514198"
summary_rows:
  - label: OGLE-BLG-LPV-225280
    value: "258.3 ± 1.6 → 197.7 ± 1.7 days"
    dim: "2001 to 2004 → 2017 to 2019; OGLE and Gaia each see the fall"
  - label: V0646 CrA
    value: "305.2 ± 0.9 → 379.2 ± 2.2 days"
    dim: "1893 to 1909 → 2014 to 2019; Harvard plates, Gaia, ASAS-SN"
  - label: OGLE-LMC-LPV-66916
    value: "322.1 ± 1.3 → 367.8 ± 1.8 days"
    dim: "2001 to 2005 → 2014 to 2019; OGLE, Gaia"
  - label: LMC V1325
    value: "421.3 ± 2.1 → 471.0 ± 3.3 days"
    dim: "1997 to 2003 → 2014 to 2019; OGLE, then Gaia and ASAS-SN"
  - label: Cause
    value: "open"
    dim: "A thermal pulse is possible, not shown"
reproduce:
  command: "python3 findings/code/miras-whose-pulse-changed/verify.py"
  files:
    - path: findings/code/miras-whose-pulse-changed/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/miras-whose-pulse-changed/stars.csv
      label: "The four stars: positions, names, published periods"
    - path: findings/code/miras-whose-pulse-changed/verify.py
      label: "Measures every period and recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/miras-whose-pulse-changed/quoted.py
      label: "The quoted numbers that verify.py compares with"
    - path: findings/code/miras-whose-pulse-changed/windows.csv
      label: "Which years of which survey each period uses"
    - path: findings/code/miras-whose-pulse-changed/periods.csv
      label: "All 28 periods with errors, as in the figure"
    - path: findings/code/miras-whose-pulse-changed/light_blg225280.csv
      label: "Light curve of OGLE-BLG-LPV-225280 (OGLE, Gaia, ASAS-SN)"
    - path: findings/code/miras-whose-pulse-changed/light_v0646cra.csv
      label: "Light curve of V0646 CrA (Harvard plates, Gaia, ASAS-SN)"
    - path: findings/code/miras-whose-pulse-changed/light_lmc66916.csv
      label: "Light curve of OGLE-LMC-LPV-66916 (OGLE, Gaia)"
    - path: findings/code/miras-whose-pulse-changed/light_lmcv1325.csv
      label: "Light curve of LMC V1325 (OGLE, Gaia, ASAS-SN)"
    - path: findings/code/miras-whose-pulse-changed/ogle_bulge_miras.csv
      label: "Periods of 6,417 bulge Miras in the two OGLE catalogues"
    - path: findings/code/miras-whose-pulse-changed/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/miras-whose-pulse-changed/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "OGLE-III and OGLE-IV I-band light curves; Gaia DR4 epoch photometry; ASAS-SN light curves; Harvard plate photometry (DASCH DR7); OGLE catalogues of Miras (VizieR J/AcA/63/21, J/ApJS/260/46)"
credit:
  observed_by: "OGLE; ESA Gaia; ASAS-SN; Harvard College Observatory plates (DASCH)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves"
  found_by: "The stars and their single periods: OGLE, GCVS, Gaia DR4 and others (see text). The changes: Josh Ludan, with AI agents (Claude)"
data:
  survey: "OGLE; Gaia; ASAS-SN; DASCH"
  release: "OGLE-III, OGLE-IV; Gaia DR4; ASAS-SN to October 2026; DASCH DR7"
  usage_rules: "Public data. Cite the OGLE papers (Soszynski et al. 2009, 2013; Iwanek et al. 2022), ESA/Gaia/DPAC, ASAS-SN and DASCH at Harvard College Observatory"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv", "SIMBAD", "VizieR", "VSX and GCVS (copies)", "Gaia DR4", "Skydex"]
  result: "Known: all four stars as Miras, each with single periods in catalogues that differ from one another (stars.csv). NASA ADS (25 December 2026, all names) and the papers SIMBAD lists for each star gave none that reports the changes described here. LMC V1325 stands in a table of possible period changes in arXiv:astro-ph/0404561 with 381 (1980s) and 410 days (OGLE-II), below that paper's mark of 10 % and without remark; we know of no paper that connects them with today's longer period. None of the four is among the stars with changing periods in arXiv:astro-ph/0504527 (547 Miras) or arXiv:2302.02206 (548 Miras). arXiv:2611.40404 sets OGLE-LMC-LPV-66916 aside as an outlier among OGLE pulse shapes and does not mention its period changing. Nothing on Skydex by position. Full log: findings/code/miras-whose-pulse-changed/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Miras are old red giants that swell and shrink about once a year, and brighten and fade as they do. Their beat is usually steady, but in one of them the time between pulses shrank by almost a quarter within 15 years, and three others have slowed down.

## Introduction

A giant that shrinks pulses faster, one that swells pulses more slowly, so a changing period shows a star changing within a human lifetime. About one known Mira in a hundred does this (Uttenthaler et al. 2011, arXiv:1105.2198). The best case is T UMi, whose period fell by 3.8 ± 0.4 days per year (Szatmáry et al. 2003, arXiv:astro-ph/0211284), most likely because of a thermal pulse: a flash of helium burning deep inside (Molnár et al. 2019, arXiv:1905.00597). Lately it is rising again (OEJV 274, 2026).

## Methods

We compared old and new periods in public catalogues and measured the period in each survey by itself, in separate stretches of years. Large changes are rare: of 6,417 Miras in both OGLE catalogues of the Milky Way's bulge (Soszyński et al. 2013, arXiv:1304.2787; Iwanek et al. 2022, arXiv:2203.16552), 18 differ by 10 to 40 %.

## Results

| Star (RA, Dec) | Period before (days) | Period after (days) | Change | Who saw it |
|---|---|---|---|---|
| OGLE-BLG-LPV-225280 (273.00895, −28.21175) | 258.3 ± 1.6 (2001–04) | 197.7 ± 1.7 (2017–19) | −23 % | OGLE alone: 258 to 214. Gaia alone: 216 to 198 |
| V0646 CrA (281.97401, −40.66153) | 305.2 ± 0.9 (1893–1909) | 379.2 ± 2.2 (2014–19) | +24 % | Harvard plates alone: 305 to 332. Gaia and ASAS-SN: the period now |
| OGLE-LMC-LPV-66916 (83.04884, −71.26329) | 322.1 ± 1.3 (2001–05) | 367.8 ± 1.8 (2014–19) | +14 % | OGLE alone: 322 to 339. Gaia: the later period |
| LMC V1325 (77.52890, −69.29220) | 421.3 ± 2.1 (1997–2003) | 471.0 ± 3.3 (2014–19) | +12 % | OGLE: the earlier period. Gaia and ASAS-SN: the later one |

**OGLE-BLG-LPV-225280.** From 2014 to 2016 OGLE and Gaia watched together and agree: 214.4 ± 1.2 and 216.4 ± 2.6 days. The period fell by 3.6 days per year in OGLE and by 7.5 ± 1.2 in Gaia. ASAS-SN has 196 ± 2 days for 2018 to 2020 and suggests about 180 by 2025, but so close to half a year the seasons can mimic a pulse.

**The three that slowed down.** On the Harvard plates the period of V0646 CrA grows in each of five stretches from 1893 to 1952, up to 331.5 ± 5.3 days; we have no data from 1952 to 2014. OGLE-LMC-LPV-66916 had two maxima per pulse in the OGLE years, which the fit allows for; MACHO and EROS-2 list 319 and 320 days. For LMC V1325 no single survey shows the whole change, but older periods fit a slow growth: 381 days in the 1980s and 410 in OGLE's first years (compared by Groenewegen 2004, arXiv:astro-ph/0404561), 405 from MACHO (Riebel et al. 2010) and 407 from EROS-2 (Spano et al. 2011).

**Already public:** the stars, their type and single periods. OGLE lists 257.5 and later 223.5 days for the first star, without comment; Gaia DR4 lists 206, 373, 369 and 476 days (table order).

## Discussion

**Cause.** If the period goes roughly as the radius squared (Vassiliadis & Wood 1993), OGLE-BLG-LPV-225280 has shrunk by about an eighth. A thermal pulse as in T UMi is possible, not shown. A sudden switch to another way of pulsing is unlikely, because the periods in between are seen. The others may only be wandering: in about 17 years at least 30 of 370 variable giants in the Magellanic Clouds changed their periods by more than 10 % (Groenewegen 2004).

**Limits.** The errors are statistical; some Miras also wander by up to 10 % over decades (arXiv:2302.02206). The distance of the first star is unknown.

**What would settle it:** weekly images of OGLE-BLG-LPV-225280 in the I band over two seasons. A period still falling below 180 days would favour a thermal pulse; one that soon turns back would point to wandering.
