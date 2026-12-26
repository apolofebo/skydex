---
id: m81-luminous-stars-that-changed
name: "Three luminous stars of the galaxy M81 that changed: Nova M81 2024-12a (M81 J095619.39+690234.3), M81 J095601.44+690416.4 and M81 J095512.32+685911.9"
batch_count: 3
short_description: "Euclid and ZTF independently detected the outburst of a dusty star in M81, reported as a probable nova; two more changed"
claim: "Euclid and ZTF independently detected the outburst of M81 J095619.39+690234.3, a dusty luminous star reported as the probable nova M81 2024-12a; Euclid saw it 1.8 ± 0.3 mag brighter near 1.7 µm 68 days before that report, and its type is open. Two more luminous stars changed: M81 J095601.44+690416.4 faded by 2.2 to 2.4 mag from 2006 to 2024 (Hubble, Gaia, Euclid), and M81 J095512.32+685911.9 varies by about 0.8 mag (Gaia, ZTF)."
claim_type: measurement
kind: luminous variable stars in a nearby galaxy
uat:
  - Massive stars
  - Luminous blue variable stars
  - Novae
  - Circumstellar dust
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/m81-luminous-stars-that-changed/figure.webp"
  figure_caption: "The three stars (circled) in Hubble's and Euclid's images, north up, east left; each pair shares one brightness scale, set by neighbouring stars, and one sharpness. Right: their light over the years, with single measurements by Gaia and Spitzer and medians or stacks of ZTF images. Arrows are limits (3 standard errors). For star 1 all curves are drawn above the brightness before the outburst; the ZTF points are compared with a slightly different Hubble filter, and Euclid's two points, of one day, are drawn side by side. ZTF blends star 3 with neighbours. Images: NASA/ESA Hubble; data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, CC BY-NC 3.0 IGO."
coords:
  ra_deg: 149.080787
  dec_deg: 69.042860
  epoch_mjd: null
identifiers:
  - "M81 J095619.39+690234.3"
  - "Nova M81 2024-12a"
  - "PNV J09561933+6902349"
  - "M81 J095601.44+690416.4"
  - "Gaia DR4 1070470849923224320"
  - "M81 J095512.32+685911.9"
  - "Gaia DR4 1070468616540275328"
  - "Gaia DR3 1070468616540275328"
summary_rows:
  - label: Star 1, Nova M81 2024-12a
    value: "1.8 ± 0.3 mag brighter near 1.7 µm on 20 October 2024"
    dim: "Euclid against Hubble in 2010; in ZTF's red light from November 2024 to May 2025"
  - label: Star 1 before
    value: "50,000 to 90,000 Suns, most of it from warm dust"
    dim: "Within about a quarter of its median at 3.6 and 4.5 µm, 2003 to 2019 (Spitzer)"
  - label: Star 2
    value: "2.2 to 2.4 mag fainter, 2006 to 2024"
    dim: "Hubble, Gaia, Euclid; about an eighth is left"
  - label: Star 3
    value: "swings by about 0.8 mag"
    dim: "Gaia 2014 to 2019, ZTF 2018 to 2025"
  - label: Type
    value: "open"
    dim: "No spectrum of any of the three stars by itself is known to us"
reproduce:
  command: "python3 findings/code/m81-luminous-stars-that-changed/verify.py"
  files:
    - path: findings/code/m81-luminous-stars-that-changed/README.md
      label: "What each file is, how the numbers come about, credits and licences"
    - path: findings/code/m81-luminous-stars-that-changed/verify.py
      label: "Recomputes the quoted numbers (standard library, a second)"
    - path: findings/code/m81-luminous-stars-that-changed/stars.csv
      label: "The three stars: positions, names, Spitzer magnitudes, Gaia class"
    - path: findings/code/m81-luminous-stars-that-changed/pairs.csv
      label: "Stars and neighbours in pairs of Hubble and Euclid images"
    - path: findings/code/m81-luminous-stars-that-changed/brightness.csv
      label: "Brightness in every Hubble and Euclid image used"
    - path: findings/code/m81-luminous-stars-that-changed/spitzer_star1.csv
      label: "Star 1 in Spitzer images, 2003 to 2019"
    - path: findings/code/m81-luminous-stars-that-changed/ztf_stacks_star1.csv
      label: "Star 1 in stacked ZTF images"
    - path: findings/code/m81-luminous-stars-that-changed/gaia_dr4.csv
      label: "Gaia DR4 light curves of stars 2 and 3"
    - path: findings/code/m81-luminous-stars-that-changed/ztf_star3.csv
      label: "ZTF light curve of star 3"
    - path: findings/code/m81-luminous-stars-that-changed/ztf_star3_and_neighbours.csv
      label: "ZTF medians per season, star 3 and six neighbours"
    - path: findings/code/m81-luminous-stars-that-changed/colours_star2.csv
      label: "Colours of star 2 and neighbours"
    - path: findings/code/m81-luminous-stars-that-changed/cutouts.csv
      label: "The six small pictures of the figure, as numbers"
    - path: findings/code/m81-luminous-stars-that-changed/make_figure.py
      label: "Draws the figure from these files"
    - path: findings/code/m81-luminous-stars-that-changed/results.json
      label: "Numbers that verify.py does not recompute"
    - path: findings/code/m81-luminous-stars-that-changed/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "Hubble programmes 9353, 10250, 10584 and 11731 (MAST); Hubble Source Catalog v3; Euclid DR1, observation 4280; Spitzer IRAC images 2003 to 2019 and ZTF images and light curves (IRSA); Gaia DR4 epoch photometry; SDSS spectrum 1879-54478-0486"
credit:
  observed_by: "NASA/ESA Hubble; ESA Euclid; ZTF; ESA Gaia; NASA Spitzer"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Nova M81 2024-12a: Kamil Hornoch and colleagues (ATel 16961). Its earlier star and early brightening, and the changes of the other two: Josh Ludan, with AI agents (Claude)"
data:
  survey: "Hubble; Euclid; ZTF; Gaia; Spitzer"
  release: "Hubble images in MAST; Euclid DR1; Gaia DR4; ZTF and Spitzer data in IRSA, December 2026"
  usage_rules: "Public data. Euclid DR1: CC BY-NC 3.0 IGO, data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, doi:10.57780/esa-d079c51. Credit NASA/ESA Hubble and MAST, ESA/Gaia/DPAC, ZTF and Spitzer through IRSA; full wording in the README"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "Latest Supernovae nova pages 2024 to 2026", "SIMBAD", "VizieR", "Gaia DR4", "arXiv", "MAST", "Skydex"]
  result: "Known: star 1 is Nova M81 2024-12a? (PNV J09561933+6902349, 27 December 2024, magnitude 20.5; ATel 16961, whose text we have not read); we found no later report on it and none that links it to the earlier star, which is in two Spitzer catalogues (arXiv:1001.3681, arXiv:1407.7530). Gaia DR4 lists stars 2 and 3 as variable and as AGN (star 3 already in DR3). A machine-learning catalogue (arXiv:2504.01232) calls star 3 a yellow supergiant and the other two Wolf-Rayet stars. Star 2 is object 50565 of J/AJ/109/1055. SIMBAD, VSX and Skydex have none of the three; NASA ADS has no paper under their names. Not reached: the light curves of M81 taken with the Large Binocular Telescope. Full log: findings/code/m81-luminous-stars-that-changed/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In late 2024 a star wrapped in dust in the neighbouring galaxy M81 flared up and was reported as a probable nova; Euclid had already caught it bright almost ten weeks earlier. Two other brilliant stars of M81 changed too: one faded to about an eighth, one swings up and down.

## Introduction

The brightest stars shed gas in outbursts that telescopes rarely catch from the start. M81, 3.6 million parsecs away, has images from more than 20 years. Star 1 was reported by Kamil Hornoch and colleagues on 27 December 2024 (PNV J09561933+6902349, ATel 16961). None of our three is among the stars studied by Humphreys et al. (2019, arXiv:1811.06559). Similar stars in two other galaxies: Skydex m83-ngc-4449-bright-stars-that-changed.

## Methods

We compared 6,418 of Hubble's stars in M81 with Euclid's image of 20 October 2024 and measured the changes against 18 to 34 neighbours in the same images. For star 1 near 1.7 µm we subtracted 0.3 ± 0.2 mag: it is very red, and Euclid's filter reaches further into the infrared. Light curves come from Spitzer, Gaia DR4 and ZTF.

## Results

| Star | RA, Dec (°) | What changed | Seen by | May be |
|---|---|---|---|---|
| 1, Nova M81 2024-12a | 149.080787, +69.042860 | 1.8 ± 0.3 mag brighter near 1.7 µm and 1.7 ± 0.2 near 0.7 µm by 20 October 2024; red outburst November 2024 to May 2025 | Euclid against Hubble; ZTF | outburst of a dusty star |
| 2, J095601.44+690416.4 | 149.006000, +69.071228 | 0.95 ± 0.11 mag fainter by 2010, 2.2 to 2.4 by 2024 (since 2006) | Hubble; Gaia; Euclid | luminous blue variable |
| 3, J095512.32+685911.9 | 148.801337, +68.986648 | up by 0.8 mag from 2014 to 2015, down again by 2017; 0.8 fainter from 2021 to 2024 | Gaia; ZTF | luminous blue variable |

**Star 1** shone with roughly 50,000 to 90,000 Suns before, mostly as warm dust. From 2003 to 2019 it stayed within about a quarter of its median at 3.6 and 4.5 µm. Euclid caught it bright 68 days before the report, within 0.03 arcsec of Hubble's position. ZTF still saw nothing then (red magnitude fainter than 21.9), but 21.2 in November, 20.8 from December to February and 20.9 in spring. From October 2025 to January 2026 it was fainter than 22.

**Star 2** was one of the brightest stars of M81 in visible light (absolute magnitude about −8.9 in 2006), and had V = 19.17 in 1981, close neighbours included (Perelmuter & Racine 1995). Gaia's yearly medians fall from 20.42 (2014) to 21.08 (2019). It stayed blue: ordinary dust would have reddened it by about 1 mag between 0.7 and 1.1 µm.

**Star 3** varies irregularly. Six neighbours changed by at most 0.1 mag from 2021 to 2024.

**Not active galaxies.** Gaia DR4's classifier calls stars 2 and 3 active galaxies with over 99.9%. But neither is a Chandra X-ray source, although both lie in its deep images. An SDSS spectrum of star 2 and its surroundings shows gas of M81 and no broad lines; star 3 lacks the hot dust of a quasar ([3.6] − [4.5] = −0.13 ± 0.10).

## Discussion

**Star 1.** An unrelated nova would have to lie exactly on this star. The infrared was already bright when the red light still had to rise by at least 1 mag. A giant pulsating that strongly should have varied in Spitzer's images. An eruption, a merger or an outburst of a hidden companion remain possible.

**Limits.** No spectrum of any of the three by itself is known to us. Star 1 may be a massive star or a very bright giant of lower mass. For stars 2 and 3 "luminous blue variable" rests on brightness and changes alone.

**What would settle it:** JWST images of star 1 from 1 to 20 µm, to show whether the star survived and made new dust; visible spectra of stars 2 and 3, to look for hydrogen and iron lines from a wind.
