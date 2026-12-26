---
id: wiseu-j095529-383538-cold-brown-dwarf-candidate
name: "WISEU J095529.42-383538.6"
short_description: "Candidate Y dwarf, the coldest kind of brown dwarf, crossing almost one arcsecond of sky a year"
claim: "Candidate very cold brown dwarf, probably of type Y. WISE images from 2010 to 2024 show a faint point source at 4.6 microns (W2 = 16.1) that moves 0.96 arcsec a year in a straight line, with nothing at 3.4 microns (W1 - W2 > 3.4). SPHEREx finds it at the predicted place in 2025 and 2026, with light beyond 4.2 microns only, most like known dwarfs of types Y0.5 to Y4. VISTA images from 2012 show nothing at 1.25 microns (J > 20.3). If it is as bright as known Y dwarfs, it is 7 to 22 pc away. It has no parallax and no detailed spectrum yet."
claim_type: new discovery
status: candidate
kind: cold-brown-dwarf-candidate
uat:
  - Brown dwarfs
  - Y dwarfs
  - Proper motions
  - Solar neighborhood
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"

viewer: data-plot

coords:
  ra_deg: 148.872609
  dec_deg: -38.594056
  epoch_mjd: 58119.0

identifiers:
  - "WISEU J095529.42-383538.6 (new name, place in 2018)"
  - "WISEA J095529.00-383533.8 (its place in 2010, listed as an ordinary source)"

images:
  cutouts:
    - src: "findings/assets/wiseu-j095529-383538-cold-brown-dwarf-candidate/2010.webp"
      label: "2010, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j095529-383538-cold-brown-dwarf-candidate/2014.webp"
      label: "2014 to 2015, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j095529-383538-cold-brown-dwarf-candidate/2017.webp"
      label: "2016 to 2018, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j095529-383538-cold-brown-dwarf-candidate/2020.webp"
      label: "2018 to 2020, WISE 4.6 microns, fixed stars removed"
    - src: "findings/assets/wiseu-j095529-383538-cold-brown-dwarf-candidate/2023.webp"
      label: "2021 to 2024, WISE 4.6 microns, fixed stars removed"
  crosshair: false
  fov_arcsec: 50
  survey: auto
  blink_surveys: []
  scale_label: "50 arcsec wide; north up, east left; the ring follows the steady motion"
  figure: "findings/assets/wiseu-j095529-383538-cold-brown-dwarf-candidate/figure.webp"
  figure_caption: "Top: WISE at four dates. Middle: all images added up along the motion. Bottom: SPHEREx spectrum"

summary_rows:
  - label: motion
    value: "+0.63 ± 0.05 east, -0.72 ± 0.05 north, arcsec a year"
    dim: "WISE, 24 visits from 2010 to 2024; 0.96 arcsec a year in total"
  - label: brightness
    value: "W2 = 16.09 ± 0.07, W1 - W2 > 3.4"
    dim: "WISE, Vega system; the 3.4 micron light is a 2 sigma limit"
  - label: spectrum
    value: "81 ± 15 microjansky at 4.2 to 4.7 microns, 60 ± 21 at 4.7 to 5.0"
    dim: "SPHEREx; 16 ± 13 at 3.83 to 4.2 microns and no light at shorter wavelengths"
  - label: near infrared
    value: "J > 20.3, Ks > 19.1, so J - W2 > 4.2"
    dim: "VISTA Hemisphere Survey images from April 2012, at the place predicted for that date"
  - label: type
    value: "probably Y0.5 to Y4"
    dim: "closest matches among 32 known T8 to Y4 dwarfs measured the same way; Y0 fits almost as well, T9 fits worse by about 10 in chi-square"
  - label: distance
    value: "7 to 22 pc"
    dim: "inferred from the brightness of 16 known Y dwarfs; no parallax"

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
          - [2010.40, -4.81]
          - [2026.40, 5.32]
      - label: "Steady motion, north or south"
        style: line
        color: "#94a3b8"
        points:
          - [2010.40, 5.48]
          - [2026.40, -6.06]
      - label: "WISE, east or west"
        style: points
        color: "#1d4ed8"
        points:
          - [2010.73, -4.93, 0.57]
          - [2014.95, -1.75, 0.40]
          - [2017.45, 0.13, 0.44]
          - [2019.65, 0.90, 0.50]
          - [2022.66, 2.57, 0.42]
      - label: "WISE, north or south"
        style: points
        color: "#0f766e"
        points:
          - [2010.73, 4.63, 0.58]
          - [2014.95, 2.26, 0.41]
          - [2017.45, 0.60, 0.43]
          - [2019.65, -1.01, 0.51]
          - [2022.66, -3.48, 0.42]
      - label: "SPHEREx, not used in the fit"
        style: points
        color: "#dc2626"
        points:
          - [2026.00, 5.58, 0.60]
          - [2026.00, -6.57, 0.70]

reproduce:
  command: "python3 findings/code/wiseu-j095529-383538-cold-brown-dwarf-candidate/measure_motion.py"
  files:
    - path: findings/code/wiseu-j095529-383538-cold-brown-dwarf-candidate/measure_motion.py
      label: "Downloads the public WISE images and measures the motion, the brightness and the 3.4 micron limit again"
    - path: findings/code/wiseu-j095529-383538-cold-brown-dwarf-candidate/positions.csv
      label: "Place and brightness in five periods from WISE, and the place from SPHEREx"
    - path: findings/code/wiseu-j095529-383538-cold-brown-dwarf-candidate/spherex_spectrum.csv
      label: "SPHEREx spectrum in 102 channels"
    - path: findings/code/wiseu-j095529-383538-cold-brown-dwarf-candidate/comparison_dwarfs.csv
      label: "The same SPHEREx measurements for 32 known T8 to Y4 dwarfs"
  repo: null
  data_inputs: "unWISE time-resolved coadds, neo11 release, tile 1496m379 (NERSC); SPHEREx spectral images, 2025 and 2026 (IRSA); VISTA Hemisphere Survey images (ESO archive); Gaia DR3; UltracoolSheet"

credit:
  observed_by: "NASA WISE and NEOWISE teams; NASA SPHEREx team; the VISTA Hemisphere Survey (ESO programme 179.A-2010); ESA Gaia (DPAC)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic), from the unWISE images (Lang 2014; Meisner et al.), the SPHEREx images and the VISTA images; comparison dwarfs from the UltracoolSheet (Best et al.)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"

data:
  survey: "WISE and NEOWISE, SPHEREx, VISTA Hemisphere Survey, Gaia"
  release: "unWISE neo11 time-resolved coadds; SPHEREx quick release; public VISTA images from the ESO archive; Gaia DR3"
  usage_rules: "All public data. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Based on data products from observations made with ESO Telescopes at the La Silla Paranal Observatory under the VISTA Hemisphere Survey programme 179.A-2010. This work has benefitted from The UltracoolSheet."

known_check:
  date: "2026-12-25"
  sources:
    - "Merged list of 153,647 known and proposed cold dwarfs, including the UltracoolSheet, a December 2026 copy of the SIMBAD list, Backyard Worlds 2026, SMDET and SPIFF: nothing within 60 arcsec"
    - "AllWISE: a source with W1 = 18.95 and W2 = 16.11 at the place of 2010, flagged as possibly touched by the halo of a bright star. CatWISE2020: only the star next to it"
    - "VizieR, all catalogues at the places of 2010 and 2018: no list of brown dwarfs or moving objects contains it"
    - "Text of arXiv 2611.37777 (blind SPHEREx search), 2604.22012, 2607.00543 and 2603.24740: not mentioned"
    - "OpenAlex full text, web search, Skydex and the public notes of Star Hunter by name and position: no match"
    - "Not checked: SIMBAD live (out of service on this date) and unpublished lists of the Backyard Worlds and SMDET teams"
  result: "Not found in these sources on this date. Someone may still know it from a list that is not public."

reported_to: "not yet"
---

## Plain-language summary
Y dwarfs are the coldest brown dwarfs, some no warmer than a living room. They are so faint that only about 50 are known, although all of them are close to us. We found a new candidate in 14 years of images from NASA's WISE telescope: a faint infrared dot that moves steadily past the stars behind it.

## Introduction
Such cold objects shine mostly near 4.6 microns. A faint one is easily lost in catalogues, because it is seen only in that one colour and does not stay in place. We are therefore searching the images themselves for things that move. We started within 10 degrees of the plane of the Milky Way and are now extending the search to 20 degrees; this object lies 12.5 degrees from the plane.

## Methods
We described the WISE images from 24 half-yearly visits as a fixed sky plus one point source that moves in a straight line at constant brightness, with no colour assumed. We then measured SPHEREx images from 2025 and 2026 at the predicted place, and did the same for 32 known T8 to Y4 dwarfs. VISTA images from 2012 were measured at the place predicted for that date.

As a control we put the dates of the WISE images in random order 200 times and ran the same fit each time. A false moving source would come out about as strong in the shuffled sets as in the real one. A star of magnitude 8.5 lies 56 arcsec to the west, and WISE marks this spot as possibly touched by its halo. We therefore ran the same fit at 11 other places at the same distance from that star.

## Results
**Measured.** The moving source improves the fit to the WISE images by 306 in chi-square. The 200 shuffled sets reach 135 at most, with a typical value of 31, and the 11 places around the bright star reach 34 at most. The source shows up in both halves of the data and in both scan directions of the telescope. Its places in five periods follow a straight line, and its brightness did not change (chi-square 2.9 for 4 degrees of freedom). Nothing moves along with it at 3.4 microns.

SPHEREx detects light at 4.2 to 4.7 microns at 5.6 sigma, 1.0 ± 0.9 arcsec from the predicted place. There is little or no light at 3.83 to 4.2 microns, 0.19 ± 0.16 of the light at 4.2 to 4.7 microns. This ratio is 0.40 for the Y4 dwarf WISE J0855-0714, 0.50 for the Y1 dwarf WISE J1541-2250, and 0.8 to 1.0 for most T9 dwarfs. VISTA shows nothing down to J = 20.3.

**Inferred.** The best matches to the spectrum are dwarfs of types Y0.5 to Y4, and T9 is less likely. The 16 known Y dwarfs that we compared would have this brightness at 6.5 to 22 pc, typically 15 pc. At 15 pc the object would move sideways at about 68 km/s, which is fast and would point to an old object.

## Discussion
The motion, the missing 3.4 micron light and the spectrum come from two telescopes and agree. An ordinary star, a galaxy or an asteroid cannot give all three.

The case has weak points. The object is faint, so single WISE visits barely show it. The SPHEREx values below 3.8 microns are slightly negative (about -13 ± 10 microjansky), probably because light of a neighbouring star 4 arcsec away was over-subtracted, so the ratios above are uncertain by about that much. WISE alone gives a parallax of 0.04 ± 0.18 arcsec, which says nothing about the distance.

In early 2027 it should be at right ascension 148.8747 and declination -38.5959 degrees. The type and the distance need an image at 1.25 microns that reaches about J = 23, or observations with the Webb telescope. A source brighter than J = 20 at that place would show that our picture is wrong.
