---
id: j165552-tidal-disruption-candidate-hendrik
name: 'WISEA J165552.2+425909: star probably torn apart by a black hole in 2021'
short_description: A quiet galaxy nucleus flared in 2021, and DESI happened to take its spectrum near the peak
claim: The nucleus of the galaxy WISEA J165552.2+425909 (RA 253.96767, Dec +42.98597, z = 0.2046) was quiet from 2014 to early 2021. It then brightened by 0.60 mag in g in mid-2021 and by a factor of 3.2 at 4.6 µm by early 2022, and has mostly faded since. A DESI spectrum from 5 July 2021, close to the optical peak, shows broad Halpha and Hbeta, both better described by two components near -650 and +730 km/s than by one, broad emission around He II 4686 and no significant [O III]. A tidal disruption event is the preferred explanation; a sudden increase of accretion in an existing disc is not excluded. TNS was not checked directly.
claim_type: new discovery
status: candidate
kind: tidal-disruption-candidate
uat:
- Tidal disruption
- Supermassive black holes
- Infrared astronomy
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-25'
viewer: data-plot
images:
  cutout: findings/assets/j165552-tidal-disruption-candidate-hendrik/w2_quiet.webp
  cutouts:
  - src: findings/assets/j165552-tidal-disruption-candidate-hendrik/w2_quiet.webp
    label: NEOWISE W2, quiet years, 120 arcsec wide, box marks the nucleus (N up, E left)
  - src: findings/assets/j165552-tidal-disruption-candidate-hendrik/w2_2022.webp
    label: NEOWISE W2, early 2022, same scale (N up, E left)
  cutout_label: NEOWISE W2, quiet years, 120 arcsec wide, box marks the nucleus (N up, E left)
  crosshair: false
  fov_arcsec: 120
  survey: auto
coords:
  ra_deg: 253.96767
  dec_deg: 42.98597
  epoch_mjd: null
identifiers:
- WISEA J165552.2+425909
- DESI 39633132239982691
summary_rows:
- label: infrared, 4.6 µm
  value: x3.16 ± 0.05 in 2022.1
  dim: quiet from 2014 to 2021.1; x1.3 in 2024.1
- label: optical, g
  value: 0.60 ± 0.02 mag brighter in 2021.5
  dim: 'r: 0.25 mag; host light included'
- label: spectrum
  value: DESI, 5 July 2021
  dim: close to the optical peak
- label: Halpha
  value: 2400 km/s wide (FWHM)
  dim: two components at -590 and +758 km/s
- label: Hbeta
  value: 2270 km/s wide (FWHM)
  dim: two components at -708 and +704 km/s
- label: '[O III] 5007'
  value: 6.2 ± 3.4
  dim: 1e-17 erg/s/cm2, not significant
- label: redshift
  value: '0.2046'
  dim: DESI
- label: not done
  value: TNS not checked directly; no spectrum from before the flare
  dim: ''
viewer_data:
  export_pill: J165552.2+425909 · flare 2021, x3.2 at 4.6 µm
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux relative to quiet level
    highlight_x: 2021.51
    series:
    - label: NEOWISE W2 (4.6 µm)
      color: '#c8432b'
      style: points
      points:
      - - 2014.145
        - 1.15
        - 0.05
      - - 2014.638
        - 0.97
        - 0.07
      - - 2015.14
        - 1.05
        - 0.08
      - - 2015.622
        - 0.89
        - 0.06
      - - 2016.137
        - 0.97
        - 0.07
      - - 2016.605
        - 0.93
        - 0.05
      - - 2017.139
        - 0.93
        - 0.05
      - - 2017.598
        - 1.31
        - 0.09
      - - 2018.139
        - 1.09
        - 0.07
      - - 2018.585
        - 1.08
        - 0.07
      - - 2019.138
        - 1.1
        - 0.07
      - - 2019.583
        - 1.03
        - 0.08
      - - 2020.141
        - 1.16
        - 0.06
      - - 2020.587
        - 0.85
        - 0.09
      - - 2021.138
        - 1.17
        - 0.08
      - - 2021.584
        - 2.73
        - 0.08
      - - 2022.136
        - 3.16
        - 0.05
      - - 2022.582
        - 2.35
        - 0.1
      - - 2023.14
        - 1.69
        - 0.07
      - - 2023.586
        - 1.38
        - 0.07
      - - 2024.137
        - 1.3
        - 0.09
      - - 2024.582
        - 1.83
        - 0.28
    - label: NEOWISE W1 (3.4 µm)
      color: '#b7791f'
      style: points
      points:
      - - 2014.145
        - 1.1
        - 0.02
      - - 2014.638
        - 0.95
        - 0.03
      - - 2015.14
        - 1.01
        - 0.03
      - - 2015.622
        - 1.0
        - 0.02
      - - 2016.137
        - 1.0
        - 0.02
      - - 2016.605
        - 1.03
        - 0.03
      - - 2017.139
        - 0.95
        - 0.03
      - - 2017.598
        - 1.2
        - 0.03
      - - 2018.139
        - 1.03
        - 0.03
      - - 2018.585
        - 1.01
        - 0.02
      - - 2019.138
        - 1.09
        - 0.02
      - - 2019.583
        - 0.96
        - 0.03
      - - 2020.141
        - 0.98
        - 0.04
      - - 2020.587
        - 0.97
        - 0.03
      - - 2021.138
        - 1.06
        - 0.04
      - - 2021.584
        - 2.35
        - 0.04
      - - 2022.136
        - 2.09
        - 0.04
      - - 2022.582
        - 1.6
        - 0.03
      - - 2023.14
        - 1.23
        - 0.03
      - - 2023.586
        - 1.14
        - 0.04
      - - 2024.137
        - 1.14
        - 0.03
      - - 2024.582
        - 1.09
        - 0.07
    - label: ZTF g
      color: '#2f8f5b'
      style: points
      points:
      - - 2018.271
        - 1.151
        - 0.06
      - - 2018.386
        - 1.042
        - 0.043
      - - 2018.493
        - 0.991
        - 0.031
      - - 2018.647
        - 1.113
        - 0.045
      - - 2018.711
        - 0.997
        - 0.04
      - - 2019.252
        - 1.038
        - 0.048
      - - 2019.4
        - 0.977
        - 0.019
      - - 2019.5
        - 0.991
        - 0.036
      - - 2019.628
        - 0.927
        - 0.029
      - - 2020.298
        - 1.105
        - 0.071
      - - 2020.372
        - 0.949
        - 0.028
      - - 2020.521
        - 0.946
        - 0.025
      - - 2020.625
        - 0.989
        - 0.039
      - - 2020.75
        - 1.095
        - 0.055
      - - 2021.128
        - 0.986
        - 0.07
      - - 2021.268
        - 1.188
        - 0.082
      - - 2021.381
        - 1.49
        - 0.033
      - - 2021.498
        - 1.744
        - 0.027
      - - 2021.629
        - 1.719
        - 0.028
      - - 2021.717
        - 1.501
        - 0.101
      - - 2022.274
        - 1.44
        - 0.101
      - - 2022.401
        - 1.271
        - 0.032
      - - 2022.504
        - 1.275
        - 0.031
      - - 2022.617
        - 1.21
        - 0.045
      - - 2022.737
        - 1.252
        - 0.046
      - - 2023.383
        - 1.161
        - 0.053
      - - 2023.504
        - 1.164
        - 0.029
      - - 2023.612
        - 1.147
        - 0.043
      - - 2023.73
        - 1.275
        - 0.062
      - - 2024.398
        - 1.128
        - 0.035
      - - 2024.49
        - 1.14
        - 0.034
      - - 2024.624
        - 1.103
        - 0.062
      - - 2025.486
        - 1.188
        - 0.071
    - label: ZTF r
      color: '#2b6cc8'
      style: points
      points:
      - - 2018.276
        - 1.033
        - 0.015
      - - 2018.397
        - 1.033
        - 0.016
      - - 2018.495
        - 1.002
        - 0.01
      - - 2018.636
        - 0.984
        - 0.014
      - - 2018.717
        - 0.973
        - 0.015
      - - 2019.14
        - 1.014
        - 0.066
      - - 2019.26
        - 1.007
        - 0.016
      - - 2019.391
        - 1.008
        - 0.014
      - - 2019.485
        - 0.976
        - 0.016
      - - 2019.628
        - 0.958
        - 0.022
      - - 2020.124
        - 1.059
        - 0.041
      - - 2020.28
        - 1.01
        - 0.028
      - - 2020.369
        - 0.989
        - 0.013
      - - 2020.518
        - 1.029
        - 0.017
      - - 2020.63
        - 0.984
        - 0.019
      - - 2020.755
        - 0.981
        - 0.016
      - - 2021.035
        - 1.082
        - 0.043
      - - 2021.137
        - 1.052
        - 0.047
      - - 2021.255
        - 1.123
        - 0.035
      - - 2021.384
        - 1.192
        - 0.013
      - - 2021.496
        - 1.26
        - 0.01
      - - 2021.629
        - 1.219
        - 0.013
      - - 2021.72
        - 1.158
        - 0.022
      - - 2022.141
        - 1.15
        - 0.064
      - - 2022.276
        - 1.116
        - 0.032
      - - 2022.394
        - 1.103
        - 0.021
      - - 2022.504
        - 1.09
        - 0.013
      - - 2022.622
        - 1.058
        - 0.016
      - - 2022.749
        - 1.046
        - 0.039
      - - 2023.276
        - 1.028
        - 0.024
      - - 2023.385
        - 1.065
        - 0.018
      - - 2023.506
        - 1.06
        - 0.01
      - - 2023.622
        - 1.025
        - 0.012
      - - 2023.727
        - 1.017
        - 0.021
      - - 2024.258
        - 1.081
        - 0.036
      - - 2024.398
        - 1.045
        - 0.018
      - - 2024.492
        - 1.023
        - 0.012
      - - 2024.633
        - 1.007
        - 0.032
      - - 2024.754
        - 1.038
        - 0.071
      - - 2025.256
        - 1.02
        - 0.02
      - - 2025.384
        - 1.06
        - 0.024
      - - 2025.486
        - 1.064
        - 0.027
      - - 2025.649
        - 0.955
        - 0.063
      - - 2025.746
        - 1.045
        - 0.031
reproduce:
  command: python3 findings/code/j165552-tidal-disruption-candidate-hendrik/analyze.py
  files:
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/analyze.py
    label: Range per band from photometry.csv
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/photometry.csv
    label: All light-curve points used
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/catalog.csv
    label: Machine-readable object entry
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/README.md
    label: Column meanings and origin of each number
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/fetch_neowise.py
    label: Rebuilds the infrared light curve
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/targets.csv
    label: Position used by fetch_neowise.py
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/neowise_visits.csv
    label: Output of fetch_neowise.py
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/ztf_bins.py
    label: Rebuilds the optical light curve
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/ztf_bins.csv
    label: Output of ztf_bins.py
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/desi_lines.py
    label: Reads the DESI spectrum and fits the lines
  - path: findings/code/j165552-tidal-disruption-candidate-hendrik/pipeline/desi_lines.csv
    label: Output of desi_lines.py
  repo: null
  data_inputs: NEOWISE single-exposure catalogue (AWS, healpix), ZTF light curves (IRSA), DESI DR1 healpix coadd main-bright-9648.
credit:
  observed_by: NEOWISE, ZTF and DESI teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude
data:
  survey: NEOWISE; ZTF; DESI
  release: NEOWISE 2014-2024; ZTF public light curves; DESI DR1
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main (position and name) and pull requests (name search)
  - SIMBAD
  - NED
  - ALeRCE (no ZTF alert object within 3 arcsec; one unrelated single alert 7.1 arcsec away)
  - Fink
  - DESI Transients Survey paper (arXiv 2601.12611), text and tables
  - arXiv and web search
  result: The galaxy is catalogued. No report of the flare was found. TNS refused access (403) and was not checked directly; the machine-readable data set of the DESI Transients Survey (Zenodo 18234629) was not opened.
reported_to: not yet
---

## Plain-language summary
For seven years nothing much happened in the centre of this galaxy, 2.5 billion light-years away. In 2021 it became brighter within months and then faded over about three years. Most likely the central black hole tore a star apart. By chance, the DESI telescope took a spectrum of this galaxy close to the brightest moment.

## Evidence
- **Three independent surveys.** ZTF (visible light), NEOWISE (infrared) and DESI (spectrum) all show the nucleus active in mid-2021.
- **Order of events.** The visible light peaked around 2021.5 to 2021.6, the 4.6 µm light about half a year later. That is expected when dust around the black hole is heated by the flash.
- **Fast gas.** Halpha and Hbeta are about 2300 to 2400 km/s wide. Two components fit better than one (chi² drops by 167 for Halpha and 36 for Hbeta, with three more parameters). Such a pair is typical of gas orbiting in a disc.
- **No sign of long activity.** [O III] 5007, normally strong in nuclei that have been active for thousands of years, is not significant.

## Measured
| Date | Band | Value |
|---|---|---|
| 2014.1-2021.1 | 4.6 µm | 0.85 to 1.31 times the quiet level |
| 2021.58 | 4.6 µm | 2.73 ± 0.08 |
| 2022.14 | 4.6 µm | 3.16 ± 0.05 |
| 2023.14 | 4.6 µm | 1.69 ± 0.07 |
| 2024.14 | 4.6 µm | 1.30 ± 0.09 |
| 2021.50 | g | 0.60 ± 0.02 mag brighter than before 2021 |
| 2021.50 | r | 0.25 ± 0.01 mag brighter than before 2021 |
| 2021-07-05 | Halpha | 573 ± 12 (1e-17 erg/s/cm²) |
| 2021-07-05 | Hbeta | 161 ± 16 (1e-17 erg/s/cm²) |

The last NEOWISE point (2024.58, 1.83 ± 0.28) rests on only 10 exposures and is uncertain. Errors are statistical only.

## Inferred
- **Nature.** Quiet for seven years, one flare, slow decline, blue light, broad hydrogen and helium lines and a delayed infrared glow together fit a tidal disruption event.
- **Alternative.** A black hole with a faint existing disc may have started to take in more gas. Double-peaked lines also occur in active nuclei.

## Confidence
Judgment calls, not computed probabilities.
- **The flare is real:** high.
- **It is a tidal disruption:** probable, not proven.
- **Not reported before:** medium, because TNS was not checked directly.

## Open questions
- **A new spectrum** would decide: after a tidal disruption the broad lines should be gone or much weaker by now.
- **The gas near He II 4686** may include N III; the blend was not separated.

## Reproduce
- `python3 findings/code/j165552-tidal-disruption-candidate-hendrik/analyze.py` prints the range per band.
- The three scripts in `pipeline/` rebuild the light curves and line fits from public files, each in under two minutes.

## Corrections
- None yet.
