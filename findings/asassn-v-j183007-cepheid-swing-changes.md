---
id: asassn-v-j183007-cepheid-swing-changes
name: "ASASSN-V J183007.85-124008.1, a star whose heartbeat swells and fades every four years"
short_description: "ASAS-SN, Gaia and ASAS-3 independently detected a Cepheid whose beat swells and fades; the cycle lasts four years"
claim: "ASAS-SN (2015-2026) followed the 5.23-day beat of the Cepheid ASASSN-V J183007.85-124008.1 through three swells and saw its swing change by a factor of about five, in a cycle of about 1,400 days. Gaia, which separates the star from its neighbour, independently shows the same fall, from 0.18 mag in late 2017 to 0.06 in 2018. ASAS-3 (2001-2009) by itself gives the same cycle, 1,450 ± 40 days. One cycle of 3.9 years fits all three, and the Bochum survey, left out of the fit, saw its swell of 2013. Two close beats do not explain it."
claim_type: measurement
kind: Cepheid with a swing that changes in a cycle
uat:
  - Cepheid variable stars
  - Stellar pulsations
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/asassn-v-j183007-cepheid-swing-changes/figure.webp"
  figure_caption: "Top: full swing of the 5.23-day beat, half year by half year, as each telescope measured it; bars are 1 standard error. The grey line is one cycle of 3.9 years fitted to ASAS-3, ASAS-SN and Gaia together, dotted where these three have no images; Bochum was left out of the fit and tests it. ASAS-3 and ASAS-SN include the steady light of a neighbour, which makes their swings smaller. TESS is scaled to the line at its first date, so only its fall is a test. Bottom: the beat when loud and when quiet, on one fixed clock; the ticks mark the brightest moment of the fitted curve, which comes later when the star is quiet."
coords:
  ra_deg: 277.532721
  dec_deg: -12.668930
  epoch_mjd: null
identifiers:
  - "ASASSN-V J183007.85-124008.1"
  - "TIC 432506294"
  - "ASAS J183008-1240.1"
  - "Gaia DR4 4152927814080345728"
  - "Gaia DR3 4152927814080345728"
  - "2MASS J18300785-1240080"
  - "AllWISE J183007.85-124008.1"
  - "UCAC4 387-096786"
summary_rows:
  - label: Beat
    value: "5.2306 days"
    dim: "ASAS-SN, Gaia and ASAS-3 together, 2001 to 2026"
  - label: Swing in ASAS-SN
    value: "0.04 to 0.26 mag"
    dim: "Neighbour's steady light included"
  - label: Swing in Gaia and Bochum
    value: "0.04 to 0.24 mag"
    dim: "Star alone, all visible and red light"
  - label: Cycle of the swing
    value: "3.9 years"
    dim: "Rises for about 2.4 years, falls in about 1.5 years"
  - label: Next maximum
    value: "around autumn of 2028"
    dim: "If the cycle holds"
reproduce:
  command: "python3 findings/code/asassn-v-j183007-cepheid-swing-changes/verify.py"
  files:
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/README.md
      label: "What each file is, tests and limits in more detail"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/verify.py
      label: "Recomputes every quoted number and compares it with the text (standard library, some seconds)"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/swings.csv
      label: "Swing by telescope and season, with errors; star and comparison star"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/cycles.csv
      label: "The cycle found in each telescope by itself, and how well other readings fit"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/trials.csv
      label: "3,000 artificial steady stars on the same dates"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/joint.csv
      label: "One cycle for all telescopes: fit against cycle length"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/curve.csv
      label: "Swing of that cycle against time, to 2032"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/asassn.csv
      label: "ASAS-SN light, 2015 to 2026, one value for each camera and night"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/asassn_comparison.csv
      label: "The steady star in ASAS-SN"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/asas3.csv
      label: "ASAS-3 light, 2001 to 2009"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/asas3_comparison.csv
      label: "The steady star in ASAS-3"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/gaia_dr4.csv
      label: "Gaia DR4 light in three bands, 2014 to 2019"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/gaia_dr4_neighbour.csv
      label: "Gaia DR4 light of the neighbour 9.4 arcsec away"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/gaia_dr4_velocity.csv
      label: "Gaia DR4 velocities of the star, 2015 to 2018"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/bochum.csv
      label: "Bochum light of star and neighbour in two colours, 2010 to 2019"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/tess.csv
      label: "Our photometry of two TESS sectors, half-hour averages"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/light_shares.csv
      label: "Brightness of star and neighbour in each kind of light"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/cepheids.csv
      label: "399 Cepheids of Gaia DR4 for comparison"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/measure.py
      label: "Measures the swings (needs numpy)"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/cycle.py
      label: "Searches each telescope for a cycle and makes the artificial stars (needs numpy)"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/joint.py
      label: "Fits one cycle to all (needs numpy)"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/fetch_light.py
      label: "Fetches the ASAS-SN, ASAS-3, Gaia and Bochum light curves"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/tess_photometry.py
      label: "Measures the TESS images"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/asassn-v-j183007-cepheid-swing-changes/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ASAS-SN Sky Patrol V3 light curves; ASAS-3 light curves; Gaia DR4 epoch photometry and epoch velocities; Bochum Galactic Disk Survey (GAVO data centre); TESS full-frame images, sectors 80 and 92 (MAST TESScut)"
credit:
  observed_by: "ASAS-SN; ASAS (University of Warsaw, Las Campanas); ESA Gaia; Bochum Galactic Disk Survey (Ruhr University Bochum); NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves and TESS images"
  found_by: "Variable star and Cepheid: ASAS-SN and VSX. Changing swing and its cycle: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ASAS-SN; ASAS-3; Gaia; Bochum Galactic Disk Survey; TESS"
  release: "ASAS-SN Sky Patrol V3, 2015 to 2026; ASAS-3, 2001 to 2009; Gaia DR4; Bochum survey, 2010 to 2019; TESS sectors 80 and 92"
  usage_rules: "Public data. Credit ASAS-SN (Shappee et al. 2014, Kochanek et al. 2017, Sky Patrol V3), ASAS, ESA/Gaia/DPAC, the Bochum Galactic Disk Survey and GAVO, NASA/MIT/TESS and MAST"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (all tables by position)", "VSX (VizieR copy)", "Gaia DR3", "Gaia DR4", "SIMBAD (mirror)", "OGLE list of Milky Way Cepheids", "Transient lists 2000 to 2026", "arXiv", "Zenodo", "NASA ADS", "Skydex"]
  result: "Known Cepheid. VSX (VizieR copy) lists it as an overtone Cepheid (DCEPS, 5.2313 d, V 12.03 to 12.22), Gaia DR4 as a fundamental one (5.23331 d, one swing of 0.158 mag in G); Gaia DR3 and SIMBAD have it among long-period variables. The OGLE list of Milky Way Cepheids does not contain it. We found no earlier report that its swing changes: nothing under its names on arXiv (7 names) and Zenodo (7 names), nor by position on Skydex or in the yearly transient lists; it is not named in the Gaia DR4 Cepheid paper (arXiv:2612.03559), the TESS study of overtone Cepheids (arXiv:2510.05017) or the OGLE study of modulated Milky Way Cepheids (arXiv:2106.02872). SIMBAD knows one paper, the Gaia DR3 list of long-period variables. NASA ADS full text (23 December 2026): no paper names the star. Full log: findings/code/asassn-v-j183007-cepheid-swing-changes/searches.json."
reported_to: "not yet"
---

## Plain-language summary

ASASSN-V J183007.85-124008.1 is a Cepheid of 11th magnitude in Scutum, a giant star that swells and shrinks like a beating heart. Its 5.23-day beat grows to about five times its quietest strength and fades again, over and over, every 3.9 years.

## Introduction

Most Cepheids beat with much the same strength for as long as anyone has watched. Strong, repeating changes are rarely documented in the Milky Way. The nearest relative is ASAS J160125-5150.3 (3.4 years, Berdnikov et al. 2017, doi:10.1007/s10509-017-3088-x), whose beat of 5.02 days is almost the same. Others are V473 Lyrae (3.3 and 14.5 years, arXiv:1406.0494), ASAS J103158-5814.7 (arXiv:2405.19840) and TYC 7662-1647-1 (Skydex tyc-7662-1647-1-swing-grows-and-collapses).

## Methods

We fitted the beat, half year by half year, to light curves of ASAS-SN, ASAS-3, Gaia DR4 and the Bochum survey, and to our own photometry of two TESS sectors. "Swing" is the full height of the fitted wave. ASAS-SN, Gaia and ASAS-3 were then searched one by one for a cycle between 120 and 6,000 days. A steady star 2.7 arcminutes away, treated alike, stays below 0.02 mag in ASAS-SN and shows no cycle there or in ASAS-3.

## Results

| Telescope | Loud (mag) | Quiet (mag) | Cycle by itself (days) |
|---|---|---|---|
| ASAS-SN (V to 2018, then g) | 0.26 ± 0.01 (2017), 0.24 ± 0.01 (2020), 0.25 ± 0.01 (2024) | 0.05 ± 0.01 (2018), 0.04 ± 0.01 (2022), 0.06 ± 0.01 (2026) | 1,390 to 1,410 |
| Gaia, star alone | 0.18 ± 0.01 (late 2017) | 0.08 ± 0.01 (2015), 0.060 ± 0.003 (2018) | one swell seen, too few for a cycle |
| ASAS-3 | 0.26 ± 0.03 (early 2005), 0.32 ± 0.04 (late 2008) | 0.04 ± 0.04 (2002), 0.05 ± 0.02 (2006) | 1,449 ± 36 |
| Bochum, star alone | 0.24 ± 0.01 (2013), 0.19 ± 0.01 (2017) | 0.05 ± 0.01 (2010), 0.04 ± 0.02 (2014), 0.05 ± 0.01 (2018) | too few nights |

**One cycle, seven swells.** ASAS-SN, Gaia and Bochum watched the same fall from 2017 to 2018. A common cycle of 1,430 days fits ASAS-SN, Gaia and ASAS-3 from 2001 to 2026, though single cycles may differ by some weeks: ASAS-SN alone prefers 1,390 to 1,410 days. Bochum, left out of the fit, follows it through 2010, 2013 and 2014. None of 3,000 artificial steady stars on the same dates imitates the cycle.

**Slow rise, quick fall.** The swing grows for about 2.4 years and fades in about 1.5 years. When quiet, the beat also runs late by a tenth of a beat, half a day.

**TESS** saw the swing fall by 28% from July 2024 to May 2025, as in ASAS-SN.

## Discussion

**Not two beats in step.** Two close beats would have to drift in and out of step every 3.8 years. They would grow as fast as they fade and keep time at both extremes, and they fit worse: chi-square 2,060 against 1,430 in ASAS-SN (1,304 nights), 209 against 107 in Gaia (83 points). This is one beat whose size and timing change, as in RR Lyrae stars with the Blazhko effect. The cause is unknown.

**Not the neighbour.** A star 9.4 arcsec away adds about 45% of the light in V, 60% in g and 13% in TESS. Gaia and Bochum separate the two, and Gaia shows it steady to 0.002 mag. Its light only makes all swings smaller; the star alone swings by 0.09 to 0.5 mag in V.

**Limits.** The swell of 2013 rests on Bochum alone. The kind of beat is open: VSX says overtone, Gaia DR4 fundamental. By Gaia's distance the star lies 0.1 mag from the overtones and 0.7 mag brighter than the fundamental Cepheids, which favours the overtone.

The swing was low in 2026 and should peak around the autumn of 2028, give or take three months. Gaia's 25 public velocities, four of them from 2018, fit a surface that moves less when quiet, if the star's mean velocity is constant. Velocities over a whole quiet beat would settle it.
