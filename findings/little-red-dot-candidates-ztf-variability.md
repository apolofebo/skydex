---
id: little-red-dot-candidates-ztf-variability
name: "Brightness changes of 13 nearby Little Red Dot candidates"
short_description: "Six of 13 nearby Little Red Dot candidates vary like quasars, three stay quiet"
claim: "ZTF light curves from 2018 to 2025 show clear slow brightness changes in six of 13 nearby Little Red Dot candidates, as in ordinary quasars. Three candidates are as quiet in red light as three confirmed local Little Red Dots measured in the same way: SDSSV J162443.38+425828.0, LAMOST J010923.43+090227.1 and DESI J222924.90+310400.5."
claim_type: measurement
kind: optical variability of Little Red Dot candidates
hunt: low-z-little-red-dots
uat:
  - Active galactic nuclei
  - Quasars
  - Time domain astronomy
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 246.180768
  dec_deg: 42.974436
  epoch_mjd: null
identifiers:
  - "SDSSV J162443.38+425828.0"
  - "LAMOST J010923.43+090227.1"
  - "DESI J222924.90+310400.5"
summary_rows:
  - label: Candidates tested
    value: "13 of 28"
    dim: "brighter than about red magnitude 20.9, with enough ZTF data in green and red"
  - label: Clearly variable
    value: "6"
    dim: "shared green and red change of 0.12 to 0.23 mag"
  - label: Quiet
    value: "3"
    dim: "red scatter of 0.017 to 0.021 mag"
  - label: Weakly variable or open
    value: "3 weakly variable, 1 open"
    dim: "close to the limit of the test"
  - label: Confirmed local Little Red Dots
    value: "0.009 to 0.027 mag in red"
    dim: "J1025+1402, J1047+0739 and J1022+0841, in line with published values"
  - label: Control
    value: "3 of 58 galaxies and 2 of 63 neighbours pass the variability test"
    dim: "114 of 171 matched quasars pass"
viewer_data:
  plot:
    mode: scatter
    title: "Slow brightness changes in ZTF red light"
    x_label: "Median red magnitude (ZTF r)"
    y_label: "Scatter of the 90-day means beyond the errors (mag)"
    series:
      - label: "13 candidates from Skydex"
        points: [[20.24, 0.141], [20.38, 0.171], [19.41, 0.060], [19.43, 0.070], [19.16, 0.138], [19.95, 0.017], [19.41, 0.122], [19.21, 0.064], [19.89, 0.192], [18.99, 0.021], [19.15, 0.140], [19.75, 0.020], [20.75, 0.056]]
      - label: "3 confirmed local Little Red Dots"
        points: [[19.96, 0.027], [19.01, 0.024], [18.85, 0.009]]
      - label: "60 of the 207 quasars"
        points: [[19.13, 0.278], [19.93, 0.169], [19.49, 0.283], [19.74, 0.051], [19.73, 0.090], [19.92, 0.066], [20.10, 0.096], [19.97, 0.080], [20.30, 0.174], [19.92, 0.094], [20.06, 0.046], [19.82, 0.064], [19.88, 0.157], [20.48, 0.103], [19.44, 0.024], [19.93, 0.151], [19.86, 0.064], [19.77, 0.057], [19.98, 0.077], [19.55, 0.076], [19.93, 0.119], [20.11, 0.118], [19.60, 0.027], [20.67, 0.108], [19.71, 0.064], [20.10, 0.106], [20.23, 0.101], [20.33, 0.031], [20.37, 0.033], [20.57, 0.063], [20.45, 0.089], [20.53, 0.052], [20.42, 0.122], [20.80, 0.090], [20.59, 0.117], [19.64, 0.099], [20.45, 0.042], [19.83, 0.207], [21.05, 0.084], [19.33, 0.057], [18.96, 0.091], [18.88, 0.170], [19.50, 0.111], [19.65, 0.193], [19.26, 0.058], [18.99, 0.042], [19.11, 0.143], [19.18, 0.115], [18.77, 0.165], [19.01, 0.054], [19.29, 0.058], [19.43, 0.120], [18.89, 0.048], [19.52, 0.071], [19.44, 0.153], [19.40, 0.353], [19.53, 0.119], [19.54, 0.230], [18.84, 0.066], [19.35, 0.114]]
      - label: "60 of the 83 galaxies"
        points: [[19.82, 0.027], [19.78, 0.033], [19.84, 0.035], [20.11, 0.049], [19.76, 0.030], [19.77, 0.027], [19.99, 0.044], [20.56, 0.033], [19.59, 0.041], [19.78, 0.033], [19.57, 0.056], [20.07, 0.032], [20.73, 0.100], [20.45, 0.064], [20.49, 0.031], [20.62, 0.026], [20.08, 0.044], [18.99, 0.015], [19.62, 0.134], [19.22, 0.023], [19.20, 0.015], [19.36, 0.009], [18.64, 0.020], [19.13, 0.023], [19.11, 0.016], [19.31, 0.020], [19.19, 0.141], [19.01, 0.012], [20.42, 0.051], [20.31, 0.099], [20.71, 0.038], [20.46, 0.054], [18.57, 0.018], [18.82, 0.129], [18.49, 0.027], [19.08, 0.005], [18.32, 0.050], [18.72, 0.017], [19.29, 0.000], [18.74, 0.018], [19.25, 0.019], [19.26, 0.020], [19.64, 0.024], [19.46, 0.019], [19.09, 0.017], [19.12, 0.014], [19.27, 0.023], [19.06, 0.032], [18.79, 0.019], [18.53, 0.036], [18.52, 0.011], [18.96, 0.021], [19.10, 0.018], [18.93, 0.026], [18.55, 0.018], [18.73, 0.026], [19.50, 0.031], [19.36, 0.039], [19.37, 0.039], [19.41, 0.021]]
reproduce:
  command: "python findings/code/little-red-dot-candidates-ztf-variability/analyze.py"
  files:
    - path: findings/code/little-red-dot-candidates-ztf-variability/analyze.py
      label: "Repeats all numbers from the 90-day means"
    - path: findings/code/little-red-dot-candidates-ztf-variability/objects.csv
      label: "All candidates, confirmed objects, quasars, galaxies and neighbour objects"
    - path: findings/code/little-red-dot-candidates-ztf-variability/means_a.csv
      label: "90-day mean magnitudes, candidates and quasars"
    - path: findings/code/little-red-dot-candidates-ztf-variability/means_b.csv
      label: "90-day mean magnitudes, galaxies and neighbour objects"
  data_inputs: "ZTF public light curves from the SNAD ZTF database; quasars and galaxies from SDSS DR18; positions from earlier Skydex entries"
credit:
  observed_by: "Zwicky Transient Facility, SDSS"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "The candidates come from earlier Skydex entries of this hunt; the variability comparison is by SputnikKaputtnik"
data:
  survey: "ZTF"
  release: "ZTF public data release served by SNAD (latest version on 2026-12-25)"
  usage_rules: "Public archive data; credit ZTF, SNAD and SDSS."
known_check:
  date: "2026-12-25"
  sources: ["Skydex", "arXiv"]
  result: "Earlier entries checked ZTF alerts for many of these candidates; one reported long-term variability of SDSSV J055814.52-255716.6. We found no earlier comparison of these candidates with matched quasars on Skydex. arXiv 2511.16082 and 2603.01473 study other local objects. SIMBAD, NED and IRSA were not reachable."
reported_to: "not yet"
---

## Plain-language summary

Little Red Dots are small, very red objects in the young universe. They probably hide growing black holes, but their light hardly changes. Skydex lists several nearby candidates. We checked whether they are really that calm. Six flicker like ordinary quasars. Three are quiet and look like the best targets for a closer look.

## Introduction

Three confirmed local Little Red Dots [change by less than about 3 to 4 percent](https://arxiv.org/abs/2511.16082) in red light over years. Ordinary quasars change much more. A long light curve is therefore a useful test for new candidates. It is not a final proof, because [three of seven local analogs](https://arxiv.org/abs/2603.01473) in another study also vary.

## Methods

We took the 28 candidates with a listed position in the ZTF area from nine entries of this hunt. ZTF, a telescope survey that repeats the sky every few nights, gives useful data in both green and red for 13 of them.

We averaged the magnitudes over 90 days and measured the scatter beyond the errors. Real changes should appear in green and red together, so we also measured the shared change. We call an object variable if this change is above 0.066 mag, the level that 95 % of the galaxies stay below, and if shuffled data reach it in less than 1 % of cases.

The same steps were applied to SDSS quasars and compact SDSS galaxies of similar redshift and brightness, to objects next to the candidates, and to the three confirmed Little Red Dots.

## Results

| Candidate | Red scatter (mag) | Shared change (mag) | Result |
|---|---|---|---|
| LAMOST J123237.97+051019.6 | 0.192 | 0.229 | variable |
| SDSSV J055814.52-255716.6 | 0.138 | 0.210 | variable |
| SDSS J152728.55+440119.0 | 0.171 | 0.190 | variable |
| LAMOST J230841.99+072339.8 | 0.140 | 0.164 | variable |
| SDSSV J041159.57-071442.2 | 0.122 | 0.155 | variable |
| SDSS J104638.57+314619.4 | 0.141 | 0.121 | variable |
| SDSS J024529.43+012249.8 | 0.056 | 0.082 | weak |
| DESI J085828.84-062833.3 | 0.060 | 0.070 | weak |
| LAMOST J080823.21+011100.6 | 0.064 | 0.069 | weak |
| DESI J031329.13-073256.0 | 0.070 | 0.048 | open |
| LAMOST J010923.43+090227.1 | 0.021 | 0.038 | quiet |
| DESI J222924.90+310400.5 | 0.020 | 0.029 | quiet |
| SDSSV J162443.38+425828.0 | 0.017 | 0.026 | quiet |

The median shared change is 0.092 mag for the quasars, 0.020 mag for the galaxies and 0.082 mag for the candidates. The confirmed Little Red Dots show a red scatter of 0.009, 0.024 and 0.027 mag, close to the published values.

## Discussion

The six variable candidates behave like quasars, so a normal quasar reddened by dust should be tested first. This does not rule them out as Little Red Dots.

Quiet does not mean confirmed. Light from a host galaxy can hide the changes of a weak nucleus, and some ordinary quasars are quiet too. LAMOST J010923.43+090227.1 still shows a small real change, mostly in green.

We set the limits for "variable" and "quiet" after seeing the data. The three weak cases lie close to the limit. The other 15 candidates are too faint for this test or lack enough data.
