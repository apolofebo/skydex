---
id: cold-brown-dwarfs-milky-way-plane-wise-images
name: "Eleven cold brown dwarf candidates along the Milky Way"
batch_count: 11
short_description: "Eleven cold brown dwarf candidates 45 to 135 light years away, found among the crowded stars of the Milky Way"
claim: "Candidate list: 11 brown dwarfs of about type T5 to Y0, at estimated distances of 14 to 41 pc, within about 10 degrees of the plane of the Milky Way. Each one moves in WISE 4.6 micron images from 2010 to 2024 and has a SPHEREx spectrum that fits a cold brown dwarf better than a star. They were found by searching the images for motion, not a catalogue. We found none of them in the published lists that we could check."
claim_type: new discovery
status: candidate
kind: cold-brown-dwarf-candidates
uat:
  - Brown dwarfs
  - T dwarfs
  - Y dwarfs
  - Proper motions
  - Solar neighborhood
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"

viewer: data-plot

# Nearest object of the list (first row of catalog.csv), place in 2018
coords:
  ra_deg: 319.532587
  dec_deg: 54.014016
  epoch_mjd: 58119.0

identifiers:
  - "WISEU J211807.85+540050.6"
  - "WISEU J202700.83+504859.7"
  - "WISEU J170741.86-494850.2"
  - "WISEU J194109.14+300133.3"
  - "WISEU J220026.07+604225.7"
  - "WISEU J021521.74+574027.4"
  - "WISEU J091233.09-462454.0"
  - "WISEU J213801.35+421546.9"
  - "WISEU J063022.93+301318.8"
  - "WISEU J200901.77+492957.6"
  - "WISEU J090349.85-430314.0"

images:
  cutouts:
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2010.webp"
      label: "2010, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2015.webp"
      label: "2015, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2017.webp"
      label: "2017, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2019.webp"
      label: "2019, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2020.webp"
      label: "2020, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2022.webp"
      label: "2022, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/2024.webp"
      label: "2024, WISE 4.6 microns, fixed stars removed"
  crosshair: false
  fov_arcsec: 252
  survey: auto
  blink_surveys: []
  scale_label: "each panel 1 arcmin wide; north up, east left; the cross stays on the place in 2010"
  figure: "findings/assets/cold-brown-dwarfs-milky-way-plane-wise-images/spectra.webp"
  figure_caption: "SPHEREx spectra (orange), a known brown dwarf of that type (blue) and an ordinary star (grey)"

summary_rows:
  - label: objects
    value: "11 candidates, about T5 to Y0"
    dim: "types from SPHEREx spectra and colours; no classification spectra yet"
  - label: nearest
    value: "J2118+5400, about T5, about 14 pc (12 to 16 pc)"
    dim: "W2 = 13.46 ± 0.04, J = 15.60 ± 0.03, W1 - W2 = 1.4"
  - label: coldest
    value: "J2027+5048, about Y0, about 20 pc (15 to 25 pc)"
    dim: "W2 = 16.09 ± 0.11, W1 - W2 > 3.5; not seen in J (fainter than 19.5)"
  - label: distances
    value: "14 to 41 pc"
    dim: "inferred from the brightness of known dwarfs of the same type; no parallaxes"
  - label: motions
    value: "0.15 to 0.63 arcsec a year"
    dim: "WISE from 2010 to 2024, with sharper infrared images where they exist"
  - label: area searched
    value: "99% of the band within 10 degrees of the plane"
    dim: "about 7,100 square degrees"
  - label: test on known dwarfs
    value: "36 of 44 found again"
    dim: "known and proposed T5 to Y dwarfs with W2 between 12 and 15.7 that move more than 0.2 arcsec a year"

viewer_data:
  export_pill: "Cold brown dwarfs along the Milky Way"
  plot:
    mode: timeseries
    x_label: "Galactic longitude (degrees; 0 is the centre of the Milky Way)"
    y_label: "Galactic latitude (degrees)"
    legend_pos: top-right
    series:
      - label: "Found in this search (11)"
        style: points
        color: "#ea580c"
        points:
          - [-176.4, 9.2]
          - [-94.9, 2.5]
          - [-91.3, 1.4]
          - [-21.4, -5.6]
          - [65.0, 3.6]
          - [84.6, 8.9]
          - [87.3, 7.2]
          - [89.0, -7.5]
          - [94.8, 3.2]
          - [103.5, 4.5]
          - [134.0, -3.4]
      - label: "WISEU J1028-4932, separate entry"
        style: points
        color: "#dc2626"
        points:
          - [-79.5, 7.0]
      - label: "Known or proposed before, T5 to Y (85)"
        style: points
        color: "#2563eb"
        points:
          - [-177.7, -0.4]
          - [-171.4, -9.1]
          - [-167.2, 9.9]
          - [-164.8, -0.6]
          - [-160.1, -3.6]
          - [-159.8, 7.7]
          - [-153.4, 9.8]
          - [-152.0, -0.0]
          - [-150.0, 1.8]
          - [-149.9, 9.1]
          - [-145.9, -8.5]
          - [-145.0, -2.7]
          - [-143.7, -9.2]
          - [-143.3, 8.3]
          - [-141.3, -8.5]
          - [-139.9, -0.3]
          - [-138.5, 4.3]
          - [-138.5, 3.1]
          - [-136.5, -5.3]
          - [-136.0, 2.3]
          - [-133.1, -8.0]
          - [-118.5, -8.6]
          - [-109.9, 8.0]
          - [-104.9, 6.1]
          - [-104.4, 9.0]
          - [-103.8, 10.0]
          - [-99.5, 9.4]
          - [-96.5, -10.0]
          - [-90.4, -3.5]
          - [-89.2, 2.3]
          - [-88.7, 2.2]
          - [-88.0, -0.2]
          - [-87.5, -4.5]
          - [-84.5, 8.0]
          - [-82.5, -5.7]
          - [-79.7, -5.7]
          - [-75.1, -8.0]
          - [-70.3, -9.9]
          - [-68.1, 7.9]
          - [-67.8, -8.2]
          - [-67.3, -1.5]
          - [-66.4, -5.8]
          - [-46.0, -9.8]
          - [-16.8, 0.7]
          - [38.5, -9.9]
          - [41.9, -8.2]
          - [57.4, -9.2]
          - [58.3, 3.1]
          - [62.5, 6.1]
          - [63.6, 2.3]
          - [66.1, 8.4]
          - [69.1, 6.5]
          - [72.7, 3.3]
          - [82.0, -8.0]
          - [85.5, 3.0]
          - [89.2, 4.5]
          - [93.7, -0.9]
          - [95.1, -7.3]
          - [95.8, 8.6]
          - [100.3, -7.6]
          - [102.3, 4.1]
          - [102.4, -6.3]
          - [114.8, 7.9]
          - [117.3, -6.1]
          - [117.6, 1.5]
          - [118.8, -9.7]
          - [119.3, 7.4]
          - [121.5, 8.8]
          - [123.5, -3.1]
          - [143.6, -8.6]
          - [144.5, -4.2]
          - [150.3, -9.7]
          - [152.0, -4.5]
          - [152.2, -3.9]
          - [154.3, -3.1]
          - [157.2, -1.2]
          - [159.7, 3.6]
          - [162.7, 9.4]
          - [164.7, 5.1]
          - [165.5, 5.6]
          - [170.4, -7.6]
          - [170.7, -0.0]
          - [171.6, 7.2]
          - [173.3, -9.9]
          - [178.8, 0.4]

reproduce:
  command: "python3 findings/code/cold-brown-dwarfs-milky-way-plane-wise-images/measure_motions.py"
  files:
    - path: findings/code/cold-brown-dwarfs-milky-way-plane-wise-images/measure_motions.py
      label: "Downloads the public WISE images and measures the motion of every object again"
    - path: findings/code/cold-brown-dwarfs-milky-way-plane-wise-images/catalog.csv
      label: "The 11 objects: places, motions, brightness, types and distances with errors"
    - path: findings/code/cold-brown-dwarfs-milky-way-plane-wise-images/spherex_spectra.csv
      label: "SPHEREx spectra in 102 channels"
    - path: findings/code/cold-brown-dwarfs-milky-way-plane-wise-images/known_dwarfs_test.csv
      label: "Known and proposed T5 to Y dwarfs in the searched area, and which ones the search found"
    - path: findings/code/cold-brown-dwarfs-milky-way-plane-wise-images/artificial_objects.csv
      label: "Artificial objects placed in the images, and which ones the search found"
  repo: null
  data_inputs: "unWISE time-resolved coadds, neo11 release (NERSC); SPHEREx spectral images (IRSA); UKIDSS, UHS, VHS, VVV, Spitzer, Pan-STARRS and DECaPS images; Gaia DR3; CatWISE2020"

credit:
  observed_by: "NASA WISE and NEOWISE teams; NASA SPHEREx team; UKIDSS, UHS, VHS, VVV, Spitzer GLIMPSE, Pan-STARRS and DECaPS survey teams; ESA Gaia (DPAC)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic), from the unWISE images (Lang 2014; Meisner et al.) and SPHEREx images; comparison dwarfs from the UltracoolSheet (Best et al.)"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)."

data:
  survey: "WISE and NEOWISE, SPHEREx, UKIDSS, UHS, VHS, VVV, Spitzer, Pan-STARRS, DECaPS, Gaia"
  release: "unWISE neo11 time-resolved coadds; SPHEREx quick release; public releases of the other surveys"
  usage_rules: "All public data. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). This work has benefitted from The UltracoolSheet."

known_check:
  date: "2026-12-25"
  sources:
    - "Merged list of 153,647 known and proposed cold dwarfs, including the UltracoolSheet, a December 2026 copy of the SIMBAD list, Backyard Worlds 2026, SMDET and SPIFF: none of the 11 within 60 arcsec"
    - "The 976 T and Y dwarfs with SPHEREx spectra of arXiv 2611.37777 (Zenodo 24527431), and the 61 nearby cold objects of VIRAC2 (arXiv 2501.06295): none"
    - "Zenodo 25392553 (71,470 moving CatWISE sources in the plane) and other December 2026 Zenodo lists: none"
    - "VizieR, all catalogues within 4 arcsec: only general survey catalogues. Most of the 11 have an entry in CatWISE2020, some with a wrong colour or motion because of a neighbour"
    - "Skydex and Star Hunter reports up to number 235: none of the 11"
    - "Left out because already public: J1253-6339 (arXiv 2501.06295), J0635+2146 and J0550+0911 (Star Hunter reports 173 and 216). Also left out: J0955-6719 and J0452+3421, which our search found too, because the public notes of Star Hunter (player Starlord, starhunter.fun) named them first as open leads"
    - "Not checked: SIMBAD live (out of service on this date) and unpublished lists of the Backyard Worlds and SMDET teams"
  result: "Not found in these sources on this date. Someone may still know some of them from a list that is not public."

reported_to: "not yet"
---

## Plain-language summary
Brown dwarfs are balls of gas too small to shine like stars. The cold ones are faint, and along the Milky Way they are easily lost among the many stars behind them. By looking for things that move in 14 years of infrared images, we found eleven candidates about 45 to 135 light years away.

## Introduction
Within 10 degrees of the plane of the Milky Way we count 78 known or proposed brown dwarfs of types T5 to Y brighter than W2 = 16.5. Scaling from the rest of the sky, about 340 would be expected. Many searches start from a catalogue, where a dwarf blended with a star gets a wrong colour or no entry at all. We searched the images themselves.

## Methods
For every place we took the WISE 4.6 micron images from up to 25 half-yearly visits, removed what stays fixed, and looked for a point source that moves in a straight line. The search did not use colour. Each candidate was then fitted again in all visits, measured at 3.4 microns, compared with sharper infrared images, and measured in SPHEREx images at its predicted place. In the WISE pictures above the mean image is subtracted, and the object's own share of it is put back from the fit.

An object is in this list only if its motion improves the fit clearly and its SPHEREx spectrum fits a cold brown dwarf better than a star. Types come from the spectrum and the colours, and distances from known dwarfs of the same type.

## Results
| Object | Type (range) | Distance, pc (range) | W2 | W1 - W2 | J | Motion east, north (mas/yr) |
|---|---|---|---|---|---|---|
| J2118+5400 | T5 (T5 to T5.5) | 14 (12 to 16) | 13.46 | 1.38 | 15.60 | +43, +146 |
| J2027+5048 | Y0 (T9 to Y0.5) | 20 (15 to 25) | 16.09 | > 3.50 | > 19.47 | +539, -13 |
| J1707-4948 | T6.5 (T6 to T7) | 22 (19 to 26) | 14.72 | 2.33 | 16.95 | -224, -201 |
| J1941+3001 | T8 (T7.5 to T8.5) | 23 (19 to 27) | 15.46 | 2.93 | 19.33 | +446, +316 |
| J2200+6042 | T8.5 (T8 to T9) | 23 (18 to 28) | 15.60 | > 2.66 | > 17.52 | +291, +245 |
| J0215+5740 | T5.5 (T5 to T6) | 23 (20 to 27) | 14.64 | 1.54 | 16.55 | -61, -146 |
| J0912-4624 | T8 (T7.5 to T9) | 28 (24 to 34) | 15.93 | 2.81 | 19.56 | +371, -508 |
| J2138+4215 | T7 (T6.5 to T7.5) | 28 (24 to 33) | 15.52 | 2.72 | 18.00 | +266, +295 |
| J0630+3013 | T6 (T5.5 to T7) | 33 (27 to 39) | 15.46 | 1.96 | > 17.52 | +85, -289 |
| J2009+4929 | T7.5 (T7 to T8) | 36 (30 to 42) | 16.07 | 2.64 | 18.87 | -585, -8 |
| J0903-4303 | T6 (T5.5 to T6.5) | 41 (35 to 47) | 15.91 | 2.33 | 17.59 | +57, -330 |

J is a Vega magnitude, and "> " marks a 2 sigma limit. Errors are in catalog.csv. Eight of the 11 also move, or sit at the expected place, in sharper images from other telescopes. J2118+5400 is the nearest and brightest; CatWISE gives it W1 - W2 = 0.95, too blue for most searches, because a neighbour blends with it at 3.4 microns. J2027+5048 is the coldest: SPHEREx sees it only beyond 3.8 microns.

**Tests.** The search found 36 of the 44 known and proposed dwarfs that are bright and fast enough. Of 2,044 artificial objects in 104 fields, it found 89% at W2 = 13.5 to 14, 74% at 14.5 to 15, 48% at 15 to 15.5 and 18% at 15.5 to 16. Within 60 degrees of the centre of the Milky Way the shares are lower, 74% at 13.5 to 14 and 21% at 15 to 15.5. With the dates of the images scrambled in 16 fields, no false object passed the main threshold and one passed the looser threshold for fast objects. That is why we also ask for a spectrum.

## Discussion
These are candidates. The motion and the spectrum are separate evidence, but the SPHEREx spectra are coarse and the types are uncertain by up to one and a half subtypes. J0903-4303 has the weakest motion. Weaker candidates, which SPHEREx could not confirm, are left out.

The search is far from complete. It loses at least half of the objects fainter than W2 = 15, and more in the inner Milky Way. An infrared spectrum of each object would settle the types, and a parallax the distances. J2118+5400, at J = 15.6, is within reach of small telescopes. If it turned out not to share the motion given here, or to lack methane, our picture of it would be wrong.
