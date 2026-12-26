---
id: gaia-dr4-escaping-stars-falling-inward
name: Most of the newest "escaping" stars in Gaia DR4 are not escaping
short_description: 69 of 161 stars listed as leaving the Milky Way are falling inward, and distance errors alone explain the list
claim: "The 161 stars published as probably unbound from Gaia DR4 (Fu et al. 2026) do not move like escaping stars: 69 are falling towards the Galactic centre (43%, against 0 to 19% for simulated escapers from the centre or the disc) and 7 have more than half their speed along our line of sight (81 to 100 expected). At most 26 can be genuine escapers (95% confidence), and a model of bound stars with ordinary parallax errors makes a list like it."
claim_type: independent test of a published result
kind: hypervelocity-star-audit
uat:
- Hypervelocity stars
- Stellar kinematics
- Milky Way dynamics
- Astrometry
moving: false
hunt: galactic-centre-cluster-hvs
discoverer: Wentao Li (@VictorLiwentao)
discovered_date: '2026-12-24'
viewer: figure
images:
  figure: findings/assets/gaia-dr4-escaping-stars-falling-inward/flight.webp
  figure_caption: "Left: the 161 published stars flown forward 13 million years at their published distances and speeds. Orange stars are falling towards the Galactic centre today. Right: the same stars as their parallaxes are raised by up to one published error. The white line is the escape speed."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
- label: falling inward
  value: "69 of 161"
  dim: "65 of them with > 95% confidence"
- label: along line of sight
  value: "7 of 161"
  dim: "81 to 100 expected for real escapers"
- label: genuine escapers
  value: "at most 26 of 161"
  dim: "95% confidence"
- label: parallax shift to be bound
  value: "0.38 of the error (median)"
  dim: "154 of 161 need one error or less"
viewer_data: {}
reproduce:
  command: python3 findings/code/gaia-dr4-escaping-stars-falling-inward/reproduce.py
  files:
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/README.md
    label: What each file is, the Gaia query and the model choices
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/reproduce.py
    label: All three tests and the limit
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/figure.py
    label: Draws the comparison figure
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/results.json
    label: Every number quoted here
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/stars_161.csv
    label: Direction, line-of-sight share and shift needed for each star
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/published_161.csv
    label: The authors' table
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/parent_1.csv
    label: 13,645 fast Gaia DR4 stars used as the comparison sample, first half
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/parent_2.csv
    label: The same sample, second half
  - path: findings/code/gaia-dr4-escaping-stars-falling-inward/sigma.csv
    label: Parallax error against brightness in Gaia DR4
  repo: null
  data_inputs: Gaia DR4 gaia_source and the table in the source files of arXiv:2612.25759.
credit:
  observed_by: ESA Gaia
  measured_by: "Gaia DPAC and Fu et al. (2026). Tests by Wentao Li, with Claude Opus 5.6 (Anthropic)."
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. Acknowledgement for ESA/Gaia/DPAC.
known_check:
  date: '2026-12-24'
  sources:
  - Fu et al. 2026, arXiv 2612.25759, full text
  - All 2,351 Skydex entries of 2026-12-24, searched for the paper and for hypervelocity stars
  - Web and arXiv searches for Gaia DR4 and DESI hypervelocity stars
  result: "No earlier test of this list was found. The paper says bound orbits remain possible for its 11 Galactic-centre candidates. Two Skydex entries make related points about other samples: gaia-dr4-published-unbound-stars-audit (55 stars from Gaia DR2 and EDR3) and gaia-dr4-unbound-halo-runaway-stars (parallax bias)."
reported_to: not yet
---

## Plain-language summary

A paper from 16 December lists 161 stars that seem fast enough to leave the Milky Way for good. We checked which way they are going: 69 of them are falling in towards the centre, and most of them probably look that fast only because they were placed a little too far away.

## Introduction

Gaia sees how fast a star crosses the sky as an angle, so its speed depends on its distance. [Fu et al. (2026)](https://arxiv.org/abs/2612.25759) searched 84 million Gaia DR4 stars and kept 161 with a better than even chance of being unbound, and they note that bound orbits remain possible for their 11 Galactic-centre candidates. We asked whether the list as a whole moves the way escaping stars must.

## Methods

We took the authors' own table and error model and ran two tests. Stars that really escape should be flying outward, and many should show their speed directly along our line of sight, which the spectrum gives without any distance. We simulated escapers launched from the Galactic centre and from the disc, and separately a stellar halo in which every star is bound, seen with Gaia's parallax errors. As a control we used 314 fast bound stars whose parallaxes are better than 5%.

## Results

![Share of stars falling inward and share moving mostly along our line of sight, for simulated escapers, the 161 published stars and simulated bound stars.](findings/assets/gaia-dr4-escaping-stars-falling-inward/checks.png)

| Test | Real escapers | The 161 stars | Bound stars with distance errors |
|---|---:|---:|---:|
| Falling towards the centre | 0 to 19% | 43% (69) | 44 to 54% |
| More than half the speed along our line of sight | 50 to 62% | 4% (7) | 4 to 9% |

- **Limit.** Even if all 7 line-of-sight stars are genuine, at most 26 of the 161 can be escaping (95% confidence).
- **Size of the error needed.** Raising each parallax by a median of 0.38 of its error makes the star bound, and 154 of 161 need one error or less. With the heavier McMillan (2017) Galaxy, 114 are already bound at the published distances.
- **Bound stars are enough.** With the same simple cuts, Gaia DR4 gives 222 "escaping" stars of which 47% are falling inward, and the bound model gives 270 to 480. In the model their distances come out about 1.4 times too large, and their true speeds are typically 360 to 410 km/s.
- **Control.** Among the 314 fast stars with good distances, 54% move mostly along our line of sight, so the test does see such stars when they are there.

## Discussion

A cut at "five times the parallax error" still lets in many stars scattered to larger distances, and picking the fastest ones selects exactly those. The bound model is simple and makes more false escapers than observed, so it shows that errors are enough, not how many of the 161 are false. Single stars on the list may still be escaping: the tests are about the group. They also say nothing against some stars having been thrown out of the Galactic centre on bound orbits. The star that needs the largest shift, Gaia DR4 513892394595822464 (3.3 errors), is bound in the McMillan Galaxy. Distances from the stars' spectra or from Gaia DR5 would settle each case.

## Corrections
