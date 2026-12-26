---
id: gaia-dr3-1542771017438944768-deep-irregular-dips
name: "Gaia DR3 1542771017438944768"
short_description: "Sun-like star far above the Milky Way's disk, dimmed again and again for at least 20 years by coarse dust"
claim: "The G/K-type star Gaia DR3 1542771017438944768 is a candidate for a luminous warm dust disk whose material repeatedly passes in front of the star. It has dimmed irregularly since at least 2005, by up to about 70 % in TESS, and is about 25 times brighter at 12 μm than the bare star."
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
  ra_deg: 190.49956
  dec_deg: 46.01224
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 1542771017438944768"
  - "AllWISE J124159.89+460044.0"
  - "2MASS J12415989+4600440"
  - "TIC 115919920"
  - "ASASSN-V J124159.89+460044.1"
summary_rows:
  - label: Star
    value: "G 14.59, 609 pc, about 5400 K"
    dim: "Gaia; about 590 pc above the Galactic plane"
  - label: Visible light, 2018–2025
    value: "r 14.57–15.64 (5–95 %), g 15.03–16.35"
    dim: "ZTF, 505 and 594 nights"
  - label: Deepest dip in TESS
    value: "73 %"
    dim: "sector 49 (2022), 2-hour medians, against the bright level of the sector"
  - label: Dimming ratio g/r and r/i
    value: "1.19 ± 0.02 and 1.11 ± 0.02"
    dim: "ordinary interstellar dust: about 1.40 and 1.35"
  - label: Recurrence
    value: "14.43 days"
    dim: "ZTF g, r and i; ASAS-SN shows half of it, 7.21 days"
  - label: Brightness against the bare star, 2010
    value: "2.4–2.9 times (W2), 23–27 times (W3)"
    dim: "AllWISE; bare star estimated from K, J or Gaia G"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "about 140 %"
    dim: "June to December 2025, highest of 14 control stars 4 %"
  - label: Fractional luminosity
    value: "0.08–0.15 (model-dependent)"
    dim: "two blackbodies near 1100 and 340 K; SPHEREx with W3 and W4, or WISE 2010 alone"
viewer_data:
  plot:
    mode: timeseries
    title: "Visible and infrared brightness, 2005-2025"
    x_label: "Year"
    y_label: "Magnitudes below the bright level (visible) or relative to the mean (W2)"
    invert_y: true
    y_ref: 0
    series:
      - label: "Catalina, unfiltered, 20-day means"
        points: [[2005.44, 0.065], [2005.94, 0.083], [2006.09, -0.008], [2006.17, -0.068], [2006.36, 0.018], [2006.41, 0.259], [2006.45, 0.024], [2007.10, -0.117], [2007.15, 0.086], [2007.20, 0.223], [2007.28, 0.158], [2007.40, 0.290], [2007.47, 0.146], [2008.13, 0.323], [2008.92, 0.144], [2009.08, 0.054], [2009.16, 0.491], [2009.22, 0.113], [2009.31, 0.213], [2009.38, 0.504], [2009.47, 0.025], [2010.21, 0.192], [2010.25, 0.370], [2010.35, 0.187], [2010.42, 0.056], [2011.19, 0.161], [2011.24, 0.139], [2011.32, 0.017], [2011.34, 0.140], [2012.01, 0.258], [2012.08, 0.371], [2012.23, 0.729], [2012.30, 0.780], [2013.04, 0.734], [2013.22, 0.899], [2013.29, 0.676], [2013.34, 0.664], [2013.44, 0.683], [2014.00, 0.443], [2014.19, 0.192], [2014.25, 0.379], [2014.32, 0.283], [2014.34, 0.412], [2014.42, 0.256], [2015.05, 0.352], [2015.10, 0.100], [2015.20, 0.161], [2015.22, 0.313], [2015.28, 0.207], [2015.34, 0.345], [2015.40, 0.306], [2015.92, 0.206], [2016.11, 0.222], [2016.16, 0.201], [2016.20, 0.570], [2016.27, 0.060], [2016.32, 0.279]]
      - label: "ASAS-SN V, 20-day means"
        points: [[2013.93, 0.707], [2013.97, 0.581], [2014.05, 0.580], [2014.08, 0.747], [2014.20, 0.399], [2014.31, 0.152], [2014.35, 0.421], [2014.42, 0.339], [2014.46, 0.416], [2014.93, 0.415], [2014.95, 0.229], [2015.03, 0.224], [2015.07, 0.412], [2015.13, 0.447], [2015.20, 0.114], [2015.23, 0.336], [2015.29, 0.210], [2015.35, -0.035], [2015.40, 0.281], [2015.47, 0.328], [2015.50, 0.172], [2015.90, 0.082], [2015.95, 0.331], [2016.01, 0.226], [2016.06, 0.247], [2016.11, 0.228], [2016.16, 0.238], [2016.22, 0.316], [2016.27, 0.257], [2016.33, 0.226], [2016.39, 0.184], [2016.44, 0.069], [2016.50, 0.340], [2016.88, 0.179], [2016.93, 0.838], [2016.99, 0.307], [2017.05, 0.179], [2017.10, 0.201], [2017.17, 0.368], [2017.20, 0.508], [2017.26, 0.431], [2017.34, 0.394], [2017.37, 0.693], [2017.43, 0.364], [2017.49, 0.011], [2017.51, 0.158], [2017.89, 0.346], [2017.99, 0.406], [2018.00, 0.384], [2018.12, 0.313], [2018.20, 0.494], [2018.29, 0.434], [2018.37, 0.514], [2018.41, 0.500], [2018.46, 0.543], [2018.50, 0.386], [2018.86, 0.656], [2018.90, 0.815]]
      - label: "ZTF r, 20-day means"
        points: [[2018.22, -0.039], [2018.27, 0.014], [2018.30, 0.200], [2018.36, 0.136], [2018.42, 0.132], [2018.46, 0.252], [2018.52, 0.143], [2018.58, 0.239], [2018.67, 0.388], [2018.85, 0.321], [2018.90, 0.439], [2018.96, 0.417], [2019.01, 0.510], [2019.06, 0.379], [2019.13, 0.203], [2019.18, 0.440], [2019.23, 0.388], [2019.29, 0.408], [2019.34, 0.570], [2019.41, 0.523], [2019.45, 0.548], [2019.51, 0.550], [2019.55, 0.462], [2019.66, 0.406], [2019.84, 0.687], [2019.88, 0.810], [2019.95, 0.943], [2020.02, 0.693], [2020.06, 0.801], [2020.11, 0.588], [2020.16, 0.639], [2020.24, 0.465], [2020.28, 0.435], [2020.33, 0.675], [2020.39, 0.696], [2020.45, 0.600], [2020.50, 0.648], [2020.54, 0.546], [2020.60, 0.842], [2020.66, 0.630], [2020.84, 0.409], [2020.88, 0.744], [2020.93, 0.547], [2020.99, 0.344], [2021.03, 0.771], [2021.10, 0.676], [2021.15, 0.615], [2021.21, 0.779], [2021.26, 0.578], [2021.32, 0.714], [2021.37, 0.709], [2021.43, 0.538], [2021.48, 0.602], [2021.52, 0.512], [2021.59, 0.675], [2021.66, 0.634], [2021.68, 0.492], [2021.87, 0.350], [2021.92, 0.286], [2022.14, 0.646], [2022.27, 0.277], [2022.29, 0.450], [2022.36, 0.456], [2022.44, 0.318], [2022.53, 0.043], [2022.61, 0.154], [2022.67, 0.284], [2022.87, 0.047], [2022.89, -0.016], [2022.98, 0.002], [2023.03, 0.022], [2023.06, 0.049], [2023.12, 0.122], [2023.24, 0.714], [2023.42, -0.115], [2023.48, -0.051], [2023.67, -0.035], [2023.85, -0.227], [2023.94, 0.174], [2025.03, -0.001], [2025.38, 0.084], [2025.45, -0.024], [2025.47, 0.085]]
      - label: "WISE W2 (4.6 μm)"
        points: [[2014.42, -0.041, 0.011], [2014.94, -0.036, 0.004], [2015.41, -0.007, 0.012], [2015.94, -0.040, 0.012], [2016.39, -0.094, 0.011], [2016.93, -0.019, 0.015], [2017.38, 0.007, 0.019], [2017.93, 0.025, 0.014], [2018.37, -0.011, 0.017], [2018.94, 0.022, 0.011], [2019.37, 0.043, 0.015], [2019.93, -0.052, 0.011], [2020.37, 0.082, 0.009], [2020.94, 0.071, 0.008], [2021.36, 0.012, 0.014], [2021.94, 0.058, 0.017], [2022.37, 0.023, 0.016], [2022.93, 0.000, 0.018], [2023.37, 0.020, 0.021], [2023.94, -0.051, 0.010], [2024.36, -0.011, 0.011]]
reproduce:
  command: "python findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/analyze.py"
  files:
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/analyze.py
      label: "Recomputes the numbers"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/target.json
      label: "Catalogue magnitudes of the star"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/optical_nightly.csv
      label: "Nightly medians from Catalina, ASAS-SN and ZTF"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/tess_2h.csv
      label: "TESS light curve from full-frame cutouts, 2-hour medians"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-1542771017438944768-deep-irregular-dips/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "ZTF through the SNAD viewer, ASAS-SN variable star pages, Catalina Surveys DR2, TESS full-frame cutouts from MAST, NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, AllWISE, 2MASS, Gaia"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, NASA TESS, ZTF, ASAS-SN, Catalina Sky Survey, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik (infrared excess); ASAS-SN and ATLAS (visible variability)"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, TESS, ZTF, ASAS-SN, Catalina, 2MASS, Gaia"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, TESS sectors 22, 49 and 76, Catalina Surveys DR2, Gaia DR3 and DR4"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "ATLAS variable stars (Heinze et al. 2018)", "Marton et al. 2016 and 2019", "Gaia Science Alerts", "OpenAlex full text", "GitHub code search", "Skydex"]
  result: "Warm dust colours were noted before: Tisserand et al. (2020) list the star as a candidate R Coronae Borealis star, selected by its infrared colours, and Karambelkar et al. (2024) classify its J-band light curve. No study of the dust as a disk around a dwarf star was found. The visible variability was known: ATLAS lists the star as an irregular variable, and VSX, following ASAS-SN, as a possible dwarf nova. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

Something keeps blocking the light of this Sun-like star, sometimes most of it for up to 18 hours. The star also glows far too brightly in infrared light, which points to warm dust close to it. The likely explanation is a dusty disk whose material repeatedly passes in front of the star.

## Introduction

A few stars, such as RZ Piscium ([de Wit et al. 2013](https://arxiv.org/abs/1303.4138)), combine strong warm dust emission with irregular dimming. We found this star in a search of about 6.8 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We compared the AllWISE brightness with the 200 stars most similar in colour and absolute magnitude. We measured SPHEREx DR1 images against 14 nearby stars and NEOWISE visits against 25 control stars. For visible light we used nightly medians from Catalina, ASAS-SN and ZTF, and TESS full-frame cutouts (3 × 3 pixels) from three sectors.

## Results

**Dimming.** The star faded in every survey since 2005. It was faintest on average in 2020 and 2021 and has been brighter since 2023. In each of three TESS sectors it spent at least 78 % of the time more than 10 % below its bright level.

**Coarse dust.** The dips are redder than grey but less red than ordinary interstellar dust would make them, so the grains in front of the star are probably larger.

**Recurrence.** Part of the variation, roughly 10–20 % of the scatter, repeats every 14.43 days in all three ZTF filters. ASAS-SN shows half that period in older data. Dust on such an orbit would be about 0.11 au from the star and near 690 K. The rotation of the star could also set this period.

**Warm dust.** None of the 2,000 most similar stars is as red in W1−W2 or W1−W3. SPHEREx shows the excess clearly from 2.7 μm onwards (30 %), with a hint at 2 μm (7 ± 4 %). At 4.6 μm the extra light is centred 0.02 ± 0.08 arcsec from the star.

## Discussion

The dips and the infrared light together point to dust at the star itself. The infrared data alone would leave room for a galaxy behind it: we expect about 0.1 such chance matches within 0.3 arcsec in the whole search. A faint galaxy 6 arcsec away adds some 12 μm light, up to about 15 %.

NEOWISE varies more at 3.4 μm (55 mmag) than at 4.6 μm (38 mmag). The infrared variation therefore looks like dimmed starlight, not like changing dust emission.

VSX lists the star as a possible dwarf nova. The star shows dips but no outbursts above its bright level. This, the parallax and the infrared excess do not fit that class.

The age is open. The star is about 590 pc above the Galactic plane. In a simple model of the Milky Way it was last inside the gas layer 23–37 million years ago, so it is either older than typical young disk stars or was ejected when young. There is no published spectrum. Lithium and Hα would separate the two cases.
