---
id: century-test-ellipsoidal-companions-harvard-plates
name: "A century of steady waves in 13 candidates for unseen companions"
short_description: "Old Harvard plates show the double brightness wave of 13 stars with suspected unseen companions"
claim: "Harvard plates from 1890 to 1990 show the double brightness wave of 13 out of 51 tested candidates for unseen companions, at the orbital periods measured today. In ASAS J091029-4855.5 the wave stays in step from 1899 to 2016, and its 8.1-hour period changes by less than 8e-9 days per year."
claim_type: measurement
kind: century-long test of ellipsoidal variables
hunt: ellipsoidal-compact-companions
uat:
  - Ellipsoidal variable stars
  - Compact binary stars
  - Photographic photometry
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 137.61938
  dec_deg: -48.92360
  epoch_mjd: null
identifiers:
  - "ASAS J091029-4855.5"
  - "Gaia DR4 5326021891021427840"
  - "Gaia DR4 6648454003772324608"
  - "TYC 7182-1579-1"
  - "HD 300315"
  - "Gaia DR4 757599245666062720"
  - "Gaia DR4 3344089887749564160"
summary_rows:
  - label: Candidates tested
    value: "51, with 30,697 plate measurements"
    dim: "from entries of this hunt; at least 150 good plates each"
  - label: Double wave found on the plates
    value: "13 stars"
    dim: "false-alarm probability below 0.001 for each star"
  - label: Controls
    value: "0 of 47 comparison stars, 0 of 585 wrong periods"
    dim: "same search and same limit"
  - label: ASAS J091029-4855.5
    value: "period 0.3383381 d, in step from 1899 to 2016"
    dim: "period change below 8e-9 days per year (95 %)"
  - label: Not explained by drifting spots
    value: "Gaia DR4 757599245666062720 and 3344089887749564160"
    dim: "an earlier census had put both into its class for spotted or drifting rotators"
viewer_data:
  plot:
    mode: scatter
    title: "ASAS J091029-4855.5: the same wave in three eras"
    x_label: "Phase of the 8.1-hour orbit (0 = conjunction from Gaia velocities)"
    y_label: "Brightness change (mag, fainter is down)"
    invert_y: true
    series:
      - label: "Harvard plates 1899–1940"
        points: [[0.05, 0.151], [0.15, -0.014], [0.25, -0.162], [0.35, -0.063], [0.45, 0.075], [0.55, 0.087], [0.65, -0.020], [0.75, -0.064], [0.85, -0.025], [0.95, 0.108]]
      - label: "Harvard plates 1940–1989"
        points: [[0.05, 0.197], [0.15, -0.009], [0.25, -0.175], [0.35, -0.061], [0.45, 0.052], [0.55, 0.080], [0.65, -0.028], [0.75, -0.135], [0.85, 0.022], [0.95, 0.080]]
      - label: "Gaia 2014–2016"
        points: [[0.05, 0.164], [0.15, -0.068], [0.25, -0.114], [0.35, -0.054], [0.45, 0.041], [0.55, 0.050], [0.65, -0.077], [0.75, -0.095], [0.85, -0.037]]
reproduce:
  command: "python findings/code/century-test-ellipsoidal-companions-harvard-plates/analyze.py"
  files:
    - path: findings/code/century-test-ellipsoidal-companions-harvard-plates/analyze.py
      label: "Repeats the search, the controls and the period-change limit"
    - path: findings/code/century-test-ellipsoidal-companions-harvard-plates/stars.csv
      label: "The 51 candidates with positions and orbital periods"
    - path: findings/code/century-test-ellipsoidal-companions-harvard-plates/plates_a.csv
      label: "Plate brightness, part 1"
    - path: findings/code/century-test-ellipsoidal-companions-harvard-plates/plates_b.csv
      label: "Plate brightness, part 2"
    - path: findings/code/century-test-ellipsoidal-companions-harvard-plates/modern.csv
      label: "ASAS and Gaia DR3 brightness of the detected stars"
    - path: findings/code/century-test-ellipsoidal-companions-harvard-plates/comparison_stars.csv
      label: "Search result for 47 comparison stars"
  data_inputs: "DASCH DR7 light curves from the public StarGlass service (APASS calibration); ASAS-3 V light curves; Gaia DR3 epoch photometry (VizieR I/355/epphot); periods from the Skydex entries of this hunt"
credit:
  observed_by: "Harvard College Observatory (DASCH), ASAS, ESA Gaia"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "The candidates and their orbits come from ESA Gaia DR4 and earlier Skydex entries; the plate test is by SputnikKaputtnik"
data:
  survey: "DASCH"
  release: "DASCH DR7"
  usage_rules: "Public archive data; credit DASCH, ASAS and ESA Gaia."
known_check:
  date: "2026-12-25"
  sources: ["ADS search", "VSX", "Skydex"]
  result: "No entry of this hunt used photographic plates, and an ADS full-text search for five of the stars gave no paper. VSX lists 12 of the 13 stars as variables, often as rotating stars or Cepheids at half the orbital period; ASAS J061408+1257.5 (Gaia DR4 3344089887749564160) is already listed as ellipsoidal. SIMBAD and NED were not reachable."
reported_to: "not yet"
---

## Plain-language summary

A heavy unseen companion pulls its star into an egg shape, so the star brightens and fades twice in every orbit. We looked for this double wave on photographic plates from a whole century. We found it in 13 stars. In the best case it has kept time since 1899.

## Introduction

Star spots can imitate the double wave. Spots move and change, but a wave caused by the shape of the star must follow the orbit for decades. The candidates of this hunt were found with data from about 2000 onwards, so old plates are an independent test.

## Methods

We collected 92 candidates: 37 discussed in entries of this hunt and 55 bright stars from the [northern census](https://skydex.org/northern-gaia-dr4-ztf-chromatic-ellipsoidal-null-census). For 51 of them the digitised Harvard plates ([DASCH](https://arxiv.org/abs/1211.1051)) give at least 150 good measurements.

We removed plates with quality warnings, the median of each plate series and slow changes over several years. Then we searched for a wave at half the known orbital period, allowing a difference of 0.04 %. As controls we repeated the search for 47 neighbouring stars and for the same candidates with periods of other stars.

## Results

**Detections.** The plates show the wave in 13 stars, with half amplitudes of 0.03 to 0.13 mag. When we split the plates of each star into three eras, the wave stays in step within the errors.

**Best case.** ASAS J091029-4855.5 is a [white dwarf candidate](https://skydex.org/asas-j091029-4855-single-lined-dark-companion) with an 8.1-hour orbit. One constant period fits the plates and the Gaia brightness from 1899 to 2016. With this period, the star is faintest at the times expected from the Gaia velocities, within 2 ± 2 degrees of the orbit. The period changes by less than 8e-9 days per year, which speaks against fast mass exchange.

**Stars set aside before.** The northern census put Gaia DR4 757599245666062720 and 3344089887749564160 into its class for spotted or drifting rotators. Their waves stay in step for about 90 years, so drifting spots do not explain them.

## Discussion

A steady wave confirms the egg shape, but not what the companion is. TYC 7182-1579-1 shows this well: its wave is steady, yet [Gaia spectra](https://skydex.org/tyc-7182-1579-1-gaia-dr4-ellipsoidal-compact-companion) point to a second, cool star. The two census stars may also have normal companions.

There are further limits. Waves below about 0.03 mag are usually lost in the plate errors, so the 38 stars without a detection are not refuted. The best period was chosen from the plates themselves, which makes the three eras agree more easily. For three stars, Gaia DR4 6847434375394217216, 232673187472943872 and 257219200446399488, the plates and the modern data can be joined with more than one period. Plate times were not corrected for the light travel time to the Sun. For ASAS J091029-4855.5 this is at most 4 minutes, and a test with the correction gave the same result.
