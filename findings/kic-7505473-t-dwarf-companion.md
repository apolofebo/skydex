---
id: kic-7505473-t-dwarf-companion
name: "J185339.8+431012 (KIC 7505473 companion)"
short_description: "Brown dwarf with methane in its air, travelling with a pair of flaring red dwarfs 131 light years away"
claim: "J185339.8+431012 is a T6 (give or take one type) brown dwarf 25.9 arcsec (about 1,040 au) from the M5 flare star KIC 7505473 at 40 pc. Both move about 86 mas/yr in the same direction, and 490 public SPHEREx images show the deep methane bands of a T dwarf. Gaia's raw images split the star into two red dwarfs 0.08 to 0.12 arcsec apart, so this is probably a triple system."
claim_type: new discovery
status: candidate
kind: t-dwarf-companion
uat:
  - T dwarfs
  - Substellar companion stars
  - Flare stars
  - Wide binary stars
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"

viewer: data-plot

coords:
  ra_deg: 283.415779
  dec_deg: 43.169813
  epoch_mjd: 61322.0

identifiers:
  - "CWISE J185339.82+431012.5"
  - "KIC 7505473 (the star)"
  - "Gaia DR4 2104992681847323264 (the star)"

images:
  cutouts:
    - src: "findings/assets/kic-7505473-t-dwarf-companion/2013.webp"
      label: "June 2013, UKIRT J"
    - src: "findings/assets/kic-7505473-t-dwarf-companion/2026.webp"
      label: "Oct 2026, Roman F146"
  crosshair: false
  fov_arcsec: 40
  survey: auto
  blink_surveys: []
  scale_label: "40 arcsec wide; rings stay at the 2026 positions, both objects slide into them"
  figure: "findings/assets/kic-7505473-t-dwarf-companion/methane.webp"
  figure_caption: "490 real SPHEREx images, May 2025 to November 2026, sorted by wavelength. Left: the sky around the brown dwarf (ring), 76 arcsec wide, with the light of the neighbouring stars subtracted and the two brightest covered. The dwarf shines at 1.3, 1.6, 2.1 and 4.1 microns and goes dark where water and methane absorb. Right: its spectrum"

summary_rows:
  - label: separation
    value: "25.9 arcsec, about 1,040 au projected"
    dim: "at 40.2 pc (Gaia DR4 parallax of the star 24.85 mas; it is a blend of two stars, so allow about 0.4 mas)"
  - label: motion
    value: "-33 ± 1, -79 ± 1 mas/yr"
    dim: "eight images from four telescopes, 2012 to 2026; star -35, -78 (Gaia DR4)"
  - label: type from the spectrum
    value: "T6 ± 1"
    dim: "SPHEREx, 0.75 to 5 microns; colours and brightness alone gave T5 ± 1"
  - label: light left in the methane bands
    value: "34 ± 8%, 8 ± 9% and 9 ± 4%"
    dim: "at 1.7, 2.3 and 3.3 microns, compared with the clear window beside each band"
  - label: brightness
    value: "J = 17.73 ± 0.04, H = 17.85 ± 0.07, K = 18.12 ± 0.14"
    dim: "UKIRT; Roman F146 = 19.70 (AB); WISE W2 = 15.77, W1 = 17.2 ± 0.15 (blended with the glow of the star)"
  - label: mass and temperature
    value: "about 20 to 60 Jupiter masses, roughly 700 to 800 °C"
    dim: "from models, for ages of 0.4 to 4 billion years; the age is not known"
  - label: the star
    value: "two red dwarfs, 0.12 arcsec apart in 2015, 0.08 in 2020"
    dim: "Gaia DR4 raw images; the fainter one gives half as much light. Kepler spin periods 0.184 and 0.319 days"

viewer_data:
  export_pill: "Spectrum from 490 SPHEREx images"
  plot:
    mode: spectrum
    x_label: "Wavelength (microns)"
    y_label: "Brightness (micro-Jansky)"
    y_ref: 0
    legend_pos: top-left
    series:
      - label: "Average T6 dwarf (Cepeda-Arroita and Rebolo 2026), scaled"
        style: line
        color: "#94a3b8"
        points:
          - [0.897, 8.7]
          - [0.919, 11.7]
          - [0.941, 13.8]
          - [0.963, 22.1]
          - [0.985, 35.4]
          - [1.007, 50.7]
          - [1.028, 72.8]
          - [1.050, 97.6]
          - [1.072, 117.0]
          - [1.094, 71.0]
          - [1.099, 57.0]
          - [1.131, 34.7]
          - [1.164, 33.3]
          - [1.196, 81.4]
          - [1.229, 157.2]
          - [1.261, 217.0]
          - [1.294, 203.1]
          - [1.326, 81.3]
          - [1.359, 6.9]
          - [1.391, 5.8]
          - [1.424, 7.7]
          - [1.456, 20.3]
          - [1.489, 38.4]
          - [1.521, 73.3]
          - [1.554, 135.2]
          - [1.586, 151.6]
          - [1.619, 67.7]
          - [1.636, 56.6]
          - [1.682, 48.0]
          - [1.728, 44.8]
          - [1.775, 26.8]
          - [1.821, 19.4]
          - [1.867, 19.0]
          - [1.913, 23.7]
          - [1.959, 24.4]
          - [2.005, 47.3]
          - [2.052, 74.4]
          - [2.098, 81.7]
          - [2.144, 64.4]
          - [2.190, 33.4]
          - [2.236, 18.2]
          - [2.282, 12.8]
          - [2.329, 9.7]
          - [2.375, 10.3]
          - [2.423, 17.8]
          - [2.505, 18.5]
          - [2.588, 14.6]
          - [2.670, 17.2]
          - [2.752, 17.6]
          - [2.834, 23.4]
          - [2.917, 39.4]
          - [2.999, 52.7]
          - [3.081, 40.8]
          - [3.164, 16.1]
          - [3.246, 13.5]
          - [3.328, 13.3]
          - [3.411, 15.3]
          - [3.493, 21.3]
          - [3.575, 35.3]
          - [3.657, 66.0]
          - [3.740, 101.2]
          - [3.809, 133.3]
          - [3.845, 137.8]
          - [3.881, 158.5]
          - [3.917, 172.5]
          - [3.953, 192.3]
          - [3.989, 206.3]
          - [4.025, 223.8]
          - [4.061, 235.1]
          - [4.097, 242.8]
          - [4.132, 239.5]
          - [4.168, 218.5]
          - [4.204, 157.4]
          - [4.240, 135.4]
          - [4.276, 144.3]
          - [4.312, 142.9]
          - [4.348, 143.3]
          - [4.384, 147.9]
          - [4.412, 140.0]
          - [4.447, 122.7]
          - [4.481, 104.9]
          - [4.516, 84.4]
          - [4.551, 76.0]
          - [4.586, 76.9]
          - [4.620, 88.5]
          - [4.655, 102.9]
          - [4.690, 106.9]
          - [4.724, 96.5]
          - [4.759, 88.5]
          - [4.794, 92.1]
          - [4.828, 96.0]
          - [4.863, 101.9]
          - [4.898, 106.2]
          - [4.933, 107.3]
          - [4.967, 120.2]
      - label: "Same measurement at eight places without a listed star (median)"
        style: points
        color: "#64748b"
        points:
          - [0.824, 0.3]
          - [0.951, 3.5]
          - [1.044, 1.7]
          - [1.106, 12.3]
          - [1.169, 2.6]
          - [1.216, -8.1]
          - [1.284, 1.3]
          - [1.342, 8.1]
          - [1.400, 4.5]
          - [1.471, -13.9]
          - [1.527, -6.6]
          - [1.583, 0.2]
          - [1.650, 1.7]
          - [1.734, -0.8]
          - [1.877, -2.8]
          - [1.998, -6.2]
          - [2.085, -7.1]
          - [2.152, -9.9]
          - [2.238, -7.0]
          - [2.349, -2.7]
          - [2.563, -6.5]
          - [2.906, -3.8]
          - [3.287, -2.8]
          - [3.652, -7.2]
          - [3.868, 5.5]
          - [4.012, 13.6]
          - [4.096, -4.5]
          - [4.193, -2.7]
          - [4.331, 7.8]
          - [4.508, -9.0]
          - [4.706, -9.1]
          - [4.902, 11.0]
      - label: "J1853+4310"
        style: points
        color: "#dc2626"
        points:
          - [0.824, -11.4, 8.4]
          - [0.951, 11.6, 9.6]
          - [1.044, 56.5, 12.7]
          - [1.106, 43.2, 13.3]
          - [1.169, 46.4, 14.3]
          - [1.216, 108.6, 21.3]
          - [1.284, 161.4, 13.2]
          - [1.342, -4.5, 21.6]
          - [1.400, -13.1, 12.5]
          - [1.471, 14.0, 14.1]
          - [1.527, 75.7, 20.5]
          - [1.583, 137.1, 16.0]
          - [1.650, 62.6, 12.5]
          - [1.734, 46.5, 9.8]
          - [1.877, 11.4, 9.0]
          - [1.998, 37.5, 10.2]
          - [2.085, 103.9, 11.4]
          - [2.152, 77.3, 11.5]
          - [2.238, 10.6, 10.1]
          - [2.349, 3.2, 10.9]
          - [2.563, 20.3, 9.1]
          - [2.906, 47.2, 8.2]
          - [3.287, 18.1, 8.1]
          - [3.652, 86.8, 10.1]
          - [3.868, 167.2, 18.1]
          - [4.012, 242.7, 27.3]
          - [4.096, 262.7, 35.4]
          - [4.193, 133.6, 26.7]
          - [4.331, 157.0, 25.7]
          - [4.508, 57.8, 19.5]
          - [4.706, 75.4, 20.4]
          - [4.902, 101.6, 27.3]

reproduce:
  command: "python3 findings/code/kic-7505473-t-dwarf-companion/spherex_spectrum.py && python3 findings/code/kic-7505473-t-dwarf-companion/check_companion.py --kepler"
  files:
    - path: findings/code/kic-7505473-t-dwarf-companion/spherex_spectrum.py
      label: "Spectrum, depth of the methane bands and type, from the table of measurements"
    - path: findings/code/kic-7505473-t-dwarf-companion/spherex_measure.py
      label: "Downloads the 530 SPHEREx cutouts and measures the dwarf in each"
    - path: findings/code/kic-7505473-t-dwarf-companion/spherex_photometry.csv
      label: "Brightness in each SPHEREx image, with eight comparison places as a control"
    - path: findings/code/kic-7505473-t-dwarf-companion/spherex_spectrum.csv
      label: "The spectrum in 32 steps"
    - path: findings/code/kic-7505473-t-dwarf-companion/t_dwarf_averages.csv
      label: "Average SPHEREx spectra of known T4 to T8 dwarfs, made from the release of Cepeda-Arroita and Rebolo (CC BY 4.0)"
    - path: findings/code/kic-7505473-t-dwarf-companion/type_check.csv
      label: "Test of the type matching on 224 known T dwarfs"
    - path: findings/code/kic-7505473-t-dwarf-companion/neighbours.csv
      label: "Stars held fixed in the SPHEREx fit"
    - path: findings/code/kic-7505473-t-dwarf-companion/gaia_pair.py
      label: "One star or two: test on Gaia's raw images (downloads them)"
    - path: findings/code/kic-7505473-t-dwarf-companion/check_companion.py
      label: "Motion, separation, chance-match odds, type from brightness, Kepler spin periods and flare"
    - path: findings/code/kic-7505473-t-dwarf-companion/positions.csv
      label: "Positions tied to Gaia DR4 stars, 2012 to 2026"
    - path: findings/code/kic-7505473-t-dwarf-companion/nearby_stars.csv
      label: "Stars within 100 pc in the field (Gaia Catalogue of Nearby Stars)"
    - path: findings/code/kic-7505473-t-dwarf-companion/known_dwarfs.csv
      label: "Comparison dwarfs with measured distances (UltracoolSheet)"
    - path: findings/code/kic-7505473-t-dwarf-companion/moving_red_dwarfs.csv
      label: "All 28 moving L and T dwarfs and candidates from this search"
  repo: null
  data_inputs: "SPHEREx DR1 and Quick Release 3 spectral images (IRSA); Roman program 1087 level 4 source catalogues and level 2 images (MAST, s3 stpubdata/roman/public/1087); UKIRT Hemisphere Survey DR3 (WFCAM Science Archive); Mayall z-band Legacy Survey; CatWISE2020 (IRSA); Pan-STARRS1; Gaia DR4 with its epoch images; Kepler light curves (MAST)"

credit:
  observed_by: "NASA SPHEREx; NASA Nancy Grace Roman Space Telescope, program 1087; UKIRT Hemisphere Survey; NASA WISE and NEOWISE; NASA Kepler; Pan-STARRS1; Mayall z-band Legacy Survey; ESA Gaia (DPAC)"
  measured_by: "Roman source catalogues; UKIRT Hemisphere Survey (Dye et al. 2018); CatWISE2020 (Marocco et al. 2021); Gaia DR4; comparison spectra from Cepeda-Arroita and Rebolo (2026); comparison dwarfs from the UltracoolSheet (Best et al.); masses from Sonora Bobcat models (Marley et al. 2021); spectrum, motion, spin periods and the split of the star measured by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "SPHEREx, Roman, UKIRT Hemisphere Survey, WISE, Gaia, Kepler, Pan-STARRS1, Legacy Surveys"
  release: "SPHEREx DR1 and QR3; Roman program 1087; UHS DR3; CatWISE2020; Gaia DR4; Kepler DR25; PS1; Legacy Surveys DR9"
  usage_rules: "All public data. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by NASA. This paper uses data from the Nancy Grace Roman Space Telescope and the Kepler mission, obtained from MAST at the Space Telescope Science Institute. The UKIRT Hemisphere Survey is a partnership between the UK STFC, the University of Hawaii, the University of Arizona, Lockheed Martin and NASA. This publication makes use of data products from the Wide-field Infrared Survey Explorer. This work has benefitted from The UltracoolSheet. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."

known_check:
  date: "2026-12-25"
  sources:
    - "Cepeda-Arroita and Rebolo 2026 (arXiv 2611.37777 and Zenodo 24527431; 976 new, confirmed or possible T and Y dwarfs and 596 known ones, from SPHEREx): this dwarf is not in it, its W1 - W2 colour falls just below their limit; the second dwarf of our first version is"
    - "UltracoolSheet, Schneider et al. 2023 (UKIRT L, T and Y dwarfs), Best et al. 2018, Kirkpatrick et al. 2021 and 2024: not listed; all five searches do return the known T dwarfs in the field that they should"
    - "Schneider et al. 2026 (arXiv 2604.01323, 3,086 L and T dwarf candidates), Rothermich et al. 2024 and Marocco et al. 2024 (wide companions): not listed"
    - "Text and tables of 303 arXiv papers on cold dwarfs, wide companions and Kepler red dwarfs, and 37 VizieR catalogues, searched by position: only survey catalogues list the dwarf, and none calls the star double"
    - "SIMBAD by position (South African mirror, 24 December): the star is there (M5Ve), the dwarf is not"
    - "Already published about the star: the 0.184 day period (Fetherolf et al. 2023), the giant flare (Yang and Liu 2019; Althukair and Tsiklauri 2023) and X-rays (Smith et al. 2015)"
    - "Not checked: the ADS full-text search, the binary star list of Medan and Lepine (2023) and the rotation table of Gaia DR4"
  result: "The dwarf is in survey catalogues, but neither its nature nor its link to KIC 7505473 is listed in these sources. Not found means not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
We found a brown dwarf, an object too light to shine like a star, drifting through space together with a small red star that throws out giant flares, 131 light years away. New infrared data show methane in its air, as expected at only 700 to 800 degrees Celsius, and the star itself turns out to be two red dwarfs side by side.

## Introduction
T dwarfs are cold brown dwarfs, and without a distance or an age their masses are guesswork. One that travels with a star gets its distance, and in time its age, from the star. NASA's Roman telescope photographed 145 square degrees of the Kepler field in one infrared band in October and November 2026.

## Methods
We compared 27.7 million Roman detections with the UKIRT Hemisphere Survey, where the difference between Roman F146 and UKIRT J works as a thermometer, and kept red point sources that moved more than about 0.9 arcsec. We then compared their motion with that of every nearby star around them.

The spectrum comes from 490 SPHEREx images, each of which sees the dwarf at one wavelength. The dwarf sits between two stars more than 200 times brighter at 1.25 microns, so we fixed all stars at their known positions and fitted only their brightness. We repeated the fit at eight places without a listed star. Seven average within 15 micro-Jansky of zero, and the eighth turned out to hold a faint infrared source. For J192155.7+370632, a T6 dwarf with a published SPHEREx spectrum, the method gives the same shape but 10% less light, and a type of T6.7. To test the star, we compared Gaia's raw images of it with those of four single red stars.

## Results
J185339.8+431012 moves with KIC 7505473: the two motions differ by less than 1 km/s. Chance would produce such a match about twice in a million tries for one dwarf, and about once in 10,000 for a pair this close anywhere in our search.

Its spectrum follows the average T6 dwarf, with peaks at 1.3, 1.6, 2.1 and 4.1 microns and much less light in the methane bands between them, in both halves of the data. An average T4 or T8 dwarf fits much worse. Its colours alone put it at 38 to 50 pc, and the star is at 40.

The star's image in Gaia is wider in one direction, and that direction turned by 68 degrees between 2015 and 2020. Two red dwarfs explain it, 0.12 and then 0.08 arcsec apart (5 and 3 au on the sky). A background star would have drifted off at 85 mas/yr; the second star moves by only 23. Kepler's two rhythms, 0.184 and 0.319 days, are then most likely the spins of the two.

## Discussion
The type is good to about one class, because the same matching scatters by 0.9 around the published types of equally faint dwarfs. Mass and temperature are model values, and the age is unknown; a young system would mean a lighter dwarf. The motions fit a bound system but do not prove one.

If they keep moving in a straight line, the two red dwarfs should be 0.2 arcsec apart in early 2027, the fainter one almost due south, so one sharp image can test this. Their orbit takes many decades, but following it would weigh them. A spectrum from an 8 m telescope would refine the type of the brown dwarf.

## Corrections
2026-12-25, after a second look with separate code:
- The second dwarf of the first version, J192155.7+370632, was not new. Cepeda-Arroita and Rebolo had published it as a T6 dwarf with a SPHEREx spectrum on 27 November 2026 (arXiv 2611.37777). We had missed that paper, and the object is no longer part of this claim.
- The type now rests on a spectrum. It was T5 ± 1 from colours.
- The red dwarf pair was called inferred, not seen, and very close together. Gaia's raw images show it.
- The first UKIRT image was taken on 6 June 2013; our table had it four months later. The motion was (-36, -82) ± 3 mas/yr from two dates and is now measured from eight.
- The largest flare reached 5.1 times normal brightness, not 4.6, and had been published before.
- Smaller changes: the temperature is 700 to 800 degrees Celsius (was about 800), K is 18.12 ± 0.14 (was 18.15 ± 0.23), W1 is blended with the star, and the star's distance is less exact than quoted because it is two stars.
- The odds of a chance match for the whole search were missing.
