---
id: galaxy-nuclei-changing-hendrik
name: '22 galaxy nuclei that switched on, faded or flared (lead: WISEA J015707.75+133717.4)'
batch_count: 22
short_description: 'Giant black holes changing within years: 17 infrared rises and flares, 5 with changed broad hydrogen lines'
claim: Candidates from two archival searches. In NEOWISE data from 2014 to 2024, 17 galaxy nuclei brightened at 4.6 µm by factors of 2.3 to 9.2. The lead, the merging galaxy WISEA J015707.75+133717.4 (RA 29.28231, Dec +13.62150, z = 0.125), has risen steadily since about 2016 to 3.9 times its quiet level. In five further nuclei, SDSS, DESI and SDSS-V spectra show broad Halpha strongly weakened (three) or strengthened (two) within 12 to 23 years. No report of these changes was found. Tidal disruption, dust echoes and changing accretion are candidate explanations. TNS was not checked directly.
claim_type: new discovery
status: candidate
kind: changing-galactic-nuclei
uat:
- Active galactic nuclei
- Tidal disruption
- Infrared astronomy
- Supermassive black holes
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: findings/assets/galaxy-nuclei-changing-hendrik/lead_w2_quiet.webp
  cutouts:
  - src: findings/assets/galaxy-nuclei-changing-hendrik/lead_w2_quiet.webp
    label: Lead J015707.75+133717.4, W2 before the rise, 120 arcsec wide (N up, E left)
  - src: findings/assets/galaxy-nuclei-changing-hendrik/lead_w2_2024.webp
    label: Lead J015707.75+133717.4, W2 in 2024, same scale (N up, E left)
  cutout_label: Lead J015707.75+133717.4, W2 before the rise, 120 arcsec wide (N up, E left)
  crosshair: false
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 29.28231
  dec_deg: 13.6215
  epoch_mjd: null
identifiers:
- WISEA J015707.75+133717.4
- WISEA J223133.92+120529.9
- WISEA J125527.68+190216.7
- WISEA J153203.72+140304.1
- WISEA J134417.35-165831.6
- WISEA J052407.62-220924.7
- WISEA J163224.56+203841.2
- WISEA J162449.56+181956.0
- WISEA J203431.76-110306.6
- WISEA J014035.94+185109.8
- WISEA J044249.89+012227.3
- WISEA J002406.52-030133.4
- WISEA J095321.71+045411.8
- WISEA J114951.24+020431.2
- WISEA J140635.95-034407.0
- WISEA J111719.44+491927.9
- WISEA J012741.15-115417.3
- WISEA J152159.64+033335.1
- WISEA J125148.91+520026.8
- WISEA J095342.24+140358.1
- WISEA J032402.12-002448.6
- WISEA J112526.85+070520.3
- 2MASX J01570777+1337172
- LEDA 1403642
summary_rows:
- label: 'lead: J015707.75+133717.4'
  value: W2 ×3.9, W1 ×3.5 (2016 to 2024)
  dim: z = 0.125, merger; g and r nearly quiet; no spectrum since the rise
- label: J223133.92+120529.9
  value: W2 ×3.8 within a year (2023/24)
  dim: z = 0.081; constant for ten years before; last visit is the brightest
- label: 15 infrared flares
  value: W2 ×2.3 to ×9.2
  dim: most decline again by 2024; peak years 2015 to 2024
- label: 3 broad-line fades
  value: Halpha down to 3-17% of the first value
  dim: z = 0.08 to 0.24
- label: 2 broad-line rises
  value: Halpha ×3.2 and ×5.7
  dim: z = 0.096 and 0.225
- label: time-reversed control
  value: 995 flares vs 56 in mirrored light curves
  dim: nuclei without earlier AGN colours
- label: not done
  value: TNS not checked directly; no new spectra
  dim: NEOWISE ends in mid-2024
viewer_data:
  export_pill: 22 changing galaxy nuclei · lead J015707.75+133717.4 (W2 ×3.9)
  plot:
    mode: timeseries
    x_label: Year
    y_label: W2 (4.6 µm) flux relative to quiet level
    y_ref: 1
    series:
    - label: J015707.75+133717.4 W2
      color: '#c8432b'
      style: points
      points:
      - - 2014.053
        - 0.84
        - 0.0096
      - - 2014.571
        - 0.825
        - 0.0105
      - - 2015.045
        - 0.88
        - 0.0033
      - - 2015.562
        - 0.907
        - 0.0062
      - - 2016.033
        - 0.979
        - 0.0132
      - - 2016.559
        - 1.0
        - 0.0138
      - - 2017.024
        - 1.073
        - 0.0144
      - - 2017.563
        - 1.132
        - 0.0067
      - - 2018.012
        - 1.241
        - 0.012
      - - 2018.561
        - 1.317
        - 0.013
      - - 2018.999
        - 1.518
        - 0.0082
      - - 2019.567
        - 1.686
        - 0.0334
      - - 2019.996
        - 1.947
        - 0.0075
      - - 2020.563
        - 2.172
        - 0.0175
      - - 2021.001
        - 2.344
        - 0.0253
      - - 2021.56
        - 2.48
        - 0.0223
      - - 2021.999
        - 2.743
        - 0.0202
      - - 2022.565
        - 3.092
        - 0.0145
      - - 2023.562
        - 3.687
        - 0.0188
      - - 2024.001
        - 3.873
        - 0.0104
      - - 2024.559
        - 3.705
        - 0.0225
    - label: J223133.92+120529.9 W2
      color: '#2b6cc8'
      style: points
      points:
      - - 2014.432
        - 1.048
        - 0.0112
      - - 2014.926
        - 1.038
        - 0.0149
      - - 2015.422
        - 0.994
        - 0.0144
      - - 2015.909
        - 1.034
        - 0.0199
      - - 2016.427
        - 0.995
        - 0.0211
      - - 2016.892
        - 1.044
        - 0.0132
      - - 2017.424
        - 1.0
        - 0.0143
      - - 2017.88
        - 1.028
        - 0.0118
      - - 2018.424
        - 1.019
        - 0.0138
      - - 2018.868
        - 1.057
        - 0.0237
      - - 2019.427
        - 1.029
        - 0.009
      - - 2019.872
        - 1.017
        - 0.0102
      - - 2020.423
        - 1.016
        - 0.0174
      - - 2020.869
        - 1.028
        - 0.0148
      - - 2021.428
        - 1.0
        - 0.0133
      - - 2021.872
        - 0.992
        - 0.0097
      - - 2022.426
        - 0.985
        - 0.0112
      - - 2022.872
        - 1.008
        - 0.0105
      - - 2023.423
        - 1.102
        - 0.013
      - - 2023.87
        - 3.074
        - 0.025
      - - 2024.428
        - 3.819
        - 0.029
    - label: J125527.68+190216.7 W2
      color: '#2f8f5b'
      style: points
      points:
      - - 2013.994
        - 2.889
        - 0.0693
      - - 2014.476
        - 5.622
        - 0.0723
      - - 2014.992
        - 6.101
        - 0.0889
      - - 2015.46
        - 6.104
        - 0.0583
      - - 2015.983
        - 5.186
        - 0.0308
      - - 2016.44
        - 3.558
        - 0.0403
      - - 2016.988
        - 2.494
        - 0.0613
      - - 2017.435
        - 1.992
        - 0.031
      - - 2017.985
        - 1.935
        - 0.062
      - - 2018.422
        - 1.579
        - 0.0209
      - - 2018.982
        - 1.609
        - 0.0788
      - - 2019.419
        - 1.44
        - 0.0486
      - - 2019.987
        - 1.355
        - 0.0352
      - - 2020.424
        - 1.164
        - 0.0712
      - - 2020.985
        - 1.034
        - 0.0492
      - - 2021.421
        - 0.994
        - 0.0326
      - - 2021.985
        - 1.0
        - 0.0525
      - - 2022.418
        - 0.944
        - 0.0392
      - - 2022.986
        - 0.968
        - 0.0647
      - - 2023.424
        - 0.949
        - 0.0272
      - - 2023.984
        - 0.953
        - 0.0454
    - label: J153203.72+140304.1 W2
      color: '#b7791f'
      style: points
      points:
      - - 2014.104
        - 0.967
        - 0.1126
      - - 2014.599
        - 0.813
        - 0.1163
      - - 2015.096
        - 1.08
        - 0.1102
      - - 2015.582
        - 1.033
        - 0.0898
      - - 2016.1
        - 0.896
        - 0.0927
      - - 2016.564
        - 1.09
        - 0.0981
      - - 2017.097
        - 0.863
        - 0.1645
      - - 2017.551
        - 1.038
        - 0.1337
      - - 2018.094
        - 0.831
        - 0.1652
      - - 2018.539
        - 0.841
        - 0.0964
      - - 2019.099
        - 5.329
        - 0.1352
      - - 2019.543
        - 9.181
        - 0.1142
      - - 2020.096
        - 8.595
        - 0.217
      - - 2020.54
        - 7.527
        - 0.1451
      - - 2021.098
        - 8.848
        - 0.1202
      - - 2021.538
        - 8.909
        - 0.1904
      - - 2022.098
        - 7.925
        - 0.1692
      - - 2022.542
        - 6.334
        - 0.1983
      - - 2023.096
        - 5.266
        - 0.1737
      - - 2023.539
        - 4.687
        - 0.095
      - - 2024.101
        - 3.864
        - 0.1453
      - - 2024.539
        - 3.256
        - 0.2373
    - label: J163224.56+203841.2 W2
      color: '#7a4bb5'
      style: points
      points:
      - - 2014.147
        - 1.119
        - 0.0776
      - - 2014.639
        - 1.057
        - 0.0537
      - - 2015.141
        - 0.813
        - 0.0936
      - - 2015.623
        - 0.965
        - 0.0989
      - - 2016.138
        - 0.972
        - 0.0579
      - - 2016.606
        - 0.991
        - 0.0769
      - - 2017.142
        - 0.877
        - 0.0799
      - - 2017.599
        - 1.117
        - 0.0849
      - - 2018.14
        - 1.0
        - 0.06
      - - 2018.586
        - 1.108
        - 0.0602
      - - 2019.138
        - 1.045
        - 0.0739
      - - 2019.584
        - 3.603
        - 0.0852
      - - 2020.142
        - 4.862
        - 0.1276
      - - 2020.588
        - 4.379
        - 0.0914
      - - 2021.139
        - 3.484
        - 0.0658
      - - 2021.585
        - 2.678
        - 0.1129
      - - 2022.137
        - 2.21
        - 0.0768
      - - 2022.583
        - 1.914
        - 0.0955
      - - 2023.141
        - 1.672
        - 0.1042
      - - 2023.587
        - 1.678
        - 0.0837
      - - 2024.138
        - 1.546
        - 0.0844
    - label: J162449.56+181956.0 W2
      color: '#0f8a8a'
      style: points
      points:
      - - 2014.143
        - 1.155
        - 0.0525
      - - 2014.635
        - 1.104
        - 0.0759
      - - 2015.137
        - 0.932
        - 0.093
      - - 2015.618
        - 1.127
        - 0.0944
      - - 2016.134
        - 1.162
        - 0.0665
      - - 2016.601
        - 1.093
        - 0.0466
      - - 2017.135
        - 0.953
        - 0.0407
      - - 2017.595
        - 0.998
        - 0.0821
      - - 2018.136
        - 0.956
        - 0.0787
      - - 2018.582
        - 1.002
        - 0.0411
      - - 2019.134
        - 1.053
        - 0.0837
      - - 2019.58
        - 0.909
        - 0.0596
      - - 2020.138
        - 0.919
        - 0.0826
      - - 2020.584
        - 1.092
        - 0.0651
      - - 2021.135
        - 1.052
        - 0.1001
      - - 2021.581
        - 1.605
        - 0.0832
      - - 2022.133
        - 2.822
        - 0.0732
      - - 2022.579
        - 3.501
        - 0.1129
      - - 2023.137
        - 4.877
        - 0.0807
      - - 2023.583
        - 4.928
        - 0.0925
      - - 2024.134
        - 3.697
        - 0.0608
      - - 2024.58
        - 2.887
        - 0.0884
reproduce:
  command: python3 findings/code/galaxy-nuclei-changing-hendrik/analyze.py
  files:
  - path: findings/code/galaxy-nuclei-changing-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/galaxy-nuclei-changing-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/galaxy-nuclei-changing-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/galaxy-nuclei-changing-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: NEOWISE single-exposure source table (IRSA parquet on AWS, years 1-11), rebuilt by pipeline/fetch_neowise.py; SDSS DR17, SDSS-V DR20 and DESI DR1 spectra; ZTF DR24 light curves.
credit:
  observed_by: WISE/NEOWISE, SDSS, SDSS-V, DESI and ZTF teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: NEOWISE; SDSS DR17; SDSS-V DR20; DESI DR1; ZTF DR24
  release: public products as of 24 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (positions and names)
  - NED
  - AAVSO VSX
  - ALeRCE/ZTF
  - SIMBAD (17 infrared nuclei only)
  - Flaires (Necker et al. 2025), MIRONG (Jiang et al. 2021), Hammerstein et al. 2023, Masterson et al. 2024 and other lists of flares and changing-look nuclei
  - Milliquas
  - Gaia alerts
  result: The galaxies are catalogued, and four of the five spectral cases are known active nuclei (the fifth, J152159.64+033335.1, only as a galaxy). No report of the changes was found for the 22 nuclei. The change in a 23rd, J112250.01+003031.0, was already listed in the supplement to arXiv 2605.24429 (see Corrections). ZTF alerts exist for J112250.01+003031.0, J032402.12-002448.6, J112526.85+070520.3, J044249.89+012227.3, J111719.44+491927.9 and J012741.15-115417.3. TNS refused access (403), so earlier reports there are possible. SIMBAD could not be reached for the spectral cases.
reported_to: not yet
---

## Evidence
- **Infrared rises and flares.** The extra light comes from the nucleus: the difference images are centred 0.04 to 0.38 arcsec from it. Comparison stars nearby scatter by about 20% or less, except for the faint ones beside J002406.52-030133.4, which scatter by up to about 50%.
- **Null control.** Among nuclei without earlier AGN colours, the search finds 995 flares, and 56 in the same light curves mirrored in time.
- **Known events recovered.** 89, among them AT 2019qiz and AT 2022fpx.
- **Independent rebuild.** The NEOWISE light curves here were computed again from the public files on 2026-12-25 and give the same factors.
- **Broad lines.** Four of the five cases rest on three spectra from different instruments, J095342.24+140358.1 on two. The narrow lines hardly change. A test on 180 unchanged pairs gave one false alarm.

## Measured
### Infrared (NEOWISE, 3.4 and 4.6 µm)
Factors are relative to the quiet level. L is the increase of νLν at 4.6 µm in erg/s.

| WISEA | RA, Dec (ICRS) | z | Factor | Brightest | L | Note |
|---|---|---|---|---|---|---|
| J015707.75+133717.4 | 29.28231 +13.6215 | 0.1253 | W2 x3.87, W1 x3.51 | 2024.0 | 2.3e+44 | steady rise since about 2016; merger; no spectrum since the rise; W1-W2 was already 0.7 in 2010 |
| J223133.92+120529.9 | 337.89134 +12.09164 | 0.0811 | W2 x3.82, W1 x2.64 | 2024.4 | 5.9e+43 | constant until mid-2023; still rising at last visit; dust-hidden supernova energetically unlikely, not excluded |
| J125527.68+190216.7 | 193.86532 +19.03798 | 0.19 (phot.) | W2 x6.10, W1 x3.69 | 2015.5 | 1.3e+44 | back to quiet level by 2020; no spectrum |
| J153203.72+140304.1 | 233.01552 +14.05113 | 0.153 (phot.) | W2 x9.18, W1 x5.31 | 2019.5 | 4.7e+43 | two maxima; no spectrum |
| J134417.35-165831.6 | 206.0723 -16.97544 | 0.071 (phot.) | W2 x3.13, W1 x1.82 | 2022.1 | 1.4e+43 | slow four-year rise; no ZTF data |
| J052407.62-220924.7 | 81.03174 -22.15687 | 0.0673 | W2 x3.00, W1 x1.74 | 2023.1 | 2.0e+43 | weak radio source (NVSS, RACS) |
| J163224.56+203841.2 | 248.10234 +20.64477 | 0.17 (phot.) | W2 x4.86, W1 x3.12 | 2020.1 | 4.0e+43 | fast rise, smooth decline; z uncertain (0.17-0.24) |
| J162449.56+181956.0 | 246.2065 +18.33221 | 0.115 (phot.) | W2 x4.93, W1 x1.82 | 2023.6 | 2.1e+43 | W1 rose only x1.8; no spectrum |
| J203431.76-110306.6 | 308.63232 -11.05183 | 0.119 (phot.) | W2 x4.76, W1 x2.44 | 2021.8 | 1.5e+43 | bright star nearby; small g-band rise before |
| J014035.94+185109.8 | 25.14974 +18.85272 | 0.17 (phot.) | W2 x5.39, W1 x2.57 | 2021.6 | 3.0e+43 | no spectrum |
| J044249.89+012227.3 | 70.70789 +1.37424 | 0.17 (phot.) | W2 x4.74, W1 x2.57 | 2022.1 | 3.4e+43 | no spectrum |
| J002406.52-030133.4 | 6.02717 -3.02594 | 0.1533 | W2 x5.64, W1 x2.85 | 2021.9 | 1.4e+43 | DESI spectrum near peak shows broad Halpha (2300 km/s); none from before |
| J095321.71+045411.8 | 148.34045 +4.90328 | 0.1311 | W2 x3.30, W1 x2.21 | 2024.3 | 2.2e+43 | still rising at last visit; SDSS 2002: normal galaxy |
| J114951.24+020431.2 | 177.46348 +2.07534 | 0.1085 | W2 x3.56, W1 x2.12 | 2022.0 | 7.7e+42 | DESI 2021: no broad lines; near the upper limit of dusty supernovae |
| J140635.95-034407.0 | 211.64979 -3.73528 | 0.0788 | W2 x4.15, W1 x2.33 | 2016.1 | 1.0e+43 | rise only partly covered; DESI 2021: no active nucleus |
| J111719.44+491927.9 | 169.33101 +49.32443 | 0.2867 | W2 x2.25, W1 x1.77 | 2022.9 | 4.9e+43 | g rose by 1.3 mag in 2020/21; DESI 2022: broad Halpha; probably a turning-on nucleus |
| J012741.15-115417.3 | 21.92147 -11.9048 | 0.31 (phot.) | W2 x2.85, W1 x2.24 | 2024.0 | 1.2e+44 | g rose from 20.5 to 18.6 mag (2018-2024); probably a turning-on quasar |

### Broad Halpha flux (1e-17 erg/s/cm², with MJD)
| WISEA | RA, Dec (ICRS) | z | Flux |
|---|---|---|---|
| J152159.64+033335.1 | 230.49849 +3.55974 | 0.078 | 5720 (55708, SDSS) → 1079 (59683, DESI) → 741 (60111, SDSS-V) |
| J125148.91+520026.8 | 192.95389 +52.00745 | 0.122 | 10537 (52381, SDSS) → 1439 (59655, DESI) → 1788 (60661, SDSS-V) |
| J095342.24+140358.1 | 148.42599 +14.06611 | 0.238 | 1641 (54139, SDSS) → 47 (60646, SDSS-V) |
| J112250.01+003031.0 | 170.70827 +0.50857 | 0.206 | 1645 (51614, SDSS) → 296 (59646, DESI) → 346 (59676, SDSS-V); already known, not counted (see Corrections) |
| J032402.12-002448.6 | 51.00889 -0.41355 | 0.225 | 170 (52647, SDSS) → 713 (59623, DESI) → 971 (59970, SDSS-V) |
| J112526.85+070520.3 | 171.36192 +7.08902 | 0.096 | 562 (53116, SDSS) → 1415 (59624, DESI) → 1810 (60681, SDSS-V) |

The fits have no individual error bars in the source tables. Flux calibration between surveys is not exact, so small differences should not be read as changes.

## Inferred
- **Luminosity.** All but one of the infrared increases reach 1e43 erg/s or more, while ordinary supernovae mostly stay below 1e42. J114951.24+020431.2 lies close to what bright, dust-hidden supernovae can produce. Photometric redshifts make L uncertain by a factor of 2 to 3.
- **Smooth single flares** fit a star torn apart by the black hole, seen as a dust echo. A temporary increase in accretion fits as well.
- **Steady rises** (the lead, J111719.44+491927.9, J012741.15-115417.3) fit a nucleus that is switching on.
- **J152159.64+033335.1** has only one bright epoch, so a disruption event around 2011 cannot be told apart from a fading nucleus.

## Confidence
Judgment calls, not computed probabilities.
- **The changes are real:** high for all 22.
- **Not reported before:** medium, because TNS was not checked directly.
- **Which mechanism is at work:** open in every case.

## Left out
- 21 further infrared nuclei and 11 further spectral cases of lower confidence or possibly described already.
- Twelve infrared candidates that turned out to be known events, four of them supernovae.

## Open questions
- **Current spectra** would show whether the lead and J223133.92+120529.9 are now active.
- **After mid-2024** NEOWISE has no data; J223133.92+120529.9 and J095321.71+045411.8 were brightest at their last visit.
- **Light curves between the spectra** would date the broad-line changes.

## Reproduce
- `python3 findings/code/galaxy-nuclei-changing-hendrik/analyze.py` prints the range of every light curve and line flux from `photometry.csv`.
- `pipeline/fetch_neowise.py` rebuilds the NEOWISE light curves from the public files.

## Corrections
- 2026-12-25: J112250.01+003031.0 is no longer counted as new. Its fading was already published as J112250.00+003030.9 in the supplementary data (Zenodo 10.5281/zenodo.21827419, August 2026) to "Changing-look Active Galactic Nuclei from SDSS, LAMOST and DESI Surveys" (arXiv 2605.24429). The other spectral cases are not among the 45 objects shown there. The measurements stay in the tables. The count changes from 23 to 22.
