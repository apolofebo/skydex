---
id: l-subdwarf-companion-j0542-4125
name: "J054202.8-412537"
short_description: "Likely metal-poor L dwarf at the edge of being a brown dwarf, travelling with a close pair of stars"
claim: "Candidate L subdwarf, J054202.8-412537, 25.9 arcsec (about 4,760 au) from the metal-poor K dwarf Gaia DR3 4804659620591175168 at 184 pc. Both move 134 mas/yr in the same direction. Colours and brightness point to type L3 to L5 of the metal-poor kind, next to the limit between stars and brown dwarfs. Gaia shows the K dwarf to be a 170-day binary, which makes this a triple. The case rests on photometry and motion; there is no spectrum and no parallax of the faint object."
claim_type: new discovery
status: candidate
kind: l-subdwarf-companion-candidate
uat:
  - L dwarfs
  - Substellar companion stars
  - Wide binary stars
  - Trinary stars
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"

viewer: data-plot

coords:
  ra_deg: 85.511517
  dec_deg: -41.426960
  epoch_mjd: 57190.1

identifiers:
  - "NSC DR2 163194_867"
  - "VHS J054202.76-412537.2"
  - "Gaia DR3 4804659620591175168"

images:
  cutouts:
    - src: "findings/assets/l-subdwarf-companion-j0542-4125/2013-12.webp"
      label: "Dec 2013, DECam z"
    - src: "findings/assets/l-subdwarf-companion-j0542-4125/2018-02.webp"
      label: "Feb 2018, DECam z"
  fov_arcsec: 13
  survey: legacy
  blink_surveys: []
  scale_label: "13 arcsec wide; the lower object moves, the upper one is a background star"
  figure: "findings/assets/l-subdwarf-companion-j0542-4125/figure.webp"
  figure_caption: "Left: the system in DECam r, i, z (false colour, saturated star core smoothed). Right: known dwarfs from the UltracoolSheet"

summary_rows:
  - label: separation
    value: "25.9 arcsec, about 4,760 au projected"
    dim: "at 183.6 pc (Gaia DR4 parallax of the star 5.448 ± 0.006 mas)"
  - label: motion
    value: "+40.6 ± 6.6, +130.4 ± 6.6 mas/yr"
    dim: "22 DECam images over 4.3 years; star +47.3, +125.7 (Gaia DR4)"
  - label: brightness
    value: "z = 20.54 (AB), J = 18.40, Ks = 18.38 ± 0.15"
    dim: "M_J = 12.09 at the distance of the star; DECam and VISTA VHS"
  - label: colour
    value: "J - Ks = 0.02 ± 0.16"
    dim: "normal L3 to L5 dwarfs have about 1.5"
  - label: type from colours and brightness
    value: "L3 to L5, extreme subdwarf (esdL)"
    dim: "nearest known match in colour: ULAS J151913.03-000030.0, type esdL4, 2,100 K, 0.081 Msun"
  - label: metallicity of the star
    value: "[Fe/H] -0.8 to -1.4"
    dim: "range of eight published estimates from Gaia spectra"
  - label: inner pair
    value: "170-day orbit, 0.64 and 0.16 Msun"
    dim: "Gaia DR4, from sky positions and velocities together"

viewer_data:
  export_pill: "Colours against known normal and metal-poor dwarfs"
  plot:
    mode: scatter
    x_label: "z - J (magnitudes)"
    y_label: "J - K (magnitudes)"
    legend_pos: top-left
    series:
      - label: "Normal M7 to L8 dwarfs"
        style: points
        color: "#64748b"
        points:
          - [2.53, 1.55]
          - [2.88, 1.78]
          - [2.75, 1.64]
          - [2.48, 1.29]
          - [2.29, 1.09]
          - [2.61, 1.43]
          - [3.58, 2.25]
          - [2.61, 1.27]
          - [2.27, 1.09]
          - [2.99, 2.02]
          - [2.03, 0.99]
          - [2.79, 1.69]
          - [2.80, 1.66]
          - [2.73, 1.62]
          - [3.09, 2.16]
          - [2.25, 1.12]
          - [2.50, 1.25]
          - [2.29, 1.08]
          - [2.73, 1.51]
          - [2.59, 1.39]
          - [2.40, 1.43]
          - [2.27, 1.23]
          - [2.29, 1.30]
          - [2.36, 1.16]
          - [2.37, 1.20]
          - [2.88, 1.89]
          - [2.93, 1.59]
          - [2.40, 1.20]
          - [2.62, 1.28]
          - [2.38, 1.06]
          - [2.84, 1.62]
          - [2.53, 1.31]
          - [2.80, 1.54]
          - [2.16, 1.01]
          - [2.81, 1.64]
          - [2.17, 1.00]
          - [2.50, 1.12]
          - [2.23, 0.87]
          - [2.73, 1.22]
          - [2.37, 1.25]
          - [2.50, 1.26]
      - label: "Known L subdwarfs (metal-poor)"
        style: points
        color: "#1d4ed8"
        points:
          - [1.69, -0.02]
          - [1.80, -0.02]
          - [1.80, 0.38]
          - [1.74, 0.47]
          - [1.70, 0.67]
          - [1.94, 0.66]
          - [2.10, 0.24]
          - [1.95, 0.40]
          - [1.93, 0.62]
          - [2.53, 0.79]
          - [2.32, 0.42]
          - [1.92, 0.71]
          - [2.07, 0.82]
          - [2.66, 1.00]
          - [2.25, 0.87]
          - [2.07, 0.82]
          - [2.84, 1.09]
          - [2.36, 0.73]
      - label: "J054202.8-412537"
        style: points
        color: "#dc2626"
        points:
          - [2.14, 0.02, 0.16]

reproduce:
  command: "python3 findings/code/l-subdwarf-companion-j0542-4125/motion_and_colours.py"
  files:
    - path: findings/code/l-subdwarf-companion-j0542-4125/motion_and_colours.py
      label: "Motion fit, nearest known dwarfs in colour, and type from brightness"
    - path: findings/code/l-subdwarf-companion-j0542-4125/positions.csv
      label: "Position and brightness on each DECam image (NSC DR2)"
    - path: findings/code/l-subdwarf-companion-j0542-4125/colours.csv
      label: "DECam i, z and near-infrared J, K of this object and 59 known dwarfs"
  repo: null
  data_inputs: "Astro Data Lab nsc_dr2.object and nsc_dr2.meas; VHS DR5; UltracoolSheet (Zenodo 15802304); VizieR J/MNRAS/480/5447; Gaia DR4 nss_two_body_orbit and nss_masses"

credit:
  observed_by: "The teams that took the public Dark Energy Camera (DECam) images at the CTIO Blanco 4 m telescope; the VISTA Hemisphere Survey team; ESA Gaia (DPAC)"
  measured_by: "NOIRLab Source Catalog DR2 (Nidever et al. 2021); VHS DR5 (McMahon et al. 2013); Gaia DR3 and DR4; comparison dwarfs from Zhang et al. 2018 (MNRAS 480, 5447) and the UltracoolSheet (Best et al.); picture from Legacy Surveys DR10 (Dey et al. 2019); motion between images measured by Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "NOIRLab Source Catalog (DECam), VISTA Hemisphere Survey, Gaia"
  release: "NSC DR2; VHS DR5; Gaia DR3 and DR4; Legacy Surveys DR10"
  usage_rules: "All public data. This research uses services or data provided by the Astro Data Lab, part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab, operated by AURA under a cooperative agreement with the National Science Foundation. This project used data obtained with the Dark Energy Camera (DECam), constructed by the Dark Energy Survey (DES) collaboration. Based on observations obtained as part of the VISTA Hemisphere Survey, ESO Program 179.A-2010 (PI: McMahon). This work has benefitted from The UltracoolSheet. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium)."

known_check:
  date: "2026-12-24"
  sources:
    - "VizieR (Harvard mirror), all tables at both positions: the faint object appears only in large survey catalogues; no table pairs it with the star"
    - "SIMBAD by position (South African mirror): no object within 72 arcsec"
    - "Washington Double Star Catalog, the 34 pairs of Kiwy et al. 2022 (also from NSC DR2) and the Gaia DR4 list of multiple stars: not listed"
    - "UltracoolSheet v2.1.0: nearest object 3.6 degrees away"
    - "Zhang et al. 2026 (arXiv 2606.00300), Casewell et al. 2026 (arXiv 2612.00379) and Zhang et al. 2026 (arXiv 2612.13405) on metal-poor ultracool dwarfs and companions: not mentioned"
    - "OpenAlex and Zenodo searches for the Gaia number: no match"
    - "The binary nature of the star is known: Gaia DR3 and DR4 orbits, and mass estimates by Perez-Couto et al. 2024 and Bailer-Jones et al. 2026"
    - "Not checked: the ADS full-text search"
  result: "The faint object is in survey catalogues, but neither its nature nor its link to the star is listed in these sources. Not found means not found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
We found what looks like a very rare, ancient kind of object, so light that it sits on the line between a star and a failed star. It travels through space with a pair of old stars 600 light years away, and those stars tell us how far away it is and what it is made of.

## Introduction
L subdwarfs are small, cool objects that formed from gas with few heavy elements. Some are the lightest stars, others are the heaviest brown dwarfs, and models that tell them apart need objects of known composition and distance. A companion gets both from its star. These are scarce: a deep survey of 57 halo stars found none (Zhang et al. 2026). That paper names two known L subdwarf companions, one beside a red dwarf and one beside a white dwarf, and another beside a white dwarf was reported this month (Casewell et al. 2026). We found none beside a K-type or hotter star whose make-up can be measured well.

## Methods
We searched the NOIRLab Source Catalog DR2 for faint objects that share the motion of 83,745 Gaia stars moving 120 to 196 mas/yr. We then measured this one in two DECam images taken 4.2 years apart, fitted all 22 catalogue positions, and compared its colours with 18 known L subdwarfs and 41 normal dwarfs seen by the same camera.

## Results
Between the two images it moved 0.21 arcsec east and 0.52 north; the star predicts 0.19 and 0.53 (chi-square 1.1 for two axes, against 684 for standing still). Among 44,544 catalogue sources of similar brightness within one degree, it is the only one this red that shares the star's motion.

Three clues agree on its nature. The J − Ks colour is about 1.5 magnitudes bluer than that of a normal L4 dwarf, as expected when hydrogen gas absorbs the light near 2 microns. The nearest match in three colours is the esdL4 dwarf ULAS J1519-0000 (chi-square 2.2, against 23 or more for every normal dwarf). The brightness at the star's distance gives L4.3, with a range of L3.1 to L5.4, from the relation of Zhang et al. (2017). The star itself is poor in heavy elements.

ULAS J1519-0000 has a published mass of 0.081 Msun and is counted among nine "transitional" brown dwarfs, which burn hydrogen too weakly to stay steady (Zhang et al. 2018).

## Discussion
The type, temperature and mass are borrowed from look-alikes, not measured. The Ks brightness is a detection of only about 7 sigma from two overlapping VHS images. The WISE data are probably blended with a background star 6 arcsec north, so we do not use them. Our search should contain about two chance matches among its 22 red ones, but the metal-poor colours of both objects make chance unlikely here. The star's orbit in the Milky Way stays close to the disc, so it may belong to the old disc rather than the halo.

A near-infrared spectrum on an 8 m telescope would settle the type, and a radial velocity near +104 km/s would confirm the link.
