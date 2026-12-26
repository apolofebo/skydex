---
id: m83-ngc-4449-stars-listed-as-quasars
name: "Two luminous blue variable candidates that Gaia lists as quasars: J133654.85-294815.3 in M83 and J122809.11+440640.3 (AT 2019ejn) in NGC 4449"
batch_count: 2
short_description: "Hubble and Gaia independently detected big swings of a likely unstable star in M83 that Gaia lists as a quasar."
claim: "Hubble (1.22 mag brighter in green light from 2004 to 2012) and Gaia (0.7 mag brighter from 2017 to the turn of 2019/20) independently detected big swings of J133654.85-294815.3 in M83, and in NGC 4449 Gaia saw J122809.11+440640.3 (the transient AT 2019ejn, already suspected to be a luminous blue variable) brighten by 1.15 mag and ZTF saw it fade again by 0.4 mag. Gaia lists both as quasars (redshifts 4.35 and 4.40 in DR3, 1.36 and 1.62 in DR4), but ultraviolet light rules out the first pair, and extra light at Hα, the swings and missing X-rays point to luminous blue variable candidates; neither has a spectrum."
claim_type: measurement
kind: luminous blue variable candidates
uat:
  - Luminous blue variable stars
  - Massive stars
  - Emission line stars
  - Quasars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/m83-ngc-4449-stars-listed-as-quasars/figure.webp"
  figure_caption: "Top: brightness in Hubble's filters; the open symbols are filters around Hα, the bars show the width of each filter. Bottom: brightness over the years; diamonds, triangles and squares are green light, dots Gaia's broad band. Data: NASA/ESA Hubble through MAST, Gaia DR4, ZTF through IRSA, NOIRLab Source Catalog DR2."
coords:
  ra_deg: 204.228560
  dec_deg: -29.804244
  epoch_mjd: null
identifiers:
  - "J133654.85-294815.3"
  - "Gaia DR4 6175803882318179456"
  - "Gaia DR3 6175803882318179456"
  - "M83-9306"
  - "TIC 1055725116"
  - "J122809.11+440640.3"
  - "AT 2019ejn"
  - "kait-19Q"
  - "Gaia DR4 1535630033011362048"
  - "Gaia DR3 1535630033011362048"
  - "TIC 950286231"
summary_rows:
  - label: Star in M83
    value: "1.22 mag brighter, 2004 to 2012 (Hubble); 0.6 to 0.7 fainter, 2013 to 2018 (DECam); 0.7 brighter, 2017 to 2020 (Gaia)"
    dim: "Each telescope alone. RA 204.228560, Dec -29.804244"
  - label: Star in NGC 4449
    value: "1.15 mag brighter, 2015 to 2019 (Gaia); 0.4 fainter, 2023 to 2025 (ZTF)"
    dim: "Each telescope alone. RA 187.037950, Dec +44.111196; AT 2019ejn"
  - label: Light at Hα
    value: "1.1 mag (M83) and 0.8 mag (NGC 4449) above the light beside it"
    dim: "Hubble alone, 2012 and 2005; for NGC 4449 a broad quasar line would fit too"
  - label: Gaia's redshifts
    value: "4.350, 4.396 (DR3); 1.360, 1.624 (DR4)"
    dim: "DR3 ruled out by ultraviolet light; DR4 very unlikely"
  - label: Known stars in the same lists
    value: "428 of 1,006 cataclysmic variables (DR3), 583 (DR4)"
    dim: "Ordinary stars of like brightness and colour: about 1%"
viewer_data:
  export_pill: "Two luminous blue variable candidates in M83 and NGC 4449 that Gaia lists as quasars"
reproduce:
  command: "python3 findings/code/m83-ngc-4449-stars-listed-as-quasars/verify.py"
  files:
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a few seconds)"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/stars.csv
      label: "The two stars: positions, names, Gaia's redshifts, distances"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/hubble.csv
      label: "Our magnitudes in 25 Hubble images"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/hubble_neighbours.csv
      label: "Neighbours in the same images"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/gaia_g.csv
      label: "Gaia DR4 light curves, 2014 to 2020, with a steady neighbour in M83"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/decam_m83.csv
      label: "DECam magnitudes of the star in M83 and of 62 neighbours, 2013 and 2018"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/ztf_ngc4449_star.csv
      label: "ZTF light curve of the star in NGC 4449, 2018 to 2025"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/gaia_low_resolution_spectra.csv
      label: "Gaia DR4 low-resolution spectra near Hα"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/gaia_line_test.csv
      label: "Strength of the Hα light in these spectra"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/chandra_neighbours.csv
      label: "Chandra sources within 90 arcsec of each star"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/known_stars.csv
      label: "2,711 known stars and whether they are in Gaia's quasar tables"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/comparison_stars.csv
      label: "The same count for ordinary stars nearby"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/make_figure.py
      label: "Draws the figure from the tables"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/m83-ngc-4449-stars-listed-as-quasars/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "Hubble programmes 9774, 10522, 10585, 12513, 13364; Gaia DR3 and DR4 tables, epoch photometry and low-resolution spectra; NOIRLab Source Catalog DR2 (DECam); ZTF public light curves (IRSA); Chandra Source Catalog 2.1 (VizieR); catalogues of known stars (VizieR)"
credit:
  observed_by: "NASA/ESA Hubble (programmes 9774, 10522, 10585, 12513, 13364); ESA Gaia; Dark Energy Camera on the Blanco telescope (NOIRLab); Zwicky Transient Facility; NASA Chandra"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "AT 2019ejn (kait-19Q): Lick Observatory Supernova Search, 30 April 2019; possible luminous blue variable: Tranin et al. 2025 (A&A 695, A226). Star in M83 as yellow supergiant candidate: Tranin et al. 2025, Maravelias et al. 2026 (A&A 709, A218). Quasar tables, light curves and flag as variable (class active galaxy): Gaia DR3 and DR4. DECam photometry: NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192). False redshifts, Hubble photometry, joint light curves: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hubble; Gaia; DECam; ZTF; Chandra"
  release: "MAST, Gaia DR4 (December 2026), NOIRLab Source Catalog DR2, ZTF light curves at IRSA, Chandra Source Catalog 2.1"
  usage_rules: "Public data. Credit NASA/ESA Hubble and MAST, ESA/Gaia/DPAC, NSF NOIRLab and Astro Data Lab, the Dark Energy Survey collaboration (DECam), ZTF/IRSA, NASA Chandra, VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD (mirror)", "NED", "VizieR (Harvard copy)", "Gaia DR3 and DR4", "VSX (VizieR copy)", "Latest Supernovae lists 2000 to 2026", "NASA ADS", "arXiv", "Zenodo", "Skydex"]
  result: "M83, J133654.85-294815.3: yellow supergiant candidate by colour in Tranin et al. 2025 (A&A 695, A226) and in Maravelias et al. 2026 (A&A 709, A218, M83-9306), infrared source in Williams et al. 2015 (A&A 578, A100). NGC 4449, J122809.11+440640.3: known as the transient AT 2019ejn = kait-19Q (Lick Observatory Supernova Search, 30 April 2019, type unknown); Tranin et al. 2025 have it as a yellow supergiant candidate and note that the transient may be a luminous blue variable; it is none of the four stars of Solovyeva et al. 2021 (MNRAS 507, 4352). Gaia DR4 marks both as variable, class active galaxy. We found no earlier report of the false redshifts, of the Hα light, or of the star in M83 as changing except Gaia's flag. Neither is in VSX, in the quasar catalogue Milliquas or in Skydex. NASA ADS full text (23 December 2026) by the J names, the Gaia and TIC numbers and M83-9306: no paper; AT 2019ejn stands in its discovery report and in Tranin et al. 2025. The Transient Name Server was not asked. Full log: findings/code/m83-ngc-4449-stars-listed-as-quasars/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Gaia's lists of distant quasars hold two objects that are most likely brilliant, unstable stars in the galaxies M83 and NGC 4449. Each shines like roughly 180,000 Suns or more and swings in brightness within a few years.

## Introduction

- **J133654.85-294815.3 (M83):** yellow supergiant candidate by its colours (Tranin et al. 2025, A&A 695, A226; Maravelias et al. 2026, A&A 709, A218).
- **J122809.11+440640.3 (NGC 4449):** reported on 30 April 2019 as the transient AT 2019ejn (kait-19Q) by the Lick Observatory Supernova Search, type unknown. Tranin et al. (2025) note that it may be a luminous blue variable.

Gaia DR4 marks both as variable, as active galaxies. We found no earlier report of the false redshifts or of the light at Hα.

## Methods

We measured the stars in Hubble's public images ourselves, took light curves from Gaia DR4, ZTF and the NOIRLab Source Catalog (DECam, against 62 neighbours), and looked for X-rays in the Chandra Source Catalog.

## Results

| Star in | Telescope | Dates | Change |
|---|---|---|---|
| M83 | Hubble | 2004 to 2012 | 1.10 mag (blue), 1.22 (green), 1.49 (near-infrared) brighter |
| M83 | DECam, green | May 2013 to March 2018 | 0.6 to 0.7 mag fainter |
| M83 | Gaia | early 2017 to turn of 2019/20 | 0.7 mag brighter |
| NGC 4449 | Gaia | late 2015 to 2019 | 1.15 mag brighter |
| NGC 4449 | ZTF, green | 2023 to 2025 | 0.4 mag fainter |

**Gaia's DR3 redshifts are wrong.** Both stars are bright at 336 nm. At a redshift of 4.4, hydrogen on the way would swallow this light.

**Light at Hα.** Around 657 nm the star in M83 jumps up by 1.1 mag, the one in NGC 4449 by 0.8.

**No X-rays.** A typical quasar of this brightness would send 2 to 4 × 10⁻¹⁴ erg/s/cm² (Steffen et al. 2006, AJ 131, 2826). Chandra lists nothing at the two places, but sources some 70 or more times fainter close by.

**The mix-up is common.** Of 1,006 known cataclysmic variables, 428 sit in Gaia's DR3 table of quasar candidates and 583 in that of DR4; of 178 Wolf-Rayet stars 18 and 70. For ordinary stars it is about 1%. The Gaia team itself says that many stars remain in these tables (arXiv:2612.06191). Two more such stars are Skydex m94-massive-star-listed-as-quasar and ngc-253-j004717-star-listed-as-quasar.

## Discussion

**What still speaks for quasars?** At M83's DR4 redshift, 1.360, a quasar's magnesium line would fall into the same Hubble filters. But two filters of different width agree better with a narrow line, and the star turned redder as it brightened; quasars usually turn bluer. NGC 4449 is the weaker case: a neighbouring filter that hardly passes Hα is 0.6 mag brighter too. Nitrogen beside Hα could do this, but so could broad magnesium at redshift 1.34, which Gaia does not list. Against a quasar stands its light curve: a steep rise, then seven years almost flat.

**What kind of star?** Hydrogen light and swings over years suit luminous blue variables, unstable massive stars. The star in M83 behaves like the classical kind, redder when brighter (Weis & Bomans 2020, Galaxies 8, 20).

**Limits.** Neither has a spectrum. Gaia lists a motion for the star in NGC 4449 (5 sigma) that neither a star there nor a quasar can have; a fainter neighbour 0.5 arcsec away probably shifts the common centre.

One visible spectrum each would decide: hydrogen and iron lines near +510 km/s in M83 and +200 km/s in NGC 4449.
