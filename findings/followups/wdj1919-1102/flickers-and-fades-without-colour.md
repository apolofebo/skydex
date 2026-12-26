---
parent: wdj1919-1102
id: flickers-and-fades-without-colour
title: "Confirmed, and more: the white dwarf also changes within hours and days, dims equally in green and red, and is nearly back in 2026"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "New photometry of ZTF, DECam and Gaia data confirms the fade. The star also changes by 15 to 23% within hours to days. Green and red fade by the same amount, so fine dust or a cooler surface does not fit; large grains or solid debris do. By 2026 the star is almost back to normal."
reproduce:
  command: cd findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour && python3 quick.py && python3 nights.py && python3 colour.py && python3 period.py
  files:
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/cut.py
      label: "Downloads the ZTF image cutouts"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/phot.py
      label: "Photometry of all stars in each ZTF cutout"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/phot.csv
      label: "ZTF photometry of the white dwarf and its neighbour"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/nights.py
      label: "Three nights in June 2018, and pairs of close nights"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/colour.py
      label: "Green against red, with injected dust and cooling"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/slow.csv
      label: "ZTF light in 60-day steps, plotted"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/decam.py
      label: "DECam photometry"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/hdu.csv
      label: "DECam image list"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/decam_raw.csv
      label: "DECam photometry of every star"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/gaiaep.py
      label: "Reads the Gaia DR4 single-visit photometry"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/getall.py
      label: "Finds the Gaia DR4 file for a star"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/gaia_epoch.csv
      label: "Gaia visits of the white dwarf and the control stars"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/quick.py
      label: "Fast changes in Gaia against control stars"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/period.py
      label: "Period search"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/inject.py
      label: "Period search on made-up signals"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/gaia.csv
      label: "Gaia stars in the field"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/ps1.csv
      label: "Pan-STARRS stars in the field"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/nights.json
      label: "Results of nights.py"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/colour.json
      label: "Results of colour.py"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/decam.json
      label: "Results of decam.py"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/quick.json
      label: "Results of quick.py"
    - path: findings/followups/wdj1919-1102/code/flickers-and-fades-without-colour/period.json
      label: "Results of period.py and inject.py"
  data_inputs: "ZTF science images 2018 to 2026 (IRSA); DECam calibrated images 2019 to 2022 (NOIRLab Astro Data Archive); Gaia DR4 epoch photometry; Pan-STARRS DR2"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Magnitude (a larger number is fainter)"
  series:
    - label: "White dwarf, green (g)"
      color: "#16a34a"
      style: points
      points:
        - [2018.42, 19.921]
        - [2018.57, 20.078]
        - [2018.7, 20.129]
        - [2019.41, 20.309]
        - [2019.57, 20.266]
        - [2019.73, 20.077]
        - [2020.39, 20.094]
        - [2020.55, 20.032]
        - [2020.77, 20.13]
        - [2021.37, 20.39]
        - [2021.54, 20.36]
        - [2021.69, 20.369]
        - [2021.83, 20.183]
        - [2022.36, 20.223]
        - [2022.52, 20.214]
        - [2022.69, 20.325]
        - [2022.8, 20.149]
        - [2023.36, 20.136]
        - [2023.51, 20.053]
        - [2023.66, 20.112]
        - [2023.81, 20.178]
        - [2024.31, 20.097]
        - [2024.49, 20.06]
        - [2024.65, 20.019]
        - [2024.8, 19.969]
        - [2025.34, 20.06]
        - [2025.48, 20.036]
        - [2025.64, 19.979]
        - [2025.8, 20.029]
        - [2026.34, 19.868]
        - [2026.46, 19.829]
        - [2026.63, 19.822]
        - [2026.74, 19.811]
    - label: "White dwarf, red (r)"
      color: "#dc2626"
      style: points
      points:
        - [2018.47, 19.677]
        - [2018.58, 19.762]
        - [2018.7, 19.671]
        - [2019.44, 19.786]
        - [2019.61, 19.782]
        - [2019.66, 19.784]
        - [2019.88, 19.624]
        - [2020.42, 19.641]
        - [2020.53, 19.666]
        - [2020.76, 19.59]
        - [2020.87, 19.631]
        - [2021.19, 19.698]
        - [2021.38, 19.92]
        - [2021.54, 19.891]
        - [2021.69, 19.912]
        - [2021.86, 19.896]
        - [2022.38, 19.862]
        - [2022.52, 19.876]
        - [2022.68, 19.839]
        - [2022.86, 19.79]
        - [2023.35, 19.802]
        - [2023.53, 19.763]
        - [2023.69, 19.754]
        - [2023.8, 19.795]
        - [2024.33, 19.653]
        - [2024.51, 19.634]
        - [2024.65, 19.671]
        - [2024.79, 19.683]
        - [2025.15, 19.638]
        - [2025.34, 19.62]
        - [2025.48, 19.575]
        - [2025.63, 19.535]
        - [2025.8, 19.569]
        - [2026.16, 19.414]
        - [2026.33, 19.433]
        - [2026.47, 19.459]
        - [2026.62, 19.419]
        - [2026.74, 19.458]
    - label: "Neighbour, red (r)"
      color: "#9ca3af"
      style: points
      points:
        - [2018.47, 19.655]
        - [2018.58, 19.658]
        - [2018.7, 19.625]
        - [2019.44, 19.657]
        - [2019.61, 19.673]
        - [2019.66, 19.635]
        - [2019.88, 19.45]
        - [2020.42, 19.63]
        - [2020.52, 19.674]
        - [2020.76, 19.73]
        - [2020.87, 19.552]
        - [2021.19, 19.704]
        - [2021.38, 19.612]
        - [2021.54, 19.652]
        - [2021.7, 19.647]
        - [2021.87, 19.574]
        - [2022.17, 19.593]
        - [2022.37, 19.597]
        - [2022.52, 19.676]
        - [2022.68, 19.658]
        - [2022.86, 19.666]
        - [2023.35, 19.679]
        - [2023.53, 19.656]
        - [2023.69, 19.642]
        - [2023.8, 19.626]
        - [2024.13, 19.553]
        - [2024.33, 19.618]
        - [2024.51, 19.643]
        - [2024.65, 19.634]
        - [2024.79, 19.671]
        - [2024.93, 19.526]
        - [2025.34, 19.682]
        - [2025.48, 19.645]
        - [2025.63, 19.671]
        - [2025.8, 19.633]
        - [2026.17, 19.608]
        - [2026.33, 19.653]
        - [2026.47, 19.647]
        - [2026.62, 19.676]
        - [2026.74, 19.602]
    - label: "Before the fade, green"
      color: "#86efac"
      style: line
      points:
        - [2018, 19.832]
        - [2026.9, 19.832]
    - label: "Before the fade, red"
      color: "#fca5a5"
      style: line
      points:
        - [2018, 19.328]
        - [2026.9, 19.328]
evidence:
  - label: "Fast changes"
    value: "0.23 mag in two nights (ZTF, June 2018), 0.15 mag in five days (DECam, June 2019), 0.17 mag in 1.8 hours (Gaia, 2 May 2018)"
  - label: "Steady stars at those times"
    value: "0.02 mag or less in ZTF and DECam; 0.03 typical in Gaia"
  - label: "Flicker after the fade"
    value: "0.033 +/- 0.005 mag within days (Gaia); the largest of 117 stars"
  - label: "Colour of the fade"
    value: "green changes 1.02 +/- 0.07 times as much as red; fine dust gives 1.39, a cooler surface 1.33"
  - label: "Repeat period"
    value: "none found in 61 Gaia visits"
  - label: "Brightness in 2026"
    value: "g 19.83, r 19.43; before the fade g 19.83, r 19.33"
---

The entry found a white dwarf that lost 28% of its light in 2018, and left the cause open. It described slow changes over months and years. I measured the star again in the images themselves, and asked three things. Does it also change fast? Does the fade have a colour? What has it done since?

## Findings

**The fade is real.** I measured 1,324 ZTF images, fitting the white dwarf and its neighbour 3.1 arcsec away together, and moving the white dwarf along its known path. The neighbour stays flat in red light. The white dwarf follows the ups and downs the entry reports.

**The star also changes within hours and days.** This is new.

| When | Data | White dwarf | Steady stars |
|---|---|---|---|
| 2 May 2018 | Gaia, two visits 1.8 hours apart | 0.17 +/- 0.03 mag fainter | neighbour 0.00; 108 stars, none above 0.084 |
| 22 to 24 June 2018 | ZTF red, 84 and 87 images | 0.23 +/- 0.01 mag fainter | neighbour 0.02 |
| 3 to 8 June 2019 | DECam green | 0.15 mag fainter | 28 stars, none above 0.023 |
| April to July 2021 | DECam near-infrared (i) | 0.08 mag fainter | typical 0.008 |

On the middle night of the three in June 2018 the star was in between, so it was sliding down.

Gaia shows the same thing in general. In its 61 closely spaced visits after the fade, the star scatters by 0.033 +/- 0.005 mag more than its measuring errors. I ran 116 other stars of similar brightness, seen on the same scans, through the same test. The largest gave 0.027, and the neighbour gave 0.011.

**The fade has no colour.** I compared green and red light in 33 periods of 60 days.

| Cause | Green change / red change |
|---|---|
| Measured | 1.02 +/- 0.07 |
| Same dimming in all colours | 1.00 |
| Cooler or spotted surface | 1.33 |
| Fine dust, as between the stars | 1.39 |

Fine dust and a cooler surface are both 4 to 5 sigma away. What is left is something that blocks all colours alike: grains larger than about half a micron, or solid pieces.

**It is almost back.** The ZTF images run to October 2026, a year past the light curves the entry used.

| | Before the fade (Pan-STARRS) | Faintest (2021) | 2026 |
|---|---|---|---|
| Green | 19.83 | 20.38 | 19.83 |
| Red | 19.33 | 19.91 | 19.43 |

The entry saw a hint of this in ATLAS, which cannot separate the two stars. Here they are separate, and it is the white dwarf that recovered.

**What this means.** Sudden steps within hours, no colour, metals on the surface and a slow recovery are all what a cloud of broken-up rock passing in front of the star would give. This makes debris the best explanation, but it is not proof. No single dip has been followed from start to end.

**No repeat period.** I searched the Gaia visits for a repeating signal between 1.5 hours and 50 days. The best one is no better than in shuffled data (95% of shuffles do as well). So a spinning spotted star is not supported.

## Controls

- **Made-up colours.** I gave the same weeks the colour of no-colour dimming, fine dust and a cooler surface, with the real errors. The method returned 1.00, 1.39 and 1.33, each within 0.06.
- **Made-up periods.** A steady wave as strong as the flicker would have stood out in 78% of tries. So a steady period is unlikely, not excluded.
- **Neighbour.** It was fitted in the same way in every image. In red light it stays within 0.05 mag in 85% of the well-measured periods, and always within about 0.1.
- **Errors.** My raw ZTF errors were too large. I scaled them by 0.56, so that the neighbour's scatter within a night comes out right.
- **Second opinion on DECam.** The NOIRLab Source Catalog, made with other software, gives a drop of 0.12 mag for the same two images, and 0.02 for the neighbour.

## Limits

- Gaia has only 14 closely spaced visits before the fade. They are too few to say whether the star flickered then too.
- Green ZTF images are weaker, and the neighbour there scatters more from night to night than its errors allow. I therefore make no claim about fast changes from green ZTF data.
- Pan-STARRS and ZTF filters differ a little. The comparison with the time before the fade is good to about 0.1 mag, so the red light may or may not be fully back.
- If unseen fine dust and large grains were mixed, a small share of fine dust could hide in the error.
- I did not look for heat from dust. The star is faint and the field is crowded for WISE.

## Next steps

Watch the star for several full nights with a camera that takes an image every minute or so. Debris would show as dips lasting minutes to hours, perhaps repeating every few hours. A new spectrum, now that the star is bright again, would show whether the metal lines changed.
