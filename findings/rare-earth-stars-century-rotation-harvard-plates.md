---
id: rare-earth-stars-century-rotation-harvard-plates
name: "Century-long rotation of three rare-earth-rich stars"
short_description: "Harvard plates show three stars rich in rare earths turning in step for about 90 years"
claim: "Harvard plates from about 1890 to 1990 show the rotation of three stars rich in rare earths: TYC 5417-664-1 (2.61523 days), BD+60 805 (10.1433 days) and TYC 6808-1379-1 (10.967 days). TESS confirms all three. For BD+60 805 we found no earlier published period."
claim_type: measurement
kind: rotation periods of chemically peculiar stars
hunt: atypical-chemical-abundances
uat:
  - Chemically peculiar stars
  - Stellar rotation
  - Photographic photometry
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 66.10160
  dec_deg: 61.22372
  epoch_mjd: null
identifiers:
  - "BD+60 805"
  - "TIC 148284964"
  - "TYC 5417-664-1"
  - "TYC 6808-1379-1"
  - "HD 101065"
summary_rows:
  - label: Stars tested
    value: "25, with 26,754 plate measurements"
    dim: "rare-earth-rich stars from entries of this hunt"
  - label: BD+60 805
    value: "10.1433 days"
    dim: "plates show two waves per turn (5.07166 ± 0.00007 d); TESS finds 10.2 d"
  - label: TYC 5417-664-1
    value: "2.61523 ± 0.00002 days"
    dim: "found blindly on the plates; TESS finds 2.61 d"
  - label: TYC 6808-1379-1
    value: "10.9670 ± 0.0004 days"
    dim: "found near its K2 period of 10.93 d; TESS finds 11.1 d"
  - label: Control
    value: "1 of 30 neighbour stars passes the blind search"
    dim: "it is the known eclipsing binary ASAS J113639-4724.9, found at half its period"
  - label: Przybylski's Star (HD 101065)
    value: "no slow change seen on 978 plates"
    dim: "too weak a test to confirm or refute the proposed 188-year rotation"
viewer_data:
  plot:
    mode: scatter
    title: "Plate brightness through one turn of each star"
    x_label: "Rotation phase"
    y_label: "Brightness change in blue light (mag, fainter is down)"
    invert_y: true
    series:
      - label: "TYC 5417-664-1, 2.61523 days"
        points: [[0.05, 0.026], [0.15, 0.031], [0.25, -0.027], [0.35, -0.018], [0.45, -0.031], [0.55, -0.040], [0.65, -0.019], [0.75, -0.002], [0.85, 0.026], [0.95, 0.045]]
      - label: "BD+60 805, 10.1433 days"
        points: [[0.05, 0.034], [0.15, 0.077], [0.25, -0.014], [0.35, -0.025], [0.45, 0.001], [0.55, 0.007], [0.65, 0.003], [0.75, -0.013], [0.85, -0.025], [0.95, 0.004]]
      - label: "TYC 6808-1379-1, 10.967 days"
        points: [[0.05, 0.037], [0.15, 0.009], [0.25, 0.006], [0.35, -0.009], [0.45, -0.022], [0.55, -0.003], [0.65, -0.025], [0.75, 0.005], [0.85, 0.005], [0.95, 0.016]]
reproduce:
  command: "python findings/code/rare-earth-stars-century-rotation-harvard-plates/analyze.py"
  files:
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/analyze.py
      label: "Repeats the searches, the TESS check and the HD 101065 limit"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/stars.csv
      label: "The 25 tested stars"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/plates_a.csv
      label: "Plate brightness, part 1"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/plates_b.csv
      label: "Plate brightness, part 2"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/tess.csv
      label: "TESS brightness of the three detected stars, 2-hour steps"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/neighbour_stars.csv
      label: "Blind search result for 30 neighbour stars"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/hd101065.csv
      label: "HD 101065 minus its neighbours, plate by plate"
    - path: findings/code/rare-earth-stars-century-rotation-harvard-plates/hd101065_neighbours.csv
      label: "Apparent 188-year waves of the neighbours"
  data_inputs: "DASCH DR7 light curves from the public StarGlass service (APASS calibration); TESS QLP and SPOC light curves (MAST)"
credit:
  observed_by: "Harvard College Observatory (DASCH), NASA TESS"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "The rare-earth-rich stars come from earlier Skydex entries of this hunt; the rotation on the plates is by SputnikKaputtnik"
data:
  survey: "DASCH"
  release: "DASCH DR7"
  usage_rules: "Public archive data; credit DASCH and NASA TESS."
known_check:
  date: "2026-12-25"
  sources: ["ADS search", "VSX", "Skydex"]
  result: "BD+60 805 and TYC 5417-664-1 are not in VSX; TYC 6808-1379-1 is listed there as EPIC 202660422 with 10.9267 d. An ADS full-text search for the three names gave no paper. A TESS period of 2.605808 d for TYC 5417-664-1 was already in a Skydex entry. SIMBAD and NED were not reachable."
reported_to: "not yet"
---

## Plain-language summary

Some stars carry rare elements in large patches that a magnetic field holds in place. As the star turns, the patches make it brighter and fainter. We looked for this on photographic plates from a whole century and found it in three stars. Their patches have kept time for about 90 years.

## Introduction

Przybylski's Star (HD 101065) is the extreme case of a star rich in rare earths. This hunt looks for its relatives. In magnetic stars of this kind the patches should stay fixed for decades, while the spots of active stars like the Sun move and fade. Old plates can test this and give very precise rotation periods.

## Methods

We took rare-earth-rich stars from three entries of this hunt ([first](https://skydex.org/galah-dr4-four-przybylski-star-analogs), [second](https://skydex.org/galah-dr4-seven-przybylski-star-analogs), [third](https://skydex.org/bps-cs-22959-0126-and-ree-ap-r2-survey)) and [three pulsating magnetic stars](https://skydex.org/gaia-dr4-tess-three-uncatalogued-roap-stars). For 25 of them the digitised Harvard plates ([DASCH](https://arxiv.org/abs/1211.1051)) give at least 150 good measurements.

We removed plates with quality warnings, the median of each plate series and slow changes. We searched all periods from 0.5 to 200 days without using known values. For eight stars with a published period we also searched within 1.5 % of it. As a control, 30 neighbours of HD 101065 went through the blind search. TESS then served as an independent test.

## Results

**BD+60 805.** The plates show a wave of 5.07166 days (false-alarm probability 1e-4). TESS shows one wave in about 10.2 days, which is twice that value. The rotation period is therefore 10.1433 days, and in blue light the star has two waves per turn.

**TYC 5417-664-1.** The blind search gives 2.61523 days (2e-6). This matches our TESS value of 2.61 days and refines the earlier 2.605808 days.

**TYC 6808-1379-1.** The search near the K2 period gives 10.9670 days (6e-4), and this period explains 98 % of the TESS variation.

In all three stars the wave stays in step when the plates are split into three eras.

**HD 101065.** A rotation period of about 188 years has been [proposed from magnetic data](https://arxiv.org/abs/1804.07260). Compared with its neighbours on the same plates, the star shows no slow change. For most phases a 188-year wave with a half amplitude above 0.08 to 0.14 mag is excluded, but for unlucky phases up to 0.37 mag remains possible. Nearly all plates date from 1900 to 1950.

## Discussion

Waves that keep time for about 90 years fit patches held by a magnetic field, but we did not measure the fields. The other 22 stars are not shown to be constant, because waves below about 0.03 mag are usually lost in the plate errors.

In a test with published periods, chance results below 0.01 were more common among the neighbours than the formula predicts. The weakest case, TYC 6808-1379-1, therefore relies on TESS and K2 as well. The three eras are not fully independent of the period, because the period was fitted to the same plates.
