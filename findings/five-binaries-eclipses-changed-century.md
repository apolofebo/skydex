---
id: five-binaries-eclipses-changed-century
name: "Five known eclipsing stars whose eclipses changed over a century (AN Puppis, DN Cep and 3 more)"
batch_count: 5
short_description: "Harvard plates and Gaia each measured five double stars' eclipses in their own time: two now dim less, three dim more."
claim: "Harvard plates and Gaia each measured the main eclipses of five known binaries in their time: AN Puppis lost 65% of its blue light before 1940, 28% today, DN Cep 59% and 27%; CW Vel (amount uncertain), V1216 Sco and ASAS J065416-0751.8 now lose 1.4 to 2.6 times as much. The change is a comparison; TESS alone sees AN Puppis fading. Colour, drifting periods and added light (AN Puppis: tested only from 2019) do not explain it. Gaia DR4 lists four outer orbits; tipping by third stars is not shown."
claim_type: measurement
kind: eclipsing binaries with changing eclipses
uat:
  - Eclipsing binary stars
  - Close binary stars
  - Trinary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/five-binaries-eclipses-changed-century/figure.webp"
  figure_caption: "Light lost in the middle of the main eclipse, 1890 to 2026, on the same scale for all five stars (last one: ASAS J065416-0751.8). TESS sees red light and includes neighbour stars, which makes its eclipses look somewhat shallower."
coords:
  ra_deg: 112.524380
  dec_deg: -21.439976
  epoch_mjd: null
identifiers:
  - "AN Pup"
  - "AN Puppis"
  - "TIC 456656536"
  - "Gaia DR4 5619963405450401536"
  - "Gaia DR3 5619963405450401536"
  - "TYC 5991-3104-1"
  - "BD-21 1971"
  - "CPD-21 2250"
  - "2MASS J07300585-2126239"
  - "AllWISE J073005.85-212623.9"
  - "UCAC4 343-030178"
  - "ASAS J073006-2126.4"
  - "DN Cep"
  - "TIC 330233600"
  - "Gaia DR4 2006159196548316544"
  - "Gaia DR3 2006159196548316544"
  - "2MASS J22133290+5558249"
  - "AllWISE J221332.91+555824.9"
  - "TYC 3986-116-1"
  - "CW Vel"
  - "TIC 401524492"
  - "Gaia DR4 5323479304755873152"
  - "Gaia DR3 5323479304755873152"
  - "2MASS J09022128-5250290"
  - "AllWISE J090221.27-525028.9"
  - "TYC 8582-273-1"
  - "V1216 Sco"
  - "HD 326440"
  - "TIC 247315421"
  - "Gaia DR4 5964740324591287424"
  - "Gaia DR3 5964740324591287424"
  - "2MASS J16545772-4356272"
  - "AllWISE J165457.69-435627.0"
  - "TYC 7880-1749-1"
  - "ASAS J065416-0751.8"
  - "TIC 123888584"
  - "Gaia DR4 3051136834282738048"
  - "Gaia DR3 3051136834282738048"
  - "2MASS J06541606-0751513"
  - "AllWISE J065416.06-075151.3"
summary_rows:
  - label: AN Puppis
    value: "65 ± 3% of the light before 1940, 28% today"
    dim: "Blue light lost at mid-eclipse: Harvard plates, then Gaia in 2014-2017. TESS sees it still fading: 26% of the red light in 2019, 22% in late 2026"
  - label: DN Cep
    value: "59 ± 4% before 1940, 27% today"
    dim: "On Harvard plates of 1965-1993 already down to 34 ± 3%"
  - label: CW Vel
    value: "62 ± 3% before 1940, 85% today"
    dim: "Bamberg plates show today's depth in 1964-1970, Harvard plates up to 1993 do not"
  - label: V1216 Sco
    value: "17 ± 1% before 1940, 33% today"
    dim: "The second eclipse deepened as well"
  - label: ASAS J065416-0751.8
    value: "19 ± 3% before 1940, 49% today"
    dim: "The change shows only between the plates and later surveys. The second eclipse deepened as well"
  - label: Cause
    value: "not settled"
    dim: "Gaia DR4 lists an outer orbit of 316 to 1,255 days for four of the five, none for AN Puppis; the angle between the orbits is unknown"
viewer_data:
  export_pill: "Five eclipsing stars whose eclipses changed over a century"
reproduce:
  command: "python3 findings/code/five-binaries-eclipses-changed-century/verify.py"
  files:
    - path: findings/code/five-binaries-eclipses-changed-century/verify.py
      label: "Fits all eclipses again, recomputes the quoted numbers and compares them with this text (standard library, seconds)"
    - path: findings/code/five-binaries-eclipses-changed-century/stars.csv
      label: "The five stars: positions, names, periods, clocks, Gaia DR4 values and outer orbits"
    - path: findings/code/five-binaries-eclipses-changed-century/depth_per_era.csv
      label: "Depth of the eclipses for every span of years on Harvard plates, and in three Gaia colours, all five stars"
    - path: findings/code/five-binaries-eclipses-changed-century/other_surveys.csv
      label: "The same for Bamberg plates, ASAS-3 and TESS"
    - path: findings/code/five-binaries-eclipses-changed-century/plates.csv
      label: "Brightness of the four stars besides AN Puppis, and of their neighbours, on Harvard plates"
    - path: findings/code/five-binaries-eclipses-changed-century/gaia_visits.csv
      label: "Brightness of these four in Gaia, visit by visit, 2014 to 2017"
    - path: findings/code/five-binaries-eclipses-changed-century/eclipse_shape.csv
      label: "Shape of both eclipses of these four as TESS sees it, used in their fits"
    - path: findings/code/five-binaries-eclipses-changed-century/comparison_stars.csv
      label: "Old plate depth and Gaia depth of 3,505 known binaries"
    - path: findings/code/five-binaries-eclipses-changed-century/same_plate_neighbours.csv
      label: "Old depths of 72 other binaries on the very same plates"
    - path: findings/code/five-binaries-eclipses-changed-century/second_fit.csv
      label: "All old depths of these four again, from an independent reduction of the plates"
    - path: findings/code/five-binaries-eclipses-changed-century/outer_orbits.csv
      label: "The 416 searched stars with an outer orbit in Gaia DR4"
    - path: findings/code/five-binaries-eclipses-changed-century/normal_brightness.csv
      label: "Brightness between eclipses on plates, against neighbours"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_plates.csv
      label: "AN Puppis: brightness on Harvard and Bamberg plates, 1889 to 1989"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_visible_light.csv
      label: "AN Puppis: brightness in ASAS-3 and Gaia, 2000 to 2017"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_tess_folded.csv
      label: "AN Puppis: TESS brightness through the orbit, seven sectors, two apertures"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_tess_eclipses.csv
      label: "AN Puppis: time and depth of 119 eclipses in TESS"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_tess_brightness.csv
      label: "AN Puppis: total brightness in every TESS sector"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_tess_clock_check.csv
      label: "Eclipse times of AN Puppis and the nearby binary V610 Puppis in TESS, measured alike"
    - path: findings/code/five-binaries-eclipses-changed-century/an_pup_comparison_stars.csv
      label: "96 other known binaries measured like AN Puppis on Harvard plates, with their depth in Gaia"
    - path: findings/code/five-binaries-eclipses-changed-century/tilt_estimate.py
      label: "Rough estimate of how far four of the pairs tipped and what a third star can do"
    - path: findings/code/five-binaries-eclipses-changed-century/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/five-binaries-eclipses-changed-century/README.md
      label: "Data, methods, counts and limits in more detail; next eclipses of AN Puppis for observers"
  data_inputs: "DASCH DR7 (Harvard plates); APPLAUSE DR4 (Bamberg plates); ASAS-3; Gaia DR3 epoch photometry; Gaia DR4; TESS full-frame images (TESScut); VSX"
credit:
  observed_by: "Harvard College Observatory (DASCH); Bamberg Observatory (APPLAUSE); ASAS; ESA Gaia; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binaries: GCVS, ASAS (AN Puppis as a variable star: Hoffmeister 1930). Outer orbits: Gaia DR4. DN Cep's shallower eclipse: noted by Zakirov et al. 1993. Other changes: Josh Ludan, with AI agents (Claude)"
data:
  survey: "DASCH; APPLAUSE; ASAS-3; Gaia; TESS"
  release: "DASCH DR7; APPLAUSE DR4; ASAS-3 (2000 to 2009); Gaia DR3 and DR4; TESS sectors 6 to 111"
  usage_rules: "Public data; credit the surveys, AAVSO VSX and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "GCVS", "VizieR", "SIMBAD", "Gaia DR3", "Gaia DR4", "arXiv", "Crossref", "Zenodo", "GitHub", "Skydex"]
  result: "All five are known eclipsing binaries in VSX (all but ASAS J065416-0751.8 also in the GCVS), without a remark on a change. AN Puppis was reported as a variable star in 1930 (AN 240, 193). For DN Cep the 4th edition of the GCVS gives 1.0 mag on photographic plates and the current one 0.49 mag in V. Zakirov, Azimov & Umarov (1993, IBVS 3926) measured this V depth in 1990 to 1992 and already note that the eclipse was 0.5 mag deep in blue light but near 1.0 mag on photographic plates. V1216 Sco was studied in detail with TESS and spectra (arXiv:2501.03770; Zenodo 13641509): 11.7 and 4.3 solar masses. Its authors note in passing that the eclipse depths can vary slightly from one TESS sector to the next; a change over decades or a third star is not mentioned. The ASAS-SN catalogue of variable stars lists all five (AN Puppis without a period), the ZTF catalogue of periodic variables none. The outer orbits stand in the Gaia DR4 tables; that of V1216 Sco is also in the Skydex entry gaia-dr4-bh-impostor-triples. Beyond this note on DN Cep we found no earlier report that these eclipses change. Searched under 10 to 15 names per star in arXiv, Zenodo and on the web: catalogues only, besides the paper on V1216 Sco. None of the five is in the lists of oval or turning orbits J/MNRAS/378/179, J/ApJS/235/41 and J/A+A/619/A85, in the open tables on changing eclipse depths of Zenodo 25292580 and 25013090, or in Zenodo 25451082; about 1,100 further VizieR lists of binaries and variable stars, searched by position, say nothing on a change. J/MNRAS/520/2386 lists DN Cep as spotted, with a second period of 3.27 days: no rival report, as spots strong enough to change its eclipses this much would also change its brightness between them. SIMBAD lists 10 papers for AN Puppis (titles read), 18 for DN Cep, 19 for CW Vel and 26 for V1216 Sco (titles not read); it does not know the name of the fifth star. NASA ADS full text, asked for seven names and numbers of AN Puppis, knows only the ASAS catalogue. NASA ADS full text (23 December 2026): besides IBVS 3926 no earlier report of this result under any of their names. Not reached: Florja 1937, a study of 77 variable stars that probably gives an old depth for AN Puppis; Zenodo 25401404 (124 candidate multiple stars, closed); the observations behind the GCVS depths; the live VSX page of AN Puppis. Full log: findings/code/five-binaries-eclipses-changed-century/searches.json."
reported_to: "not yet"
---

## Plain-language summary

The five stars below are known eclipsing binaries: pairs that block each other's light in turn. Within a century the main eclipses of AN Puppis and DN Cep shrank by more than half; those of the other three now take 1.4 to 2.6 times as much light.

## Introduction

A third star can tip the orbit of a close pair, so that its eclipses deepen or fade, as in HS Hydrae (Davenport et al. 2021, AJ 162, 189). This is rare: Kepler saw changing depths in 43 of 2,878 binaries (Kirk et al. 2016, AJ 151, 68).

## Methods

We measured 5,405 known binaries on Harvard plates of 1885 to 1993 and in Gaia. TESS gives the eclipse shape, neighbour stars correct each plate, and every span of years has its own clock, so a drifting period cannot fake shallow eclipses. AN Puppis was measured more simply: a smooth dip as shape, no neighbour stars, 96 similar binaries as test.

## Results

**Harvard plates and Gaia each saw the eclipses of their time:**

| Star (period in days) | Harvard before 1940 | Harvard 1965-1993 | Gaia 2014-2017 | Outer orbit, Gaia DR4 (days) |
|---|---|---|---|---|
| AN Puppis (2.668) | 65 ± 3% | 44 ± 2% (12 plates) | 28% | none |
| DN Cep (3.306) | 59 ± 4% | 34 ± 3% | 27% | 464 |
| CW Vel (2.361) | 62 ± 3% | 72 ± 2% | 85% | 1,255 |
| V1216 Sco (3.921) | 17 ± 1% | 27 ± 3% | 33% | 750 |
| ASAS J065416-0751.8 (2.448) | 19 ± 3% | 25 ± 6% | 49% | 316 |

Blue light lost at mid-eclipse; V1216 Sco's outer orbit is also in gaia-dr4-bh-impostor-triples. For the last four, a second fit differs by up to 9 percentage points, and none of 72 binaries on the same plates changed as much in the same direction. AN Puppis kept 32% of its old depth in magnitudes, the 96 similar binaries at least 69%.

**AN Puppis keeps fading:** TESS alone shows 26% of the red light lost in 2019, 22% in late 2026. Colour explains at most a third of the drop since the plates. When it began is unknown.

**The other four.** Zakirov et al. (1993, IBVS 3926) already noted DN Cep's halved depth. TESS and, for the last three, ASAS-3 show depths near Gaia's. CW Vel's eclipses deepened, but how much and until when is uncertain: Bamberg plates of 1964-1970 show today's depth, Harvard plates up to 1993 do not. The last two stars' second eclipses deepened too. ASAS J065416-0751.8 has neighbours 44 arcseconds away; sharp plates, which separate them, agree.

**Neither colour nor added light explains it.** Gaia's blue and red depths differ by at most 0.03 mag (CW Vel: 0.31, deeper in blue); the changes are 0.2 to 1.0 mag. Added light would change the brightness between eclipses by 0.3 to 1.0 mag; it stayed within 0.2 (AN Puppis: tested only since 2019).

## Discussion

**Third stars.** Gaia DR4 lists an outer orbit, probably of a third star, for four of five, but only for 8% of all stars searched. For this the pairs would have to tip by about 4 to 12°, possible in a century only if these orbits are strongly tilted.

**Limits.** Plates usually make eclipses 14% shallower than Gaia does; allowing for this, the deepening ones grew 1.3- to 2.2-fold, CW Vel perhaps only 1.1-fold. At most 0.7% of comparison stars differ as much: four blended with neighbours, one that changed itself, one unexplained. All depths before 1940 come from one plate archive.

**How common?** Eight of the 5,405 stars changed by about 0.3 mag or more, at least 1.5 ± 0.5 per 1,000: these except V1216 Sco, and four others such as hd-319866-eclipses-on-and-off.

The cause stays open until spectra and eclipse times over the outer orbits show the tilts.
