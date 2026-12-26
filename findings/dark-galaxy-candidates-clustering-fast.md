---
id: dark-galaxy-candidates-clustering-fast
name: "Dark galaxy candidates that FAST does not list have fewer neighbours"
short_description: "Gas clouds without a visible galaxy cluster normally if FAST lists them, but only half as strongly if it does not"
claim: "Of 122 published dark galaxy candidates from the Arecibo ALFALFA survey, the 51 that also appear in the FAST catalogue FASHI DR2 cluster with galaxies like ordinary hydrogen sources (1.0 times the normal excess of neighbours, 95 % range 0.6-1.5). The 71 others show only 0.5 times the normal excess (0.1-0.8). Ordinary galaxies missing from FASHI cluster normally. Part of these 71 candidates may therefore not be real gas clouds, though a preference for emptier regions is also possible."
claim_type: measurement
kind: dark galaxy candidate test
hunt: hi-dark-galaxies
uat:
  - Neutral hydrogen clouds
  - Large-scale structure of the universe
  - Catalogs
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-26"
viewer: data-plot
coords:
  ra_deg: 341.51498
  dec_deg: 33.96445
  epoch_mjd: null
identifiers:
  - "AGC 322753"
summary_rows:
  - label: Candidates listed by FAST
    value: "1.0 times the normal excess of neighbours"
    dim: "51 candidates; 95 % range 0.6-1.5"
  - label: Candidates not listed
    value: "0.5 times the normal excess"
    dim: "71 candidates; 95 % range 0.1-0.8"
  - label: Chance
    value: "0.06-0.2 % of random groups of ordinary galaxies score as low"
    dim: "7-17 % if one sky field is left out"
  - label: Control
    value: "ordinary galaxies missing from FAST cluster normally"
    dim: "284 galaxies of similar signal strength"
viewer_data:
  plot:
    mode: scatter
    title: "Excess of neighbouring galaxies over chance"
    x_label: "Test (1-3: ALFALFA neighbours, 4-6: SDSS neighbours; each at three scales)"
    y_label: "Excess of neighbours (0 = pure chance)"
    series:
      - label: "Candidates also listed by FAST (51)"
        points: [[1, 1.52], [2, 1.09], [3, 0.75], [4, 1.88], [5, 1.25], [6, 0.95]]
      - label: "Candidates not listed by FAST (71)"
        points: [[1, 1.0], [2, 0.5], [3, 0.24], [4, 1.0], [5, 0.6], [6, 0.31]]
      - label: "Ordinary galaxies not listed by FAST (284)"
        points: [[1, 1.55], [2, 0.96], [3, 0.64], [4, 1.88], [5, 1.09], [6, 0.71]]
reproduce:
  command: "python findings/code/dark-galaxy-candidates-clustering-fast/analyze.py"
  files:
    - path: findings/code/dark-galaxy-candidates-clustering-fast/analyze.py
      label: "Repeats the comparison and the significance tests"
    - path: findings/code/dark-galaxy-candidates-clustering-fast/neighbour_counts.csv
      label: "Neighbour counts for 122 candidates and 994 ordinary galaxies"
    - path: findings/code/dark-galaxy-candidates-clustering-fast/count_neighbours.py
      label: "Makes the counts from the public catalogues"
  data_inputs: "ALFALFA alpha.100; candidate list of Kwon et al. 2025; FASHI DR2; SDSS DR18 galaxy redshifts"
credit:
  observed_by: "Arecibo (ALFALFA), FAST (FASHI), Sloan Digital Sky Survey"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "The candidates were published by Kwon et al. 2025 (arXiv:2506.03678); this test is by SputnikKaputtnik"
data:
  survey: "ALFALFA, FASHI, SDSS"
  release: "ALFALFA alpha.100, FASHI DR2, SDSS DR18"
  usage_rules: "Public catalogue data; credit ALFALFA, FASHI and SDSS."
known_check:
  date: "2026-12-26"
  sources: ["Skydex", "arXiv"]
  result: "An earlier Skydex follow-up showed that FASHI DR2 lists only 56 of the 142 candidates. A Skydex code search and arXiv abstract searches found no test of how strongly the two groups cluster with galaxies."
reported_to: "not yet"
---

## Plain-language summary

Some clouds of hydrogen gas seem to have no stars. They could be dark galaxies, but some may be false signals. Real clouds should gather where galaxies are; false signals should not. Candidates seen by a second telescope pass this test. The others gather only about half as strongly, so some of them may not be real.

## Introduction

[Kwon et al. (2025)](https://arxiv.org/abs/2506.03678) selected 142 dark galaxy candidates from the Arecibo survey ALFALFA. They found that the candidates lie in less dense regions than ordinary galaxies. A [Skydex follow-up](https://skydex.org/fashi-alfalfa-position-dependence) then showed that the larger FAST telescope lists only 56 of them, against 119 of 142 comparison sources. A missing entry alone does not prove a false signal. Here we add an independent test.

## Methods

We used the 122 candidates with velocities of 2,500-15,500 km/s. A candidate counts as listed by FAST if [FASHI DR2](https://zcp521.github.io/fashi) has a source within 3 arcminutes and 100 km/s.

We counted galaxies near each candidate in position and velocity, using ALFALFA galaxies and, separately, SDSS galaxies. We tried three scales: 0.3-2 and 0.5-4 megaparsecs within 400 km/s, and 0.5-4 megaparsecs within 700 km/s. To find the number expected by chance, we swapped the velocities among the candidates and counted again. The result is the excess of neighbours over chance.

We repeated this for ordinary ALFALFA galaxies with similar velocity, signal strength and line width. All of them are isolated from other hydrogen sources, as the candidates are.

## Results

| Group | Number | Excess relative to galaxies listed by FAST |
|---|---|---|
| Candidates listed by FAST | 51 | 1.03 (0.63-1.54) |
| Candidates not listed | 71 | 0.47 (0.14-0.82) |

**All six tests agree.** The unlisted candidates always show the weakest excess, between 0.3 and 0.6 times the normal value. Only 0.06 % of random groups of 71 ordinary galaxies score as low on average. Compared with ordinary galaxies that FAST does not list, the figure is 0.2 %.

**A missing FAST entry is not the cause.** Ordinary galaxies without a FAST entry cluster normally.

**One sky field matters.** Without the field at 12-14 hours of right ascension, the ratio rises to 0.7 and the chance probability to 7-17 %. Leaving out the field at 22-24 hours, which has the most candidates, changes little. Nearby and distant candidates show the same trend.

## Discussion

If the real clouds cluster normally, roughly half of the 71 unlisted candidates would be false signals. The uncertainty is large, and the test cannot say which ones. Real clouds that prefer empty regions would look similar. However, the candidates listed by FAST show no such preference. The lower density reported for the whole sample could therefore come partly from false signals.

The analysis is exploratory: we saw the difference before we chose the control groups, and the six tests overlap. The FAST catalogue is also not fully independent, because some of its positions repeat the Arecibo ones exactly.

For follow-up, candidates listed by both telescopes are the better choice. One example is AGC 322753, already described in a [separate study](https://arxiv.org/abs/2609.39152). New FAST observations of the 71 others would settle how many are real.
