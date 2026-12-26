---
id: gaia-dr3-1848805991537033728-strongly-variable-warm-dust
name: "Gaia DR3 1848805991537033728"
short_description: "Probably evolved star with much warm dust that changes strongly while the star itself stays almost steady"
claim: "The star Gaia DR3 1848805991537033728, about 1030 pc away, is a candidate for a warm dust disk that emits about 10 % as much light as the star itself. The dust light at 4.6 μm more than doubled between 2020 and 2022, while the star stayed steady within a few percent."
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
  ra_deg: 323.02237
  dec_deg: 27.85046
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 1848805991537033728"
  - "AllWISE J213205.36+275101.7"
  - "2MASS J21320536+2751016"
  - "TIC 15454567"
summary_rows:
  - label: Star
    value: "G 13.76, about 1030 pc, about 5290 K"
    dim: "Gaia DR4 parallax; temperature from the TESS Input Catalog"
  - label: Luminosity and radius
    value: "about 3.3 and 2.2 times the Sun"
    dim: "from Gaia G, corrected for reddening E(B−V) = 0.10"
  - label: Brightness against the bare star, 2010
    value: "2.8 times (W2), 25 times (W3)"
    dim: "AllWISE; bare star estimated from Gaia G"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "136–179 %"
    dim: "May to November 2025, two calibrations; highest of 14 control stars 8 %"
  - label: Fractional luminosity
    value: "about 0.10 (0.09–0.13)"
    dim: "model with two blackbodies near 1100 and 320 K, WISE 2010"
  - label: Dust light at 4.6 μm
    value: "148 % to 340 % of the star's light"
    dim: "NEOWISE visits, lowest in 2020 and highest in 2022"
  - label: W2 variability, 2014–2024
    value: "152 mmag (range 0.61 mag)"
    dim: "highest of 25 control stars 10 mmag"
viewer_data:
  plot:
    mode: timeseries
    title: "Visible and infrared brightness, 2014-2025"
    x_label: "Year"
    y_label: "Magnitudes below the bright level"
    invert_y: true
    y_ref: 0
    series:
      - label: "Gaia G, 20-day medians"
        points: [[2014.84, 0.028], [2014.90, 0.022], [2014.98, 0.029], [2015.30, 0.011], [2015.58, 0.019], [2015.74, 0.011], [2015.87, 0.016], [2015.94, 0.017], [2016.01, 0.020], [2016.33, 0.024], [2016.42, 0.032], [2016.48, 0.020], [2016.77, 0.019], [2016.89, 0.012], [2016.98, 0.020], [2017.04, 0.015], [2017.22, 0.016], [2017.24, 0.021], [2017.36, 0.034], [2017.51, 0.028], [2017.78, 0.073], [2017.83, 0.032], [2017.92, 0.026], [2018.02, 0.031], [2018.07, 0.037], [2018.24, 0.029], [2018.29, 0.026], [2018.39, 0.032], [2018.52, 0.038], [2018.81, 0.034], [2018.86, 0.036], [2018.95, 0.019], [2019.08, 0.018], [2019.27, 0.020], [2019.34, 0.015], [2019.42, 0.015], [2019.58, 0.001], [2019.59, 0.002], [2019.78, 0.027], [2019.85, 0.021], [2019.93, 0.026], [2020.04, 0.018]]
      - label: "ZTF r, 20-day medians"
        points: [[2018.30, 0.009], [2018.38, 0.024], [2018.42, 0.036], [2018.47, 0.044], [2018.52, 0.035], [2018.57, 0.027], [2018.64, 0.028], [2018.69, 0.030], [2018.73, 0.038], [2018.77, 0.041], [2018.85, 0.031], [2018.92, 0.037], [2018.97, 0.019], [2018.99, 0.002], [2019.24, 0.032], [2019.28, 0.018], [2019.33, 0.020], [2019.41, 0.004], [2019.45, 0.015], [2019.51, 0.004], [2019.57, 0.010], [2019.62, -0.002], [2019.67, 0.011], [2019.73, 0.022], [2019.78, 0.026], [2019.84, 0.035], [2019.89, 0.028], [2019.95, 0.018], [2020.01, -0.001], [2020.06, 0.023], [2020.25, 0.032], [2020.33, 0.026], [2020.39, 0.024], [2020.44, 0.028], [2020.49, 0.026], [2020.55, 0.024], [2020.60, 0.042], [2020.66, 0.030], [2020.72, 0.021], [2020.77, 0.029], [2020.82, 0.033], [2020.88, 0.035], [2020.93, 0.033], [2020.98, 0.026], [2021.17, 0.042], [2021.20, 0.039], [2021.25, 0.045], [2021.32, 0.048], [2021.37, 0.053], [2021.43, 0.049], [2021.48, 0.059], [2021.53, 0.059], [2021.58, 0.062], [2021.64, 0.051], [2021.70, 0.049], [2021.74, 0.044], [2021.80, 0.046], [2021.85, 0.048], [2021.90, 0.047], [2022.25, 0.045], [2022.31, 0.055], [2022.37, 0.048], [2022.41, 0.040], [2022.47, 0.050], [2022.53, 0.046], [2022.57, 0.039], [2022.63, 0.041], [2022.67, 0.050], [2022.74, 0.037], [2022.80, 0.041], [2022.85, 0.047], [2022.89, 0.061], [2022.95, 0.039], [2023.20, 0.063], [2023.23, 0.053], [2023.28, 0.035], [2023.36, 0.041], [2023.39, 0.045], [2023.46, 0.053], [2023.50, 0.039], [2023.56, 0.042], [2023.61, 0.050], [2023.66, 0.048], [2023.72, 0.040], [2023.78, 0.036], [2023.84, 0.037], [2023.87, 0.045], [2023.94, 0.033], [2024.04, 0.031], [2024.18, 0.021], [2024.21, 0.029], [2024.33, 0.007], [2024.39, 0.009], [2024.44, 0.021], [2024.49, 0.033], [2024.54, 0.003], [2024.60, 0.008], [2024.66, 0.010], [2024.71, 0.024], [2024.77, 0.014], [2024.82, 0.005], [2024.87, 0.011], [2024.93, 0.012], [2024.98, 0.003], [2025.21, 0.021], [2025.26, 0.005], [2025.32, 0.019], [2025.37, 0.015], [2025.42, 0.024], [2025.48, 0.025], [2025.53, 0.022], [2025.58, 0.021], [2025.64, 0.024], [2025.69, 0.021], [2025.76, 0.038], [2025.79, 0.031]]
      - label: "WISE W2 (4.6 μm)"
        points: [[2014.41, 0.327, 0.006], [2014.90, 0.284, 0.005], [2015.40, 0.491, 0.004], [2015.89, 0.393, 0.010], [2016.40, 0.326, 0.005], [2016.87, 0.600, 0.006], [2017.41, 0.366, 0.005], [2017.86, 0.363, 0.006], [2018.40, 0.231, 0.005], [2018.85, 0.431, 0.007], [2019.41, 0.454, 0.005], [2019.86, 0.411, 0.006], [2020.41, 0.621, 0.004], [2020.85, 0.342, 0.005], [2021.40, 0.194, 0.005], [2021.85, 0.138, 0.005], [2022.41, 0.131, 0.005], [2022.85, 0.000, 0.004], [2023.40, 0.153, 0.004], [2023.85, 0.328, 0.005], [2024.40, 0.378, 0.006]]
reproduce:
  command: "python findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/analyze.py"
  files:
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/analyze.py
      label: "Recomputes the brightness numbers"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/target.json
      label: "Catalogue values of the star"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/optical_nightly.csv
      label: "Nightly medians from ASAS-SN and ZTF, single Gaia transits"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/ztf_neighbours.csv
      label: "ZTF medians of neighbouring stars around each NEOWISE visit"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/tess_2h.csv
      label: "TESS light curve (QLP), 2-hour medians"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/gaia_rv.csv
      label: "Gaia DR4 radial velocities"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-1848805991537033728-strongly-variable-warm-dust/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, AllWISE, 2MASS, unWISE, Gaia DR4 epoch photometry and radial velocities, Gaia DR3, ZTF through the SNAD viewer, ASAS-SN photometry database, TESS QLP light curves from MAST, TESS Input Catalog, LoTSS"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, NASA TESS, ZTF, ASAS-SN, 2MASS, LOFAR"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik (dust disk candidate); Gaia and VSX (visible variability)"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, Gaia, ZTF, ASAS-SN, TESS, 2MASS, LoTSS"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, Gaia DR3 and DR4, TESS sectors 15, 55, 56 and 82"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "Marton et al. 2016 and 2019", "Cotten and Song 2016", "Assef et al. 2018", "Milliquas", "OpenAlex full text", "GitHub code search", "Skydex"]
  result: "No study of this star and no entry in the dust or galaxy lists found. VSX lists it as a rotating variable star with a range of 0.03 mag in Gaia G. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

This star is about twice as wide as the Sun and has probably begun to swell in old age. A large amount of warm dust close to it glows in the infrared. This dust light changes strongly from year to year, while the star itself stays almost steady.

## Introduction

A few Sun-like stars have unusually large amounts of warm dust. These extreme debris disks may come from giant collisions between forming planets ([Moór et al. 2021](https://arxiv.org/abs/2103.00568)). We found this star in a search of about 9.7 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We compared the AllWISE brightness with the 200 stars most similar in colour and absolute magnitude. We measured SPHEREx DR1 images outside 2.4–3.8 μm against 14 nearby stars and tied the spectrum of the bare star to wavelengths below 1.7 μm. NEOWISE exposures were averaged per half-yearly visit and compared with 25 control stars. Visible light comes from ASAS-SN, Gaia DR4, ZTF and TESS. Positions come from WISE images and the unWISE catalogue.

## Results

**Dust.** None of the 2,000 most similar stars is as red in W1−W2. SPHEREx shows an excess that rises from about 100–130 % at 4.0 μm to 170–220 % at 4.9 μm, depending on the calibration. In a model with two blackbodies, the dust emits about 10 % as much light as the star.

**Changing dust light.** At 4.6 μm the dust added 148 % to the star's light in 2020 and 340 % in late 2022. By 2025 it had faded again. The varying light has the colour of a 1160 K blackbody (1025–1375 K, 95 %) and is centred 0.03 ± 0.07 arcsec from the star.

**Star.** In visible light the star varies by only a few percent, and four TESS sectors show no dips. From 2018 to 2024 it was slightly fainter when the infrared was brighter (r = −0.87 in ZTF g, 13 visits). Neighbouring stars do not show this, but earlier Gaia and ASAS-SN data do not confirm it. It is only a hint. Gaia velocities over five years show no close companion.

## Discussion

The size and temperature fit a star that has just left the main sequence. The main alternative is a star only 3–6 million years old (a rough energy estimate) that still has a dusty disk. Three points speak against it. The star is about 280 pc from the Galactic plane and was last within 100 pc of it 17–22 million years ago. Gaia's low-resolution spectra show no strong Hα emission. We found no co-moving young group.

A dusty galaxy behind the star could have similar infrared colours, but we expect only about 0.01–0.02 such chance matches within 0.3 arcsec in the whole search. A giant star that sheds dust would be far more luminous than 3.3 Suns. The images cannot exclude that the dust surrounds an unseen companion within roughly 100 au.

In six systems of Moór et al. (2021) the dust emits 1–7 % as much light as the star, in V488 Persei about 16 % ([Sankar et al. 2021](https://arxiv.org/abs/2108.03700)). Around an old star the dust needs a recent source, such as colliding planets. For the dusty giant TYC 4144 329 2, an interaction with a close companion was proposed ([Melis et al. 2009](https://arxiv.org/abs/0901.4360)).

We know of no optical spectrum. Its surface gravity, lithium and Hα would show whether the star is young or old.
