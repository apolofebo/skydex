---
id: gaia-dr4-rr-lyrae-check-two-new-streams
name: "RR Lyrae stars in the proposed streams Serpens-24 and CorBor-Serpens"
short_description: "Pulsating stars give two newly proposed star streams little extra support"
claim: "A search of Gaia DR4 finds only one RR Lyrae star on the orbit of the proposed stellar stream Serpens-24, and that star was already listed as a member. CorBor-Serpens has three stars with fitting distance and motion, but an SDSS velocity excludes one of them and only Gaia DR4 1218150208020820480 fits well. The same search finds 11 such stars in the known tails of Palomar 5."
claim_type: null-result
kind: stellar stream membership check
hunt: new-stellar-streams
uat:
  - Stellar streams
  - RR Lyrae variable stars
  - Milky Way stellar halo
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 236.501101
  dec_deg: 24.133262
  epoch_mjd: null
identifiers:
  - "Gaia DR4 1218150208020820480"
  - "Gaia DR4 4358123243900238080"
  - "Gaia DR4 4456515039074017024"
  - "Gaia DR4 3656394719527009920"
summary_rows:
  - label: Serpens-24
    value: "1 RR Lyrae star within 1.5 degrees of the orbit"
    dim: "already a listed member; 0.3 expected by chance"
  - label: CorBor-Serpens
    value: "3 stars within 1.5 degrees of the orbit"
    dim: "0.3 expected by chance; one is excluded by its velocity"
  - label: Best new candidate
    value: "Gaia DR4 1218150208020820480 in CorBor-Serpens"
    dim: "magnitude 17.1, about 20.7 kpc away; expected velocity about +39 km/s"
  - label: Excluded star
    value: "Gaia DR4 4456515039074017024"
    dim: "SDSS velocity -38 km/s, expected about +26 km/s"
  - label: Control
    value: "11 stars in the tails of Palomar 5, plus 11 in the cluster"
    dim: "0.2 expected by chance in the tails"
viewer_data:
  plot:
    mode: scatter
    title: "RR Lyrae stars with fitting distance and motion"
    x_label: "Distance from the orbit on the sky (degrees)"
    y_label: "Number of stars per 1.5 degrees"
    series:
      - label: "Palomar 5 tails (known stream)"
        points: [[0.75, 11], [2.25, 0], [3.75, 2], [5.25, 0], [6.75, 0], [8.25, 0], [9.75, 0], [11.25, 0]]
      - label: "Serpens-24"
        points: [[0.75, 1], [2.25, 0], [3.75, 0], [5.25, 0], [6.75, 1], [8.25, 0], [9.75, 0], [11.25, 0]]
      - label: "CorBor-Serpens"
        points: [[0.75, 3], [2.25, 1], [3.75, 1], [5.25, 1], [6.75, 0], [8.25, 0], [9.75, 1], [11.25, 0]]
reproduce:
  command: "python findings/code/gaia-dr4-rr-lyrae-check-two-new-streams/analyze.py"
  files:
    - path: findings/code/gaia-dr4-rr-lyrae-check-two-new-streams/analyze.py
      label: "Repeats the orbits, star counts and control tests"
    - path: findings/code/gaia-dr4-rr-lyrae-check-two-new-streams/rr_lyrae_ra_low.csv
      label: "Gaia DR4 RR Lyrae stars, western half of the northern Galactic sky"
    - path: findings/code/gaia-dr4-rr-lyrae-check-two-new-streams/rr_lyrae_ra_high.csv
      label: "Gaia DR4 RR Lyrae stars, eastern half"
  data_inputs: "Gaia DR4 RR Lyrae table and variability classes (ESA archive); SDSS DR18 spectrum catalogue; DESI DR1 stellar velocities; published stream parameters"
credit:
  observed_by: "ESA Gaia, Sloan Digital Sky Survey, DESI"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "Both streams were proposed in earlier Skydex entries; this check is by SputnikKaputtnik"
data:
  survey: "Gaia, SDSS, DESI"
  release: "Gaia DR4, SDSS DR18, DESI DR1"
  usage_rules: "Public archive data; credit ESA/Gaia/DPAC, SDSS and DESI."
known_check:
  date: "2026-12-25"
  sources: ["Skydex", "arXiv"]
  result: "No Skydex entry names the three CorBor-Serpens candidate stars. An earlier Skydex search used RR Lyrae stars to look for new streams, not to test these two. The stream names give no match on arXiv. SIMBAD was not reachable."
reported_to: "not yet"
---

## Plain-language summary

Star streams are the remains of small galaxies or star clusters torn apart by the Milky Way. Two new streams were recently proposed. We looked for pulsating stars whose brightness reveals their distance. We found many in a known stream but almost none in the two new ones. This does not disprove them, but it adds little support.

## Introduction

[Serpens-24](https://skydex.org/gaia-dr4-desi-serpens24-halo-stream) and [CorBor-Serpens](https://skydex.org/gaia-dr4-desi-corbor-serpens-stream) were proposed from giant stars and hot old stars with measured velocities. RR Lyrae stars are an independent test because their true brightness is well known. Old streams often contain some.

## Methods

We calculated each stream's orbit from its published position, distance, motion and velocity. We then counted Gaia DR4 RR Lyrae stars within 1.5 degrees of the orbit. Their distance had to agree to about 17 % and their motion on the sky to 0.35 milliarcseconds per year. Distances use the [relation between brightness and metal content](https://arxiv.org/abs/1805.08742).

To estimate chance matches, we repeated the count on 111 copies of each orbit rotated around the Milky Way's centre. We tested the method on the known stream of Palomar 5. The main Gaia catalogue adds 1 % more stars to its special RR Lyrae table; one patch of this addition, south of both orbits, could not be downloaded.

## Results

**Palomar 5.** The search finds 11 stars in the tails and 11 in the cluster, so the method works.

**Serpens-24.** Only Gaia DR4 3656394719527009920 matches, a member already listed in the discovery entry. Its DESI velocity of -8 ± 5 km/s is roughly as expected (+3 km/s).

**CorBor-Serpens.** Three stars match, and none of the 111 rotated orbits has more than two.

- **Gaia DR4 4456515039074017024 is not a member.** SDSS measured -38 ± 5 km/s, while the orbit predicts about +26 km/s. The spectrum was taken in the middle of the pulsation cycle, when the surface moves little, so pulsation is unlikely to explain the gap.
- **Gaia DR4 1218150208020820480 is the best candidate.** It stays a match in 87 % of the orbits when we vary the stream's parameters.
- **Gaia DR4 4358123243900238080 is weaker.** It matches in only 40 % of these orbits.

## Discussion

The result does not rule out either stream. A [separate Skydex search](https://skydex.org/desi-dr1-gaia-dr4-faint-halo-streams-census-null) of DESI stars also recovered both. Streams from small star clusters can contain few or no RR Lyrae stars. The orbits are also uncertain, because we had only average values and no member list for CorBor-Serpens. We chose the search limits ourselves, so the chance estimates are approximate.

The excluded star shows that a matching distance and motion are not enough. One spectrum of Gaia DR4 1218150208020820480 would be a direct test: a member should move at about +39 km/s after correction for pulsation.
