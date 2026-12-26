---
id: rubin-itf-paired-photometry
name: Different magnitudes for identical Rubin times, positions and filters in the MPC archive
short_description: Of 1,668 matched pairs of minor planet observations, 1,566 report different brightnesses.
claim: In the 24 December 2026 MPC Isolated Tracklet File, 1,668 pairs of Rubin X05 rows agree exactly in printed time, sky position and filter. In 97 of 255 matched groups the two sets of photometry differ in sampled brightness range by at least 0.10 mag.
claim_type: catalog-audit
kind: small-body-photometry-audit
status: candidate
uat: [Astrometry, Photometry, Minor planets, Catalogs]
moving: false
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-25'
identifiers: [JH001F5, RL025Z5, JH001DJ, RL025WX]
viewer: figure
summary_rows:
- label: Matched positions
  value: 1,668
  dim: 38 UTC dates in 2025
- label: Magnitudes differ
  value: 1,566 pairs
  dim: Median absolute gap of 0.05 mag across all pairs
- label: Largest change in range
  value: 0.44 mag
  dim: Four r-band visits to JH001F5 and RL025Z5
images:
  cutout: findings/assets/rubin-itf-paired-photometry/track.webp
  cutout_label: Reported sky positions and r-band magnitudes on four dates. Both labels trace the same path.
  crosshair: false
  figure: findings/assets/rubin-itf-paired-photometry/ranges.webp
  figure_caption: Each point compares two brightness ranges on matching visits through one filter. The shaded band covers differences below 0.10 mag.
credit:
  observed_by: NSF–DOE Vera C. Rubin Observatory, station X05
  measured_by: X05 contributors to the Minor Planet Center Isolated Tracklet File
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Public MPC Isolated Tracklet File, station X05
  release: MPC80 snapshots dated 22 and 24 December 2026
  usage_rules: Selected fields from public MPC records and derived statistics. No proprietary Rubin data.
known_check:
  date: '2026-12-25'
  sources: [MPC ITF 22 December, MPC ITF 24 December, Skydex findings, Schlichter 197 candidate links]
  result: Both snapshots contain the same 1,668 pairs. The Skydex identifier search found 46 RL labels in Schlichter’s list without paired JH labels. Live literature and MPC history queries failed. No priority claim.
reported_to: not yet
reproduce:
  command: python3 findings/code/rubin-itf-paired-photometry/audit.py
  data_inputs: Included X05 extracts and reference IDs. Offline replay uses the Python standard library. Full census requires the original archives.
  files:
  - path: findings/code/rubin-itf-paired-photometry/README.md
    label: Methods, sources, checks and limitations
  - path: findings/code/rubin-itf-paired-photometry/audit.py
    label: Full census and offline replay
  - path: findings/code/rubin-itf-paired-photometry/JH.csv
    label: All 1,676 JH measurements
  - path: findings/code/rubin-itf-paired-photometry/RL.csv
    label: All 5,981 measurements under the overlapping RL labels
  - path: findings/code/rubin-itf-paired-photometry/crosswalk.csv
    label: Paired labels and counts
  - path: findings/code/rubin-itf-paired-photometry/ranges.csv
    label: Brightness ranges on matched visits
  - path: findings/code/rubin-itf-paired-photometry/references.csv
    label: Published X05 identifier comparison
  - path: findings/code/rubin-itf-paired-photometry/figures.py
    label: Generate both figures
---

## Plain-language summary

On four July nights, two sets of Rubin records trace exactly the same path across the sky. One set shows a brightness range of 0.76 magnitudes in red light and the other shows 1.20.

## Introduction

The [Minor Planet Center’s Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/) helps astronomers connect sightings of moving objects across nights. A search for nearby moving pairs raised a practical question. How often do different labels point to the same reported observation?

## Methods

We grouped all 70,621 Rubin rows in the 24 December file by exact printed time and sky position, then checked the filters. We repeated the count with numerical coordinates and an earlier export. Shifting the right ascensions of the JH records by one unit of printed precision in either direction left zero exact matches to other labels.

## Results

Across 38 dates, 1,668 pairs share a position, time and filter, but 1,566 differ in brightness by up to 0.39 mag. For each pair of labels with at least three matching visits in a filter, we compared the brightest and faintest reported magnitudes on just those visits. The range differed by at least 0.10 mag in 97 of 255 groups, with 71 larger under RL and 26 larger under JH.

## Discussion

Counting each position once protects against giving the same measurement extra weight, while dropping the 261 overlapping RL labels would also remove 4,313 other positions. Forty-six RL labels appear in [Brandon Schlichter’s candidate links](https://skydex.org/sky-hunt-itf-links-2026-12) without their JH counterparts, so that list gives no evidence of double counting. The sampled ranges cannot establish a rotation amplitude or tell us which brightness to use. That requires the original measurement histories and calibration information.

## Corrections

2026-12-26 — Specified the matching criteria and the number of pairs compared.
