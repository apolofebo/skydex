---
id: gaia-dr3-4498863485336982272-luminous-variable-dust
name: "Gaia DR3 4498863485336982272"
short_description: "Sun-like star with an unusually large amount of warm dust, which glows brighter while the star looks fainter"
claim: "The G-type star Gaia DR3 4498863485336982272 is a candidate for a warm dust disk that emits about 18 % as much light as the star itself. At 3.8–5 μm the star appears six to eight times brighter than without dust, the dust light has varied by up to a factor of 1.8 since 2014, and it tends to rise when the star dims."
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
  ra_deg: 272.59528
  dec_deg: 15.68818
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 4498863485336982272"
  - "AllWISE J181022.86+154117.4"
  - "2MASS J18102286+1541175"
  - "TIC 150400628"
  - "ASASSN-V J181022.88+154117.5"
summary_rows:
  - label: Star
    value: "G 14.39, about 700 pc, about 5400 K"
    dim: "Gaia; temperature from the TESS Input Catalog; type G5 in LAMOST"
  - label: Brightness against the bare star, 2010
    value: "6 times (W2), 30 times (W3)"
    dim: "AllWISE; bare star estimated from Gaia G"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "575 %"
    dim: "2025/26, highest of 14 control stars 7 %"
  - label: Fractional luminosity
    value: "about 0.18"
    dim: "model with two blackbodies near 975 and 320 K, WISE 2010"
  - label: W2 variability, 2014–2024
    value: "140 mmag (range 0.53 mag)"
    dim: "highest of 25 control stars 10 mmag"
  - label: Visible against infrared light
    value: "r = −0.67"
    dim: "21 half-yearly visits; shuffled data reach this in 0.1 % of trials"
  - label: Deepest dimming
    value: "about 0.6 mag"
    dim: "ZTF, below the bright level"
viewer_data:
  plot:
    mode: timeseries
    title: "Visible and infrared brightness, 2014-2025"
    x_label: "Year"
    y_label: "Magnitudes below the bright level (visible) or relative to the mean (W2)"
    invert_y: true
    y_ref: 0
    series:
      - label: "ASAS-SN V, 20-day means"
        points: [[2014.05, 0.262], [2014.21, 0.258], [2014.28, 0.251], [2014.37, 0.259], [2014.42, 0.157], [2014.47, 0.086], [2014.54, 0.028], [2014.57, 0.065], [2014.63, 0.288], [2014.69, 0.399], [2014.73, 0.430], [2014.78, 0.342], [2015.04, 0.069], [2015.07, 0.034], [2015.13, -0.006], [2015.19, 0.104], [2015.23, 0.176], [2015.29, 0.113], [2015.35, 0.093], [2015.40, 0.055], [2015.46, 0.069], [2015.50, 0.084], [2015.56, 0.014], [2015.61, 0.075], [2015.67, 0.102], [2015.73, 0.081], [2016.06, 0.026], [2016.12, 0.025], [2016.17, 0.043], [2016.22, 0.078], [2016.28, 0.039], [2016.33, 0.043], [2016.39, 0.125], [2016.44, 0.344], [2016.49, 0.317], [2016.55, 0.464], [2016.60, 0.374], [2016.67, 0.284], [2016.73, 0.325], [2016.75, 0.167], [2017.11, 0.125], [2017.16, 0.118], [2017.21, 0.166], [2017.26, 0.106], [2017.30, 0.035], [2017.37, 0.215], [2017.43, 0.346], [2017.48, 0.475], [2017.53, 0.323], [2017.60, 0.233], [2017.64, 0.266], [2017.71, 0.149], [2017.73, 0.067], [2018.19, 0.339], [2018.25, 0.226], [2018.28, 0.361], [2018.35, 0.187], [2018.40, 0.321], [2018.46, 0.165], [2018.52, 0.126], [2018.58, 0.066], [2018.63, 0.027], [2018.69, 0.181], [2018.72, 0.182]]
      - label: "ZTF g, 20-day means"
        points: [[2018.24, 0.163], [2018.31, 0.207], [2018.37, 0.283], [2018.41, 0.209], [2018.47, 0.185], [2018.53, 0.060], [2018.58, 0.037], [2018.62, -0.007], [2018.69, 0.125], [2018.73, 0.118], [2018.85, 0.071], [2019.07, 0.504], [2019.10, 0.435], [2019.15, 0.329], [2019.23, 0.260], [2019.28, 0.189], [2019.35, 0.312], [2019.40, 0.139], [2019.46, 0.218], [2019.51, 0.254], [2019.56, 0.224], [2019.61, 0.110], [2019.67, 0.039], [2019.72, 0.051], [2019.78, 0.038], [2019.84, 0.025], [2020.12, 0.044], [2020.18, -0.016], [2020.24, 0.011], [2020.27, -0.008], [2020.33, 0.065], [2020.39, 0.251], [2020.45, 0.260], [2020.49, 0.102], [2020.54, 0.039], [2020.60, 0.086], [2020.66, 0.108], [2020.73, 0.076], [2020.77, 0.021], [2020.82, 0.003], [2020.87, 0.012], [2021.11, 0.372], [2021.15, 0.243], [2021.22, 0.045], [2021.26, 0.016], [2021.32, 0.001], [2021.37, 0.051], [2021.43, 0.204], [2021.48, 0.277], [2021.53, 0.247], [2021.59, 0.115], [2021.64, 0.039], [2021.70, 0.017], [2021.75, 0.053], [2021.81, 0.103], [2021.85, 0.113], [2022.13, 0.073], [2022.17, 0.058], [2022.26, 0.007], [2022.30, 0.075], [2022.35, 0.154], [2022.41, 0.155], [2022.47, 0.069], [2022.51, 0.030], [2022.57, 0.057], [2022.63, 0.084], [2022.67, 0.146], [2022.74, 0.103], [2022.79, 0.028], [2022.83, 0.014], [2023.11, 0.113], [2023.20, 0.280], [2023.21, 0.273], [2023.28, 0.122], [2023.34, 0.037], [2023.39, 0.072], [2023.45, 0.213], [2023.50, 0.290], [2023.56, 0.322], [2023.61, 0.422], [2023.67, 0.342], [2023.72, 0.195], [2023.78, 0.085], [2023.83, 0.083], [2023.86, -0.015], [2024.12, 0.516], [2024.16, 0.389], [2024.23, 0.121], [2024.27, 0.092], [2024.33, 0.035], [2024.38, 0.023], [2024.44, 0.048], [2024.49, 0.084], [2024.55, 0.191], [2024.60, 0.201], [2024.66, 0.075], [2024.71, 0.090], [2024.78, 0.171], [2024.82, 0.129], [2024.86, 0.250], [2025.16, 0.304], [2025.23, 0.134], [2025.27, 0.070], [2025.32, 0.049], [2025.38, 0.021], [2025.42, 0.133], [2025.48, 0.173], [2025.53, 0.229], [2025.58, 0.206], [2025.65, 0.120], [2025.69, 0.062], [2025.75, 0.095]]
      - label: "WISE W2 (4.6 μm)"
        points: [[2014.23, -0.200, 0.005], [2014.73, -0.302, 0.005], [2015.23, -0.064, 0.004], [2015.71, 0.025, 0.006], [2016.22, 0.088, 0.008], [2016.70, -0.117, 0.004], [2017.23, 0.006, 0.005], [2017.69, 0.069, 0.006], [2018.22, -0.155, 0.005], [2018.67, 0.199, 0.005], [2019.22, -0.168, 0.004], [2019.67, -0.081, 0.006], [2020.23, 0.200, 0.006], [2020.68, 0.066, 0.007], [2021.22, 0.250, 0.006], [2021.67, 0.051, 0.008], [2022.22, 0.180, 0.004], [2022.67, 0.107, 0.006], [2023.23, -0.127, 0.004], [2023.68, -0.059, 0.008], [2024.22, 0.032, 0.004]]
reproduce:
  command: "python findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/analyze.py"
  files:
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/analyze.py
      label: "Recomputes the brightness numbers"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/target.json
      label: "Catalogue magnitudes of the star"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/optical_nightly.csv
      label: "Nightly medians from ASAS-SN and ZTF"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/tess_2h.csv
      label: "TESS light curve from full-frame cutouts, 2-hour medians"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/spherex_epochs.csv
      label: "SPHEREx photometry of the star and the controls, all visits from August 2025 to October 2026"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-4498863485336982272-luminous-variable-dust/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "ZTF through the SNAD viewer, ASAS-SN variable star pages, TESS full-frame cutouts from MAST, NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, AllWISE, 2MASS, Gaia, LAMOST DR7 spectrum 746403014"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, NASA TESS, ZTF, ASAS-SN, LAMOST, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik (dust disk candidate); ATLAS and ASAS-SN (visible variability)"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, TESS, ZTF, ASAS-SN, LAMOST, 2MASS, Gaia"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, TESS sectors 26, 40, 53 and 80, LAMOST DR7, Gaia DR3 and DR4"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "ATLAS variable stars (Heinze et al. 2018)", "ASAS-SN variable stars", "Marton et al. 2016 and 2019", "Assef et al. 2018", "OpenAlex full text", "GitHub code search", "Skydex"]
  result: "No study of this star found. Automatic lists contain it: ATLAS and ASAS-SN as a variable star, Marton et al. (2016) as a young star candidate and Assef et al. (2018) as an active galaxy candidate, the last two from infrared colours. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

This Sun-like star shines six to eight times too brightly in part of the infrared, which points to a very large amount of warm dust close to it. The dust light has changed by up to a factor of 1.8 since 2014, and by up to half within six months. It tends to be brightest while the star looks faint. Dust clouds near the star that glow and also block some of its light would explain both.

## Introduction

A few Sun-like stars, such as RZ Piscium ([Su et al. 2023](https://arxiv.org/abs/2310.12336)), combine strong warm dust emission with irregular dimming. We found this star in a search of about 9.7 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We compared the AllWISE brightness with the 200 stars most similar in colour and absolute magnitude. We measured SPHEREx DR1 images against 14 nearby stars and tied the spectrum of the bare star to wavelengths below 1.7 μm, because hot dust already contributes near 2 μm. NEOWISE exposures were averaged per half-yearly visit and compared with 25 control stars. For visible light we used nightly medians from ASAS-SN and ZTF and TESS full-frame cutouts from four sectors.

## Results

**Dust.** None of the 2,000 most similar stars is as red in W1−W2. SPHEREx shows an excess of about 25–45 % already near 2 μm, which rises to about 650–950 % at 4.9 μm. At 4.6 μm the extra light is centred 0.08 ± 0.09 arcsec from the star. The dust emits about 18 % as much light as the star.

**Changing dust light.** The varying infrared light has the colour of a 780 K blackbody (715–875 K, 95 %), much cooler than the star, and is centred 0.01 ± 0.07 arcsec from it. SPHEREx also shows a sudden step. It measured 3.8–4.4 μm mostly on 17–19 March 2026 and 4.4–5.0 μm mostly on 25–28 March. With one common temperature for both parts, the dust light is 1.30 times (1.22–1.44, 95 %) as strong in the second part as in the first. SPHEREx spectra from August/September 2025, April/May 2026 and August/September 2026 show no such step (1.04, 0.93 and 1.02). On 17–19 March the star was 14 % fainter at 1.1–1.6 μm than in August/September 2026.

**Dimming.** The star fades irregularly by up to about 0.6 mag. The dimming is 1.27 ± 0.05 times as strong in g as in r. Ordinary interstellar dust would give about 1.40, so the grains may be somewhat larger. Starspots could also contribute. TESS shows slow changes of 8–18 % within single sectors.

**Link between both.** The star is fainter when W2 is brighter. ASAS-SN (2014–2018, r = −0.76) and ZTF (2018–2024, r = −0.73) show this separately.

## Discussion

A dusty galaxy, a red giant or a young star behind this star is very unlikely. It would not follow the star's dimming, and we expect fewer than about 0.02 such chance matches within 0.3 arcsec in the whole search.

If this is a debris disk, it rivals V488 Persei, described in 2021 as the dustiest main-sequence star known, whose dust emits about 16 % as much light as the star ([Sankar et al. 2021](https://arxiv.org/abs/2108.03700)). A young star that still has its gas disk is the main alternative. A LAMOST spectrum from May 2019 shows Hα in absorption (2.5 ± 0.3 Å), so the star was not strongly accreting gas then. The spectrum is too noisy to measure lithium. We found no co-moving young group. The star is about 210 pc above the Galactic plane.

The step in March 2026 cannot be a permanent emission band, such as carbon monoxide, or a calibration difference between the detector bands, because it is absent at the other three epochs. The simplest reading is that the dust brightened by 30–40 % within about six days. RZ Piscium varies on such time scales (Su et al. 2023). Short-lived gas emission cannot be strictly excluded.

A better optical spectrum with lithium and Hα and an infrared spectrum at 4.4–5 μm would separate these cases.
