---
id: gaia-dr3-5998117099570465152-recurrent-infrared-outbursts
name: "Gaia DR3 5998117099570465152"
short_description: "K-type star with four infrared outbursts since 2010, up to one magnitude, but nearly steady visible light"
claim: "Between 3.4 and 4.6 μm the K-type star Gaia DR3 5998117099570465152 has gone through at least four bright phases since 2010, three of them by about one magnitude at 4.6 μm. Its visible light changed far less, with a scatter of about 3 % in Gaia. It is a candidate for repeatedly renewed hot dust close to the star."
claim_type: candidate
kind: infrared-variability candidate
uat:
  - Debris disks
  - Circumstellar dust
  - Infrared excess
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 240.31510
  dec_deg: -38.15069
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 5998117099570465152"
  - "AllWISE J160115.63-380902.5"
summary_rows:
  - label: Star
    value: "G 15.10, about 800 pc, about 5100 K"
    dim: "Gaia; temperature from the TESS Input Catalog"
  - label: W2 variability, 2014–2024
    value: "390 mmag (range 1.09 mag)"
    dim: "highest of 25 control stars 21 mmag"
  - label: W2 excess over the bare star
    value: "37 % (quietest visit) to 270 % (brightest)"
    dim: "bare star from Gaia G and the colours of similar stars"
  - label: Colour of the varying light
    value: "1,680 K (1,480–1,865 K, 95 %)"
    dim: "blackbody through the W1 and W2 changes, r = 0.99"
  - label: Visible light in bright infrared phases
    value: "21 mmag fainter"
    dim: "Gaia G, 61 transits; 2 % of time-shifted assignments reach this"
  - label: Brightness against the bare star, 2010
    value: "29 times (W3), 220 times (W4)"
    dim: "AllWISE, during a fading bright phase"
viewer_data:
  plot:
    mode: timeseries
    title: "Infrared and visible brightness, 2010-2024"
    x_label: "Year"
    y_label: "Magnitude (Gaia G shifted by -3)"
    invert_y: true
    series:
      - label: "WISE W2 (4.6 μm)"
        points: [[2010.15, 11.472, 0.024], [2010.65, 11.693, 0.024], [2014.16, 11.975, 0.028], [2014.65, 12.217, 0.026], [2015.15, 12.208, 0.011], [2015.63, 11.268, 0.005], [2016.15, 11.285, 0.012], [2016.62, 11.886, 0.014], [2017.15, 12.095, 0.004], [2017.61, 12.161, 0.006], [2018.15, 12.258, 0.022], [2018.60, 12.332, 0.027], [2019.15, 11.465, 0.020], [2019.59, 11.419, 0.011], [2020.15, 11.318, 0.007], [2020.60, 11.575, 0.012], [2021.15, 12.029, 0.013], [2021.60, 12.260, 0.029], [2022.15, 12.225, 0.014], [2022.59, 12.077, 0.035], [2023.15, 11.523, 0.013], [2023.60, 11.256, 0.011], [2024.15, 11.485, 0.014]]
      - label: "WISE W1 (3.4 μm)"
        points: [[2010.15, 11.820, 0.022], [2010.65, 11.872, 0.022], [2014.16, 12.174, 0.013], [2014.65, 12.319, 0.012], [2015.15, 12.330, 0.011], [2015.63, 11.557, 0.006], [2016.15, 11.637, 0.012], [2016.62, 12.114, 0.010], [2017.15, 12.289, 0.010], [2017.61, 12.298, 0.007], [2018.15, 12.394, 0.008], [2018.60, 12.415, 0.010], [2019.15, 11.718, 0.005], [2019.59, 11.701, 0.005], [2020.15, 11.710, 0.008], [2020.60, 11.826, 0.009], [2021.15, 12.258, 0.008], [2021.60, 12.401, 0.010], [2022.15, 12.355, 0.009], [2022.59, 12.299, 0.007], [2023.15, 11.750, 0.008], [2023.60, 11.535, 0.006], [2024.15, 11.832, 0.009]]
      - label: "Gaia G minus 3"
        points: [[2014.68, 12.086], [2015.03, 12.106], [2015.15, 12.089], [2015.25, 12.119], [2015.28, 12.111], [2015.52, 12.130], [2015.54, 12.142], [2015.65, 12.106], [2015.78, 12.141], [2016.06, 12.110], [2016.18, 12.148], [2016.54, 12.046], [2016.59, 12.026], [2017.07, 12.071], [2017.12, 12.084], [2017.20, 12.117], [2017.57, 12.119], [2017.71, 12.072], [2018.09, 12.093], [2018.23, 12.092], [2018.60, 12.131], [2018.68, 12.078], [2018.74, 12.083], [2019.12, 12.133], [2019.20, 12.092], [2019.26, 12.120], [2019.63, 12.119], [2019.72, 12.118], [2019.77, 12.105]]
reproduce:
  command: "python findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/analyze.py"
  files:
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/analyze.py
      label: "Recomputes the brightness numbers"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/target.json
      label: "Catalogue magnitudes of the star"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/wise_2010.csv
      label: "The two WISE visits of 2010 on the NEOWISE scale"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/optical_nightly.csv
      label: "Gaia, ASAS-SN and Catalina brightness"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/tess_2h.csv
      label: "TESS light curve from full-frame cutouts, 2-hour medians"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-5998117099570465152-recurrent-infrared-outbursts/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, unWISE time-domain catalogue, Gaia DR4 epoch photometry, ASAS-SN, Catalina Surveys DR2, TESS full-frame cutouts from MAST, SPHEREx DR1 level 2 images, AllWISE, 2MASS"
credit:
  observed_by: "NASA WISE and NEOWISE, ESA Gaia and DPAC, NASA SPHEREx, NASA TESS, ASAS-SN, Catalina Sky Survey, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "AllWISE, NEOWISE, Gaia, SPHEREx, TESS, ASAS-SN, Catalina, 2MASS"
  release: "AllWISE, NEOWISE 2014–2024, Gaia DR3 and DR4, SPHEREx DR1, TESS sectors 12, 65 and 103, Catalina Surveys DR2"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "ATLAS variable stars (Heinze et al. 2018)", "ASAS-SN variable stars", "Marton et al. 2016 and 2019", "OpenAlex full text", "GitHub code search", "Skydex"]
  result: "No report of the infrared variability found. Marton et al. (2016, 2019) list the star automatically as a young star candidate from its colours. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

Every few years this star becomes two to three times brighter in infrared light for a year or more, and then fades again. In visible light it hardly changes. Something close to the star seems to be producing hot dust again and again, or an existing cloud of dust is lit up in changing ways.

## Introduction

Some stars with warm dust brighten in the infrared within months, probably after collisions between small bodies. We found this star in a search of about 9.7 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We averaged the NEOWISE exposures of each half-yearly visit and compared them with 25 equally bright control stars. The two WISE visits of 2010 come from the unWISE time-domain catalogue, shifted to the NEOWISE scale. The brightness of the bare star comes from Gaia G and the colours of the 200 most similar stars. For visible light we used Gaia DR4 epoch photometry, ASAS-SN, Catalina and TESS.

## Results

**Bright phases.** W1 and W2 rose together, by 0.7–0.8 and about one magnitude, in 2015–2016, 2019–2020 and 2023–2024. In 2010 the star was already bright and fading. WISE did not observe the star between August 2010 and February 2014. A regular period of 3.8 years, which the later phases suggest, would have put 2010 into a quiet phase, so the outbursts are not strictly periodic.

**Hot light.** The varying light has the colour of a 1,680 K blackbody (1,480–1,865 K, 95 %). That is close to the temperature at which silicate dust evaporates (about 1,500 K), so hot gas may contribute. Its position agrees with the star to 0.04 ± 0.04 arcsec, which is about 30 au at this distance.

**Cooler dust.** In 2010 the star was 29 times brighter at 12 μm and 220 times brighter at 22 μm than the bare star, which requires additional dust near 220 K. A galaxy 10 arcsec away may contribute to the 22 μm light.

**Quiet star.** Gaia G scatters by 30 mmag. The star was 21 mmag fainter, not brighter, during bright infrared phases. TESS shows no deep dips in three sectors.

**Latest state.** SPHEREx images from August 2025 to March 2026 show an excess of only about 10 % at 3.8–5 μm, which is not significant (highest control star 14 %). A galaxy 10 arcsec away lies inside the SPHEREx aperture and could cause all of it. The star was therefore in a quiet phase at that time. The Hα index from the low-resolution Gaia spectra is slightly low. Only 1.4 % of 487 comparison stars are this low, which may hint at weak emission.

## Discussion

An unrelated infrared source behind the star is very unlikely, because the varying light sits on the star within 0.12 arcsec (95 %). We expect fewer than about 0.03 such chance matches in the whole search.

Three explanations remain. Collisions close to the star could release hot dust that disappears within one or two years. A young disk of gas and dust could change the height of its hot inner edge. A hidden companion could have outbursts of its own. The high temperature fits the inner edge of a young disk well, but the star belongs to no known young group and has no published spectrum. It lies in the direction of the Lupus clouds, far behind them.

A spectrum with Hα and lithium would show whether the star is young. New infrared observations, for example the next SPHEREx visit in early 2027, could catch the start of another bright phase.
