---
id: gaia-dr3-605640416515087616-hot-dust-high-latitude
name: "Gaia DR3 605640416515087616"
short_description: "F-type star far from the Galactic plane with much hot dust, irregular flickering and a lopsided Hα line"
claim: "The F-type star Gaia DR3 605640416515087616 is a candidate for a hot disk of dust and gas. The dust emits about 15 % as much light as the star, and at 3.8–5 μm the star appears nearly six times brighter than without dust. A lopsided Hα line suggests that gas is falling towards the star, although it lies about 550 pc above the Galactic plane."
claim_type: candidate
kind: infrared-excess candidate
uat:
  - Circumstellar disks
  - Circumstellar dust
  - Infrared excess
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 135.63443
  dec_deg: 13.85011
  epoch_mjd: 57388.0
identifiers:
  - "Gaia DR3 605640416515087616"
  - "AllWISE J090232.26+135100.4"
  - "2MASS J09023227+1351005"
  - "TIC 437062279"
  - "EPIC 211550616"
  - "ASASSN-V J090232.27+135100.4"
summary_rows:
  - label: Star
    value: "G 13.28, about 930 pc, about 6600 K"
    dim: "Gaia DR4 parallax; temperature between Gaia DR3 (6680 K) and GALAH DR3 (6530 K)"
  - label: Height above the Galactic plane
    value: "about 555 pc"
    dim: "last within 100 pc of the plane 36–48 million years ago, from its motion"
  - label: Brightness against the bare star, 2010
    value: "6–8 times (W2), 22–27 times (W3)"
    dim: "AllWISE; bare star estimated from SPHEREx and from Gaia G"
  - label: Mean SPHEREx excess, 3.8–5 μm
    value: "480 %"
    dim: "2025/26, highest of 14 control stars 4 %"
  - label: Fractional luminosity
    value: "about 0.15"
    dim: "model with two blackbodies near 1200 and 280 K, WISE 2010"
  - label: W2 variability, 2014–2024
    value: "32 mmag (range 0.12 mag)"
    dim: "highest of 25 control stars 9 mmag"
  - label: Hα, red side minus blue side
    value: "−0.11 (2014), −0.16 (2019)"
    dim: "in units of the continuum, LAMOST; 78 comparison stars −0.03 to +0.01"
  - label: Lithium line at 6708 Å
    value: "−2 ± 13 mÅ"
    dim: "not detected, GALAH spectrum"
viewer_data:
  plot:
    mode: timeseries
    title: "Visible and infrared brightness, 2013-2025"
    x_label: "Year"
    y_label: "Magnitudes below the bright level (visible) or relative to the mean (W2)"
    invert_y: true
    y_ref: 0
    series:
      - label: "ASAS-SN V, 20-day means"
        points: [[2013.92, 0.131], [2013.99, 0.021], [2014.06, 0.062], [2014.21, 0.010], [2014.23, 0.057], [2014.71, 0.054], [2014.76, 0.057], [2014.85, 0.156], [2014.91, 0.214], [2014.97, 0.112], [2015.02, 0.169], [2015.06, 0.040], [2015.13, 0.024], [2015.19, 0.198], [2015.24, 0.170], [2015.29, 0.114], [2015.34, 0.246], [2015.72, 0.037], [2015.79, 0.050], [2015.84, 0.046], [2015.89, 0.068], [2015.94, 0.044], [2016.01, 0.059], [2016.06, 0.130], [2016.11, 0.098], [2016.16, 0.160], [2016.23, 0.097], [2016.27, 0.129], [2016.33, 0.226], [2016.78, 0.180], [2016.85, 0.200], [2016.86, 0.233], [2016.91, 0.215], [2016.99, 0.167], [2017.04, 0.100], [2017.09, 0.102], [2017.15, 0.137], [2017.21, 0.195], [2017.26, 0.217], [2017.31, 0.236], [2017.35, 0.163], [2017.75, 0.158], [2017.87, 0.205], [2018.11, 0.120], [2018.19, 0.062], [2018.24, 0.055], [2018.71, -0.035], [2018.80, 0.047], [2018.86, 0.018], [2018.89, 0.101]]
      - label: "Gaia G, 20-day means"
        points: [[2014.81, 0.113], [2014.90, 0.209], [2014.95, 0.092], [2015.41, 0.124], [2015.84, 0.024], [2015.96, 0.020], [2016.22, 0.073], [2016.34, 0.283], [2016.46, 0.141], [2016.73, 0.201], [2016.77, 0.187], [2016.87, 0.249], [2017.23, 0.160], [2017.28, 0.245], [2017.37, 0.181], [2017.76, 0.137], [2017.82, 0.238], [2017.90, 0.224], [2018.26, 0.069], [2018.32, 0.110], [2018.40, 0.013], [2018.78, 0.014], [2018.86, 0.107], [2019.28, 0.047], [2019.36, 0.014], [2019.43, -0.017], [2019.80, 0.039], [2019.93, -0.077]]
      - label: "ZTF g, 20-day means"
        points: [[2018.24, 0.157], [2018.31, 0.234], [2018.34, 0.214], [2018.74, 0.069], [2018.86, 0.189], [2018.96, 0.141], [2019.01, 0.039], [2019.06, 0.136], [2019.18, 0.087], [2019.22, 0.035], [2019.28, 0.076], [2019.34, 0.075], [2019.73, 0.060], [2019.78, 0.087], [2019.83, 0.068], [2019.89, -0.008], [2019.96, 0.064], [2020.01, 0.077], [2020.05, 0.057], [2020.11, 0.062], [2020.16, 0.048], [2020.25, 0.028], [2020.33, 0.054], [2020.36, 0.076], [2020.77, 0.078], [2020.82, 0.094], [2020.88, 0.102], [2020.94, 0.097], [2021.00, 0.079], [2021.03, 0.059], [2021.10, 0.094], [2021.15, 0.119], [2021.21, 0.092], [2021.26, 0.010], [2021.32, 0.029], [2021.36, 0.028], [2021.79, 0.038], [2021.86, 0.052], [2021.92, 0.142], [2022.13, 0.176], [2022.17, 0.088], [2022.26, 0.056], [2022.30, 0.076], [2022.35, 0.117], [2022.71, 0.068], [2022.73, 0.091], [2022.79, 0.113], [2022.83, 0.105], [2022.89, 0.069], [2022.96, 0.033], [2023.03, -0.000], [2023.06, 0.024], [2023.12, 0.026], [2023.20, 0.012], [2023.24, -0.038], [2023.29, 0.038], [2023.32, 0.014], [2023.37, 0.046], [2023.80, 0.125], [2023.84, 0.183], [2023.87, 0.179], [2023.94, 0.227], [2024.00, 0.071], [2024.04, 0.158], [2024.12, 0.133], [2024.16, 0.076], [2024.21, 0.220], [2024.27, 0.192], [2024.32, 0.258], [2024.79, 0.167], [2024.82, 0.133], [2024.87, 0.154], [2024.92, 0.227], [2024.99, 0.174], [2025.04, 0.161], [2025.10, 0.164], [2025.15, 0.269], [2025.22, 0.124], [2025.26, 0.239], [2025.30, 0.181], [2025.36, 0.198], [2025.77, 0.179], [2025.79, 0.143]]
      - label: "WISE W2 (4.6 μm)"
        points: [[2014.33, -0.037, 0.004], [2014.85, -0.029, 0.006], [2015.85, -0.040, 0.007], [2016.30, -0.061, 0.004], [2016.85, -0.070, 0.003], [2017.29, -0.020, 0.004], [2017.85, -0.008, 0.004], [2018.28, 0.006, 0.004], [2018.85, -0.006, 0.004], [2019.27, 0.038, 0.004], [2019.85, 0.040, 0.003], [2020.28, 0.031, 0.004], [2020.84, 0.028, 0.005], [2021.28, 0.061, 0.004], [2021.85, -0.046, 0.007], [2022.28, 0.018, 0.006], [2022.85, 0.020, 0.005], [2023.28, 0.042, 0.006], [2023.85, 0.034, 0.004], [2024.27, 0.002, 0.005]]
reproduce:
  command: "python findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/analyze.py"
  files:
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/analyze.py
      label: "Recomputes the numbers quoted here"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/target.json
      label: "Catalogue values of the star"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/spherex_photometry.csv
      label: "SPHEREx aperture photometry of the star and 14 controls"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/neowise_visits.csv
      label: "NEOWISE visit means of the star and 25 controls"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/gaia_epochs.csv
      label: "Gaia DR4 transits in G, BP and RP"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/optical_nightly.csv
      label: "Nightly medians from ASAS-SN and ZTF"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/k2_c16_2h.csv
      label: "Kepler K2 campaign 16, 2-hour medians"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/galah_2017.csv
      label: "GALAH spectrum around the H-alpha and lithium lines"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/lamost_halpha.csv
      label: "LAMOST spectra from 2014 and 2019 around H-alpha"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/lamost_comparison.csv
      label: "H-alpha and lithium in 78 LAMOST comparison stars"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/comparison_stars.csv
      label: "WISE photometry of the 2,000 most similar stars"
    - path: findings/code/gaia-dr3-605640416515087616-hot-dust-high-latitude/allwise_fields.csv
      label: "AllWISE sources for the background estimate"
  data_inputs: "Gaia DR4 epoch photometry, ZTF through the SNAD viewer, ASAS-SN variable star pages, Kepler K2 light curves from MAST, NEOWISE single exposures from the public AWS mirror of IRSA, SPHEREx DR1 level 2 images, AllWISE, 2MASS, GALAH DR3 spectrum 170122004101202, LAMOST spectra 229702239 and 725107069 and 78 comparison spectra, FIRST"
credit:
  observed_by: "ESA Gaia and DPAC, NASA WISE and NEOWISE, NASA SPHEREx, NASA Kepler/K2, ZTF, ASAS-SN, GALAH, LAMOST, 2MASS, FIRST"
  measured_by: "SputnikKaputtnik using Python with OpenAI Codex and Anthropic Claude assistance"
  found_by: "SputnikKaputtnik (hot dust and gas candidate); Marton et al. 2016 (young star candidate from infrared colours); ATLAS and ASAS-SN (visible variability)"
data:
  survey: "AllWISE, NEOWISE, SPHEREx, Kepler/K2, ZTF, ASAS-SN, GALAH, LAMOST, 2MASS, Gaia, FIRST"
  release: "AllWISE, NEOWISE 2014–2024, SPHEREx DR1, K2 campaign 16, GALAH DR3, Gaia DR3 and DR4"
  usage_rules: "Public archive data."
known_check:
  date: "2026-12-25"
  sources: ["VSX", "ATLAS variable stars (Heinze et al. 2018)", "ASAS-SN variable stars", "Marton et al. 2016 and 2019", "Cotten & Song 2016", "Assef et al. 2018", "Milliquas", "OpenAlex full text", "GitHub code search", "Skydex"]
  result: "No study of this star found. Automatic lists already contain it: Marton et al. (2016) as a young star candidate from infrared colours, ATLAS as an irregular variable and ASAS-SN as a possible young variable star. SIMBAD and NED were not reachable, and ADS was not searched."
reported_to: "not yet"
---

## Plain-language summary

This star is somewhat hotter than the Sun and shines about six times too brightly in part of the infrared. The extra light comes from hot dust close to it. The star also flickers irregularly, and gas seems to be falling towards it. That is typical of very young stars, but this one lies far from the places where stars usually form.

## Introduction

Young stars usually stop collecting gas within about ten million years ([Fedele et al. 2010](https://arxiv.org/abs/0911.3320)). The isolated star RZ Piscium, about 20 million years old, is an exception with irregular dimming and a short episode of infalling gas ([Potravnov et al. 2019](https://arxiv.org/abs/1908.08673)). We found this star in a search of about 9.7 million Gaia stars for a joint excess at 4.6 and 12 μm.

## Methods

SPHEREx DR1 images were measured against 14 nearby stars, with the bare star tied to wavelengths below 1.7 μm. NEOWISE visits were compared with 25 control stars. Visible light comes from Gaia DR4, ASAS-SN, ZTF and Kepler K2. One GALAH and two LAMOST spectra were compared with LAMOST spectra of Pleiades and Praesepe stars.

## Results

**Dust.** None of the 2,000 most similar stars is as red in W1−W2. SPHEREx shows an excess of 44 ± 7 % already near 2 μm, which rises to 570 % at 4.9 μm. The dust emits about 15 % (13–20 %) as much light as the star, most of it at roughly 1200 K.

**Changes.** Gaia saw the star vary by 0.36 mag, and K2 by 18 % within 80 days. It reddens as it fades: RP changes 0.70 ± 0.01 times as much as BP, while ordinary interstellar dust would give 0.59 ([Wang & Chen 2019](https://arxiv.org/abs/1904.04575)). Larger grains in front of the star would fit, but hot spots on it could contribute. The dust light at 4.6 μm varied by 14 %. Its colour fits small grains near 1275 K (1100–1475 K, 95 %); large grains would need about 2200 K. It tends to be stronger when the star is fainter, but this is only a hint (r = −0.48 over 19 visits without slow trends, 4–8 % chance).

**Gas.** Hα is lopsided in all three spectra (2014, 2017 and 2019). In the LAMOST spectra its blue side reaches 0.90 of the continuum, its red side only 0.74–0.78. In 22 ordinary F0–F6 stars both sides lie near 0.82. Glowing gas that partly falls towards the star is the usual explanation.

## Discussion

A young star with a gas disk would explain all of this, but two findings may speak against an ordinary one. First, the star lies about 555 pc above the Galactic plane and was last within 100 pc of it 36–48 million years ago. If it was born there, it is at least that old. Second, we see no lithium (−2 ± 13 mÅ), while 13 F stars of the Pleiades, about 125 million years old ([Bouvier et al. 2018](https://arxiv.org/abs/1712.06525)), have a median of 45 mÅ. This is disputed: a LAMOST medium-resolution catalogue ([Ding et al. 2024](https://vizier.cfa.harvard.edu/viz-bin/VizieR?-source=J/ApJS/271/58)) gives a lithium abundance of 2.8 for this star. Neither finding is proof: the star may have formed elsewhere or lost its lithium early.

The star is about four times as luminous as the Sun, too faint for an evolved giant with a dust disk. A dusty galaxy behind it is very unlikely: we expect fewer than 0.01 such chance matches within 0.3 arcsec in the whole search. A radio source 6.5 arcsec away (FIRST) is probably unrelated, because the infrared light is centred on the star within 0.1 arcsec.

This may be an older star whose disk survived unusually long or formed anew. A high-resolution spectrum with Hα, calcium and lithium would test this.
