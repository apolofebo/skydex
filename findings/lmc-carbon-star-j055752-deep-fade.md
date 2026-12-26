---
id: lmc-carbon-star-j055752-deep-fade
name: "A carbon star in the Large Magellanic Cloud that sank to a 170th of its light (2MASS J05575213-6527148)"
short_description: "Gaia and VISTA each saw a carbon star in the Large Magellanic Cloud fade deeply behind what looks like soot"
claim: "Gaia saw the carbon star 2MASS J05575213-6527148 fall by 5.6 mag during 2017, to a 170th of its light; VISTA independently shows the same fade in the infrared (4.4 mag at 1.25 microns, 2.7 mag at 2.1 microns), as does NEOWISE (1.1 mag at 3.4 microns), and the star is missing from SkyMapper's image of 14 February 2018. The fade shrinks with wavelength as it would behind fine soot, and OGLE-IV caught the end of an earlier one in 2010: a candidate DY Persei star; R Coronae Borealis, the tag of Gaia DR4's automatic sorter, is less likely because the star has the colours of DY Persei and of ordinary carbon giants, and such a giant behind dust stays possible."
claim_type: archival candidate
kind: variable-star-candidate
uat:
  - R Coronae Borealis variable stars
  - Carbon stars
  - Circumstellar dust
  - Large Magellanic Cloud
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 90
  survey: auto
  figure: "findings/assets/lmc-carbon-star-j055752-deep-fade/figure.webp"
  figure_caption: "Top: light of the star in magnitudes below its usual level; the first fade ended in 2011, the second began in spring 2017. Middle: SkyMapper images of 10 seconds, the star's place circled. Bottom: depth of the fade in early March 2018 against wavelength. The dashed line is light blocked in inverse proportion to wavelength, as by very fine grains, scaled to VISTA's J value."
coords:
  ra_deg: 89.467261
  dec_deg: -65.454147
  epoch_mjd: null
identifiers:
  - "2MASS J05575213-6527148"
  - "LMC-BM 46-3"
  - "Gaia DR4 4755949644880473600"
  - "Gaia DR3 4755949644880473600"
  - "VMC J055752.14-652714.95"
  - "OGLE LMC571.25.5430"
  - "TIC 149932430"
  - "AllWISE J055752.14-652715.0"
  - "DENIS J055752.1-652715"
  - "DCMC J055752.13-652715.3"
summary_rows:
  - label: Gaia, visible light
    value: "5.6 mag fainter on 13 December 2017"
    dim: "a 170th of its usual light, near Gaia's limit, so perhaps deeper; at the steepest 1.4 mag in 30 days. Usual G 15.4"
  - label: VISTA, infrared
    value: "4.4 mag in J, 2.7 mag in Ks"
    dim: "J on 7 January 2018, Ks on 23 November 2017; 16 Ks points. Eight neighbours steady to 0.05 mag in Ks"
  - label: NEOWISE, 3.4 and 4.6 microns
    value: "1.1 and 0.5 mag"
    dim: "11 September 2017; 1.0 and 0.3 mag on 4 March 2018"
  - label: SkyMapper, i
    value: "not seen on 14 February 2018"
    dim: "at least 4.1 mag fainter than in 2014 (3 sigma)"
  - label: Earlier fade
    value: "2010"
    dim: "OGLE-IV: I 16.8 in March 2010, 14.1 from August 2011"
  - label: Known before
    value: "carbon star; tagged R CrB by Gaia DR4's sorter"
    dim: "Class probability 0.96. VSX: slow irregular. OGLE-IV: semi-regular, 178 days"
  - label: Speaks against R CrB
    value: "colours like those of DY Persei"
    dim: "J−H 1.22, H−K 0.74, BP−RP 3.05 (DY Persei 1.18, 0.78, 3.01). Ordinary carbon giants look the same"
  - label: Not tested
    value: "hydrogen"
    dim: "R CrB stars have almost none, ordinary carbon giants plenty"
viewer_data:
  export_pill: "Deep fade of a carbon star in the Large Magellanic Cloud, from Gaia, VISTA, NEOWISE, SkyMapper and OGLE-IV"
reproduce:
  command: "python3 findings/code/lmc-carbon-star-j055752-deep-fade/verify.py"
  files:
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/README.md
      label: "What each file is, tests and limits"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/verify.py
      label: "Recomputes the quoted numbers (standard library, a second)"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/lightcurve.csv
      label: "Light in Gaia, VISTA, NEOWISE, SkyMapper and OGLE-IV, 2010 to 2024"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/older.csv
      label: "Infrared brightness before 2014 from 2MASS, DENIS and AllWISE"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/colours.csv
      label: "Colours of the star, DY Persei, 28 known R CrB stars and 147 carbon stars"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/comparison_stars.csv
      label: "Eight ordinary stars nearby on the same VISTA nights"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/skymapper_i.csv
      label: "Counts of the star, of empty spots and of a neighbour in six SkyMapper images"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/cutouts.csv
      label: "Three SkyMapper cutouts shown in the figure"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/spectra.csv
      label: "Gaia DR4 low-resolution spectrum of the star and of an M giant"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/results.csv
      label: "All measured numbers"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/measure.py
      label: "Makes results.csv (standard library)"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/make_figure.py
      label: "Draws the figure"
    - path: findings/code/lmc-carbon-star-j055752-deep-fade/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 epoch photometry and low-resolution spectrum; VMC DR7 photometry night by night (ESO catalogue facility); NEOWISE single exposures (IRSA); SkyMapper DR4 photometry and images; OGLE-IV light curve (Gaia South Ecliptic Pole field); 2MASS and Gaia DR3 colours of comparison stars"
credit:
  observed_by: "ESA Gaia; ESO VISTA (VMC survey); NASA WISE and NEOWISE; SkyMapper Southern Survey; OGLE; 2MASS; DENIS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Carbon star: Blanco and McCarthy 1990. Variable star: OGLE-IV (Soszynski et al. 2012) and Gaia DR2 to DR4; VMC DR7 lists it as variable in Ks. R CrB tag: Gaia DR4 variability classification. The fade in four telescopes together, and the one of 2010: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; VMC; NEOWISE; SkyMapper; OGLE"
  release: "Gaia DR4; VMC DR7; NEOWISE, 2014 to 2024; SkyMapper DR4; OGLE-IV GSEP, 2010 to 2012"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, ESO and the VMC team (Cioni et al. 2011, A&A 527, A116), NASA/JPL-Caltech/NEOWISE, the SkyMapper Southern Survey (ANU) and OGLE (Soszynski et al. 2012, AcA 62, 219)"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR3 and DR4 classes", "VSX (VizieR copy)", "SIMBAD", "R CrB lists of 2020, 2022, 2024 and 2026", "OGLE-IV", "VMC DR7 lists of variable stars", "all VizieR tables at the position", "Gaia alerts", "yearly transient lists 2000 to 2026", "NASA ADS", "Zenodo", "web search", "Skydex"]
  result: "Known carbon star with five papers in SIMBAD, all catalogues. Gaia DR4's sorter tags it R CrB (0.96), Gaia DR3's calls it a long-period variable, VSX (VizieR copy) slow irregular, OGLE-IV (J/AcA/62/219) semi-regular with 178.1 days; OGLE's remarks don't mention the fade of 2010. VMC DR7 lists it as variable with a range of 2.5 mag in Ks and gives no type; it is not in VMC's lists of AGB and long-period variables. It is not in the 2,356 R CrB candidates of J/A+A/635/A14 (chosen by infrared colours that leave out ordinary carbon stars), in J/A+A/667/A83 or in the HdC catalogue of November 2026 (doi:10.5281/zenodo.24200207, no DY Per stars in it). No transient alert within 30 arcsec. NASA ADS full text (23 December 2026): no paper on it under its catalogue names. We found no earlier report of either fade. Full log: findings/code/lmc-carbon-star-j055752-deep-fade/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In 2017 a giant star in the Large Magellanic Cloud, long known as a carbon star, sank to a 170th of its light within months and then climbed back. Most likely it puffed out a cloud of soot that hid it. Gaia DR4's automatic sorter already tags it as an R Coronae Borealis (R CrB) star; we add that three other telescopes saw the fade, and that it had happened before. Its colours fit the cooler DY Persei stars better.

## Introduction

R CrB stars have almost no hydrogen, are probably merged white dwarfs, and fade without warning when soot forms in front of them. DY Persei stars are cooler: relatives, or just ordinary carbon giants (arXiv:2303.12436). Ordinary ones can hide in dust too: about a third of those that pulsate as Miras do (arXiv:astro-ph/0603504).

## Methods

We compared Gaia's light with public photometry of VISTA (VMC survey), NEOWISE and OGLE-IV, and measured the star in SkyMapper's images. The usual infrared level comes from 2MASS and DENIS and is good to 0.2 mag. Eight ordinary stars nearby stayed steady to 0.05 mag in Ks on the same VISTA nights.

## Results

**One fade, four telescopes.**

| Telescope | Wavelength (µm) | Deepest seen (mag) | Early March 2018 (mag) | Expected behind fine soot |
|---|---|---|---|---|
| Gaia G | 0.7 | 5.6, 13 Dec 2017 | 4.9 | 6.6 |
| SkyMapper i | 0.8 | at least 4.1, 14 Feb 2018 | | |
| VISTA J | 1.25 | 4.4, 7 Jan 2018 | 3.8 | 3.8 (set) |
| VISTA Ks | 2.1 | 2.7, 23 Nov 2017 | 2.2 | 2.2 |
| NEOWISE | 3.4 | 1.1, 11 Sep 2017 | 1.0 | 1.4 |
| NEOWISE | 4.6 | 0.5, 11 Sep 2017 | 0.3 | 1.0 |

The infrared fade is the same event: NEOWISE saw the star normal in March 2017, dimmed in September 2017 and March 2018, and most of the way back in September 2018. VISTA watched it brighten by 1.9 mag from November 2017 to September 2018.

**An earlier fade.** OGLE-IV's first image, in March 2010, shows the star at I = 16.8. It rose to 14.1 by August 2011. AllWISE, in 2010, has it 0.6 mag too faint at 3.4 µm.

## Discussion

- **Why does the infrared fade, when soot should glow there?** Soot in the line of sight blocks infrared light too, only less. Light loss in inverse proportion to wavelength, as for very fine grains, fits Ks once scaled to J. At 3.4 and 4.6 µm the star is brighter than that: the glow of warm soot probably fills part of the gap. In visible light too it is brighter than expected, perhaps through scattered light.
- **Open:** at 3.4 µm the star had already lost its full 1.1 mag in September 2017, when Gaia had seen only 3.3. A glow that grew later could explain it; we can't show that.
- **Against R CrB:** the star has the colours of DY Persei, which are also those of ordinary carbon giants. The 28 known R CrB stars of the two Magellanic Clouds with 2MASS colours are at least a magnitude fainter in Ks and, for the 27 Gaia measured, bluer in BP−RP; the four with a similar J−H have far redder H−K, from hot dust. OGLE-IV's period of 178 days is also long for an R CrB star (usually 40 to 100 days, arXiv:2012.11629).
- **For the R CrB family:** the steep fall (up to 1.4 mag in 30 days), the slow return, small swings in between (0.5 mag) and a second fade within eight years.

One infrared spectrum (Ks 10.2) would decide: cool R CrB stars and DY Persei itself show heavy oxygen (¹⁸O) in the CO bands at 2.3 µm, ordinary carbon giants almost none (arXiv:2303.12436). In blue light, where hydrogen's CH band lies, the star is very faint.
