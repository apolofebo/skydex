---
id: supernovae-that-changed-late
name: "Three supernovae that changed late: SN 2004et brightened in radio at age 20, PTF10xfl faded, SN 2024pkt brightened again"
batch_count: 3
short_description: "VLASS and ASKAP independently detected supernova PTF10xfl 7 to 13 years on; VLASS alone saw SN 2004et brighten"
claim: "SN 2004et, a Type IIP supernova, brightened 2.5-fold at 3 GHz between ages 15 and 20 years, seen by one telescope, VLASS. VLASS and ASKAP independently detected the Type IIb supernova PTF10xfl 7 to 13 years after its explosion, and ZTF and SPHEREx show SN 2024pkt growing brighter again."
claim_type: characterization
kind: supernovae with late changes
uat:
  - Core-collapse supernovae
  - Type II supernovae
  - Radio transient sources
  - Circumstellar matter
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/supernovae-that-changed-late/figure.webp"
  figure_caption: "Top: radio brightness of SN 2004et and PTF10xfl against their age. Bottom left: SN 2024pkt in ZTF, red and green light; small dots are single red images, large marks are means (red: filled for ZTF field 598, open for field 1594), and the dashed line is the red light that the decay of radioactive cobalt would leave. Bottom right: change of the infrared light of SN 2024pkt with its galaxy in SPHEREx (purple) and of four other galaxies (grey). Bars are 1 standard error."
coords:
  ra_deg: 308.855667
  dec_deg: 60.121594
  epoch_mjd: null
identifiers:
  - "SN 2004et"
  - "PTF10xfl"
  - "PTF 10xfl"
  - "SN 2024pkt"
  - "ZTF24aawakwl"
  - "ATLAS24lex"
  - "RACS-DR1 J021949.2+151740"
  - "RACS-MID1 J021949.3+151741"
  - "NGC 6946"
  - "LEDA 1480729"
  - "WISEA J231839.07+155734.2"
summary_rows:
  - label: SN 2004et
    value: "1.10 to 2.80 mJy at 3 GHz"
    dim: "Type IIP, 7.7 Mpc; ages 15 to 20 years; VLASS alone"
  - label: PTF10xfl
    value: "1.2 to 0.3 mJy at 3 GHz"
    dim: "Type IIb, redshift 0.04 to 0.05; VLASS and ASKAP"
  - label: SN 2024pkt
    value: "r 19.76 to 19.42"
    dim: "Type II, redshift 0.025; ZTF and SPHEREx; days 315 to 690"
  - label: Cause
    value: "late collision with gas (possible)"
    dim: "SN 2004et: a compact source is as open; no late spectra of the other two known to us"
reproduce:
  command: "python3 findings/code/supernovae-that-changed-late/verify.py"
  files:
    - path: findings/code/supernovae-that-changed-late/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/supernovae-that-changed-late/objects.csv
      label: "The three supernovae: position, type, distance, date of the explosion"
    - path: findings/code/supernovae-that-changed-late/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/supernovae-that-changed-late/radio.csv
      label: "SN 2004et and PTF10xfl: VLASS, ASKAP and LOFAR measurements"
    - path: findings/code/supernovae-that-changed-late/vlass_inband.csv
      label: "SN 2004et: brightness and its slope with frequency inside the VLASS band"
    - path: findings/code/supernovae-that-changed-late/vlass_field_sources.csv
      label: "Five other sources in the VLASS images of SN 2004et"
    - path: findings/code/supernovae-that-changed-late/webb.csv
      label: "SN 2004et: change in three Webb filters, 2022 to 2023"
    - path: findings/code/supernovae-that-changed-late/ztf_images.csv
      label: "SN 2024pkt: brightness in each ZTF difference image"
    - path: findings/code/supernovae-that-changed-late/ztf_means.csv
      label: "SN 2024pkt: ZTF means, both fields together and apart"
    - path: findings/code/supernovae-that-changed-late/ztf_positions.csv
      label: "SN 2024pkt: place of the light in stacked ZTF images"
    - path: findings/code/supernovae-that-changed-late/galaxy_centre.csv
      label: "Middle of the galaxy of SN 2024pkt in five catalogues"
    - path: findings/code/supernovae-that-changed-late/spherex_exposures.csv
      label: "SN 2024pkt and four other galaxies: SPHEREx, 3.8 to 5 micrometres"
    - path: findings/code/supernovae-that-changed-late/host_level.csv
      label: "SPHEREx against WISE images from before the explosion"
    - path: findings/code/supernovae-that-changed-late/neowise_visits.csv
      label: "The galaxy of SN 2024pkt in NEOWISE, 2013 to 2024"
    - path: findings/code/supernovae-that-changed-late/vlass_photometry.py
      label: "From the VLASS images to the brightness"
    - path: findings/code/supernovae-that-changed-late/ztf_photometry.py
      label: "From the ZTF difference images to the brightness"
    - path: findings/code/supernovae-that-changed-late/ztf_lightcurve.py
      label: "Zero levels and means of the ZTF measurements"
    - path: findings/code/supernovae-that-changed-late/ztf_position.py
      label: "Place of the late light in stacked ZTF images"
    - path: findings/code/supernovae-that-changed-late/spherex_photometry.py
      label: "From the SPHEREx images to the brightness"
    - path: findings/code/supernovae-that-changed-late/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/supernovae-that-changed-late/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "VLASS images (CADC); RACS-low, RACS-mid and RACS-low3 catalogues (VizieR); LoTSS image; ZTF difference images (IRSA); SPHEREx images (IRSA); unWISE and NEOWISE; JWST MIRI images of programmes 2666 and 3772 (MAST)"
credit:
  observed_by: "NRAO VLA Sky Survey (VLASS); ASKAP (RACS); LOFAR (LoTSS); ZTF; SPHEREx; WISE; JWST"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images and catalogues"
  found_by: "The supernovae: S. Moretti (SN 2004et), PTF (PTF10xfl), ATLAS (SN 2024pkt). The late changes: Josh Ludan, with AI agents (Claude)"
data:
  survey: "VLASS; RACS; ZTF; SPHEREx; LoTSS"
  release: "VLASS epochs 1 to 4; RACS-low DR1; RACS-mid DR1; RACS-low3; ZTF images to June 2026; SPHEREx to November 2026"
  usage_rules: "Public data. Cite VLASS and NRAO, CSIRO ASKAP and RACS, LoTSS, ZTF and IRSA, SPHEREx, WISE, JWST and MAST"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS", "arXiv", "OpenAlex full text", "SIMBAD", "VizieR", "Transient name lists 2000 to 2026", "Skydex"]
  result: "Known: the three supernovae and their types. NASA ADS (25 December 2026) lists 13 texts on the radio light of SN 2004et, the newest from 2019, none by title on a late rise; one on PTF10xfl, a search for outbursts before the explosion; two on SN 2024pkt, both TNS reports. PTF10xfl is not among the 19 supernovae of arXiv:2106.09737. The transient lists hold no other report at the three places. None is on Skydex by position. Full log: findings/code/supernovae-that-changed-late/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Most supernovae fade for good within a few years. Three did not: one grew brighter in radio waves between 15 and 20 years after it exploded, one shone strongly in radio 7 to 10 years after it exploded and has faded since, and one is growing brighter again in red and infrared light.

## Introduction

Massive stars can shed gas long before they explode. When the debris reaches that gas years later, the supernova brightens again. Others are known (Stroh et al. 2021, arXiv:2106.09737; Rose et al. 2024, arXiv:2410.01375), lately SN 2007it at age 18 (Acero et al. 2026, arXiv:2604.20076).

## Methods

We measured each supernova in public VLASS and ZTF images and SPHEREx maps, and other sources in the same way. ASKAP values come from the RACS catalogues.

## Results

| Supernova (RA, Dec) | Type, distance | Exploded | What changed | Seen by |
|---|---|---|---|---|
| SN 2004et (308.85567, +60.12159) | IIP, 7.7 Mpc | September 2004 | 3 GHz: 1.10 ± 0.13 (April 2019), 1.56 ± 0.15 (October 2021), 2.80 ± 0.14 mJy (July 2024) | VLASS alone |
| PTF10xfl (34.95592, +15.29495) | IIb, redshift 0.04 to 0.05 | September 2010 | 3 GHz: 1.19 ± 0.12 (October 2017), 1.11 ± 0.16 (August 2020), 0.55 ± 0.14 (February 2023), 0.29 ± 0.17 mJy (October 2025) | VLASS; ASKAP: 1.40 ± 0.24 (0.9 GHz, October 2019), 1.24 ± 0.17 (1.4 GHz, January 2021), 0.95 ± 0.20 mJy (0.9 GHz, January 2024) |
| SN 2024pkt (349.66291, +15.95920) | II, redshift 0.025 | July 2024 | r 19.76 ± 0.05 (days 315 to 450 after the top) to 19.42 ± 0.08 (days 630 to 690), ZTF field 598; 3.8 to 5 µm: up by 0.28 ± 0.08 mJy (days 330 to 700) | ZTF; SPHEREx |

**SN 2004et.** The rise is 5.5 standard errors strong, calibration included; five other sources in the images stay within 5 percent. Only VLASS shows it. Its first radio peak reached 2.5 mJy at 5 GHz in 2004 (Argo et al. 2005, arXiv:astro-ph/0505487); the last published value we know is 1.23 ± 0.07 mJy at 8.4 GHz in February 2005 (Martí-Vidal et al. 2007, arXiv:0705.3853). Inside the VLASS band the light grows with frequency (index +1.9 ± 0.2; the other sources −1.2 to +0.2), so something absorbs the lower frequencies. LOFAR agrees: nothing at 144 MHz (below 0.7 mJy; an ordinary source would give 9). Webb saw no infrared brightening from September 2022 to August 2023. Broad lines at age 10 already pointed to a collision with gas (Long et al. 2019, arXiv:1903.01318).

**PTF10xfl.** With 5 to 7 × 10^28 erg/s/Hz at age 7 to 10 it outshone the median radio peak of supernovae (Bietenholz et al. 2021, arXiv:2011.11737) at least 1,500-fold. It has since lost 62 ± 10 percent at 3 GHz (4.4 standard errors, VLASS only; ASKAP cannot tell). It lies 8 arcsec from the centre of its galaxy. Type and redshift come from Strotjohann et al. (2015, arXiv:1508.04775).

**SN 2024pkt.** Radioactive decay alone would have left r 24 by day 660. Instead the red light stopped fading and rose: 1.4-fold in ZTF field 598 (3.9 standard errors), 1.2-fold in field 1594 from day 305 to 665 (3.6). Green light fell from g 19.7 to 21.2: a red hydrogen line would do that. SPHEREx shows the infrared rise (3.3 standard errors; four other galaxies stay within 0.04 mJy) and, at 4.6 µm, 1.2 ± 0.2 mJy more than the galaxy gave before.

## Discussion

**Interpretation.** Late collisions with shed gas may explain all three. In SN 2004et a compact source in the middle, as in SN 1986J (Bietenholz & Bartel 2017, arXiv:1707.06596), is as open: absorption is shown, its cause is not. In SN 2024pkt a flare of the galaxy's nucleus is unlikely, not excluded: the late light lies 0.1 arcsec from the supernova and 0.4 from the galaxy's middle.

**Known before.** The supernovae and their types. NASA ADS (25 December 2026) shows no title about a late change.

**What would settle it.** For SN 2004et, a second radio telescope to confirm the rise, and intercontinental baselines: a ring 5 to 11 milliarcseconds wide means a collision, a point a compact source. For SN 2024pkt, a spectrum: a broad hydrogen line means a collision.
