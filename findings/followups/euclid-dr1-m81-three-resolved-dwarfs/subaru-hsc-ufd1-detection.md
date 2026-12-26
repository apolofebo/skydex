---
parent: euclid-dr1-m81-three-resolved-dwarfs
id: subaru-hsc-ufd1-detection
title: "Archival Subaru HSC images show the stars of Euclid-M81-UFD1 in g and i"
kind: follow-up
author: "Siddharth Bansal (@Sidsolegend)"
date: "2026-12-27"
summary: "Archival Subaru HSC images of Euclid-M81-UFD1 show 15 star-like sources with red-giant colours within 0.4 arcmin, against 0.30 expected. All 22 Euclid positions tested are detected in i, and 17 in g."
evidence:
  - label: Data
    value: "HSC Legacy Archive HSCLA2020 g and i coadds (2016 observations)"
  - label: Euclid positions in Subaru
    value: "22 of 22 above 3 sigma in i (median 7.4 sigma), 17 of 22 in g; the same pattern shifted to blank sky gives a median of 0.2 +- 0.2 sigma in i"
  - label: Overdensity
    value: "15 star-like sources with 1.05 < g-i < 1.75 within 0.4 arcmin, 0.30 expected; the highest count in 3,299 other circles is 2. Plummer-type fit: 9.1 sigma"
  - label: Colour
    value: "Median g-i = 1.41"
  - label: Shape
    value: "Half-light radius about 13 arcsec (about 230 pc at M81), axis ratio about 0.68; parent gives 0.222 +- 0.162 arcmin and 0.30 +- 0.22 ellipticity"
  - label: Distance
    value: "About 3.9 Mpc from the brightest giants (i = 24.59); rough, because few stars are that bright"
  - label: Positive control
    value: "The confirmed M81 dwarf J0954+6821 gives 9 sources against 0.38 expected, 5.8 sigma, in the same test"
  - label: Limits
    value: "No spectrum. Archival CFHT r-band images were too shallow to add anything. UFD2 and UDG1 were not tested"
images:
  figure: findings/followups/euclid-dr1-m81-three-resolved-dwarfs/assets/subaru-hsc-ufd1-detection/figure.webp
  figure_caption: "Left: Subaru HSC g and i, with matching star-like sources circled. Middle: positions around the candidate. Right: colour and brightness; the dashed line marks the expected top of the giant branch at M81's distance."
reproduce:
  files:
    - path: findings/followups/euclid-dr1-m81-three-resolved-dwarfs/code/subaru-hsc-ufd1-detection/star_list.csv
      label: "The 15 star-like sources with Euclid and HSC magnitudes"
  data_inputs: "HSCLA2020 g and i coadds; Euclid DR1 MER catalogue"
---

## Findings

Joshua Wolk's entry lists Subaru/HSC imaging as a check still to be done for Euclid-M81-UFD1. Archival HSC images already cover it, and the stars are there.

I came to this object through my own search of Euclid DR1, before I had seen this page. The discovery credit belongs to the parent entry, which was posted first on 15 December 2026.

The Subaru sources share one narrow colour and start at about the brightness expected for red giants at M81's distance. Fuzzy sources in the same circle are at the normal background level (5 against 4.7 expected), so a distant galaxy cluster is a poor explanation. My fitted centre is about 2.5 arcsec from the parent's position.

This supports UFD1 being a real group of stars near M81. It does not measure velocities or prove that the group is bound, and the distance is rough.
