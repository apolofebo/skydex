---
id: fast-line-widths-hubble-constant-drift
name: "FAST line widths would bend the Hubble constant unless converted"
short_description: "Unconverted hydrogen line widths from the FAST telescope would make the Hubble constant seem to rise with distance"
claim: "Replacing the hydrogen line widths in the Cosmicflows-4 Tully-Fisher catalogue with the published widths of the FAST catalogue FASHI DR2 makes the inferred Hubble constant rise by 9.1 +/- 0.8 % between recession velocities of 3,000-6,000 and 12,000-20,000 km/s. After multiplying the FAST widths by (1+z)^2, the change is -0.8 +/- 0.6 %. FASHI gives widths in the radio velocity convention, while ALFALFA uses the optical one."
claim_type: measurement
kind: distance-scale systematic
hunt: resolve-hubble-tension
uat:
  - Hubble constant
  - Galaxy distances
  - H I line emission
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-26"
viewer: data-plot
summary_rows:
  - label: Published FAST widths
    value: "Hubble constant appears to rise by 9.1 +/- 0.8 %"
    dim: "from 3,000-6,000 to 12,000-20,000 km/s"
  - label: Converted widths
    value: "change of -0.8 +/- 0.6 %"
    dim: "after multiplying by (1+z)^2"
  - label: Sample
    value: "7,027 galaxies in Cosmicflows-4 and FASHI DR2"
  - label: Existing Cosmicflows-4 widths
    value: "no drift found in the widths taken from ALFALFA"
    dim: "checked on 2,725 galaxies"
viewer_data:
  plot:
    mode: scatter
    title: "Hubble constant if FAST widths replace the Cosmicflows-4 widths"
    x_label: "Recession velocity (km/s, bin centre)"
    y_label: "Change of the Hubble constant (%)"
    series:
      - label: "FAST widths as published"
        points: [[4500, 4.4], [7500, 7.3], [10500, 10.7], [14000, 13.9]]
      - label: "FAST widths converted"
        points: [[4500, -0.9], [7500, -1.0], [10500, -1.0], [14000, -1.7]]
reproduce:
  command: "python findings/code/fast-line-widths-hubble-constant-drift/analyze.py"
  files:
    - path: findings/code/fast-line-widths-hubble-constant-drift/analyze.py
      label: "Repeats all width comparisons and the effect on the Hubble constant"
    - path: findings/code/fast-line-widths-hubble-constant-drift/error_units.py
      label: "Checks the velocity unit inside the FASHI catalogue"
    - path: findings/code/fast-line-widths-hubble-constant-drift/cosmicflows4_pairs.csv
      label: "Line widths of 7,027 galaxies in Cosmicflows-4 and FASHI"
    - path: findings/code/fast-line-widths-hubble-constant-drift/alfalfa_pairs.csv
      label: "Line widths of 8,712 galaxies in ALFALFA and FASHI"
    - path: findings/code/fast-line-widths-hubble-constant-drift/adhi_pairs.csv
      label: "Line widths of 2,725 galaxies in ALFALFA and the All Digital HI catalogue"
  data_inputs: "FASHI DR2; ALFALFA alpha.100; Cosmicflows-4 Tully-Fisher catalogue (VizieR J/ApJ/902/145); All Digital HI catalogue (VizieR J/AJ/138/1938)"
credit:
  observed_by: "FAST (FASHI), Arecibo (ALFALFA) and the telescopes behind the All Digital HI catalogue"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "Wentao Li first reported the difference in velocity convention on Skydex (2026-12-25); its effect on Tully-Fisher distances was measured by SputnikKaputtnik"
data:
  survey: "FASHI, ALFALFA, Cosmicflows-4"
  release: "FASHI DR2, ALFALFA alpha.100, Cosmicflows-4 (Kourkchi et al. 2020)"
  usage_rules: "Public catalogue data; credit FASHI, ALFALFA and Cosmicflows-4."
known_check:
  date: "2026-12-26"
  sources: ["Skydex", "arXiv"]
  result: "A Skydex follow-up by Wentao Li (hiradio-widths, 2026-12-25) already showed that FASHI and ALFALFA widths use different velocity conventions. We found no earlier estimate of the effect on Tully-Fisher distances or the Hubble constant."
reported_to: "not yet"
---

## Plain-language summary

The faster a spiral galaxy rotates, the brighter it is. Its rotation, read from the width of a radio line of hydrogen, therefore gives its distance. The FAST telescope now offers such widths for more than 150,000 sources, but on a different velocity scale from the older catalogue made at Arecibo. Anyone who mixes the two would find a false change in the expansion rate of the universe. One simple factor removes it.

## Introduction

The Tully-Fisher relation links the rotation of a spiral galaxy to its luminosity. It is one way to measure the Hubble constant, the present expansion rate. [Cosmicflows-4](https://arxiv.org/abs/2009.00733) uses it for about 10,000 galaxies.

[FASHI DR2](https://arxiv.org/abs/2606.31539) offers 156,411 new hydrogen sources. [Wentao Li showed on Skydex](https://skydex.org/fashi-dr2-flux-errors-and-snr#followup-hiradio-widths) that its line widths follow the radio velocity convention, while [ALFALFA](https://arxiv.org/abs/1805.11499) uses the optical one. For the same line, the optical width is larger by (1+z)², where z is the redshift. Here we measure what this does to distances.

## Methods

We matched Cosmicflows-4 with FASHI within 2 arcminutes and 100 km/s. We kept 7,027 galaxies with a FASHI signal-to-noise ratio above 10. We then replaced each Cosmicflows-4 width with the FASHI width minus 6 km/s, the shift Cosmicflows-4 applies to ALFALFA widths. The [published i-band slope](https://arxiv.org/abs/2004.14499) of -8.32 magnitudes per factor of ten in width turns the difference into a change in distance. We used medians, so a few badly measured lines have little influence.

## Results

| Recession velocity (km/s) | Change of the Hubble constant, widths as published | After multiplying by (1+z)² |
|---|---|---|
| 3,000-6,000 | +4.4 ± 0.1 % | -0.9 ± 0.2 % |
| 6,000-9,000 | +7.3 ± 0.2 % | -1.0 ± 0.2 % |
| 9,000-12,000 | +10.7 ± 0.3 % | -1.0 ± 0.4 % |
| 12,000-20,000 | +13.9 ± 0.8 % | -1.7 ± 0.6 % |

**The published widths create a false trend.** The Hubble constant would seem to rise by 9.1 ± 0.8 % from the first to the last bin. After the conversion, -0.8 ± 0.6 % remains.

**The trend follows the expected power of (1+z).** The convention predicts an exponent of -2. We find -1.91 ± 0.10 against Cosmicflows-4. In the northern sky that ALFALFA did not cover, the value is -2.0 ± 0.4. Against ALFALFA it is -1.99 ± 0.09 for strong signals and -1.81 ± 0.07 for all.

**The FASHI catalogue confirms the unit itself.** Its velocity errors are calculated from the line widths. The catalogue also gives them in megahertz. The two agree exactly with the radio formula at every redshift. The optical formula would be off by 16 % at the highest redshifts.

**Cosmicflows-4 shows no such drift.** It shifts ALFALFA widths by a constant 6 km/s, without a redshift term. Compared with the redshift-corrected All Digital HI widths, the remaining exponent is +0.12 ± 0.10.

## Discussion

We know of no published Hubble constant based on FASHI widths, so this is a warning and not a correction of an existing result. It does not explain the Hubble tension. The effect would be similar in size to that tension, which is about 8 %.

Anyone combining the catalogues should multiply FASHI widths by (1+z)² first. FASHI fluxes are also summed over velocity channels, so they may need the same check. We did not test this.

There are limits. The surveys measure line widths in different ways, which can cause small trends of their own. From the conventions alone, the comparison of ALFALFA with All Digital HI should show an exponent of +1, not +0.12. We also changed only the widths and did not refit the Tully-Fisher relation. A new calibration would absorb a constant offset, but not a trend with distance.
