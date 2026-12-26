---
id: long-stellar-outbursts-hendrik
name: '16 stars in years-long outbursts (lead: a luminous star in NGC 1084)'
batch_count: 16
short_description: Ten giant-star eruptions in six galaxies, three eclipsed outbursts in Andromeda, three erupting Milky Way stars
claim: Candidates from archival searches. Ten luminous stars in NGC 1084, 1309 (five), 1566, 1672, 3810 and 4303 brightened by about 1.4 to 2.4 mag in Hubble images and mostly stayed bright for years; the lead (RA 41.50082, Dec -7.57279) rose from F814W 24.10 in 2010 to 21.72 in 2016. They resemble luminous blue variables, without a confirming spectrum. Three known M31 transients or variables show deep temporary eclipses of the outburst light, twice and 900 days apart in M31N 2021-07d. Three Milky Way stars brightened by about 3 to 4 mag in Ks between 2010 and 2019. No report of these events or eclipses was found. TNS was not checked.
claim_type: new discovery
status: candidate
kind: long-stellar-outbursts
uat:
- Massive stars
- Luminous blue variable stars
- Symbiotic novae
- Young stellar objects
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: findings/assets/long-stellar-outbursts-hendrik/ngc1084_2010.webp
  cutouts:
  - src: findings/assets/long-stellar-outbursts-hendrik/ngc1084_2010.webp
    label: NGC 1084, HST/ACS F814W, 20 September 2010 (star between the marks)
  - src: findings/assets/long-stellar-outbursts-hendrik/ngc1084_2019.webp
    label: NGC 1084, HST/ACS F814W, 29 July 2019 (star between the marks)
  cutout_label: NGC 1084, HST/ACS F814W, 20 September 2010 (star between the marks)
  crosshair: false
  fov_arcsec: 12
  survey: auto
coords:
  ra_deg: 41.50082
  dec_deg: -7.57279
  epoch_mjd: null
identifiers:
- M31N 2021-07d
- AT 2020adbp
- ZTF20abhtvor
- M31N 2024-08d
- AT 2024rsq
- ZTF24aatkhkt
- M31 J004525.49+413601.0
- ZTF23aampfra
- VIRAC2 15218525002675
- VIRAC2 15948054001347
- VIRAC2 16038117002059
summary_rows:
- label: 'lead: NGC 1084'
  value: F814W 24.10 (2010) → 21.72 (2016) → 21.81 (2019)
  dim: bright by November 2013; 5.3 arcsec from SN 2012ec, resolved from it
- label: NGC 1309
  value: five stars, up to 1.9 mag brighter in F555W
  dim: 2005 to 2025; four still bright in October 2025
- label: NGC 3810
  value: F555W 24.20 (2002) → 22.31 (Jan 2025)
  dim: brighter in the optical, fainter in the UV
- label: NGC 4303 / NGC 1566 / NGC 1672
  value: 1.4 to 1.8 mag brighter (F555W)
  dim: NGC 1566 is back to its old level; NGC 1672 brightest in 2023
- label: M31N 2021-07d
  value: two total eclipses 900 d apart
  dim: third passage in 2026 only partial; featureless spectrum
- label: M31N 2024-08d, M31 J004525.49+413601.0
  value: one deep eclipse each
  dim: periods unknown
- label: three Milky Way stars
  value: Ks up by 3.0, 3.1 and 4.0 mag
  dim: one lies in RCW 108 and lights up a nebula
- label: not done
  value: TNS not checked; almost no spectra
  dim: ''
viewer_data:
  export_pill: 16 long stellar outbursts · lead in NGC 1084
  plot:
    mode: timeseries
    x_label: Year
    y_label: AB magnitude (Hubble)
    invert_y: true
    legend_pos: bottom-left
    series:
    - label: NGC 1084, F814W
      color: '#c8432b'
      style: points
      points:
      - - 2010.717
        - 24.1
        - 0.18
      - - 2016.578
        - 21.72
        - 0.02
      - - 2019.572
        - 21.81
        - 0.02
    - label: NGC 3810, F555W
      color: '#2b6cc8'
      style: points
      points:
      - - 2002.482
        - 24.2
        - 0.09
      - - 2023.033
        - 22.39
        - 0.06
      - - 2025.011
        - 22.31
        - 0.06
    - label: NGC 4303, F555W
      color: '#2f8f5b'
      style: points
      points:
      - - 2020.241
        - 24.33
        - 0.08
      - - 2021.569
        - 23.8
        - 0.05
      - - 2023.326
        - 22.53
        - 0.01
      - - 2023.342
        - 22.58
        - 0.01
      - - 2023.356
        - 22.59
        - 0.01
      - - 2023.364
        - 22.58
        - 0.01
      - - 2023.372
        - 22.58
        - 0.01
      - - 2023.378
        - 22.58
        - 0.01
      - - 2023.383
        - 22.65
        - 0.01
      - - 2023.419
        - 22.61
        - 0.01
      - - 2023.438
        - 22.63
        - 0.01
      - - 2023.465
        - 22.57
        - 0.01
      - - 2023.49
        - 22.59
        - 0.01
    - label: NGC 1566, F555W
      color: '#b7791f'
      style: points
      points:
      - - 2009.189
        - 24.62
        - 0.18
      - - 2013.389
        - 24.01
        - 0.09
      - - 2013.671
        - 23.73
        - 0.06
      - - 2017.583
        - 22.35
        - 0.02
      - - 2023.561
        - 24.02
        - 0.08
      - - 2024.137
        - 24.1
        - 0.08
      - - 2024.526
        - 23.94
        - 0.08
      - - 2024.613
        - 23.93
        - 0.08
    - label: NGC 1309 star 1, F555W
      color: '#7a4bb5'
      style: points
      points:
      - - 2005.594
        - 23.63
        - 0.04
      - - 2005.624
        - 23.71
        - 0.04
      - - 2005.643
        - 23.6
        - 0.04
      - - 2005.652
        - 23.73
        - 0.05
      - - 2005.668
        - 23.61
        - 0.04
      - - 2005.684
        - 23.54
        - 0.04
      - - 2005.706
        - 23.64
        - 0.04
      - - 2005.717
        - 23.57
        - 0.04
      - - 2005.736
        - 23.64
        - 0.04
      - - 2006.764
        - 23.51
        - 0.04
      - - 2006.81
        - 23.5
        - 0.04
      - - 2010.559
        - 22.31
        - 0.02
      - - 2013.008
        - 22.27
        - 0.02
      - - 2013.493
        - 22.3
        - 0.02
      - - 2014.493
        - 22.35
        - 0.02
      - - 2016.019
        - 22.47
        - 0.02
      - - 2019.104
        - 22.5
        - 0.02
      - - 2020.717
        - 22.45
        - 0.02
      - - 2025.821
        - 22.5
        - 0.02
    - label: NGC 1309 star 2, F555W
      color: '#0f8a8a'
      style: points
      points:
      - - 2005.594
        - 25.52
        - 0.08
      - - 2005.624
        - 25.44
        - 0.06
      - - 2005.643
        - 25.43
        - 0.07
      - - 2005.652
        - 25.33
        - 0.07
      - - 2005.668
        - 25.41
        - 0.06
      - - 2005.684
        - 25.44
        - 0.07
      - - 2005.706
        - 25.35
        - 0.06
      - - 2005.717
        - 25.41
        - 0.06
      - - 2005.736
        - 25.4
        - 0.07
      - - 2006.764
        - 25.2
        - 0.06
      - - 2006.81
        - 25.27
        - 0.06
      - - 2013.008
        - 23.51
        - 0.02
      - - 2013.493
        - 23.61
        - 0.02
      - - 2014.493
        - 23.52
        - 0.02
      - - 2016.019
        - 24.07
        - 0.02
      - - 2019.104
        - 24.68
        - 0.04
      - - 2020.717
        - 24.73
        - 0.05
      - - 2025.819
        - 25.9
        - 0.13
    - label: NGC 1309 star 4, F555W
      color: '#c2417a'
      style: points
      points:
      - - 2005.668
        - 25.29
        - 0.08
      - - 2005.684
        - 25.29
        - 0.1
      - - 2005.706
        - 25.4
        - 0.1
      - - 2005.736
        - 25.49
        - 0.12
      - - 2006.764
        - 25.47
        - 0.12
      - - 2006.81
        - 25.62
        - 0.15
      - - 2016.027
        - 25.22
        - 0.09
      - - 2019.11
        - 24.74
        - 0.06
      - - 2025.819
        - 24.02
        - 0.03
    - label: NGC 1672, F555W
      color: '#555555'
      style: points
      points:
      - - 2019.476
        - 24.72
        - 0.08
      - - 2023.427
        - 23.29
        - 0.03
reproduce:
  command: python3 findings/code/long-stellar-outbursts-hendrik/analyze.py
  files:
  - path: findings/code/long-stellar-outbursts-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/long-stellar-outbursts-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/long-stellar-outbursts-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/long-stellar-outbursts-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: MAST HST archival images of NGC 1084, 1309, 1566, 1672, 3810 and 4303; ESO EFOSC2 and MUSE data of NGC 1084 and NGC 1566; ZTF DR24 and ZTF difference images of M31; ESO VVV/VVVX (VIRAC2) and NEOWISE.
credit:
  observed_by: HST, ESO (EFOSC2, MUSE, VISTA), ZTF, CFHT and NEOWISE teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude; the three M31 objects were found earlier by others as transients or variables
data:
  survey: HST archive (MAST); ZTF; ESO VVV/VVVX; NEOWISE
  release: public products as of 24 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (positions and names)
  - NED
  - AAVSO VSX
  - ALeRCE/ZTF
  - Asiago and Rochester supernova lists
  - SIMBAD (NGC 1309, NGC 1672 and Milky Way stars)
  - M31 nova catalogue (Shafter), CBAT
  - VIVACE, SPICY, Lucas et al. 2024
  result: 'None of the ten eruptions was found. The M31 stars are known: M31N 2021-07d (AT 2020adbp), M31N 2024-08d (AT 2024rsq) and the variable M31V_J00452548+4136007; no report of their eclipses was found. Two papers name the first two: arXiv 2409.11347 lists AT 2020adbp as a slowly brightening possible precursor of a luminous red nova, and arXiv 2602.12955 notes a 500-day rise of AT 2024rsq. Neither mentions eclipses of these objects. The two M31 novae appear in a Skydex input table on nova X-ray links, without the eclipses. The three Milky Way stars have automatic long-period-variable entries in VIVACE, without the outbursts. SIMBAD could not be reached for NGC 1084, 1566, 3810 and 4303. TNS refused access (403) and was not checked.'
reported_to: not yet
---

## Evidence
- **Hubble stars.** All ten are point sources seen in several visits and filters. In the images of NGC 1084 and NGC 1309 they do not move, which rules out nearby Milky Way stars.
- **Not the supernovae nearby.** SN 2012ec lies 5.3 arcsec from the NGC 1084 star and fades separately in the same ESO images. SN 2002fk and SN 2012Z lie 17 arcsec or more from the stars in NGC 1309.
- **Known-object control.** The searches recovered five supernovae blindly (SN 2020jfo, 2021aefx, 2021pit, 2022acko and 2023rve).
- **Null control.** Brightened and faded sources are about equally common (26 against 23 in the second search). Each star therefore rests on its own light curve.
- **M31 stars.** The outburst light falls in g and r at the same time and returns.
- **Milky Way stars.** Each rise covers many nights. NEOWISE shows the first two independently.

## Measured
### Luminous stars in other galaxies (AB magnitudes)
| Star | RA, Dec (ICRS) | Change | Reading |
|---|---|---|---|
| NGC 1084 star | 41.50082 -7.57279 | F814W 24.10 (2010) to 21.72 (2016), 21.81 (2019) | LBV-like probable; MUSE 2017 shows no LBV emission |
| NGC 3810 star | 175.24095 +11.46809 | F555W 24.20 (2002) to 22.31 (Jan 2025) | LBV-like probable; still bright at last image |
| NGC 4303 star | 185.48152 +4.46862 | F555W 24.33 (2020), 23.80 (2021) to about 22.6 (Apr-Jun 2023) | LBV-like probable |
| NGC 1566 star | 64.99722 -54.93083 | F555W 24.01 (May 2013) to 22.35 (2017), 24.0 (2023/24) | LBV-like probable; eruption over |
| NGC 1309 star 1 | 50.52469 -15.39632 | F555W 23.6 (2005) to 22.3 (2010-2014), 22.5 (Oct 2025) | LBV probable |
| NGC 1309 star 2 | 50.51932 -15.40872 | F555W 25.4 (2005) to 23.5 (2013/14), 25.9 (2025) | LBV probable; complete eruption |
| NGC 1309 star 3 | 50.52376 -15.40629 | F555W 25.3 (2005) to 23.5 (2016), 23.8 (Oct 2025) | LBV probable |
| NGC 1309 star 4 | 50.52959 -15.39783 | F555W 25.4 (2005) to 24.0 (Oct 2025) | LBV probable; at maximum in last image |
| NGC 1309 star 5 | 50.53474 -15.39851 | F555W 26.6 (2005/06) to 25.1 (since 2010) | LBV-like possible; blend of two stars not excluded |
| NGC 1672 star | 71.46073 -59.22902 | F555W 24.72 (2019) to 23.29 (June 2023); F814W 25.94 (2005) | LBV probable; brightest in last image |

### Eclipsed outbursts in M31
| Star | RA, Dec (ICRS) | Change | Reading |
|---|---|---|---|
| M31N 2021-07d | 10.50242 +41.14673 | two total eclipses 900 d apart (2021, Oct 2023 - Jan 2024) | nature open; featureless spectrum (ATel 15815) |
| M31N 2024-08d | 11.20255 +41.70332 | three-year rise; drop to about 11% of outburst flux from 5 Dec 2025 | symbiotic nova candidate |
| M31 J004525.49+413601.0 | 11.35621 +41.60027 | outburst since 2022; eclipse Sep 2024 to spring 2025 | symbiotic star candidate; dust not excluded |

- **M31N 2021-07d:** the second eclipse began at MJD 60221.1 ± 1.4, was total from 60247.5 to 60310.4 and ended at 60330.6 ± 3.9. The first ended at 59430.9 ± 2.5.
- **M31 J004525.49+413601.0:** the eclipse began at MJD 60561.9 ± 2.7, was total from 60585.6 to about 60693 and ended near 60749 ± 20.

### Infrared outbursts in the Milky Way (Vega magnitudes)
| Star | RA, Dec (ICRS) | Change | Reading |
|---|---|---|---|
| VIRAC2 15218525002675 | 250.04901 -48.78151 | Ks 16.13 (2013.5) to 13.10 (2017.5), 13.48 (2019.6) | young star in RCW 108, lights up a nebula |
| VIRAC2 15948054001347 | 223.42163 -60.23260 | Ks 16.46 (2010) to 13.67 (2014.5), 13.33 (2019.6) | young star or return from obscuration |
| VIRAC2 16038117002059 | 214.00870 -61.96196 | Ks 17.58 (2010) to 13.63 (2019.6) | young star candidate; still rising |

## Inferred
- **Luminous blue variables.** Duration, brightness and, for NGC 1309 stars 1 and 2, the change from blue to yellowish fit such eruptions. Spectra exist for two stars only: MUSE 2017 shows no broad supernova lines in NGC 1084 and NGC 1566, but no clear luminous-blue-variable emission either.
- **M31N 2021-07d.** A companion passing in front would explain the eclipses. If the period is 900 d, the next one starts in early September 2028. The passage in spring 2026 dimmed r only to about half. ATel 15815 reports a featureless spectrum, "most likely not a nova", so its nature is open. arXiv 2409.11347 lists it as a possible precursor of a luminous red nova.
- **The other two M31 stars** fit a white dwarf accreting from a red giant. Neither has a spectrum.
- **Milky Way stars.** Young stars gaining mass in bursts fit best. The second could instead be emerging from dust.

## Confidence
Judgment calls, not computed probabilities.
- **The brightness changes are real:** high for all 16.
- **The physical type:** probable for most, only possible for NGC 1309 star 5, open for M31N 2021-07d.
- **Not reported before:** medium, because TNS was not checked.

## Left out
- Two further stars in NGC 3810, one each in NGC 6951 and NGC 4394, and six weaker cases of uncertain type.
- Four more M31 outbursts without eclipses, and one Milky Way star with an outburst in 2015-2018.

## Open questions
- **Spectra** are the key test. NGC 1309 star 1 (F555W 22.5 in October 2025) and the NGC 3810 star (22.3 in January 2025) are the best targets.
- **NGC 1084:** nothing after 2019 shows whether the star is still bright.
- **M31:** a second eclipse of the other two stars would give their periods.

## Reproduce
- `python3 findings/code/long-stellar-outbursts-hendrik/analyze.py` prints the range per star and band from `photometry.csv`.
- `data/` holds the ZTF difference light curves of the three M31 stars.

## Corrections
- None yet.
