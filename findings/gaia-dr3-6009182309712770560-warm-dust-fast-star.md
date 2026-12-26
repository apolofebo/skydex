---
id: gaia-dr3-6009182309712770560-warm-dust-fast-star
name: "Gaia DR3 6009182309712770560"
short_description: "Fast-moving, probably evolved star whose warm dust emits about 14 % as much light as the star"
claim: "The star Gaia DR3 6009182309712770560 is a candidate for a large amount of warm dust around a probably evolved star. The dust emits about 14 % as much light as the star and makes it about four times as bright at 4.6 μm. The star has about twice the radius of the Sun, and its speed of 71 km/s argues against a young star."
claim_type: candidate
kind: infrared-excess candidate
uat:
  - Debris disks
  - Circumstellar dust
  - Infrared excess
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 235.49645
  dec_deg: -38.35699
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 6009182309712770560"
  - "AllWISE J154159.15-382125.1"
  - "2MASS J15415916-3821250"
  - "TIC 176203877"
summary_rows:
  - label: Star
    value: "G 13.76, about 860 pc, about 5100 K, 2.1 solar radii"
    dim: "Gaia DR4 parallax; temperature and reddening from the TESS Input Catalog"
  - label: Speed against the local standard of rest
    value: "71 km/s"
    dim: "Gaia proper motion and DR4 radial velocity"
  - label: Brightness against the bare star, 2010
    value: "4.7 times (W2), 20 times (W3), about 65 times (W4)"
    dim: "AllWISE; bare star estimated from Gaia G"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "241 % as measured, about 290 % of the star's own light"
    dim: "February 2026; highest of 14 control stars 5 %"
  - label: Fractional luminosity
    value: "about 0.14 (0.13–0.16)"
    dim: "model with two blackbodies near 925 and 240 K, WISE 2010"
  - label: W2 variability, 2014–2024
    value: "52 mmag (range 0.18 mag)"
    dim: "highest of 25 control stars 10 mmag"
  - label: W2 in 2010
    value: "0.14 mag brighter than the 2014–2020 mean"
    dim: "0 of 160 control stars changed as much"
viewer_data:
  plot:
    mode: timeseries
    title: "Infrared and visible brightness, 2010-2024"
    x_label: "Year"
    y_label: "Magnitude relative to the 2014-2020 mean (Gaia: median)"
    invert_y: true
    y_ref: 0
    series:
      - label: "WISE W2 (4.6 μm)"
        points: [[2010.14, -0.140, 0.008], [2010.63, -0.144, 0.008], [2014.15, 0.027, 0.006], [2014.64, 0.002, 0.008], [2015.14, 0.033, 0.005], [2015.62, 0.010, 0.005], [2016.14, -0.022, 0.009], [2016.60, 0.012, 0.006], [2017.14, 0.025, 0.004], [2017.60, 0.066, 0.006], [2018.14, 0.020, 0.007], [2018.59, -0.091, 0.007], [2019.14, -0.018, 0.004], [2019.58, 0.043, 0.005], [2020.14, -0.099, 0.005], [2020.59, -0.008, 0.008], [2021.14, -0.059, 0.005], [2021.59, 0.022, 0.004], [2022.14, 0.034, 0.005], [2022.58, 0.001, 0.004], [2023.14, -0.078, 0.006], [2023.59, -0.057, 0.006], [2024.14, -0.118, 0.002]]
      - label: "WISE W1 (3.4 μm)"
        points: [[2010.14, -0.069, 0.008], [2010.63, -0.098, 0.008], [2014.15, 0.020, 0.005], [2014.64, 0.021, 0.009], [2015.14, 0.037, 0.004], [2015.62, 0.012, 0.006], [2016.14, -0.006, 0.004], [2016.60, 0.039, 0.003], [2017.14, 0.035, 0.004], [2017.60, 0.065, 0.005], [2018.14, 0.021, 0.004], [2018.59, -0.101, 0.004], [2019.14, -0.040, 0.004], [2019.58, 0.014, 0.005], [2020.14, -0.082, 0.004], [2020.59, -0.034, 0.004], [2021.14, -0.052, 0.004], [2021.59, -0.030, 0.005], [2022.14, 0.010, 0.004], [2022.58, -0.007, 0.006], [2023.14, -0.046, 0.005], [2023.59, -0.058, 0.004], [2024.14, -0.092, 0.003]]
      - label: "Gaia G, 20-day medians"
        points: [[2015.02, -0.005], [2015.05, -0.004], [2015.15, 0.006], [2015.26, -0.001], [2015.27, 0.001], [2015.51, -0.020], [2015.55, -0.001], [2015.65, -0.016], [2015.77, -0.001], [2016.04, -0.005], [2016.09, -0.011], [2016.18, -0.011], [2016.54, 0.003], [2016.60, 0.003], [2017.06, 0.001], [2017.13, 0.000], [2017.20, 0.008], [2017.56, 0.008], [2017.64, 0.010], [2017.71, 0.007], [2018.09, 0.009], [2018.23, 0.008], [2018.59, 0.007], [2018.68, 0.017], [2018.74, 0.004], [2019.21, 0.003], [2019.26, -0.004], [2019.63, -0.010], [2019.72, -0.004], [2019.77, -0.000]]
reproduce:
  command: "python findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/analyze.py"
  files:
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/analyze.py
      label: "Recomputes the numbers"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/target.json
      label: "Catalogue values of the star"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/unwise_epochs.csv
      label: "unWISE epoch brightness 2010-2020"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/positions.csv
      label: "Measured offsets of the extra and the varying infrared light"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/stars_2mass.csv
      label: "2MASS magnitudes of the star and the SPHEREx controls"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/radial_velocities.csv
      label: "Gaia DR4 radial velocities per transit"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/optical_nightly.csv
      label: "Gaia and ASAS-SN brightness"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/tess_2h.csv
      label: "TESS light curves (QLP), 2-hour medians"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-6009182309712770560-warm-dust-fast-star/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, unWISE time-domain catalogue, SPHEREx DR1 level 2 images, AllWISE, 2MASS, Gaia DR3 and DR4, ASAS-SN, TESS QLP light curves from MAST. Catalina data were left out, because their scatter follows small errors in the measured position."
credit:
  observed_by: "NASA WISE and NEOWISE, NASA SPHEREx, ESA Gaia and DPAC, NASA TESS, ASAS-SN, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, Gaia, TESS, ASAS-SN, 2MASS"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, Gaia DR3 and DR4, TESS sectors 12, 38, 65 and 103"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "ASAS-SN variable stars", "Marton et al. 2016 and 2019", "OpenAlex full text", "GitHub code search"]
  result: "No study of this star alone found. Marton et al. (2016) list it as a young star candidate from infrared colours, and Zhang et al. (2025, ApJS 281, 64) list it as a young star with irregular infrared variability. Gaia DR4 flags it as variable. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

In the infrared at 4.6 μm this star is about four times as bright as it should be, which points to a large amount of warm dust around it. The star is twice as large as the Sun and moves fast through the Galaxy. Both suggest an old star that has begun to expand, not a newborn one. Why it has so much warm dust is unknown.

## Introduction

Large amounts of warm dust are common around very young stars but rare around older ones. Possible sources there are collisions of planet-sized bodies ([Watt et al. 2021](https://arxiv.org/abs/2101.05106)) or, for a few giant stars, a swallowed companion ([Melis et al. 2009](https://arxiv.org/abs/0901.4360)). We found this star in a search of about 9.7 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We estimated the brightness of the bare star from Gaia G and the colours of the 200 most similar stars, because dust already contributes at 3.4 μm. NEOWISE exposures were averaged per half-yearly visit and compared with 25 control stars.

We measured SPHEREx DR1 images against 14 nearby stars and tied the spectrum of the bare star to wavelengths below 1.7 μm. There, neighbouring stars add about 21 % to the light in the SPHEREx aperture compared with 2MASS, so we also give the excess relative to the star alone.

## Results

**Star.** The distance of 861 ± 11 pc and a reddening E(B−V) of 0.16 give 2.7 solar luminosities and 2.1 solar radii, too large for a main-sequence star of 5,100 K. The radial velocity was constant within its errors in 23 Gaia transits.

**Dust.** None of the 2,000 most similar stars is as red in W1−W2 or W1−W3. SPHEREx shows an excess of 15 ± 5 % already near 2 μm. At 3.8–5 μm the mean excess is 241 %, or about 290 % of the star's own light. In a simple model with two temperatures, near 925 and 240 K, the dust emits about 14 % as much light as the star.

**Position.** The extra light is centred 0.09 ± 0.08 arcsec from the star at 4.6 μm and 0.08 ± 0.09 arcsec at 12 μm. The varying part lies 0.04 ± 0.08 arcsec from it.

**Changes.** W1 and W2 vary together (r = 0.94). The varying light has the colour of a blackbody near 1,165 K (1,020–1,410 K, 95 %). W2 was 0.14 mag brighter in 2010 than on average in 2014–2020; none of 160 control stars changed as much.

**Quiet star.** Gaia G scatters by 5 mmag, neighbouring stars by 2.5 mmag. TESS shows changes of at most about 2 % and no dips in four sectors.

## Discussion

An unrelated infrared source is very unlikely. We expect about 0.01 chance matches or fewer within 0.3 arcsec in the whole search.

The size alone would also fit a young star that is still contracting. But this star moves at 71 km/s against the local standard of rest, and young stars usually move slowly. A low-resolution Gaia spectrum shows no Hα emission, which strong gas accretion would produce. [Zhang et al. (2025)](https://iopscience.iop.org/article/10.3847/1538-4365/ae1e7e) list it as a young star, but the luminosity they adopt (about 13 Suns) does not agree with the Gaia distance. The Lupus star-forming clouds in the same direction are much closer to us. A young star thrown out of its birthplace is not fully excluded, because it was within 100 pc of the Galactic plane only about 6 million years ago.

If the star is evolved, it may resemble the giant TYC 4144 329 2 with its dust disk (Melis et al. 2009) or BP Piscium ([Zuckerman et al. 2008](https://arxiv.org/abs/0802.0226)). A recent collision of planets is another explanation.

A high-resolution spectrum with surface gravity, lithium and Hα could decide between these cases.
