---
id: gaia-dr3-6865315286324246400-hot-dust-quiet-star
name: "Gaia DR3 6865315286324246400"
short_description: "Quiet K-type star with hot dust that makes it four to five times brighter at 4.6 μm"
claim: "The dwarf star Gaia DR3 6865315286324246400 is a candidate for a large amount of hot dust. From 2014 to 2024 it was 4.1 to 5.4 times as bright at 4.6 μm as the bare star would be. The dust emits about 11 % as much light as the star, while the visible light hardly changes."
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
  ra_deg: 298.11754
  dec_deg: -20.77443
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 6865315286324246400"
  - "AllWISE J195228.21-204627.8"
  - "2MASS J19522820-2046278"
  - "TIC 241936844"
summary_rows:
  - label: Star
    value: "G 15.39, about 880 pc, 5000–5260 K"
    dim: "Gaia DR4 parallax; temperatures from Gaia DR3 and the TESS Input Catalog"
  - label: Brightness against the bare star, 2010
    value: "2.3 times (W1), 4.6 times (W2), 14 times (W3)"
    dim: "AllWISE; bare star estimated from Gaia G"
  - label: W2 brightness, 2014–2024
    value: "4.1 to 5.4 times the bare star"
    dim: "NEOWISE, 20 visits; scatter 79 mmag, highest of 25 control stars 31 mmag"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "218 % as measured, about 300 % of the star's own light"
    dim: "April 2026; highest of 14 control stars 9 %"
  - label: Fractional luminosity
    value: "about 0.11 (0.10–0.14)"
    dim: "model with two blackbodies near 900 and 180 K, WISE 2010"
  - label: Visible light
    value: "steady: scatter 3 mmag (Gaia), 14–16 mmag (ZTF)"
    dim: "2014–2019 and 2018–2025"
  - label: Distance from the Galactic plane
    value: "313 pc; last within 100 pc 16–25 million years ago"
    dim: "model of the vertical motion with Gaia DR4 velocity"
viewer_data:
  plot:
    mode: timeseries
    title: "Infrared and visible brightness, 2014-2025"
    x_label: "Year"
    y_label: "Magnitude relative to the mean"
    invert_y: true
    y_ref: 0
    series:
      - label: "WISE W2 (4.6 μm)"
        points: [[2014.79, -0.012, 0.010], [2015.29, -0.005, 0.023], [2015.77, -0.001, 0.013], [2016.29, -0.021, 0.017], [2016.76, 0.136, 0.008], [2017.29, -0.029, 0.018], [2017.75, -0.164, 0.005], [2018.29, -0.044, 0.013], [2018.74, -0.111, 0.015], [2019.29, 0.001, 0.006], [2019.74, 0.126, 0.013], [2020.29, 0.128, 0.009], [2020.74, 0.003, 0.017], [2021.29, -0.041, 0.015], [2021.74, -0.064, 0.006], [2022.29, -0.072, 0.011], [2022.74, -0.069, 0.009], [2023.29, 0.072, 0.008], [2023.74, 0.095, 0.007], [2024.29, 0.070, 0.016]]
      - label: "WISE W1 (3.4 μm)"
        points: [[2014.79, -0.057, 0.006], [2015.29, -0.043, 0.009], [2015.77, -0.056, 0.008], [2016.29, -0.099, 0.006], [2016.76, 0.149, 0.008], [2017.29, 0.033, 0.014], [2017.75, -0.075, 0.011], [2018.29, 0.004, 0.007], [2018.74, -0.044, 0.008], [2019.29, 0.029, 0.013], [2019.74, 0.038, 0.005], [2020.29, 0.103, 0.008], [2020.74, 0.027, 0.008], [2021.29, -0.018, 0.017], [2021.74, -0.101, 0.005], [2022.29, -0.072, 0.009], [2022.74, -0.082, 0.003], [2023.29, 0.058, 0.007], [2023.74, 0.109, 0.012], [2024.29, 0.097, 0.009]]
      - label: "Gaia G, 20-day medians"
        points: [[2014.71, 0.007], [2014.80, 0.001], [2014.92, -0.000], [2015.19, -0.002], [2015.31, 0.003], [2015.69, -0.001], [2015.74, -0.000], [2015.83, 0.008], [2016.19, 0.003], [2016.33, -0.010], [2016.72, -0.001], [2016.78, -0.000], [2017.22, -0.002], [2017.36, -0.001], [2017.82, 0.005], [2017.88, 0.004], [2018.25, 0.001], [2018.33, 0.003], [2018.39, 0.008], [2018.77, -0.001], [2018.86, -0.042], [2018.91, 0.001], [2019.28, 0.002], [2019.39, 0.001], [2019.79, 0.002], [2019.91, -0.002]]
      - label: "ZTF r, 20-day medians"
        points: [[2018.36, -0.007], [2018.42, 0.020], [2018.45, 0.015], [2018.50, 0.011], [2018.58, 0.018], [2018.62, 0.012], [2018.68, 0.015], [2019.42, -0.006], [2019.45, -0.009], [2019.50, -0.003], [2019.57, -0.001], [2019.63, -0.001], [2019.65, -0.003], [2019.73, 0.043], [2019.81, -0.000], [2019.83, -0.017], [2020.46, 0.021], [2020.49, 0.004], [2020.54, -0.007], [2020.79, 0.012], [2020.81, 0.001], [2021.42, 0.008], [2021.48, 0.004], [2021.52, -0.002], [2021.59, -0.009], [2021.64, -0.002], [2021.69, -0.001], [2021.75, 0.000], [2021.79, -0.007], [2022.42, -0.014], [2022.47, -0.001], [2022.52, -0.005], [2022.57, -0.010], [2022.63, -0.009], [2022.67, -0.017], [2022.74, -0.010], [2022.79, -0.002], [2023.41, -0.016], [2023.44, 0.004], [2023.50, -0.011], [2023.55, -0.001], [2023.61, 0.000], [2023.67, -0.003], [2023.72, -0.002], [2023.78, 0.006], [2024.45, -0.013], [2024.49, 0.003], [2024.55, -0.003], [2024.60, 0.011], [2024.66, -0.002], [2024.71, -0.001], [2024.78, 0.003], [2024.80, 0.011], [2025.41, -0.000], [2025.48, -0.005], [2025.53, 0.004], [2025.59, -0.003], [2025.64, 0.003], [2025.70, 0.003], [2025.75, 0.011], [2025.79, 0.007]]
reproduce:
  command: "python findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/analyze.py"
  files:
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/analyze.py
      label: "Recomputes the numbers"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/target.json
      label: "Catalogue values of the star"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/unwise_epochs.csv
      label: "unWISE epoch brightness 2010-2020"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/positions.csv
      label: "Measured offsets of the extra and the varying infrared light"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/stars_2mass.csv
      label: "2MASS magnitudes of the star and the SPHEREx controls"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/optical_nightly.csv
      label: "Gaia, ZTF, ASAS-SN and Catalina brightness"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/tess_2h.csv
      label: "TESS sector 92 from full-frame cutouts, 2-hour medians"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-6865315286324246400-hot-dust-quiet-star/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "NEOWISE single exposures from the public AWS mirror of IRSA, unWISE time-domain catalogue, SPHEREx DR1 level 2 images, AllWISE, 2MASS, Gaia DR3 and DR4, ZTF through the SNAD viewer, ASAS-SN, Catalina Surveys DR2, TESS full-frame cutouts from MAST"
credit:
  observed_by: "NASA WISE and NEOWISE, NASA SPHEREx, ESA Gaia and DPAC, ZTF, ASAS-SN, Catalina Sky Survey, NASA TESS, 2MASS"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, Gaia, ZTF, ASAS-SN, Catalina, TESS, 2MASS"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, Gaia DR3 and DR4, Catalina Surveys DR2, TESS sector 92"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "ATLAS variable stars (Heinze et al. 2018)", "ASAS-SN variable stars", "Marton et al. 2016 and 2019", "OpenAlex full text", "GitHub code search"]
  result: "No study of this star found, and none of the lists contains it. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

In visible light this star looks ordinary and steady. In the infrared it shines several times more brightly than it should. A large amount of hot dust close to the star would explain this. The extra light has been there since at least 2010, but its strength varies.

## Introduction

Stars with very large amounts of warm dust are rare. The dust is thought to come from collisions of planet-sized bodies ([Watt et al. 2021](https://arxiv.org/abs/2101.05106)). We found this star in a search of about 9.7 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

We estimated the brightness of the bare star from Gaia G and the colours of the 200 most similar stars, because dust already contributes at 3.4 μm. NEOWISE exposures were averaged per half-yearly visit and compared with 25 control stars.

We measured SPHEREx DR1 images against 14 nearby stars and tied the spectrum of the bare star to wavelengths below 1.7 μm. There, neighbouring stars add about 40 % to the light in the SPHEREx aperture compared with 2MASS (control stars agree to about 5 %), so we also give the excess relative to the star alone.

## Results

**Dust.** None of the 2,000 most similar stars is as red in W1−W2 or W1−W3. SPHEREx shows an excess of 16 ± 3 % already near 2 μm. At 3.8–5 μm the mean excess is 218 %, or about 300 % of the star's own light. In a simple model with two temperatures, near 900 and 180 K, the dust emits about 11 % as much light as the star (10–14 %). The cooler part is poorly known, because the star was not detected at 22 μm.

**Position.** The extra light is centred 0.06 ± 0.16 arcsec from the star at 4.6 μm and 0.33 ± 0.34 arcsec at 12 μm. The varying part lies 0.20 ± 0.16 arcsec from it.

**Changes.** W1 and W2 vary together (r = 0.78). The varying light has the colour of a blackbody near 1,100 K (790–1,840 K, 95 %), much cooler than the star.

**Quiet star.** Gaia G scatters by 3 mmag, like neighbouring stars. TESS sector 92 shows drifts of several percent that ZTF does not show on the same nights, so we treat them as instrumental.

## Discussion

An unrelated infrared source is very unlikely. We expect fewer than 0.03 such chance matches within 0.5 arcsec in the whole search.

If this is a debris disk, it comes close to that of V488 Persei, whose dust emits about 16 % as much light as the star ([Sankar et al. 2021](https://arxiv.org/abs/2108.03700)).

The main alternative is a young star that still has its gas disk, because such disks also have hot inner edges. Two findings argue against it but do not exclude it. A low-resolution Gaia spectrum shows no strong Hα emission. The star is also 313 pc from the Galactic plane. With its Gaia DR4 radial velocity (−20 ± 7 km/s), it was last within 100 pc of the plane, where most stars form, 16–25 million years ago. Few stars still accrete gas after ten million years ([Fedele et al. 2010](https://arxiv.org/abs/0911.3320)). A faint companion wrapped in dust is also possible.

A spectrum with lithium and Hα would show whether the star is young. A spectrum near 10 μm would show what the dust is made of.
