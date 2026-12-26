---
id: wdj2120p1432-red-swing-79-minutes
name: "WDJ212045.12+143207.11: a white dwarf candidate that swings most in red light, every 79 minutes"
short_description: "ZTF and Pan-STARRS independently show a white dwarf candidate swinging every 79 minutes, mostly in red light"
claim: "ZTF (2018 to 2024) and Pan-STARRS (2010 to 2014) independently show the white dwarf candidate WDJ212045.12+143207.11 brightening and fading every 78.73 minutes, by 0.24 and 0.30 mag in red light, 0.13 and 0.17 mag in green and not measurably in the near infrared; Gaia DR4 already lists the period, and Pan-STARRS was tested at it. White dwarfs that glow through strong magnetic fields do this (arXiv:2412.15153), but that is an interpretation: there is no spectrum, and spots or a companion are not ruled out."
claim_type: archival candidate
kind: white dwarf candidate with a colour-dependent periodic light change
uat:
  - White dwarf stars
  - Periodic variable stars
  - Stellar magnetic fields
  - Compact binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/wdj2120p1432-red-swing-79-minutes/figure.webp"
  figure_caption: "Light of the star folded at 78.73 minutes; the rhythm is shown twice. Left: ZTF, averages of many points. Right: Pan-STARRS, single exposures. Grey: the best wave in each colour. In the near infrared neither wave differs from zero."
coords:
  ra_deg: 320.187890
  dec_deg: 14.535173
  epoch_mjd: null
identifiers:
  - "WDJ212045.12+143207.11"
  - "Gaia DR4 1759416413455564672"
  - "Gaia DR3 1759416413455564672"
  - "Gaia DR2 1759416413455564672"
  - "Pan-STARRS objID 125443201879282719"
  - "SDSS DR16 objID 1237678536882062115"
summary_rows:
  - label: Known before
    value: "period, in Gaia DR4"
    dim: "Table vari_classifier_feature: 78.726 minutes; Gaia gives the star no class. White dwarf candidate since Gaia DR2"
  - label: Swing in red
    value: "0.24 ± 0.01 mag (ZTF), 0.30 ± 0.05 (Pan-STARRS)"
    dim: "From brightest to faintest"
  - label: Swing in green
    value: "0.13 ± 0.01 mag (ZTF), 0.17 ± 0.03 (Pan-STARRS)"
  - label: Swing in the near infrared (i)
    value: "below about 0.10 mag"
    dim: "95 % limit, both surveys together"
  - label: Kind
    value: "candidate for cyclotron light"
    dim: "Like the stars of arXiv:2412.15153, which does not list this one. No spectrum"
viewer_data:
  export_pill: "White dwarf candidate with a 79-minute swing, strongest in red"
reproduce:
  command: "python3 findings/code/wdj2120p1432-red-swing-79-minutes/verify.py"
  files:
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/README.md
      label: "What each file is, how the comparison was made, limits"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/verify.py
      label: "Recomputes the quoted numbers (standard library, seconds)"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/ztf.csv
      label: "ZTF light in g, r and i, 2018 to 2024"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/panstarrs.csv
      label: "Pan-STARRS single exposures in g, r, i and z, 2010 to 2014"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/gaia_dr4.csv
      label: "Gaia DR4 light, 66 visits"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/gaia_dr4_period.csv
      label: "Frequencies from Gaia DR4's variability table"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/comparison_ztf.csv
      label: "The same fit for 32 stars nearby, in ZTF"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/comparison_panstarrs.csv
      label: "Pan-STARRS exposures of 25 of them"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/colours.csv
      label: "Mean brightness in three surveys"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/compare.py
      label: "Makes the table for the 32 stars from ZTF files (needs numpy, pandas, astropy)"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/make_figure.py
      label: "Draws the figure"
    - path: findings/code/wdj2120p1432-red-swing-79-minutes/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ZTF light curves (IRSA); Pan-STARRS DR2 detections (MAST); Gaia DR4 epoch photometry and variability tables; mean magnitudes of Pan-STARRS, SDSS and the Legacy Surveys"
credit:
  observed_by: "Zwicky Transient Facility; Pan-STARRS1; ESA Gaia; Sloan Digital Sky Survey; DESI Legacy Imaging Surveys"
  measured_by: "Josh Ludan, with AI agents (Claude), from public light curves"
  found_by: "White dwarf candidate: Gentile Fusillo et al. 2019 and 2021. Period: Gaia DR4 (vari_classifier_feature). Method of finding cyclotron light by its colours: van Roestel et al. 2025. Colours of this star's swing: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; Pan-STARRS; Gaia"
  release: "ZTF light curves, May 2018 to October 2024; Pan-STARRS DR2, May 2010 to May 2014; Gaia DR4"
  usage_rules: "Public data. Credit ZTF and IRSA, Pan-STARRS1 and MAST, ESA/Gaia/DPAC, SDSS and the DESI Legacy Imaging Surveys"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR4 variability tables", "SIMBAD", "VSX (VizieR copy)", "VizieR", "arXiv", "NASA ADS", "DESI DR1", "SDSS", "LAMOST", "yearly transient lists 2000 to 2026", "Skydex"]
  result: "Gaia DR4 lists the period (vari_classifier_feature, 78.726 minutes) but no class for the star. SIMBAD knows it as a white dwarf candidate from two Gaia catalogues (Gentile Fusillo et al. 2019, 2021). It is not in VSX (VizieR copy), in two catalogues of cataclysmic variables (B/cb, V/123A) or in the variable star catalogues of ZTF (J/ApJS/249/18), ATLAS (J/AJ/156/241) and ASAS-SN (II/366). It is not among the 22 stars of arXiv:2412.15153, which finds cyclotron light by the same sign, a folded light curve that differs between g, r and i. NASA ADS full text (23 December 2026): no paper under any of its names. No spectrum found in DESI DR1, SDSS or LAMOST. No transient alert within 8 arcminutes in the yearly lists of 2000 to 2026. No Skydex entry at this position. We found no earlier report of the colours of the swing. Full log: findings/code/wdj2120p1432-red-swing-79-minutes/searches.json."
reported_to: "not yet"
---

## Plain-language summary

This faint star, probably a white dwarf, brightens and fades every 79 minutes: strongly in red light, less in green, not measurably just beyond red. Gaia DR4 already lists the period. We add the odd colours, which make it a candidate of the kind found by van Roestel et al. (2025, arXiv:2412.15153): white dwarfs whose strong magnetic fields make gas glow in a few colours only.

## Introduction

When a companion feeds a little gas to a strongly magnetic white dwarf, electrons circling in the field shine in broad humps at certain colours (cyclotron light). As the white dwarf turns, a hump comes and goes in one filter but not in the next. Van Roestel et al. picked 22 stars from ZTF by this sign and saw such light in the spectra of 19. Ours is not among them.

## Methods

We fitted one wave per colour to ZTF (1,558 points), Pan-STARRS single exposures and Gaia DR4 photometry. "Swing" is the full height from faintest to brightest. ZTF's red light alone gives a period of 78.726 minutes, the same as Gaia DR4's table of variability features. Pan-STARRS has few points: we tested it only at this known period.

## Results

**Two surveys, years apart, show the same pattern.** Swing in magnitudes, in step with the common rhythm:

| Colour | ZTF, 2018 to 2024 | Pan-STARRS, 2010 to 2014 |
|---|---|---|
| Green (g) | 0.13 ± 0.01 | 0.17 ± 0.03 |
| Red (r) | 0.24 ± 0.01 | 0.30 ± 0.05 |
| Near infrared (i) | −0.10 ± 0.09 | 0.06 ± 0.05 |
| Further infrared (z) | no data | 0.02 ± 0.10 |

The minus (out of step) is noise. Gaia's broad filter swings by 0.16 mag. In Pan-STARRS green and red, none of 5,000 random periods fits as well, though red rests on only 12 exposures.

**The colours really differ.** Red exceeds green by 5.7 sigma in ZTF (4.9 by resampling), but only 2.2 sigma in Pan-STARRS alone. Red exceeds i by 3.2 sigma in Pan-STARRS alone, 4.6 sigma with ZTF. The swing in i is below about 0.10 mag (95 % limit). At this period none of 27 comparison stars exceeds 0.04 mag in ZTF red. Of 3,750 waves of equal height in all colours, planted in Pan-STARRS data of 25 neighbours, none came out as uneven.

**The swing is steady.** In ZTF's red light it was 0.25 ± 0.03 mag before July 2021 and 0.23 ± 0.02 after, in step, one hump per 78.73 minutes.

## Discussion

Cyclotron light is our interpretation, not a measurement: it would explain a swing strong in red, weaker in green, gone in i. The mean colours hint at the same extra red light: r − i is −0.40 in Pan-STARRS and −0.41 in SDSS, where a smooth spectrum of the same g − r would give about −0.2. The star could then be a faint polar, a magnetic white dwarf fed by a companion.

- **Heated or distorted cool companion:** should show more in i, not less.
- **Plain spot on the white dwarf:** should change i almost as much as red.
- **But:** van Roestel et al. warn that simple waves like this can also come from spots or a distorted companion; they dropped 6 of 28 candidates, most likely spotted stars.

**Limits.** There is no spectrum. That this is a white dwarf rests on Gaia's colour and distance (about 1300 light-years, absolute magnitude 11.9).

One spectrum from 4000 to 9000 Å at red maximum would decide: broad humps mean cyclotron light, split hydrogen lines a magnetic white dwarf with spots.
