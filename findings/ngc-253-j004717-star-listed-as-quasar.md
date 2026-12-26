---
id: ngc-253-j004717-star-listed-as-quasar
name: "J004717.78-251956.9, a luminous star in the galaxy NGC 253 (luminous blue variable or B[e] supergiant candidate) that Gaia lists as a quasar"
short_description: "Gaia and DECam independently detected the fading of a luminous star in NGC 253 that Gaia lists as a quasar."
claim: "Gaia (0.78 mag fainter from late 2014 to 2019) and the Dark Energy Camera DECam (0.3 to 0.4 mag fainter in green light from December 2014 to September 2016, when Gaia shows 0.45) independently detected the fading of J004717.78-251956.9, which Gaia lists as a quasar at redshift 4.36 (DR3) and 0.93 (DR4). A VLT spectrum of 2022 shows hydrogen, helium and ionised iron near +450 km/s, the speed of the gas around it in NGC 253: it is a luminous star in that galaxy, a candidate for a luminous blue variable or B[e] supergiant."
claim_type: measurement
kind: luminous blue variable or B[e] supergiant candidate
uat:
  - Luminous blue variable stars
  - Massive stars
  - Emission line stars
  - Variable stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/ngc-253-j004717-star-listed-as-quasar/figure.webp"
  figure_caption: "Top: brightness from Gaia (dots) and DECam (squares: green and red light, measured against field stars). Bottom: VLT/MUSE spectrum of 2022; the sulfur lines come from thin gas close to the star. Data: Gaia DR4; NOIRLab Source Catalog DR2; ESO/MUSE."
coords:
  ra_deg: 11.824085
  dec_deg: -25.332465
  epoch_mjd: null
identifiers:
  - "J004717.78-251956.9"
  - "Gaia DR4 2344027918470422144"
  - "Gaia DR3 2344027918470422144"
  - "TIC 610089984"
  - "DES J004717.77-251956.8"
summary_rows:
  - label: Gaia
    value: "0.78 mag fainter, G 19.42 (late 2014) to 20.19 (2019)"
    dim: "Gaia alone, 63 measurements"
  - label: DECam
    value: "0.3 to 0.4 mag fainter in green light by December 2015 and by September 2016"
    dim: "DECam alone, since December 2014; good to about 0.1 mag; red light agrees only in the smallest circle, wider ones take in a redder neighbour"
  - label: Spectrum
    value: "Hα at 30 times the starlight; helium, ionised iron, nitrogen at about +450 km/s"
    dim: "VLT alone, 2022; gas around the star: +440 km/s"
  - label: Gaia's redshifts
    value: "4.355 (DR3), 0.926 (DR4)"
    dim: "Both wrong; in DR3 Hα was most likely read as Lyman alpha"
  - label: Brightness in NGC 253
    value: "absolute magnitude -8.4, about 160,000 Suns or more (estimate)"
    dim: "At 3.5 million parsecs, at its brightest in Gaia"
viewer_data:
  export_pill: "Luminous star in NGC 253, luminous blue variable or B[e] supergiant candidate: 0.78 mag fading from 2014 to 2019, strong hydrogen and iron lines, listed as a quasar by Gaia"
reproduce:
  command: "python3 findings/code/ngc-253-j004717-star-listed-as-quasar/verify.py"
  files:
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a few seconds)"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/gaia_g.csv
      label: "Gaia DR4 light curve, 2014 to 2019"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/decam.csv
      label: "DECam magnitudes of the star and of field stars, 2014 to 2016"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/decam_exposures.csv
      label: "Names of the twelve DECam images"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/muse_spectrum.csv
      label: "VLT/MUSE spectrum of the star and of its surroundings"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/muse_single_exposures.csv
      label: "Two single MUSE exposures of 26 September 2022, for comparison"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/gaia_low_resolution_spectrum.csv
      label: "Gaia DR4 low-resolution spectrum near Hα, with the star in M94 for comparison"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/gaia_line_test.csv
      label: "The same line test on 658 other Gaia sources"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/gaia_lists.csv
      label: "What Gaia's tables say about the star"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/chandra_neighbours.csv
      label: "Chandra sources within 90 arcsec"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/make_figure.py
      label: "Draws the figure from the tables"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/ngc-253-j004717-star-listed-as-quasar/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Gaia DR3 and DR4 tables, epoch photometry and low-resolution spectrum; NOIRLab Source Catalog DR2 (DECam); ESO/VLT MUSE programme 108.2289; Chandra Source Catalog 2.1 (VizieR)"
credit:
  observed_by: "ESA Gaia; Dark Energy Camera on the Blanco telescope (NOIRLab); ESO/VLT MUSE (programme 108.2289); NASA Chandra"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Quasar tables, light curve and flag as variable (class active galaxy): Gaia DR3 and DR4. DECam photometry: NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192). Reading as a star with false redshifts, spectrum, joint fading: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; DECam; VLT; Chandra"
  release: "Gaia DR4 (December 2026), NOIRLab Source Catalog DR2, ESO archive, Chandra Source Catalog 2.1"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, NSF NOIRLab and Astro Data Lab, the Dark Energy Survey collaboration (DECam), ESO, NASA Chandra, VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD (mirror)", "VizieR (Harvard copy)", "Gaia DR3 and DR4", "VSX (VizieR copy)", "Latest Supernovae lists 2000 to 2026", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "Not in SIMBAD, VSX, the quasar catalogue Milliquas or Skydex, and no alert at its place. Catalogues hold its brightness (among them Bailin et al. 2011, ApJ 736, 24, V 18.9, and the Dark Energy Survey) and list it as a quasar candidate (Gaia DR3, DR4), as a variable active galaxy (Gaia DR4) and as a very unlikely RR Lyrae star (Stringer et al. 2019, AJ 158, 16, score 0.04). The B[e] supergiant NGC253-1 of arXiv:2307.03320 is another star, 178 arcsec away; so is ngc-253-luminous-star-dimmed on Skydex. We found no earlier report of the spectrum, of the false redshifts or, apart from Gaia's flag, of the fading. NASA ADS full text (23 December 2026) by the J name, position, Gaia and TIC numbers: no paper. Not reached: NED; the Transient Name Server was not asked. Full log: findings/code/ngc-253-j004717-star-listed-as-quasar/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Gaia's lists call this point of light a distant quasar, but it is a brilliant star in NGC 253, a spiral galaxy 11 million light years away. It shines like 160,000 Suns or more, and within five years it lost half of its light.

## Introduction

Very massive stars can throw off gas and swing in brightness near the end of their lives; few are known beyond our closest neighbour galaxies. This one stood so far only in brightness catalogues and quasar tables. Gaia DR4 marks it as variable, as an active galaxy. We found no earlier report of its spectrum or of its nature.

## Methods

We compared Gaia DR4's light curve with DECam images from the NOIRLab Source Catalog, measured against field stars of like brightness and shape, and took the spectrum from a public cube of the MUSE instrument.

## Results

| Telescope | Dates | Change |
|---|---|---|
| Gaia | late 2014 to turn of 2015/16 | 0.41 mag fainter |
| DECam | December 2014 to December 2015 | 0.33 (green) and 0.29 mag (red) fainter |
| Gaia | late 2014 to second half of 2016 | 0.45 mag fainter |
| DECam | December 2014 to September 2016 | 0.37 (green) and 0.41 mag (red) fainter |
| Gaia | late 2014 to 2019 | 0.78 mag fainter |

**Two telescopes each see the star fade,** by about the same amount. The DECam values are for a circle 1 arcsec wide; single ones are good to about 0.15 mag. In wider circles green light fades as well, but red light less or not at all, most likely because a redder neighbour 1.5 arcsec away leaks in. So DECam's evidence rests on green light.

**The spectrum of 2022 shows a star.** Hα peaks at 30 times the starlight. Hydrogen, helium, ionised iron and nitrogen all sit near +450 km/s; the gas of NGC 253 around the star moves at +440.

**The false redshifts.** Lyman alpha at Gaia's DR3 redshift of 4.355 would lie at 651 nm, close to Hα; most likely the software took one for the other. Gaia's own coarse spectrum shows extra light at Hα, about five times the error. DR4 gives 0.926, which no line in the VLT spectrum supports. Another such star is Skydex m94-massive-star-listed-as-quasar.

## Discussion

**Why one star.** The fading shows that one object gives at least half of the light, so this is no star cluster. A catalogue of 2011 already has it (Bailin et al., ApJ 736, 24), so it is no recent nova or supernova. Chandra lists no X-ray source there.

**Which kind?** Strong hydrogen and iron lines and swings over years suit a luminous blue variable, an unstable massive star. A B[e] supergiant, wrapped in a dusty disc, is possible too, but neutral oxygen at 630 nm, usual for that kind (Humphreys et al. 2017, ApJ 836, 64), is not seen.

**Limits.** There is one spectrum. Whether the star itself faded or a cloud of dust veiled it is open. Sulfur lines show that thin gas within ten parsecs of the star adds to the narrow lines. Dust in NGC 253 is not corrected, so the star may be brighter still.

A second visible spectrum would help decide: a luminous blue variable must change its lines along with its light. Carbon monoxide at 2.3 µm would point to the disc of a B[e] supergiant.
