---
id: gaia-dr3-6900334216267177600-dimming-dusty-star
name: "Gaia DR3 6900334216267177600"
short_description: "Sun-like star with very bright warm dust, whose own light fades and recovers irregularly"
claim: "The G-type star Gaia DR3 6900334216267177600 is a candidate for a massive warm dust disk. It is 2.2–2.7 times brighter at 4.6 μm and more than 10 times brighter at 12 μm than the bare star, and it varies irregularly both in the infrared (0.49 mag in W2, 2014–2024) and in visible light (about 0.4 mag, 5–95 % range, 2005–2022). The star tends to be fainter when the dust is brighter."
claim_type: candidate
kind: infrared-excess candidate
uat:
  - Debris disks
  - Circumstellar dust
  - Infrared excess
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-23"
viewer: data-plot
coords:
  ra_deg: 311.621146
  dec_deg: -11.775520
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 6900334216267177600"
  - "AllWISE J204629.07-114631.9"
  - "2MASS J20462906-1146320"
  - "TIC 51631612"
  - "ASASSN-V J204629.07-114632.0"
summary_rows:
  - label: Star
    value: "G 13.88, 767 pc, about 6000 K"
    dim: "Gaia"
  - label: Brightness against the bare star, 2010
    value: "2.2–2.7 times (W2), 10–12 times (W3)"
    dim: "AllWISE; bare star estimated from K or G"
  - label: Infrared range, 2014–2024
    value: "0.34 mag (W1), 0.49 mag (W2)"
    dim: "scatter 0.145 mag in W2, noisiest of 24 control stars 0.022"
  - label: Visible range, 2012–2018
    value: "V 13.83–14.28 (5–95 %)"
    dim: "ASAS-SN, 317 nights, typical error 0.024 mag"
  - label: Visible range, 2005–2015
    value: "V 13.56–14.07"
    dim: "Catalina, 105 nights, its V scale is 0.25 mag brighter than ASAS-SN"
  - label: Visible against 4.6 μm brightness
    value: "r = −0.76 to −0.87"
    dim: "11–15 epochs, depending on the averaging window; five separate spells"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "196 %"
    dim: "2025/26, highest of 13 control stars 3 %"
  - label: Fractional luminosity
    value: "about 0.07–0.09"
    dim: "two blackbodies, poor fit, data from different years"
viewer_data:
  plot:
    mode: timeseries
    title: "Infrared and visible brightness, 2004-2024"
    x_label: "Year"
    y_label: "Magnitude relative to the mean"
    invert_y: true
    y_ref: 0
    series:
      - label: "WISE W2 (4.6 μm), 2010 and 2014–2024"
        points: [[2010.60, 0.224], [2014.34, -0.202, 0.019], [2014.84, -0.094, 0.004], [2015.33, -0.112, 0.009], [2015.82, -0.101, 0.007], [2016.33, -0.102, 0.008], [2016.80, 0.212, 0.010], [2017.33, 0.260, 0.008], [2017.79, 0.110, 0.007], [2018.33, -0.043, 0.008], [2018.78, -0.170, 0.007], [2019.33, -0.109, 0.005], [2019.78, -0.061, 0.004], [2020.33, 0.073, 0.007], [2020.78, -0.010, 0.014], [2021.33, -0.089, 0.008], [2021.77, -0.231, 0.007], [2022.33, -0.011, 0.006], [2022.78, 0.137, 0.010], [2023.33, 0.132, 0.011], [2023.78, 0.174, 0.007], [2024.32, 0.238, 0.008]]
      - label: "Visible light, 20-day means (Catalina, ASAS-SN, ZTF)"
        points: [[2005.43, -0.203], [2005.49, -0.153], [2005.53, -0.166], [2005.68, -0.220], [2005.71, -0.193], [2005.77, -0.235], [2005.83, -0.225], [2005.89, -0.202], [2005.91, -0.203], [2006.41, 0.128], [2006.46, 0.058], [2006.66, 0.033], [2006.70, -0.026], [2006.80, -0.037], [2006.87, -0.073], [2006.90, -0.138], [2007.36, -0.000], [2007.39, -0.014], [2007.44, -0.011], [2007.68, -0.095], [2007.76, -0.012], [2007.78, -0.090], [2007.92, -0.053], [2008.36, -0.082], [2008.43, 0.102], [2008.68, 0.133], [2008.72, 0.128], [2008.83, 0.270], [2008.89, -0.020], [2009.40, 0.082], [2009.45, 0.263], [2009.52, 0.256], [2009.59, 0.134], [2009.66, 0.060], [2009.69, 0.178], [2009.81, -0.001], [2009.90, -0.102], [2010.38, -0.183], [2010.43, -0.140], [2010.46, -0.123], [2010.70, -0.155], [2010.78, -0.231], [2010.87, -0.147], [2011.35, -0.195], [2011.41, -0.175], [2011.47, -0.162], [2011.50, -0.214], [2011.71, -0.180], [2011.79, -0.153], [2011.87, -0.154], [2012.32, -0.044], [2012.37, -0.089], [2012.46, -0.095], [2012.54, -0.048], [2012.61, 0.121], [2012.65, -0.044], [2012.71, -0.003], [2012.76, 0.057], [2012.84, 0.119], [2012.89, -0.013], [2013.38, -0.014], [2013.43, 0.031], [2013.48, 0.060], [2013.54, 0.029], [2013.60, 0.112], [2013.66, 0.011], [2013.69, 0.104], [2013.76, 0.057], [2013.82, 0.028], [2013.87, 0.033], [2014.28, 0.132], [2014.33, 0.127], [2014.37, 0.032], [2014.42, 0.109], [2014.48, 0.030], [2014.53, 0.076], [2014.57, 0.244], [2014.63, 0.155], [2014.70, 0.092], [2014.74, 0.078], [2014.78, 0.153], [2014.86, 0.007], [2014.90, 0.067], [2015.40, 0.031], [2015.46, 0.108], [2015.51, 0.016], [2015.56, 0.122], [2015.60, 0.042], [2015.68, 0.092], [2015.73, 0.242], [2015.78, 0.142], [2015.84, 0.114], [2015.88, 0.008], [2015.93, 0.023], [2016.22, 0.169], [2016.28, 0.093], [2016.33, 0.071], [2016.38, 0.095], [2016.44, 0.080], [2016.50, 0.012], [2016.55, 0.072], [2016.60, -0.015], [2016.66, -0.027], [2016.72, -0.022], [2016.77, -0.058], [2016.83, -0.019], [2016.87, -0.050], [2017.21, -0.140], [2017.26, -0.144], [2017.33, -0.054], [2017.38, -0.184], [2017.42, -0.175], [2017.49, -0.198], [2017.54, -0.130], [2017.60, -0.187], [2017.64, -0.185], [2017.70, -0.193], [2017.76, -0.179], [2017.79, -0.057], [2017.87, -0.023], [2018.21, 0.053], [2018.23, 0.153], [2018.30, 0.178], [2018.35, -0.009], [2018.42, 0.099], [2018.47, 0.156], [2018.53, 0.200], [2018.56, 0.193], [2018.62, 0.105], [2018.69, 0.171], [2018.75, 0.168], [2018.80, 0.184], [2018.85, 0.296], [2020.66, 0.009], [2020.72, -0.094], [2020.78, -0.038], [2020.82, -0.008], [2020.87, -0.076], [2020.95, -0.090], [2021.59, 0.278], [2021.65, 0.138], [2022.46, -0.167], [2022.55, -0.097], [2022.58, -0.087], [2022.64, -0.170], [2022.67, -0.148], [2022.74, -0.207]]
      - label: "Visible light, CTIO 0.9 m"
        points: [[2004.60, 0.030], [2004.60, -0.069], [2004.60, -0.093], [2004.61, -0.063], [2004.74, -0.104], [2005.41, -0.195], [2005.64, -0.198], [2006.37, 0.114], [2006.53, 0.080], [2006.62, 0.135], [2007.44, -0.021], [2008.71, 0.238], [2009.32, 0.154], [2009.57, 0.091], [2009.75, -0.074], [2010.58, -0.144], [2010.73, -0.190]]
      - label: "Faintest of 24 control stars (W2)"
        points: [[2014.34, 0.056], [2014.84, 0.014], [2015.33, 0.020], [2015.82, 0.033], [2016.33, 0.062], [2016.80, 0.034], [2017.33, 0.037], [2017.79, 0.023], [2018.33, 0.024], [2018.78, 0.030], [2019.33, 0.027], [2019.78, 0.028], [2020.33, 0.031], [2020.78, 0.025], [2021.33, 0.026], [2021.77, 0.036], [2022.33, 0.034], [2022.78, 0.039], [2023.33, 0.021], [2023.78, 0.029], [2024.32, 0.027]]
      - label: "Brightest of 24 control stars (W2)"
        points: [[2014.34, -0.034], [2014.84, -0.042], [2015.33, -0.029], [2015.82, -0.018], [2016.33, -0.062], [2016.80, -0.027], [2017.33, -0.034], [2017.79, -0.023], [2018.33, -0.019], [2018.78, -0.025], [2019.33, -0.020], [2019.78, -0.025], [2020.33, -0.036], [2020.78, -0.023], [2021.33, -0.019], [2021.77, -0.024], [2022.33, -0.022], [2022.78, -0.014], [2023.33, -0.030], [2023.78, -0.028], [2024.32, -0.019]]
reproduce:
  command: "python findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/analyze.py"
  files:
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/analyze.py
      label: "Recomputes the brightness numbers"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/target.json
      label: "Catalogue magnitudes of the star"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/neowise_visits.csv
      label: "NEOWISE visit means of the star and 24 controls"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/optical_photometry.csv
      label: "ASAS-SN V and ZTF g, r photometry"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/catalina_nightly.csv
      label: "Catalina V nightly medians of the star and 23 controls"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/ctio_photometry.csv
      label: "CTIO 0.9 m R photometry of the star and 9 field stars"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/zero_point_stars.csv
      label: "Field stars that tie ZTF to the Catalina scale"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/allwise_controls.csv
      label: "AllWISE magnitudes of the 24 NEOWISE controls"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
    - path: findings/code/gaia-dr3-6900334216267177600-dimming-dusty-star/position_offsets.csv
      label: "AllWISE minus Gaia positions of 168 stars"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, ASAS-SN variable star pages, ZTF through the SNAD viewer, Catalina Surveys DR2, CTIO 0.9 m raw images from the NOIRLab Astro Data Archive, Pan-STARRS DR2, AllWISE, 2MASS, Gaia"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, ASAS-SN, ZTF, Catalina Sky Survey, CTIO 0.9 m (SMARTS, CTIOPI parallax program), Pan-STARRS, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik (infrared excess); ASAS-SN and ATLAS (visible variability)"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, ASAS-SN, ZTF, Catalina, CTIO 0.9 m, Pan-STARRS, 2MASS, Gaia"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, Catalina Surveys DR2, Pan-STARRS DR2, Gaia DR3 and DR4"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-24"
  sources: ["VizieR J/AJ/156/241, J/ApJS/213/9, J/MNRAS/469/3688, J/ApJS/249/18, J/ApJ/910/27, J/ApJS/225/15, J/ApJS/212/10, J/AJ/153/165, J/AJ/150/95, J/AJ/167/275, J/MNRAS/433/2334", "Marton et al. 2016 and 2019", "VSX", "OpenAlex", "GitHub code search", "Skydex"]
  result: "No earlier report of the infrared excess found. The visible variability was already known: ASAS-SN lists the star as a variable without a period, ATLAS (Heinze et al. 2018) as a candidate irregular variable, and VSX as a young stellar object. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

This Sun-like star glows far too brightly in infrared light, which points to a lot of warm dust close to it. The star itself has faded and recovered irregularly since at least 2006, and the dust tends to glow brighter while the star is faint, perhaps because dust clouds pass in front of it.

## Introduction

A few Sun-like stars, such as RZ Piscium, combine strong warm dust emission with irregular fading. We found this star in a search of about 3.0 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We compared the AllWISE brightness with the 200 stars most similar in colour and absolute magnitude. We averaged the NEOWISE exposures of each half-yearly visit against 24 equally bright control stars, measured SPHEREx DR1 images against 14 nearby stars, and used the public ASAS-SN and ZTF light curves. We extended the visible record back to 2004 with Catalina (23 control stars, typical scatter 0.007 mag, two also vary) and 64 archival CTIO 0.9 m images (nine field stars).

## Results

None of the 2,000 most similar stars is as red in W1−W2 or W1−W3. SPHEREx confirms the excess in 2025/26: it starts near 2.7 μm and reaches 249 % of the starlight at 4.9 μm. W1 and W2 vary together, and the varying light has the colour of a 955 K blackbody (900–1015 K, 95 %), much cooler than the star. In V the star changed by up to 0.28 mag within three days. The older data show similar fadings in 2006 and 2008–2009, and Catalina and CTIO agree (r = 0.95, four pairs within five days).

The star is fainter when W2 is brighter: r = −0.76 to −0.87 for averaging windows of 10 to 80 days, and −0.78 to −0.88 without the episode of 2016–2017. The dust emits about 1.5 times as much at 4.6 μm in faint spells as in bright ones. Two unrelated, slowly varying curves reach such a correlation in 0.3–3 % of simulations.

## Discussion

Dust released in bursts could explain the link, because it glows and also blocks starlight, but only five separate bright or faint spells support it. The CTIO images lack a flat-field correction, and the star lies near their edge.

A dusty galaxy behind the star is unlikely. AllWISE and Gaia positions agree to 0.03 arcsec, so a blended source would have to lie within about 0.6 arcsec. At most one of about 450 AllWISE sources of similar W3 brightness in 13.6 square degrees fits the excess, which limits chance matches within 0.6 arcsec in the whole search to fewer than 0.1 (95 %). In the sharper unWISE images, calibrated on 75 ordinary stars of similar signal-to-noise, the 12 μm light is centred 0.4 arcsec from the star; 13–20 % of those stars show an offset at least as large.

The age is open. We found no co-moving group and no Ca II emission in the Gaia DR4 activity index, but there is no published spectrum, so this could also be a late remnant of a young disk. An optical spectrum with Hα and lithium would separate the two cases.

## Corrections

- 2026-12-24: Added visible light curves from Catalina (2005–2015) and CTIO (2004–2010). The first version called the link between visible and infrared light only a hint, because it rested mostly on one episode (r = −0.80 with nine visits, −0.43 without 2016–2017). With 11–15 epochs it no longer depends on that episode. Also added the ATLAS variable star listing, which the first check had missed.
- 2026-12-25: Remeasured the position of the 12 μm light in unWISE images (Lang 2014). The earlier value (1.5 arcsec, 2.5 % by chance) came from smoothed AllWISE images and included a shift of about 0.6 arcsec that affects the whole image. The size of the excess is unchanged.
