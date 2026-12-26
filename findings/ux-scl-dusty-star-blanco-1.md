---
id: ux-scl-dusty-star-blanco-1
name: UX Scl
short_description: "A star in a 126-million-year-old cluster keeps being dimmed by dust, and glows in the infrared"
claim: "UX Scl, a known irregular variable in the open cluster Blanco 1 (241 pc, about 126 million years old), fades by up to 1.9 mag and reddens in Gaia DR4. Spitzer (2007) and WISE (2010) show warm excess emission centered on the star. Together these make it a candidate dusty debris disk seen close to edge-on, at an age when birth disks are gone."
claim_type: measurement
kind: variable-star
uat:
  - Debris disks
  - Circumstellar dust
  - Open star clusters
moving: false
discoverer: "cenobyte (@cenobyte)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutouts:
    - src: findings/assets/ux-scl-dusty-star-blanco-1/cutout1.webp
      label: "Spitzer 4.5 µm, Aug 2007"
    - src: findings/assets/ux-scl-dusty-star-blanco-1/cutout2.webp
      label: "Spitzer 8.0 µm, Aug 2007"
    - src: findings/assets/ux-scl-dusty-star-blanco-1/cutout3.webp
      label: "WISE 12 µm, 2010"
  fov_arcsec: 60
coords:
  ra_deg: 0.642944
  dec_deg: -30.429217
identifiers: ["UX Scl", "Gaia DR4 2320769193094622464", "TIC 70744127", "2MASS J00023427-3025451", "AllWISE J000234.29-302545.1"]
summary_rows:
  - label: Deepest fade
    value: "1.9 mag, 82% of the light (Gaia G)"
  - label: Infrared excess
    value: "W1 − W3 = 0.87, cluster stars 0.04 ± 0.06"
  - label: Cluster age
    value: "126 (+13, −14) million years"
  - label: Temperature
    value: "5,300 to 5,600 K (Gaia DR4, GALAH)"
  - label: Dust temperature
    value: "roughly 400 K"
  - label: Distance
    value: "241 pc"
viewer_data:
  plot:
    mode: timeseries
    x_label: Year
    y_label: Brightness (% of maximum)
    series:
      - label: Gaia DR4 G band
        points: [[2014.563, 50.7], [2014.563, 49.3], [2014.564, 52.1], [2014.564, 48.0], [2014.564, 49.6], [2014.864, 43.0], [2014.864, 48.8], [2015.061, 73.9], [2015.061, 69.2], [2015.079, 82.5], [2015.079, 86.1], [2015.079, 81.0], [2015.080, 75.8], [2015.345, 66.9], [2015.406, 63.2], [2015.406, 62.0], [2015.492, 97.9], [2015.493, 100.0], [2015.839, 74.5], [2015.905, 39.6], [2015.905, 45.8], [2015.981, 24.0], [2015.981, 30.4], [2016.372, 49.4], [2016.373, 46.9], [2016.446, 45.8], [2016.446, 43.4], [2016.523, 37.7], [2016.523, 35.1], [2016.868, 90.1], [2016.944, 87.3], [2017.009, 72.3], [2017.402, 57.9], [2017.488, 83.6], [2017.488, 77.6], [2017.552, 82.1], [2017.552, 82.6], [2017.896, 54.3], [2017.982, 42.9], [2017.982, 41.8], [2018.034, 60.2], [2018.034, 56.1], [2018.294, 49.5], [2018.295, 53.3], [2018.295, 50.7], [2018.324, 80.8], [2018.324, 83.4], [2018.432, 66.9], [2018.533, 96.0], [2018.534, 95.1], [2018.534, 97.1], [2018.577, 83.8], [2018.577, 81.5], [2018.578, 63.8], [2018.793, 81.4], [2018.793, 82.2], [2018.794, 90.8], [2018.794, 92.3], [2018.794, 89.8], [2018.794, 92.4], [2018.795, 84.9], [2018.815, 76.5], [2018.815, 74.5], [2018.815, 67.4], [2018.816, 82.2], [2018.925, 72.1], [2018.925, 68.7], [2019.021, 94.4], [2019.058, 93.3], [2019.059, 86.9], [2019.318, 43.7], [2019.318, 43.9], [2019.365, 46.3], [2019.365, 39.1], [2019.462, 17.5], [2019.462, 27.6], [2019.564, 49.8], [2019.564, 48.9], [2019.829, 63.7], [2019.830, 69.2], [2019.876, 67.0], [2019.876, 68.4], [2019.967, 95.7]]
reproduce:
  command: python3 findings/code/ux-scl-dusty-star-blanco-1/check.py
  files:
    - path: findings/code/ux-scl-dusty-star-blanco-1/check.py
      label: Rebuilds the quoted numbers
    - path: findings/code/ux-scl-dusty-star-blanco-1/gaia.csv
      label: Gaia DR4 epoch photometry, with comparison stars
    - path: findings/code/ux-scl-dusty-star-blanco-1/wise.csv
      label: WISE photometry of cluster members
    - path: findings/code/ux-scl-dusty-star-blanco-1/spitzer.csv
      label: Spitzer photometry of cluster members
    - path: findings/code/ux-scl-dusty-star-blanco-1/galah.csv
      label: GALAH DR3 values for cluster members
    - path: findings/code/ux-scl-dusty-star-blanco-1/tess.csv
      label: TESS light curves (blended with a neighbor)
    - path: findings/code/ux-scl-dusty-star-blanco-1/tess_extract.py
      label: Extracts the TESS light curves from cutouts (as used)
  data_inputs: "Gaia DR4 epoch photometry (ESA), AllWISE, Spitzer Enhanced Imaging Products, GALAH DR3 (VizieR), TESS cutouts (MAST)"
credit:
  observed_by: "Gaia, Spitzer, WISE, GALAH and TESS teams"
  measured_by: "cenobyte, with Claude (AI)"
  found_by: "Known variable since 1939 or earlier; dust interpretation by cenobyte, with Claude (AI)"
data:
  survey: "Gaia, Spitzer, WISE, GALAH, TESS"
  release: "Gaia DR4, SEIP, AllWISE, GALAH DR3, TESS sectors 2, 29, 69, 96, 106, 107"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-25"
  sources: ["VSX, GCVS, ASAS-SN and ATLAS variable catalogs", "Stauffer et al. 2010 Blanco 1 debris disks", "Moór et al. 2021 extreme debris disks", "Tajiri et al. 2020 TESS dippers", "Bell et al. 2026 extreme debris disk survey", "Gillen et al. 2020 Blanco 1 rotation", "arXiv", "OpenAlex", "Zenodo", "Skydex"]
  result: "The star, its variability and its cluster membership were all known. It is on the Gaia DR4 dimming-star lists of Pinho 2026 and Xu 2026, and in the audit of such lists by Martini 2026. No report found that links the fading to dust or notes an infrared excess. SIMBAD was offline: its 17 references were seen only as titles, in a copy made by Pinho on 11 December 2026."
reported_to: "not yet"
---

## Plain-language summary

This star loses up to 82% of its light, over and over, and turns redder as it does. It also glows in the infrared, as warm dust would. It belongs to a cluster about 126 million years old, when the dust a star is born with should be long gone. Colliding rocky bodies could be making new dust.

## Introduction

UX Scl has been listed as an irregular variable for decades, with no cause given. It came out of a search of 45,636 Gaia stars in groups older than 100 million years for deep, lopsided fading.

## Methods

I used Gaia DR4 epoch photometry for the fades, and Spitzer and WISE for the infrared, always against other members of the cluster. GALAH DR3 gives two spectra from one night in 2017. TESS blends the star with a brighter one 24 arcsec away, so I use it only as support.

## Results

**The fades are deep, frequent and red.** Gaia saw the star more than 0.5 mag below its brightest level in 17 of 39 visits over 5.4 years. It fades 1.4 times as much in blue light (BP) as in red (RP). TESS shows changes within days.

**Two telescopes, three years apart, see extra infrared light.** In 2007 the Spitzer flux ratio (8.0 to 4.5 µm) was 0.54, against 0.39 ± 0.01 for 28 other members. In 2010 WISE measured W1 − W3 = 0.87, against 0.04 ± 0.06. The 8 µm source lies within 0.2 arcsec of the star, so a background galaxy is very unlikely.

![UX Scl against other Blanco 1 stars in WISE, Spitzer and GALAH data](findings/assets/ux-scl-dusty-star-blanco-1/comparison.webp)

**The star belongs to the cluster.** Within 1.5 degrees, 71 stars brighter than G = 16 share its distance and motion (to 0.5 mas/yr). Comparison fields offset in motion have none. GALAH also lists more lithium ([Li/Fe] = 2.29) than in any member of similar temperature, which argues against an old star.

**Some dust may cover it all the time.** Its color suits a star near 4,700 K, but GALAH finds about 5,560 K and Gaia DR4 about 5,290 K with 0.38 mag of reddening. The cluster itself has almost none.

## Discussion

The excess fits dust near 400 K holding roughly 0.3% to 0.5% of the star's light. That is close to, but below, the 1% often used for "extreme" debris disks, which are linked to large collisions ([Bell et al. 2026](https://arxiv.org/abs/2612.25147)). The cluster age comes from its lithium boundary ([Juarez et al. 2014](https://arxiv.org/abs/1409.5137)).

**What is not settled:**

- The infrared and visible data were not taken together, and the star varies, so the dust temperature and amount are rough.
- The GALAH spectra are weak (signal-to-noise about 21), and the lithium value depends on the temperature.
- Gaia DR4 gives a velocity of 8.9 ± 0.5 km/s. GALAH gives 4.8 and 5.8, and the cluster 5.6. A companion could explain this.
- The fades hint at a cycle near 600 days, but slow random changes could produce it by chance.

**An infrared spectrum would show what the dust is made of. A good visible spectrum would test the lithium, the velocity and any infalling gas.**

Claude (Anthropic) wrote the code, made the measurements and drafted this text under the author's direction. No astronomer has checked it.
