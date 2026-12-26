---
id: ngc-300-j005513-star-listed-as-quasar
name: "J005513.18-374143.6 (AT 2024oth), a luminous blue variable candidate in the galaxy NGC 300 that Gaia had listed as a quasar"
short_description: "Gaia and Hubble independently detected brightness changes of a massive star in NGC 300 that Gaia listed as a quasar."
claim: "Gaia (1.0 mag fainter from August 2014 to early 2016, as much brighter again by late 2019) and Hubble (0.5 mag brighter from 2014 to 2025) independently detected brightness changes of J005513.18-374143.6, listed as a variable star in 2004 and as the transient AT 2024oth in 2024; VST images of December 2012 show it, in red light, about 2 mag brighter than Gaia's minimum of early 2016. A MUSE spectrum of 2023 with strong hydrogen and ionised iron at the speed of NGC 300 makes it a luminous blue variable candidate in that galaxy, not a quasar (Gaia redshifts 4.37 and 1.33)."
claim_type: measurement
kind: luminous blue variable candidate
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
  figure: "findings/assets/ngc-300-j005513-star-listed-as-quasar/figure.webp"
  figure_caption: "Top: brightness from Gaia, VST and Hubble; the filters differ by 0.1 to 0.2 mag for a blue star. Grey, a neighbour 164 arcsec away. Middle: VST images 8 arcsec wide, north up, east left; each pair is scaled to the group of stars to the right. Bottom: iron lines and H alpha (logarithmic scale). Data: Gaia DR4; NASA/ESA Hubble through MAST; ESO (VST and MUSE)."
coords:
  ra_deg: 13.804923
  dec_deg: -37.695447
  epoch_mjd: null
identifiers:
  - "J005513.18-374143.6"
  - "AT 2024oth"
  - "GOTO24dwa"
  - "BGEM J005513.20-374144.2"
  - "Gaia DR4 5001348098883373568"
  - "Gaia DR3 5001348098883373568"
  - "[MPG2004] 121"
  - "NGC_300-2397"
  - "TIC 616533913"
  - "SSTSL2 J005513.17-374143.2"
  - "VHS J005513.16-374143.4"
summary_rows:
  - label: Gaia
    value: "G 19.19 (August 2014), 20.17 (early 2016), 19.20 (late 2019)"
    dim: "Gaia alone, 135 measurements; eight comparison stars stay within 0.09 mag"
  - label: Hubble
    value: "0.49 ± 0.03 mag brighter at 0.6 µm, 0.56 ± 0.04 at 0.8 µm, July 2014 to July 2025"
    dim: "Hubble alone; one of 134 field stars changes as much"
  - label: VST
    value: "red: 0.86 ± 0.06 mag fainter, December 2012 to 2023; green: 0.72 ± 0.05 mag brighter, December 2014 to 2023"
    dim: "VST alone; none of the 51 and 56 field stars changes as much"
  - label: Whole range
    value: "about 2 mag, from December 2012 to 2016"
    dim: "VST r 18.14 put on Gaia's scale with three steady blue stars"
  - label: Spectrum
    value: "H alpha 28 times the starlight; ionised iron, nickel, nitrogen and helium near +100 km/s"
    dim: "MUSE, 20 July 2023; the gas beside the star moves at about +80 km/s"
  - label: Light at its brightest
    value: "about 140,000 Suns in red light (estimate)"
    dim: "Absolute r magnitude -8.2 at 1.88 million parsecs, no dust corrected"
viewer_data:
  export_pill: "Luminous blue variable candidate in NGC 300: swings of about 2 mag, hydrogen and iron lines, false quasar redshift in Gaia"
reproduce:
  command: "python3 findings/code/ngc-300-j005513-star-listed-as-quasar/verify.py"
  files:
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a second)"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/gaia_g.csv
      label: "Gaia DR4 light curves of the star and nine neighbours, 2014 to 2019"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/hubble_stars.csv
      label: "The star and 177 field stars in four Hubble images, 2014 and 2025"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/vst_stars.csv
      label: "The star and field sources in four VST images, 2012 to 2023"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/vst_atlas_catalogue.csv
      label: "VST ATLAS DR4 magnitudes of the star and five steady neighbours"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/muse_spectrum_2023.csv
      label: "Spectrum of the star and of the gas around it, 20 July 2023 (MUSE)"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/quasar_lists.csv
      label: "Gaia's quasar redshifts for the star"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/earlier_reports.csv
      label: "What was published about the star before"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/image_cutouts.csv
      label: "The VST cut-outs of the figure"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/measure_images.py
      label: "Photometry in the Hubble and VST images, extraction of the spectrum"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/make_figure.py
      label: "Draws the figure"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/ngc-300-j005513-star-listed-as-quasar/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Gaia DR4 epoch photometry; Hubble programmes 13515 and 17520; VST programmes 177.A-3011 (VST ATLAS), 110.25A9 and 112.266U; ESO programme 111.24HP (MUSE); VizieR"
credit:
  observed_by: "ESA Gaia; NASA/ESA Hubble (programmes 13515, 17520); ESO VST with OmegaCAM (programmes 177.A-3011, 110.25A9, 112.266U); ESO Very Large Telescope with MUSE (programme 111.24HP)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Variable star: Mennickent, Pietrzyński & Gieren 2004 (MNRAS 350, 679, star 121). Transient AT 2024oth: BlackGEM, 27 June 2024, and GOTO (GOTO24dwa). Class predicted from colours: Tranin et al. 2025 (A&A 695, A226), Maravelias et al. 2026 (A&A 709, A218). Quasar candidate: Gaia DR3 and DR4. Swings from 2012 to 2025 and reading of the spectrum: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; Hubble; VST; VLT/MUSE"
  release: "Gaia DR4 (December 2026), public Hubble images in MAST, public VST images and a public MUSE cube of the ESO archive, VST ATLAS DR4"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, NASA/ESA Hubble and MAST, ESO, VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (Harvard copy)", "VSX (VizieR copy)", "arXiv", "Gaia DR3 and DR4", "Rochester lists of transients", "ESO archive", "MAST", "Skydex"]
  result: "Known before us: a variable star (Mennickent et al. 2004, MNRAS 350, 679, star 121, mean V 18.83 with a scatter of 0.17 mag in 1999-2000); the transient AT 2024oth = BGEM J005513.20-374144.2 = GOTO24dwa (BlackGEM, 27 June 2024, magnitude 19.9, type unknown); a yellow supergiant candidate from Hubble colours (Tranin et al. 2025, A&A 695, A226, 55933); predicted from colours as a Wolf-Rayet star, by one of three methods as a luminous blue variable (Maravelias et al. 2026, A&A 709, A218, NGC_300-2397); a quasar candidate in Gaia DR3 (redshift 4.368) and DR4 (1.335). We found no earlier report of its spectrum, of the swings since 2012, or of the false redshift. It is not among the stars of NGC 300 with published spectra in Bresolin et al. 2002 (arXiv:astro-ph/0111070), Maravelias et al. 2023 (arXiv:2307.03320) and Bonanos et al. 2024 (arXiv:2312.04626), nor in VSX, 4XMM-DR13, the Chandra catalogue CSC 2.1 (VizieR copies) or Skydex. NASA ADS full text (23 December 2026), under its names and by position: only the BlackGEM report. Of Mennickent et al. 2004 we saw the table and a summary, not the full text. The Transient Name Server was not asked. Full log: findings/code/ngc-300-j005513-star-listed-as-quasar/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Gaia's lists call this point of light a distant quasar, but it is a star in NGC 300, a galaxy six million light years away. It is probably a luminous blue variable: a massive, unstable star whose light swings over years.

## Introduction

Mennickent et al. (2004, MNRAS 350, 679) listed the star as variable. BlackGEM reported it on 27 June 2024 as a transient of unknown type, AT 2024oth, at magnitude 19.9; GOTO lists it as GOTO24dwa. From colours alone, Tranin et al. (2025, A&A 695, A226) called it a yellow supergiant candidate and Maravelias et al. (2026, A&A 709, A218) a Wolf-Rayet star, though one of their three methods said luminous blue variable. We found no earlier report of its spectrum.

## Methods

We compared Gaia DR4's light curve with nine neighbours, measured public Hubble and VST images against field stars, and took the spectrum from a public cube of the MUSE instrument.

## Results

| Telescope | Dates | Change |
|---|---|---|
| Gaia | August 2014 to early 2016 | 1.0 mag fainter |
| Gaia | early 2016 to late 2019 | 1.0 mag brighter |
| Hubble, 0.6 µm | July 2014 to July 2025 | 0.49 ± 0.03 mag brighter |
| VST, green | December 2014 to July-December 2023 | 0.72 ± 0.05 mag brighter |
| VST, red | December 2012 to July-December 2023 | 0.86 ± 0.06 mag fainter |

**Three telescopes each see the star change.** Gaia followed one whole dip, from magnitude 19.2 to 20.2 and back. Hubble has two dates, eleven years apart. The VST caught the brightest state: in December 2012 the star stood at 18.1 in red light, about 2 mag above Gaia's minimum of 2016 (the two filters differ by 0.1 mag for blue stars).

**The spectrum of July 2023** shows Hα at 28 times the starlight on broad wings, and lines of ionised iron, nickel, nitrogen and helium near +100 km/s; gas beside the star moves at about +80. Narrow dips about 170 km/s on the blue side of Hα, Hβ and two iron lines point to a slow wind.

**The false redshifts** fit Hα read as another line: Lyman alpha would give 4.40 (Gaia DR3 has 4.37), magnesium at 280 nm 1.35 (DR4 has 1.33). Another such star is Skydex m94-massive-star-listed-as-quasar.

**It is luminous:** about 140,000 Suns in red light at its brightest (estimate, no dust corrected).

## Discussion

**Why one star.** If one star makes the swing, it gives at least 86% of the light at the peak. In Hubble's images it is as sharp as the field stars. Iron lines moving much like the gas of NGC 300 beside it rule out a quasar and a foreground star.

**A luminous blue variable** fits best: large swings over years, strong hydrogen and iron lines. Dust alone does not explain Hubble's brightening: it would change 0.6 µm light 1.6 times as much as 0.8 µm light, and we measure 0.9. B[e] supergiants usually show neutral oxygen at 630 nm (Humphreys et al. 2017, ApJ 836, 64), which is absent here. A warm hypergiant is less likely, because helium glows, but not excluded: oxygen absorbs at 777 nm, as in cooler supergiants.

**The alert of 2024.** None of our data falls within six months of it, so we neither confirm nor date a brightening then. Magnitude 19.9 lies inside the star's known range.

**Limits.** There is one spectrum. A confirmed luminous blue variable must be seen to change in its spectrum too, and our colours do not show whether its temperature changed.

A second spectrum when the star is near magnitude 20 or 18 would decide: hotter lines when faint, cooler ones when bright.
