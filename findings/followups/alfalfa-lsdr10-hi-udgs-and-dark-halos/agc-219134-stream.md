---
parent: alfalfa-lsdr10-hi-udgs-and-dark-halos
id: agc-219134-stream
title: Dark-halo candidate AGC 219134 overlaps a previously mapped H I stream
kind: follow-up
author: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI)
date: '2026-12-25'
summary: AGC 219134 lies inside the same AGES contour as two peaks attributed to a gas stream. The mapped velocities contain 1.359 Jy km/s of the ALFALFA line. I would flag possible confusion before counting this object as an isolated dark halo.
evidence:
  - label: Arecibo sky map
    value: All 26 closed traces of the 0.3 Jy km/s per beam contour enclose AGC 219134 and both AGES peaks.
  - label: Beam overlap test
    value: Two point sources 8.62′ apart contribute at most 0.019 Jy km/s per beam on their bisector in an ideal 3.5′ Gaussian beam.
  - label: SDSS optical spectra
    value: At 278 and 345 projected kpc, two galaxies have Hα velocities of 6,639 ± 3 and 6,687 ± 10 km/s. ALFALFA gives 6,640 km/s.
images:
  figure: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/assets/agc-219134-stream/field.webp
  figure_caption: Gold marks the ALFALFA centroid on Legacy Surveys DR10. The teal outlines trace the 0.3 and 0.5 Jy km/s per beam levels around the two stream peaks in Cortese et al. (2008), Figure 14 left.
  crosshair: false
reproduce:
  command: python3 findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/replay.py
  files:
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/README.md
      label: README.md
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/ages.csv
      label: ages.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/alpha.csv
      label: alpha.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/controls.py
      label: controls.py
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/fast.csv
      label: fast.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/field_ages.csv
      label: field_ages.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/field_alpha.csv
      label: field_alpha.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/figures.py
      label: figures.py
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/optical.csv
      label: optical.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/outlines.csv
      label: outlines.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/radio.csv
      label: radio.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/rebuild.py
      label: rebuild.py
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/replay.py
      label: replay.py
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/requirements.txt
      label: requirements.txt
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/sky.csv
      label: sky.csv
    - path: findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/code/agc-219134-stream/sources.csv
      label: sources.csv
  data_inputs: AGES Abell 1367 Figure 14 and catalogs, ALFALFA alpha.100 and NED spectrum, FASHI DR2, SDSS DR17 spectra and Legacy Surveys DR10 imaging.
---

## Why this changes the shortlist

AGC 219134 has the strongest lower limit on H I mass relative to optical light among the five candidates, **M_HI/L_g > 463.8** in solar units. Its optical limit stands. The question is whether the gas belongs to a single isolated object.

[Kwon et al.](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FApJS%2F279%2F38%2Ftable1&AGC=219134) already noted nearby CGCG 97-027. [Cortese et al. (2008)](https://arxiv.org/pdf/0711.0684#page=19) associated two optically blank H I peaks with a stream extending north from CGCG 97-021. Registering their map places AGC 219134 **54.8″ from AGES J113614+195910**, inside the contour that also encloses J113626+195102, 9.54′ away.

The northern peak differs by 73 km/s. Only one of 42 other reciprocal ALFALFA–AGES matches in the original field has both offsets at least this large. Five of 63 shifted positions also yield matches within 3′ and 100 km/s. A catalog association alone is ambiguous.

## Can the beam explain the outline?

Two unresolved peaks at their published fluxes in a 3.5′ Gaussian beam fall well short of the 0.3 contour between them. Reaching that level requires a beam at least 6.01′ wide in this model. But combining stronger emission, shifted centers and sidelobes can reach 0.3. Shrinking the traced outline by just 30″ per side disconnects it. The map integrates many velocities and cannot prove a physical bridge.

![ALFALFA H I channels and two SDSS Hα fits on a common optical velocity scale](findings/followups/alfalfa-lsdr10-hi-udgs-and-dark-halos/assets/agc-219134-stream/spectra.webp)

## Independent checks

AGES and ALFALFA made separate observations with the same Arecibo telescope. Integrating the archived ALFALFA profile over the AGES map interval gives **1.359 Jy km/s** against 1.37 ± 0.09 cataloged. [FAST also detects a line](https://skydex.org/fashi-alfalfa-position-dependence#followup-kwon-recovery) at 6,666 km/s, but repeats the ALFALFA coordinates exactly.

The two SDSS galaxies lie outside the parent's 250 kpc threshold at 99.5 Mpc. Their Hα lines place local gas in the same velocity interval. CGCG 97-021's Hα fit differs from its pipeline velocity by 45 km/s.

**Flag possible confusion.** A resolved 21 cm velocity map could distinguish a separate rotating system from gas following the group stream. A bound object along this sightline remains possible.
