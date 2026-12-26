---
id: gaia-dr4-513892394595822464-pulsating-escape-candidate
name: "Gaia DR4 513892394595822464, a pulsating star on an escape-speed list"
short_description: "A star moving at about 520 km/s through the Milky Way pulsates every 2.3 hours"
claim: "Gaia DR4 513892394595822464, a published candidate for escape from the Milky Way with a speed of about 520 km/s, is a pulsating star of Delta Scuti type. ZTF shows a 2.2967-hour pulsation at the same frequency as Gaia DR4. Among the 161 stars on the published list, it is the only one that Gaia DR4 classes as such a short-period pulsator."
claim_type: measurement
kind: pulsating high-velocity star
hunt: galactic-centre-cluster-hvs
uat:
  - Hypervelocity stars
  - Delta Scuti variable stars
  - Runaway stars
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 35.572465
  dec_deg: 62.756159
  epoch_mjd: null
identifiers:
  - "Gaia DR4 513892394595822464"
  - "2MASS 02221742+6245217"
summary_rows:
  - label: Pulsation in ZTF
    value: "10.44958 per day, one cycle in 2.2967 hours"
    dim: "Gaia DR4 lists 10.449517 per day"
  - label: Half amplitude
    value: "12 mmag in green, 9 mmag in red"
    dim: "signal-to-noise ratio 14; a weaker second signal at 12.7546 per day"
  - label: Control
    value: "11 neighbour stars, at most 0.9 mmag at this frequency"
    dim: "their strongest peaks reach a ratio of 4.7"
  - label: Speed around the Milky Way's centre
    value: "517 ± 4 km/s"
    dim: "555 km/s without the parallax correction of Gaia DR4"
  - label: Speed relative to its surroundings
    value: "about 320 km/s"
    dim: "mostly in the direction of the Milky Way's rotation"
  - label: Other stars on the list
    value: "51 of 161 are pulsating red giants in Gaia DR4"
    dim: "none is classed as an RR Lyrae star"
viewer_data:
  plot:
    mode: scatter
    title: "Mean ZTF brightness through one 2.2967-hour cycle"
    x_label: "Pulsation phase"
    y_label: "Brightness change (mmag, fainter is down)"
    invert_y: true
    series:
      - label: "ZTF green"
        points: [[0.031, 13.7], [0.094, 9.8], [0.156, 4.5], [0.219, 0.4], [0.281, -3.5], [0.344, -6.8], [0.406, -7.0], [0.469, -10.7], [0.531, -13.5], [0.594, -9.7], [0.656, -4.3], [0.719, -0.2], [0.781, 3.4], [0.844, 7.2], [0.906, 11.4], [0.969, 11.5]]
      - label: "ZTF red"
        points: [[0.031, 7.2], [0.094, 3.1], [0.156, 2.8], [0.219, -1.0], [0.281, -2.6], [0.344, -6.5], [0.406, -8.9], [0.469, -7.7], [0.531, -9.7], [0.594, -8.8], [0.656, -5.0], [0.719, -1.4], [0.781, 4.2], [0.844, 5.0], [0.906, 8.5], [0.969, 6.7]]
reproduce:
  command: "python findings/code/gaia-dr4-513892394595822464-pulsating-escape-candidate/analyze.py"
  files:
    - path: findings/code/gaia-dr4-513892394595822464-pulsating-escape-candidate/analyze.py
      label: "Repeats the pulsation search, neighbour check, speed and class counts"
    - path: findings/code/gaia-dr4-513892394595822464-pulsating-escape-candidate/ztf.csv
      label: "ZTF light curve of the star"
    - path: findings/code/gaia-dr4-513892394595822464-pulsating-escape-candidate/ztf_neighbours.csv
      label: "ZTF light curves of 11 neighbour stars"
    - path: findings/code/gaia-dr4-513892394595822464-pulsating-escape-candidate/listed_stars.csv
      label: "The 161 listed stars with Gaia DR4 variability classes"
  data_inputs: "ZTF light curves from the SNAD ZTF database; Gaia DR4 (ESA archive); star list from the source files of arXiv 2612.25759; 2MASS"
credit:
  observed_by: "Zwicky Transient Facility, ESA Gaia"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "Fu et al. (2026) listed the star as an escape candidate, and Gaia DR4 classed it as variable; the link and the ZTF confirmation are by SputnikKaputtnik"
data:
  survey: "ZTF, Gaia"
  release: "Gaia DR4; ZTF public data release served by SNAD (latest version on 2026-12-25)"
  usage_rules: "Public archive data; credit ZTF, SNAD and ESA/Gaia/DPAC."
known_check:
  date: "2026-12-25"
  sources: ["Skydex", "arXiv"]
  result: "The Skydex entry gaia-dr4-escaping-stars-falling-inward names this star but not its pulsation. The paper with the list (arXiv 2612.25759) does not give the star's number in its text, and arXiv abstract searches for fast Delta Scuti stars gave no match. SIMBAD and NED were not reachable."
reported_to: "not yet"
---

## Plain-language summary

A recent paper lists 161 stars that may be fast enough to leave the Milky Way. One of them gently swells and shrinks every 2.3 hours. Such stars are hotter and usually younger than the Sun, so this star was probably thrown out of the Milky Way's disc.

## Introduction

[Fu et al. (2026)](https://arxiv.org/abs/2612.25759) searched Gaia DR4 for stars above the escape speed. An [earlier Skydex entry](https://skydex.org/gaia-dr4-escaping-stars-falling-inward) showed that distance errors can explain most of the list. This star has by far the smallest relative distance error on the list, so it deserves a closer look. Pulsation gives an independent clue to what kind of star it is.

## Methods

We looked up the Gaia DR4 variability class of all 161 stars. For the pulsating star we searched the ZTF light curve for all periods between 1 and 8 hours. We ran the same search on 11 neighbour stars. We then calculated the speed from the Gaia position, motion, parallax and radial velocity.

## Results

**Pulsation.** The strongest ZTF signal lies at 10.44958 cycles per day. Gaia DR4 gives 10.449517 from its own data. The signal is stronger in green than in red, as expected for a pulsating star. The neighbour stars do not show it.

**Type.** Gaia DR4 gives a temperature of about 7,350 K and a 99 % probability for the Delta Scuti or SX Phoenicis class. With the Gaia distance of 2.05 kpc and an estimated 1.3 mag of dust dimming, the star has an absolute magnitude of about 0.4. That is too bright for a typical SX Phoenicis star, an old star of similar type.

**Motion.** The star is only about 80 pc from the plane of the disc. It moves at 517 km/s, with 471 km/s along the rotation and 196 km/s at right angles to the disc. It is about 320 km/s faster than its surroundings.

**The rest of the list.** Gaia DR4 classes 51 stars as pulsating red giants. This is no excess: about 50 are expected from ordinary Gaia stars of similar brightness, colour and position.

## Discussion

A normal metal content, high brightness and a place in the disc fit a fairly young star that was ejected from the disc, for example by a supernova in a close pair or by an encounter in a star cluster. We did not test these origins.

Whether it will escape is open. It is above the escape speed in one common model of the Milky Way but bound in a heavier one.

The pulsation does not confirm the distance. The [relation between period and brightness](https://arxiv.org/abs/1904.08101) for the basic pulsation predicts a star about 1.2 mag fainter. The star must therefore pulsate in a higher mode, or its distance or dust dimming is wrong. A spectrum would show its mass, age and chemical make-up.
