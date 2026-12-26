---
id: nine-carbon-stars-hiding-in-soot
name: "Nine carbon giants with deep, sooty fades: R CrB or DY Per candidates (2MASS J01120156-7157224 and eight more)"
batch_count: 9
short_description: "Gaia and SkyMapper both saw deep fades of seven carbon giants; ZTF backs up two more. All are candidates."
claim: "Gaia DR4 and SkyMapper independently show the same fade in seven giant stars with carbon-rich spectra, 1.7 to 3.8 mag deep in Gaia; ZTF does so for two more, CGCS 4435 and ASASSN-V J063313.94+181645.1. All nine are DY Persei or R Coronae Borealis candidates, and Gaia DR4's automatic sorter already tags them R CrB, but each could be an ordinary carbon giant behind dust: four pulsate like one, LAMOST gives two of those four ordinary spectral types, the infrared colours of five, the best case included, fit such giants or DY Persei stars better than R CrB, and hydrogen is untested."
claim_type: archival candidate
kind: variable-star-candidates
uat:
  - R Coronae Borealis variable stars
  - Carbon stars
  - Asymptotic giant branch stars
  - Circumstellar dust
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/nine-carbon-stars-hiding-in-soot/figure.webp"
  figure_caption: "Light of the nine stars, in magnitudes below each star's usual level. The first five are fairly steady between fades; the last four swing by about one magnitude all the time. SkyMapper and ZTF points are shifted to match Gaia while the star was bright. The infrared is shown for the four stars that are not too bright for NEOWISE."
coords:
  ra_deg: 18.006574
  dec_deg: -71.956232
  epoch_mjd: null
identifiers:
  - "2MASS J01120156-7157224"
  - "OGLE SMC-LPV-18182"
  - "Gaia DR4 4687524150078611072"
  - "Gaia DR3 4687524150078611072"
  - "TIC 52152232"
  - "AllWISE J011201.59-715722.5"
  - "2MASS J05531306-7017451"
  - "OGLE LMC-LPV-87824"
  - "[KDM2001] 6639"
  - "MACHO 29.11776.12"
  - "Gaia DR4 4657364683562736384"
  - "Gaia DR3 4657364683562736384"
  - "TIC 31316116"
  - "AllWISE J055313.09-701745.1"
  - "ASASSN-V J174121.29-355925.3"
  - "2MASS J17412130-3559253"
  - "Gaia DR4 4041149301746324224"
  - "Gaia DR3 4041149301746324224"
  - "AllWISE J174121.28-355925.2"
  - "C* 2479"
  - "CGCS 3876"
  - "IRAS 17439-4649"
  - "ASASSN-V J174738.23-465019.5"
  - "2MASS J17473822-4650194"
  - "Gaia DR4 5948119758921533696"
  - "Gaia DR3 5948119758921533696"
  - "TIC 33432565"
  - "CGCS 4435"
  - "Kiso C7-88"
  - "IRAS 19411+2707"
  - "ZTF J194309.16+271415.5"
  - "2MASS J19430914+2714154"
  - "Gaia DR4 2028110946217858816"
  - "Gaia DR3 2028110946217858816"
  - "TIC 285251643"
  - "2MASS J00543889-7047049"
  - "[MH95] 643"
  - "Gaia DR4 4690129167979984512"
  - "Gaia DR3 4690129167979984512"
  - "TIC 39163812"
  - "AllWISE J005438.89-704704.9"
  - "ASASSN-V J082310.37-015326.0"
  - "ATO J125.7932-01.8905"
  - "2MASS J08231037-0153257"
  - "Gaia DR4 3070045067018279040"
  - "Gaia DR3 3070045067018279040"
  - "TIC 178737050"
  - "ASASSN-V J181608.91-265501.3"
  - "IRAS 18130-2656"
  - "2MASS J18160890-2655012"
  - "Gaia DR4 4052560269567839488"
  - "Gaia DR3 4052560269567839488"
  - "TIC 378784389"
  - "ASASSN-V J063313.94+181645.1"
  - "IRAS 06303+1819"
  - "ZTF J063313.94+181644.9"
  - "2MASS J06331394+1816451"
  - "Gaia DR4 3371277026437339776"
  - "Gaia DR3 3371277026437339776"
  - "TIC 54609576"
summary_rows:
  - label: Known before
    value: "All nine tagged R CrB by Gaia DR4's sorter"
    dim: "Class probability 0.51 to 1.00. VSX lists them as slow, semi-regular, Mira or unsorted variables. Not in the R CrB lists we checked"
  - label: Same fade in SkyMapper
    value: "seven stars"
    dim: "J0112, J0553, J1741, C* 2479, J0054, J0823, J1816"
  - label: Same fade in ZTF
    value: "CGCS 4435, J0633"
    dim: "J0823 too"
  - label: Deepest
    value: "3.8 mag, J0112 in the Small Magellanic Cloud"
    dim: "Gaia, May 2018; 1.1 mag in 30 days at its steepest. J0633 was as deep in September 2016, seen by Gaia alone"
  - label: Steady between fades
    value: "five of nine"
    dim: "0.3 to 0.5 mag. The other four swing by 0.9 to 1.1 mag, like ordinary pulsating carbon giants"
  - label: Speaks for ordinary carbon giants
    value: "LAMOST spectra of two, colours of five"
    dim: "LAMOST types: J0823 C-N, J0633 C-J(N). J−H and H−K of J0112, J0553, J0054, C* 2479 and CGCS 4435 fit ordinary carbon giants and DY Persei, not known R CrB stars"
  - label: Not tested
    value: "hydrogen"
    dim: "R CrB stars have almost none, ordinary carbon giants plenty. We have not tested the two LAMOST spectra for it"
viewer_data:
  export_pill: "Nine carbon giants with deep fades, from Gaia, SkyMapper, ZTF and NEOWISE"
reproduce:
  command: "python3 findings/code/nine-carbon-stars-hiding-in-soot/verify.py"
  files:
    - path: findings/code/nine-carbon-stars-hiding-in-soot/README.md
      label: "What each file is, how the stars were chosen, which were left out, limits"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/verify.py
      label: "Recomputes the quoted numbers (standard library, a second)"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/stars.csv
      label: "Positions, names, catalogue data and the dates counted as usual and as fade"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/lightcurves.csv
      label: "Light of the nine stars in Gaia, SkyMapper, ZTF, NEOWISE, OGLE-III and, for one, VISTA"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/spectra.csv
      label: "Gaia DR4 low-resolution spectra of the nine and of an M giant"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/fades.csv
      label: "Usual level, swing, depth, date and steepest drop in Gaia"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/same_fade.csv
      label: "Fade in the second telescope and in Gaia between the same two dates"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/pulses.csv
      label: "Pulsation periods and swings"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/bands.csv
      label: "Depth of the carbon bands"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/colours.csv
      label: "Infrared colours of the nine, DY Persei, 28 known R CrB stars and 147 carbon stars"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/others.csv
      label: "Other fades and ranges quoted"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/measure.py
      label: "Makes the five tables above (standard library)"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/make_figure.py
      label: "Draws the figure"
    - path: findings/code/nine-carbon-stars-hiding-in-soot/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Gaia DR4 epoch photometry, low-resolution spectra and variability classes; SkyMapper DR4 photometry; ZTF light curves (IRSA and SNAD); NEOWISE single exposures (IRSA); OGLE-III light curves of two stars; VMC DR7 light curve of one; 2MASS colours of comparison stars"
credit:
  observed_by: "ESA Gaia; SkyMapper Southern Survey; Zwicky Transient Facility; NASA NEOWISE; OGLE; ESO VISTA (VMC survey)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves"
  found_by: "R CrB tag: Gaia DR4 variability classification (for ASASSN-V J082310.37-015326.0 already Gaia DR3). Carbon stars: Morgan and Hatzidimitriou 1995, Kontizas et al. 2001, Stephenson's catalogue, Suh 2024, OGLE-III, LAMOST (Li et al. 2018), First Byurakan Survey (Gigoyan et al. 2023, Astrophysics 66, 470). Comparison of the fades between telescopes: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Gaia; SkyMapper; ZTF; NEOWISE; OGLE; VMC"
  release: "Gaia DR4; SkyMapper DR4; ZTF light curves, March 2018 to October 2025; NEOWISE, 2014 to 2024; OGLE-III, 2001 to 2009; VMC DR7"
  usage_rules: "Public data. Credit ESA/Gaia/DPAC, the SkyMapper Southern Survey (ANU), ZTF, IRSA and SNAD, NASA/JPL-Caltech/NEOWISE, OGLE, ESO and the VMC team"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR3 and DR4 classes", "VSX (VizieR copy)", "R CrB lists of 2020, 2022, 2024 and 2026", "OGLE-III remarks", "ZTF, ASAS-SN and ATLAS variable star catalogues", "SIMBAD", "LAMOST", "Gaia alerts", "yearly transient lists 2000 to 2026", "NASA ADS", "arXiv", "Zenodo", "web search", "Skydex"]
  result: "Gaia DR4's sorter tags all nine R CrB (class probability 0.51 to 1.00); Gaia DR3's did so for ASASSN-V J082310.37-015326.0 only. An audit of the DR3 tags (doi:10.5281/zenodo.25565850) measured that star's ZTF and NEOWISE range and set it aside because VSX also calls it a young star. None of the nine is called R CrB or DY Per in VSX (VizieR copy) or SIMBAD, or stands in the 2,356 candidates of J/A+A/635/A14 (Tisserand et al. 2020; chosen by infrared colours that leave out ordinary carbon stars), from which Karambelkar et al. 2021 and 2024 drew their targets, in J/A+A/667/A83 or in the HdC catalogue of November 2026 (doi:10.5281/zenodo.24200207; no DY Per stars in it). OGLE-III remarks for the two of our stars it lists: long secondary period, not DY Per. ASAS-SN gives C* 2479 a range of 2.38 mag, the ZTF catalogue calls CGCS 4435 and J0633 Miras, ATLAS calls J0823 a Mira. LAMOST spectra give J0823 the type C-N and J0633 C-J(N) (J/ApJS/234/31, Li et al. 2018); Gigoyan et al. (2023, Astrophysics 66, 470) also list J0823 as a carbon star. SIMBAD links arXiv:2112.03306, a search for odd stars in the ZTF catalogue, to CGCS 4435 and J0633. We found no earlier report that a second telescope saw these fades. No transient alert within 30 arcsec of any of them. NASA ADS full text (23 December 2026), under all catalogue names: only the paper of 2023 on J0823. Full log: findings/code/nine-carbon-stars-hiding-in-soot/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Nine giant stars rich in carbon lost most of their light for months or years, down to a 30th. Most likely clouds of soot hid them. Gaia DR4's automatic sorter already tags all nine as R Coronae Borealis (R CrB) stars. What we add: a second telescope saw each fade.

## Introduction

R CrB stars have almost no hydrogen, are probably merged white dwarfs, and fade without warning when soot forms in front of them. A catalogue of November 2026 lists 199 (doi:10.5281/zenodo.24200207). DY Persei stars are cooler: relatives, or just ordinary carbon giants (arXiv:2303.12436). That is the catch, because ordinary carbon giants hide too, for example R Fornacis and V Hydrae: about a third of those that pulsate as Miras do (arXiv:astro-ph/0603504).

## Methods

We took stars that Gaia DR4 tags R CrB but VSX lists as something else, and compared Gaia's light with SkyMapper, ZTF and NEOWISE on the same dates. All nine show deep bands of carbon molecules in Gaia's low-resolution spectra; an M giant treated alike does not. Fades are counted from each star's usual level and are good to 0.1 to 0.2 mag. The deepest fade of this search has its own entry, lmc-carbon-star-j055752-deep-fade.

## Results

**The telescopes agree.** Between the same dates SkyMapper and Gaia give 2.4 and 2.4 mag for J0112, 3.1 and 3.1 for J0553, 1.9 and 1.9 for J0054.

| Star | RA, Dec (°) | Fade in Gaia (mag), deepest | Same fade elsewhere (mag) | Unlike an ordinary dusty carbon giant? | Weakest point |
|---|---|---|---|---|---|
| 2MASS J01120156-7157224 (Small Cloud) | 18.0066, −71.9562 | 3.8, May 2018 | SkyMapper i: 2.4, Aug 2018 | Mostly: steady, then a sudden drop | One SkyMapper night in the deep part; colours of an ordinary carbon giant |
| 2MASS J05531306-7017451 (Large Cloud) | 88.3046, −70.2958 | 3.2, Jul 2019 | SkyMapper r: 3.1, Oct 2019 | Partly: steady, but fell for a year | End of the fade not seen; VISTA had it 0.6 down in Ks in Dec 2020 |
| ASASSN-V J174121.29-355925.3 | 265.3387, −35.9904 | 1.7, Aug 2019 | SkyMapper i: 1.5, Jul 2019 | Partly: steady, but shallow | One SkyMapper night while Gaia watched; a deeper point, 3.8 in May 2020, is one picture |
| C* 2479 | 266.9093, −46.8387 | 2.0, Feb 2017 | SkyMapper r: 1.9, Apr 2017 | Partly: fell slowly | One SkyMapper night |
| CGCS 4435 | 295.7881, +27.2376 | 2.0, Apr 2018 | ZTF r: 2.3, Mar 2018 | Partly: one smooth dip | A dusty companion passing in front would fit too; ZTF missed the drop |
| 2MASS J00543889-7047049 (Small Cloud) | 13.6620, −70.7847 | 2.6, Mar 2019 | SkyMapper i: 1.9, Jul 2019 | No | Swings 0.8 every 309 days |
| ASASSN-V J082310.37-015326.0 | 125.7932, −1.8905 | 2.3, Mar 2018 | SkyMapper z: 1.3, Mar 2017; ZTF r: 2.6, Apr 2018 | No | Swings 0.8 every 203 days; fell slowly; LAMOST type C-N |
| ASASSN-V J181608.91-265501.3 | 274.0371, −26.9170 | 3.7, Feb 2018 | SkyMapper i: 2.0, May 2018 | No | Swings 1.5 every 316 days |
| ASASSN-V J063313.94+181645.1 | 98.3081, +18.2792 | 2.4, Oct 2019 | ZTF r: 3.0, Oct 2019 | No | Large swings never stop; fell 3.8 in Sep 2016, seen by Gaia alone; LAMOST type C-J(N) |

**It looks like dust.** In eight stars blue light fell more than red. J0112, J0054 and J0823 also dimmed at 3.4 µm, by 0.65 to 0.95 mag. J0553 instead became 0.8 mag brighter at 4.6 µm by 2022, as fresh warm dust would make it.

**Fades return** in J0823 (2023), J1816 (2021) and J0633 (2022, 2025), seen by ZTF.

## Discussion

- **Best case.** J0112 fell up to 1.1 mag in 30 days and otherwise varies by less than half a magnitude. OGLE-III saw no deep fade of J0112 or J0553 from 2001 to 2009.
- **Weakest cases.** J0054, J0823, J1816 and J0633 swing by about a magnitude all the time, like ordinary carbon giants with long dusty fades. Gaia's sorter is least sure of two of them (class probability 0.51 for J0054, 0.57 for J1816). LAMOST spectra give the other two ordinary types (Li et al. 2018, J/ApJS/234/31): C-N for J0823, also in Gigoyan et al. (2023, Astrophysics 66, 470), and C-J(N) for J0633, a type rich in carbon-13, of which most R CrB stars have little.
- **The five steady stars** are not safe either: carbon giants that are not Miras hide too (arXiv:astro-ph/0603504). In J−H and H−K four of them, J0112 included, and J0054 lie among ordinary carbon giants and DY Persei, away from the 28 known R CrB stars of the Magellanic Clouds. J0823 and J1816 lie in between.
- **Noted before.** Gaia DR3 already tagged J0823; an audit (doi:10.5281/zenodo.25565850) measured its range in ZTF and NEOWISE but set it aside. A search for odd stars in the ZTF catalogue (arXiv:2112.03306) picked out CGCS 4435 and J0633, according to SIMBAD.

One spectrum of J0112 (G 15.6) would decide most: ordinary carbon giants show a strong CH band near 4300 Å, R CrB stars almost none, and heavy oxygen (¹⁸O) in the CO bands at 2.3 µm.
