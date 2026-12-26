---
id: msh-15-52-carbon-monoxide-ejecta-knots
name: "Carbon monoxide knots in the supernova remnant MSH 15-52"
short_description: "Hot carbon monoxide found in the debris of a star that exploded about 1,700 years ago"
claim: "Candidate detection of molecules in the debris of the supernova remnant MSH 15-52 (RCW 89, around the pulsar B1509-58). SPHEREx spectra from 2025 and 2026 of six compact knots show two humps with a gap near 4.7 microns, the shape of the fundamental band of carbon monoxide at about 1,000 to 2,000 K, as in Cassiopeia A. Three other knots show a single sharp line at 4.49 to 4.50 microns, probably magnesium, [Mg IV]. WISE images show the knots brightening and fading since 2010. We found no earlier report."
claim_type: new discovery
status: candidate
kind: supernova-remnant-molecules
uat:
  - Supernova remnants
  - Ejecta
  - Astrochemistry
  - Core-collapse supernovae
  - Molecular spectroscopy
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"

viewer: data-plot

# Knot 1
coords:
  ra_deg: 228.50638
  dec_deg: -58.98533
  epoch_mjd: 61000.0

identifiers:
  - "MSH 15-52"
  - "SNR G320.4-1.2"
  - "RCW 89"
  - "PSR B1509-58 (the pulsar in the remnant)"

images:
  cutouts:
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2010.webp"
      label: "2010, WISE 4.6 microns, 14-year mean removed"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2014.webp"
      label: "2014 and 2015, WISE 4.6 microns, 14-year mean removed"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2016.webp"
      label: "2016 and 2017, WISE 4.6 microns, 14-year mean removed"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2018.webp"
      label: "2018 and 2019, WISE 4.6 microns, 14-year mean removed"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2020.webp"
      label: "2020 and 2021, WISE 4.6 microns, 14-year mean removed"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2022.webp"
      label: "2022, WISE 4.6 microns, 14-year mean removed"
    - src: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/2023.webp"
      label: "2023 and 2024, WISE 4.6 microns, 14-year mean removed"
  crosshair: false
  fov_arcsec: 510
  survey: auto
  blink_surveys: []
  scale_label: "8.5 arcmin wide; north up, east left; 1 to 6 carbon monoxide, A to C line at 4.49 microns"
  figure: "findings/assets/msh-15-52-carbon-monoxide-ejecta-knots/figure.webp"
  figure_caption: "Top: WISE change, then SPHEREx maps in carbon monoxide and the 4.49 micron line. Bottom: spectra of three knots"

summary_rows:
  - label: carbon monoxide
    value: "6 knots, about 1,000 to 2,000 K"
    dim: "SPHEREx; a simple gas model beats a smooth curve by 37 to 101 in chi-square in every knot (23 channels)"
  - label: sharp line, probably magnesium
    value: "3 knots, line at 4.4885 to 4.5009 microns"
    dim: "[Mg IV] is at 4.487 microns at rest; [Ar VI] at 4.530, moving towards us, is the less likely choice; knot A shows it in three separate visits, July 2025, February and July 2026"
  - label: speeds along the line of sight
    value: "about 0 to 4,000 km/s, away from us"
    dim: "rough: one SPHEREx channel covers about 2,600 km/s"
  - label: change since 2010
    value: "9 changing spots in this part of the remnant, 1 in five empty fields of the same size"
    dim: "WISE, seen at 4.6 microns and not at 3.4 microns"
  - label: distance and age
    value: "about 17,000 light years (5.2 kpc); about 1,700 years"
    dim: "from the literature (Gaensler et al. 1999; Seward et al. 1983)"

viewer_data:
  export_pill: "SPHEREx spectra of the knots"
  plot:
    mode: timeseries
    x_label: "Wavelength (microns)"
    y_label: "Flux density (millijansky)"
    legend_pos: top-left
    series:
      - label: "MSH 15-52, knot 3"
        style: line
        color: "#ea580c"
        points:
          - [3.768, 0.06]
          - [3.833, 0.20]
          - [3.867, 0.25]
          - [3.901, 0.11]
          - [3.935, 0.48]
          - [3.970, 0.02]
          - [4.005, 0.11]
          - [4.040, -0.01]
          - [4.076, 1.03]
          - [4.112, 0.22]
          - [4.148, 0.14]
          - [4.184, 0.17]
          - [4.220, 0.16]
          - [4.257, 0.29]
          - [4.294, 0.44]
          - [4.331, 1.72]
          - [4.368, 1.74]
          - [4.405, 2.41]
          - [4.435, 2.43]
          - [4.467, 3.67]
          - [4.500, 4.10]
          - [4.533, 6.52]
          - [4.566, 6.39]
          - [4.600, 5.93]
          - [4.635, 5.52]
          - [4.669, 3.80]
          - [4.704, 2.22]
          - [4.739, 2.12]
          - [4.773, 2.55]
          - [4.808, 3.32]
          - [4.843, 4.21]
          - [4.879, 4.56]
          - [4.915, 4.19]
          - [4.951, 3.04]
          - [4.988, 3.17]
      - label: "MSH 15-52, knot 1"
        style: line
        color: "#2563eb"
        points:
          - [3.768, -0.13]
          - [3.833, 0.06]
          - [3.867, 0.18]
          - [3.901, -0.28]
          - [3.935, 0.06]
          - [3.970, 0.05]
          - [4.005, -0.24]
          - [4.040, -0.28]
          - [4.076, -0.17]
          - [4.112, 0.08]
          - [4.148, 0.03]
          - [4.184, 0.12]
          - [4.220, -0.06]
          - [4.257, -0.14]
          - [4.294, 0.08]
          - [4.331, 0.49]
          - [4.368, 0.29]
          - [4.405, 1.13]
          - [4.435, 0.80]
          - [4.467, 1.84]
          - [4.500, 2.61]
          - [4.533, 2.78]
          - [4.566, 3.80]
          - [4.600, 3.54]
          - [4.635, 2.57]
          - [4.669, 1.34]
          - [4.704, 1.68]
          - [4.739, 2.46]
          - [4.773, 2.89]
          - [4.808, 2.37]
          - [4.843, 2.37]
          - [4.879, 1.85]
          - [4.915, 1.76]
          - [4.951, 1.65]
          - [4.988, 0.77]
      - label: "MSH 15-52, knot A"
        style: line
        color: "#059669"
        points:
          - [3.768, 0.30]
          - [3.833, 0.25]
          - [3.867, 0.29]
          - [3.901, 0.38]
          - [3.935, 0.65]
          - [3.970, 0.22]
          - [4.005, 0.31]
          - [4.040, 0.63]
          - [4.076, 0.46]
          - [4.112, 0.32]
          - [4.148, 0.38]
          - [4.184, 0.35]
          - [4.220, 0.20]
          - [4.257, 0.22]
          - [4.294, 0.65]
          - [4.331, 0.67]
          - [4.368, 0.96]
          - [4.405, 0.78]
          - [4.435, 1.31]
          - [4.467, 2.26]
          - [4.500, 7.61]
          - [4.533, 1.55]
          - [4.566, 1.40]
          - [4.600, 1.24]
          - [4.635, 0.83]
          - [4.669, 0.32]
          - [4.704, 0.79]
          - [4.739, 0.42]
          - [4.773, 0.49]
          - [4.808, 0.68]
          - [4.843, 0.72]
          - [4.879, 0.58]
          - [4.915, 0.78]
          - [4.951, 0.86]
          - [4.988, 0.49]
      - label: "Cassiopeia A, a knot, for comparison"
        style: line
        color: "#6b7280"
        points:
          - [3.768, -0.04]
          - [3.833, -0.08]
          - [3.867, -0.27]
          - [3.901, -0.00]
          - [3.935, -0.11]
          - [3.970, -0.10]
          - [4.005, -0.17]
          - [4.040, -0.11]
          - [4.076, -0.12]
          - [4.112, -0.13]
          - [4.148, -0.23]
          - [4.184, 0.05]
          - [4.220, -0.24]
          - [4.257, -0.17]
          - [4.294, -0.18]
          - [4.331, 0.19]
          - [4.368, 0.01]
          - [4.405, 0.16]
          - [4.435, 0.61]
          - [4.467, 0.52]
          - [4.500, 1.35]
          - [4.533, 2.54]
          - [4.566, 2.35]
          - [4.600, 2.70]
          - [4.635, 2.48]
          - [4.669, 0.91]
          - [4.704, 1.41]
          - [4.739, 2.15]
          - [4.773, 2.03]
          - [4.808, 2.04]
          - [4.843, 1.62]
          - [4.879, 1.25]
          - [4.915, 0.86]
          - [4.951, 0.44]
          - [4.988, 0.28]

reproduce:
  command: "python3 findings/code/msh-15-52-carbon-monoxide-ejecta-knots/fit_co.py"
  files:
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/fit_co.py
      label: "Fits the carbon monoxide model to every spectrum"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/knot_spectra.csv
      label: "SPHEREx spectra of the nine knots and of a knot in Cassiopeia A"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/single_exposures_near_4.49.csv
      label: "Single exposures around the line at 4.49 microns, with dates"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/other_remnants.csv
      label: "The same map test on 20 other young remnants"
    - path: findings/code/msh-15-52-carbon-monoxide-ejecta-knots/knots.csv
      label: "Places and fit results of the nine knots"
  repo: null
  data_inputs: "SPHEREx spectral images, 2025 to 2026 (IRSA); unWISE time-resolved coadds, neo11 release, tile 2275m591 (NERSC)"

credit:
  observed_by: "NASA SPHEREx team; NASA WISE and NEOWISE teams"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"

data:
  survey: "SPHEREx, WISE and NEOWISE"
  release: "SPHEREx quick release; unWISE neo11 time-resolved coadds"
  usage_rules: "All public data. This publication makes use of data products from the Spectro-Photometer for the History of the Universe, Epoch of Reionization and Ices Explorer (SPHEREx), which is a joint project of the Jet Propulsion Laboratory and the California Institute of Technology, and is funded by the National Aeronautics and Space Administration. This publication makes use of data products from the Wide-field Infrared Survey Explorer, a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, a project of the Jet Propulsion Laboratory/California Institute of Technology, both funded by NASA."

known_check:
  date: "2026-12-25"
  sources:
    - "arXiv, web and OpenAlex full-text searches under the names MSH 15-52, RCW 89, G320.4-1.2, B1509-58 and IRAS 15099-5856, for carbon monoxide, molecules, Spitzer, Webb and SPHEREx: no report of molecules in the debris"
    - "109 papers that cite the main studies of this remnant or came up in those searches, checked by title, and the infrared ones opened: iron light from the shell (Seward et al. 1983; arXiv 2511.12891), far-infrared lines and dust near the pulsar (arXiv 2108.07461) and dust in IRAS 15099-5856 (arXiv 1101.4453, 2310.15733). None reports carbon monoxide or a line at 4.49 microns"
    - "X-ray and radio papers: Borkowski et al. 2020 (arXiv 2005.07721, moving X-ray knots), arXiv 2508.14476, 2509.04723 and 2610.11813"
    - "Telescope archives: no Webb observation at this place and no Webb programme named after it in cycles 1 to 5. Spitzer covered RCW 89 only in its surveys of the Milky Way. ESO lists no infrared observation of it"
    - "Skydex and Star Hunter: no entry on this remnant"
    - "Not checked: ADS full text, SIMBAD (out of service on this date), and work that is not published yet"
  result: "Not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
When a massive star explodes, its debris flies out at thousands of kilometres a second. In the debris of one such star, seen around a pulsar about 17,000 light years away, we find small clouds of hot carbon monoxide, a simple molecule, and other clouds that glow in a single colour, probably the light of magnesium.

## Introduction
Molecules are the first step from exploded gas to dust. Carbon monoxide is known in the debris of Cassiopeia A (Rho et al. 2009, 2012, 2024), a remnant about 350 years old. MSH 15-52 is about 1,700 years old. Its northern part, RCW 89, has been known to shine in the near-infrared light of iron since 1983 (Seward et al. 1983; a new map is in arXiv 2511.12891), and it holds X-ray knots rich in neon and magnesium that move at up to 5,000 km/s (Borkowski et al. 2020). The knots turned up here by accident, in a search of WISE images for moving brown dwarfs: they change at 4.6 microns and cannot be seen at 3.4 microns.

## Methods
We measured SPHEREx spectra at the knots, together with all stars around them, and made maps in single wavelength ranges with the light of the stars at 4.15 to 4.39 microns subtracted. Each spectrum from 4.2 to 5 microns was compared with a carbon monoxide model (thin gas at one temperature), with a smooth curve and with a constant. For the sharp line we used the single exposures. To see changes, we matched 24 WISE visits from 2010 to 2024 to their mean.

## Results
| Knot | RA, Dec (degrees) | chi-square, CO / smooth curve | CO temperature (K) | CO velocity (km/s) | Centre of the sharp line (microns) |
|---|---|---|---|---|---|
| 1 | 228.5064, -58.9853 | 18 / 67 | 1000 | +1000 |  |
| 2 | 228.4711, -59.0255 | 16 / 85 | 1200 | +4000 |  |
| 3 | 228.4578, -59.0255 | 21 / 122 | 1800 | +4000 |  |
| 4 | 228.4114, -59.0442 | 19 / 56 | 1000 | +3000 |  |
| 5 | 228.3223, -59.0258 | 34 / 93 | 1200 | +1000 | 4.5063 ± 0.0024 |
| 6 | 228.3100, -59.0287 | 36 / 110 | 2000 | +2000 | 4.4981 ± 0.0031 |
| A | 228.4477, -58.9965 |  |  |  | 4.4885 ± 0.0015 |
| B | 228.4218, -59.0125 |  |  |  | 4.5009 ± 0.0019 |
| C | 228.3968, -59.0255 |  |  |  | 4.4968 ± 0.0021 |

**Carbon monoxide.** The six spectra have a hump on each side of a gap near 4.7 microns. This is the pattern of the two branches of the molecule. In the map at 4.67 to 4.70 microns, inside the gap, the knots nearly vanish. The shape is the same as that of a knot in Cassiopeia A measured in the same way. At 20 empty places beside knot 4, the same fit never improves on a smooth curve by more than 2 in chi-square.

**Could separate lines imitate it?** We also fitted nine narrow lines that occur in such debris, among them magnesium, argon, potassium, hydrogen, iron and molecular hydrogen, with free strengths and one common speed. In knots 1 to 5 they fit much worse than carbon monoxide does: chi-square 62 to 111, against 16 to 34. In knot 6 the difference is small, 45 against 36, so knot 6 is the weakest case.

**The sharp line.** Knots A, B and C are bright in one narrow range. In knot A, exposures at 4.485 to 4.489 microns are about seven times brighter than those at 4.518 to 4.521 microns, in two separate visits, and a third visit agrees. Knots 5 and 6 show the line as well, on top of the carbon monoxide. Webb spectra of Cassiopeia A show two strong lines nearby, [Mg IV] at 4.488 and [Ar VI] at 4.530 microns (Dickinson et al. 2026, arXiv 2612.15721). Here only one is seen. As magnesium it would move away from us at 100 to 1,300 km/s, like the carbon monoxide knots. As argon it would come towards us at 1,500 to 2,700 km/s. We prefer magnesium, but we cannot exclude argon.

**Other remnants.** We made the same maps of the central 10 by 10 arcminutes of 20 other young remnants. Cassiopeia A shows the carbon monoxide pattern all around its ring. In 13 others the maps are deep enough to show a knot as bright as knot 1, and none has one: 3C 58, Crab, E0102, G21.5-0.9, G292.0+1.8, G330.2+1.0, G350.1-0.3, G54.1+0.3, Kepler, N132D, Puppis A, Tycho and W49B. The other six fields are too bright to tell. The filaments of the Crab and the ring of Cassiopeia A also shine at 4.49 microns.

**Change.** In WISE, nine spots in this part of the remnant changed at 4.6 microns without a change at 3.4 microns. Five other fields of the same size in the same image contain one in total.

## Discussion
The place, the changes and the spectra fit debris that is being heated now, as in Cassiopeia A. The temperatures and speeds are rough, because SPHEREx is coarse and the model leaves out hotter bands and thick gas. WISE seems to show some knots moving outward, but neighbouring knots that brighten and fade can look like motion, so we give no speeds across the sky. The line in knots A to C could still be argon.

A spectrum from the Webb telescope, or from a large telescope on the ground near 4.7 microns, would show the separate lines of the molecule. If it showed a smooth hump instead, the carbon monoxide claim would be wrong.
