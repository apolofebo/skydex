---
id: wiseu-j102835-493252-hidden-cold-dwarf
name: "WISEU J102835.57-493252.5"
short_description: "Cold brown dwarf candidate, about 30 light years away, that was lost in the glare of a brighter star for years"
claim: "Candidate very cold brown dwarf, about type T9.5 to Y0. WISE images from 2010 to 2024 show a point source at 4.6 microns (W2 = 14.3) that moves 0.73 arcsec a year in a straight line at constant brightness, with little or no light at 3.4 microns (W1 - W2 > 2.8). Until 2016 it was within 2.3 arcsec of a star four times brighter, so the WISE catalogues list only the star. SPHEREx observations from 2025 and 2026 find the object at the predicted place, with the spectrum of a very cold dwarf. DECam images show it at 1 micron in 2018 and again in 2019 (6.9 sigma each), moved by 1 arcsec as predicted. A first parallax from the three telescopes together, 0.086 ± 0.039 arcsec, puts it farther than 6 pc with 98 per cent confidence and agrees with the distance from its colour, about 9.5 pc (7.6 to 11.9 pc)."
claim_type: new discovery
status: candidate
kind: cold-brown-dwarf-candidate
uat:
  - Brown dwarfs
  - T dwarfs
  - Y dwarfs
  - Proper motions
  - Solar neighborhood
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"

viewer: data-plot

coords:
  ra_deg: 157.148177
  dec_deg: -49.547936
  epoch_mjd: 58119.0

identifiers:
  - "WISEU J102835.57-493252.5 (new name, place in 2018)"
  - "Gaia DR3 5364167763328021760 (the bright star it passed, not related)"
  - "Gaia DR3 5364167763323051520 (the faint star it passed in 2018 and 2019, not related)"
  - "CWISE J102835.79-493255.2 (catalogue entry of that star)"

images:
  cutouts:
    - src: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/2010.webp"
      label: "2010, WISE 4.6 microns, stars removed"
    - src: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/2014.webp"
      label: "2014, WISE 4.6 microns, stars removed"
    - src: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/2017.webp"
      label: "2017, WISE 4.6 microns, stars removed"
    - src: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/2019.webp"
      label: "2019, WISE 4.6 microns, stars removed"
    - src: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/2022.webp"
      label: "2022, WISE 4.6 microns, stars removed"
    - src: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/2024.webp"
      label: "2024, WISE 4.6 microns, stars removed"
  crosshair: false
  fov_arcsec: 41
  survey: auto
  blink_surveys: []
  scale_label: "41 arcsec wide; north up, east left; the ring stays on the bright star"
  figure: "findings/assets/wiseu-j102835-493252-hidden-cold-dwarf/figure.webp"
  figure_caption: "From the top: WISE, star (blue) and object (orange); DECam at 1 micron; SPHEREx spectrum; distance"

summary_rows:
  - label: motion
    value: "-0.54 ± 0.03 east, +0.48 ± 0.03 north, arcsec a year"
    dim: "WISE, 24 visits from 2010 to 2024; 0.73 arcsec a year in total"
  - label: brightness
    value: "W2 = 14.3 ± 0.1, W1 - W2 > 2.8"
    dim: "WISE, Vega system; the 3.4 micron light is a 2 sigma limit"
  - label: spectrum
    value: "347 ± 23 microjansky at 4.2 to 4.7 microns"
    dim: "SPHEREx; nothing below 3.5 microns: J 2 ± 30, H 12 ± 26, K 14 ± 19, 3.15 to 3.5 microns -6 ± 14"
  - label: light at 1 micron
    value: "Y = 22.0 ± 0.2 (AB)"
    dim: "DECam; 6.9 sigma in February 2018 and 6.9 sigma in mid 2019, 0.6 arcsec from a faint star; control places reach 1.7 and 2.7 sigma"
  - label: type
    value: "about T9.5 to Y0"
    dim: "from the DECam brightness against W2; the SPHEREx spectrum alone allows T8.5 to Y1"
  - label: parallax
    value: "0.086 ± 0.039 arcsec"
    dim: "WISE, DECam and SPHEREx together; between 0.014 and 0.166 at 95 per cent, so at least 6 pc away"
  - label: distance
    value: "about 10 pc (8 to 12.5 pc)"
    dim: "parallax and colour together; the colour alone gives 9.5 pc (7.6 to 11.9), from 49 known dwarfs"
  - label: temperature and mass
    value: "about 440 to 510 K, 9 to 33 Jupiter masses"
    dim: "inferred from known dwarfs and from models, for ages of 1 to 10 billion years"
  - label: the bright star beside it
    value: "0.6 to 2.3 arcsec away from 2010 to 2016, 10 arcsec now"
    dim: "Gaia G = 14.4, W2 = 12.7; a distant star behind it, not related"

viewer_data:
  export_pill: "Straight-line motion from 2010 to 2026"
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Offset from the place in 2018 (arcsec; plus is east or north)"
    legend_pos: top-right
    series:
      - label: "Steady motion, east or west"
        style: line
        color: "#94a3b8"
        points:
          - [2010.40, 4.12]
          - [2026.40, -4.55]
      - label: "Steady motion, north or south"
        style: line
        color: "#94a3b8"
        points:
          - [2010.40, -3.66]
          - [2026.40, 4.05]
      - label: "WISE, east or west"
        style: points
        color: "#1d4ed8"
        points:
          - [2010.73, 3.98, 0.15]
          - [2014.49, 1.78, 0.16]
          - [2015.73, 1.38, 0.17]
          - [2016.72, 1.03, 0.16]
          - [2017.72, -0.05, 0.17]
          - [2018.71, -0.65, 0.15]
          - [2019.71, -0.95, 0.17]
          - [2020.43, -1.27, 0.25]
          - [2021.47, -1.81, 0.14]
          - [2022.71, -2.66, 0.17]
          - [2023.71, -2.95, 0.16]
          - [2024.44, -3.89, 0.27]
      - label: "WISE, north or south"
        style: points
        color: "#0f766e"
        points:
          - [2010.73, -3.45, 0.14]
          - [2014.49, -1.67, 0.16]
          - [2015.73, -1.51, 0.18]
          - [2016.72, -0.37, 0.17]
          - [2017.72, -0.31, 0.18]
          - [2018.71, 0.32, 0.15]
          - [2019.71, 0.64, 0.16]
          - [2020.43, 0.80, 0.25]
          - [2021.47, 1.72, 0.14]
          - [2022.71, 2.24, 0.17]
          - [2023.71, 2.85, 0.16]
          - [2024.44, 3.17, 0.26]
      - label: "DECam, 1 micron"
        style: points
        color: "#7c3aed"
        points:
          - [2018.10, -0.07, 0.05]
          - [2018.10, -0.05, 0.05]
          - [2019.42, -0.74, 0.07]
          - [2019.42, 0.71, 0.06]
      - label: "SPHEREx, three visits"
        style: points
        color: "#dc2626"
        points:
          - [2025.43, -4.23, 0.22]
          - [2025.43, 3.79, 0.24]
          - [2026.00, -4.17, 0.20]
          - [2026.00, 4.26, 0.23]
          - [2026.42, -4.60, 0.22]
          - [2026.42, 4.71, 0.24]

reproduce:
  command: "python3 findings/code/wiseu-j102835-493252-hidden-cold-dwarf/measure_motion.py"
  files:
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/measure_motion.py
      label: "Downloads the public WISE images and measures the motion, the brightness and the 3.4 micron limit again"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/fit_parallax.py
      label: "Fits the motion and the parallax to the 29 measured places"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/parallax_positions.csv
      label: "The 29 places: 24 WISE visits, two DECam seasons and three SPHEREx visits, tied to Gaia stars"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/positions.csv
      label: "Place in each year from WISE and SPHEREx, and WISE brightness"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/spherex_spectrum.csv
      label: "SPHEREx spectrum in 102 channels"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/decam_check.py
      label: "Downloads the public DECam images and measures the object beside the faint star, with ten control places"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/decam_frames.csv
      label: "The DECam images used, with links"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/decam_field_stars.csv
      label: "Gaia stars that give the alignment and sharpness of the DECam images"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/decam_flux.csv
      label: "Result of the DECam fit in each image"
    - path: findings/code/wiseu-j102835-493252-hidden-cold-dwarf/comparison_dwarfs.csv
      label: "The same SPHEREx measurements for known T8 to Y4 dwarfs"
  repo: null
  data_inputs: "unWISE time-resolved coadds, neo11 release, tile 1579m500 (NERSC); SPHEREx spectral images, May 2025 to July 2026 (IRSA); DECam images, 2018 and 2019 (NOIRLab Astro Data Lab); Gaia DR3; DES DR2; CatWISE2020 (IRSA); UltracoolSheet"

credit:
  observed_by: "NASA WISE and NEOWISE teams; NASA SPHEREx team; the DECaPS survey with DECam on the Blanco telescope (programmes 2018A-0251, 2018B-0271 and 2019A-0265); ESA Gaia (DPAC)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic), from the unWISE images (Lang 2014; Meisner et al.), the SPHEREx images and the DECam images; comparison dwarfs from the UltracoolSheet (Best et al.); temperatures of known dwarfs from Beiler et al. 2024; masses from Sonora Bobcat models (Marley et al. 2021)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"

data:
  survey: "WISE and NEOWISE, SPHEREx, DECam, Gaia"
  release: "unWISE neo11 time-resolved coadds; SPHEREx quick release; public DECam images from the NOIRLab archive; Gaia DR3"
  usage_rules: "All public data. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). This project used public archival data from the Dark Energy Camera (DECam) at Cerro Tololo Inter-American Observatory, NOIRLab, served by the Astro Data Lab. This work has benefitted from The UltracoolSheet."

known_check:
  date: "2026-12-25"
  sources:
    - "Merged list of 153,647 known and proposed cold dwarfs, including the UltracoolSheet, a December 2026 copy of the SIMBAD list, Backyard Worlds 2026, SMDET and SPIFF: nothing within 60 arcsec"
    - "CatWISE2020, AllWISE and unWISE catalogues: only the bright star. CatWISE gives the star a false motion of -73, +59 mas/yr, in the direction in which the hidden object moves"
    - "Zenodo 25392553 (71,470 moving CatWISE sources in the plane) and Zenodo 25416733 (SPHEREx search without catalogues): nothing within 30 arcsec"
    - "VizieR, 393 catalogues within 4 arcsec: the bright star and one faint background star (Gaia DR3 5364167763323051520, G = 21.0) that the object passed at 0.3 arcsec in late 2018"
    - "ESO, Gemini and Keck archives, and the copy of the Hubble and Webb records at the Canadian archive: no observation aimed at this place; Spitzer: no data"
    - "Skydex, OpenAlex, arXiv, Zenodo and GitHub by name: no match"
    - "NED: the bright star (WISEA J102835.81-493255.3), nothing for this object"
    - "Not checked: SIMBAD live (out of service on this date), images in the NOIRLab archive that its Data Lab does not list (Data Lab has none here after July 2019), one deleted Zenodo record (23837959), and unpublished lists of the Backyard Worlds and SMDET teams"
  result: "Not found in these sources on this date. Someone may still know it from a list that is not public."

reported_to: "not yet"
---

## Plain-language summary
The coldest brown dwarfs are no hotter than a kitchen oven and give off almost no visible light, so even near ones can be missed. This candidate, probably about 30 light years away, was lost in the glare of a brighter star for years and has now moved far enough to be seen on its own.

## Introduction
Dwarfs of types T9 and Y shine mostly near 4.6 microns, where NASA's WISE telescope mapped the sky from 2010 to 2024. Near the plane of the Milky Way the stars are crowded, and a search that starts from a catalogue loses an object that is blended with a star. We searched the images themselves.

## Methods
We described the WISE images from 24 half-yearly visits as a fixed sky plus one point source that moves in a straight line at constant brightness, with no colour assumed. The small known motion of the bright star was removed first. We then measured SPHEREx images from May 2025 to July 2026 at the predicted place, and did the same for known T8 to Y4 dwarfs. In the WISE pictures the mean image is subtracted, and the object's own share of it is put back from the fit.

In 2018 and 2019 the object passed within 0.6 arcsec of a faint star. We fitted 18 public DECam images from those years with that star, one more faint source, and the object at the predicted place. Ten other places at the same distance from the star served as controls.

For the parallax we measured the place of the object in each of the 24 WISE visits, in the two DECam seasons and in three SPHEREx visits half a year apart, each against Gaia stars in the same images. The same WISE measurement on 60 known T7 to Y dwarfs with good parallaxes is right on average (off by -10 ± 7 milliarcsec) but scatters 1.4 times more than its formal errors, so we made the WISE errors 1.45 times larger.

We made two more tests. The same blind search found 36 of the 44 known and proposed T5 to Y dwarfs that are bright and fast enough (W2 between 12 and 15.7, more than 0.2 arcsec a year) in the whole area searched. Artificial objects placed around the same star came back with the right motion to within 0.04 arcsec a year.

## Results
**Measured.** The moving source improves the fit by 4,500 in chi-square and shows up in both halves of the data. Its yearly places follow a straight line (chi-square 26 for 20 degrees of freedom), and its brightness stayed the same within 4 per cent. At 3.4 microns it has at most 7 per cent of its 4.6 micron brightness. SPHEREx detects it at more than 20 sigma between 3.8 and 5 microns, 0.24 arcsec from the predicted place, and sees nothing below 3.5 microns, where methane and water absorb the light of such dwarfs.

DECam shows a source in the Y filter (1 micron) in February 2018 and in mid 2019, at 6.9 sigma each time and with the same brightness within the errors. The place was left free: the best fits lie 0.05 and 0.10 arcsec from the common track, although the object moved 1 arcsec in between. The strongest signal at the control places is 1.7 sigma in 2018 and 2.7 sigma in 2019. With the place fixed in advance from WISE alone, as in the first version of this page, the two detections were 4.6 and 2.2 sigma.

The parallax is 0.086 ± 0.039 arcsec (0.014 to 0.166 at 95 per cent). WISE alone gives 0.12 ± 0.07, and DECam with SPHEREx, taking only the motion from WISE, gives 0.07 ± 0.04. The 29 places fit a straight line with this parallax (chi-square 46 for 53).

**Inferred.** The object is 7.7 magnitudes fainter in DECam Y than in W2. For known T8.5 and T9 dwarfs the difference is about 6.1 to 7, so this one is colder. On the usual Y scale, Y - W2 is about 5.8 ± 0.3, as for known T9.5 and Y0 dwarfs, and the SPHEREx spectrum is closest to that of the Y0 dwarf WISE J0410+1502. Known dwarfs of this colour put it at 9.5 pc (7.6 to 11.9 pc), and with the parallax at about 10 pc (8 to 12.5 pc), moving sideways at 28 to 43 km/s. Their temperatures are about 440 to 510 K, and models give 9 to 33 Jupiter masses for ages of 1 to 10 billion years.

## Discussion
The motion, the colour, the spectrum and the faint light at 1 micron are separate pieces of evidence, and three telescopes agree on the place. If it is a Y dwarf, only seven of the 50 in the UltracoolSheet are brighter at 4.6 microns, so the Webb telescope could study it easily.

The case has weak points. Until 2021 the object was closer to the bright star than WISE can separate, so the errors of the motion come from our tests. DECam sees it only beside another star. The parallax is only a 2.2 sigma measurement: it rules out a very near object and a distant one, but it does not fix the distance. In SPHEREx a source 8 arcsec to the north blends with the object, so we allowed those places a constant shift. We make no claim about its rank among the nearest systems.

A camera with sharp near-infrared images would measure the parallax to a few milliarcsec within a year. The object is now about 10 arcsec from the bright star. In early 2027 it should be at right ascension 157.1461 and declination -49.5467 degrees, with J between about 19 and 20.2. An infrared image would settle it: a source brighter than J = 18.5 there, or nothing down to J = 21.5, would show that our picture is wrong.
