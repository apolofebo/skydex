---
id: omega-cen-residual-xray-census-post-trapum
name: "Residual X-Ray Source Census of Omega Centauri Post-TRAPUM"
batch_count: 233
short_description: "Re-aligning Chandra to pulsar positions in omega Cen matches 5 of 8 pulsars and ranks 39 X-ray sources for follow-up"
claim: "Registering the 233-source Chandra catalogue of Henleywillis et al. (2018) to the radio timing frame of the 19 TRAPUM pulsars (+0.42 arcsec in Dec) raises tier-1 MSP-X-ray matches from 3/8 to 5/8 (separations 0.018-0.340 arcsec). The 39 catalogue-unidentified sources inside the colour-flux region of the confirmed counterparts (15-39 under anchor leave-one-out) are published as a ranked follow-up list, not a detection: their excess over a log N-log S background is -1.9 (-70.5, +52.6), consistent with zero."
claim_type: audit
kind: xray-catalog-census
uat:
  - "X-ray point sources"
  - "Millisecond pulsars"
  - "Globular star clusters"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-08-20"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 201.696991
  dec_deg: -47.479473
identifiers:
  - "NGC 5139"
  - "Henleywillis et al. 2018 (233 Chandra sources)"
  - "Colom i Bernadich et al. 2026 (A&A 715, A312; 19 TRAPUM pulsars)"
  - "Zhao & Heinke 2023"
  - "OCS Paper G v1.35 (last revised 2026-12-23), doi:10.5281/zenodo.25569664"
  - "Chen et al. 2026 (arXiv:2610.30604; multiwavelength classification of the cluster's Chandra sources)"
summary_rows:
  - label: Catalogue size
    value: "233 sources"
    dim: "Henleywillis+ 2018 (Chandra)"
  - label: Dec frame shift
    value: "+0.42 arcsec"
    dim: "Henleywillis+ 2018 list vs radio timing"
  - label: Tier-1 MSP matches
    value: "5 / 8"
    dim: "up from 3/8 (0.018-0.340 arcsec)"
  - label: 47 Tuc control
    value: "18 / 21"
    dim: "known counterparts recovered"
viewer_data:
  plot:
    mode: scatter
    x_label: "Offset from NGC 5139 centre (core radii)"
    y_label: "95% positional uncertainty (arcsec)"
    series:
      - label: "Henleywillis+ 2018 Chandra sources (n=233)"
        color: "#2563eb"
        style: points
        points: [[0.39, 0.49], [0.6, 0.33], [0.43, 0.46], [0.32, 0.43], [0.61, 0.49], [0.41, 0.36], [0.56, 0.33], [0.23, 0.41], [0.42, 0.29], [0.3, 0.33], [0.45, 0.29], [0.29, 0.36], [0.4, 0.42], [0.21, 0.34], [0.45, 0.41], [0.22, 0.36], [0.62, 0.39], [0.42, 0.55], [0.53, 0.43], [1.06, 0.43], [0.78, 0.56], [0.73, 0.38], [0.75, 0.39], [0.85, 0.48], [0.8, 0.58], [0.81, 0.52], [0.7, 0.32], [0.9, 0.44], [0.86, 0.39], [0.77, 0.36], [0.81, 0.72], [0.91, 0.49], [0.65, 0.53], [0.64, 0.46], [0.8, 0.65], [0.51, 0.4], [0.59, 0.36], [0.83, 0.47], [0.74, 0.47], [0.85, 0.55], [0.86, 0.55], [0.76, 0.46], [0.83, 0.55], [0.88, 0.5], [0.92, 0.4], [0.83, 0.49], [0.75, 0.45], [0.95, 0.39], [0.69, 0.49], [0.68, 0.45], [0.77, 0.81], [1.19, 0.4], [1.08, 0.56], [1.16, 0.6], [1.18, 0.42], [1.26, 0.72], [1.45, 0.62], [1.17, 0.63], [1.35, 0.55], [1.29, 0.55], [1.2, 0.44], [1.26, 0.55], [1.21, 0.39], [1.14, 0.71], [1.4, 0.48], [0.96, 0.83], [1.26, 0.45], [1.07, 0.65], [0.97, 0.39], [1.03, 0.43], [1.07, 0.51], [0.96, 0.59], [1.08, 0.35], [1.18, 0.4], [1.18, 0.41], [1.03, 0.32], [1.13, 0.49], [1.05, 0.9], [1.1, 0.55], [0.92, 0.68], [1.25, 0.76], [1.04, 0.39], [1.09, 0.43], [0.97, 0.51], [1.36, 0.85], [1.33, 0.78], [1.08, 0.61], [1.65, 0.56], [1.79, 0.62], [1.51, 0.38], [1.53, 0.6], [1.82, 0.48], [1.78, 0.57], [1.6, 0.91], [1.69, 0.84], [1.7, 0.66], [1.46, 0.76], [1.51, 0.72], [1.53, 0.61], [1.41, 0.46], [1.39, 0.53], [1.34, 0.42], [1.39, 0.61], [1.34, 0.37], [1.26, 0.69], [1.31, 0.57], [1.26, 0.61], [1.26, 0.66], [1.36, 0.91], [1.46, 0.39], [1.5, 0.64], [1.72, 0.94], [1.68, 0.65], [1.8, 0.38], [1.49, 1.01], [1.91, 0.56], [2.22, 1.21], [1.88, 0.47], [2.03, 0.94], [2.17, 1.18], [1.75, 0.46], [1.86, 0.68], [1.96, 0.47], [1.78, 0.57], [2.03, 0.74], [1.7, 0.74], [1.89, 1.04], [1.86, 0.91], [1.72, 0.48], [1.89, 0.48], [2.03, 0.46], [1.84, 0.86], [1.86, 0.87], [1.83, 0.42], [1.96, 1.48], [2.08, 1.15], [2.1, 1.11], [2.16, 0.62], [2.19, 1.19], [2.01, 1.26], [2.31, 0.97], [2.55, 0.52], [2.27, 1.08], [2.52, 1.27], [2.52, 0.7], [2.43, 0.51], [2.36, 0.68], [2.41, 0.8], [2.41, 0.96], [2.48, 1.06], [2.35, 1.01], [2.42, 1.12], [2.34, 1.06], [2.15, 0.55], [2.2, 0.51], [2.31, 0.54], [2.21, 1.07], [2.08, 0.99], [2.29, 0.76], [2.26, 1.04], [2.28, 1.03], [2.46, 0.69], [2.23, 0.9], [2.2, 0.64], [2.25, 0.68], [2.39, 1.16], [2.4, 1.41], [2.83, 1.63], [2.82, 0.78], [2.87, 0.73], [2.78, 0.99], [2.79, 0.71], [2.64, 1.53], [2.78, 1.16], [2.86, 1.63], [2.68, 0.86], [2.64, 0.48], [2.82, 0.77], [2.6, 0.74], [2.65, 1.19], [2.52, 0.54], [2.79, 0.97], [2.63, 1.3], [2.56, 1.0], [2.71, 0.58], [2.85, 1.42], [2.64, 1.04], [2.52, 1.48], [3.15, 1.7], [3.19, 1.59], [3.2, 0.77], [3.03, 1.2], [3.05, 0.64], [3.19, 0.8], [2.97, 0.69], [2.93, 1.0], [3.14, 1.1], [2.84, 0.6], [2.85, 1.18], [3.07, 1.03]]
reproduce:
  command: "python3 -c \"import json; d=json.load(open('findings/code/omega-cen-residual-xray-census-post-trapum/xray_census.json')); print(len(d['sources']), 'sources')\""
  files:
    - path: findings/code/omega-cen-residual-xray-census-post-trapum/xray_census.json
      label: Complete 233-source Chandra census JSON
    - path: findings/code/omega-cen-residual-xray-census-post-trapum/msp_counterparts.json
      label: Matched MSP-X-ray counterparts JSON
    - path: findings/code/omega-cen-residual-xray-census-post-trapum/fG_target_list.json
      label: Ranked follow-up list of the 39 pool sources (pre-registered ranking rule, P_member and P_chance per source)
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "Henleywillis et al. (2018) Chandra catalogue, Colom i Bernadich et al. (2026) TRAPUM timing positions, 47 Tuc control catalogue."
credit:
  observed_by: "Chandra X-ray Observatory, MeerKAT / TRAPUM (published catalogues)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed in source manuscript"
data:
  survey: "Chandra X-ray + MeerKAT TRAPUM timing"
  release: "OCS Paper G v1.35 (last revised 2026-12-23), Zenodo doi:10.5281/zenodo.25569664 (2026-12-24); public mirror PostOakLabs/OCS papers/source/census-paper.tex"
  usage_rules: "Derived table from published catalogues; no proprietary data."
known_check:
  date: "2026-12-18"
  sources:
    - "Skydex index (llms.txt and macrogrants/skydex main 5e781cbf, 1,517 findings, 2026-12-18)"
    - "Henleywillis et al. 2018"
    - "Zhao & Heinke 2023"
    - "Colom i Bernadich et al. 2026 (A&A 715, A312)"
    - "Chen et al. 2026 (arXiv:2610.30604)"
    - "arXiv / OpenAlex / Zenodo (2026-12-18)"
  result: "No prior Skydex entry reporting the post-TRAPUM registered X-ray census of omega Cen; nearest Skydex entry is post-csc-chandra-serendipitous-dwarf-imbh-candidates (dwarf galaxies, unrelated). No new omega Cen X-ray census in arXiv/OpenAlex/Zenodo since 2026-12-01. Related prior work, already cited in Paper G v1.33: Chen et al. (arXiv:2610.30604, posted 2026-10-22) cross-match and machine-learning-classify more than 200 of the cluster's Chandra sources; its abstract describes cross-matching and classification, with no ranked residual follow-up list. ADS was not queried (no API token in this session)."
reported_to: "Zenodo deposit doi:10.5281/zenodo.25569664 (2026-12-24, v1.2; first deposit 2026-12-18); no journal submission recorded"
---

## Plain-language summary
The published list of Chandra X-ray sources in Omega Centauri sits slightly offset from the very precise radio positions of its pulsars. Correcting that offset lets more pulsars be matched to their X-ray counterparts and gives a ranked list of unexplained X-ray sources worth checking for new pulsars.

## Introduction
MeerKAT's TRAPUM survey (Colom i Bernadich et al. 2026) raised the omega Cen pulsar census to 19 with timing positions. Matching those positions to the 233-source Chandra catalogue of Henleywillis et al. (2018) tests both the X-ray astrometry and how many X-ray binaries and pulsars remain unidentified.

## Methods
We measured the offset between the catalogue positions and the radio frame from pulsar anchors, re-matched all eight probes with timing positions inside the X-ray field, and estimated chance coincidence with three separate estimators. The pipeline was first run blind on 47 Tucanae as a control. Sources were then ranked for follow-up by a rule fixed before the ranking was computed (membership probability times one minus chance probability).

## Results
The Henleywillis et al. (2018) source list sits +0.42 arcsec in declination from the radio frame, comparable to the 0.36-0.49 arcsec tier-1 match radii; registering it raises tier-1 matches from 3/8 to 5/8. The five registered associations lie 0.018-0.340 arcsec from their pulsars (unmatched probes: 1.83-23.3 arcsec), with chance probabilities below 2.3e-3 under each estimator, though the anchors also fix the registration and are not independent of it. The offset belongs to that source list and should not be applied to other Chandra positions: the same five anchors in the Chandra Source Catalog 2.1 sit at +0.22 arcsec in declination. About half of the offset therefore arises in the published list, and the origin of the rest is not established. The 47 Tuc control recovers 18 of 21 known counterparts. Inside the colour-flux region of the confirmed counterparts, 39 catalogue-unidentified sources remain (15-39 under anchor leave-one-out).

## Discussion
The 39 sources are a follow-up priority list, not a population detection: the count of unidentified sources above the flux limit exceeds the log N-log S background by -1.9 (-70.5, +52.6), consistent with zero, no AGN screen was applied, and four pool members are already matched to TRAPUM pulsars in the attached table. Targeted radio pulsar searches and deep optical or ultraviolet imaging of the top-ranked sources are the next test. The full paper is mirrored publicly in PostOakLabs/OCS (papers/source/census-paper.tex).

*AI assistance: archive queries, coding, citation checks and drafting were done with substantial help from large language models (Claude, Anthropic; Gemini, Google) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 2026-12-18: first posted.
- 2026-12-24: the +0.42 arcsec declination offset is now assigned to the source list of Henleywillis et al. (2018). The first version assigned it to the Chandra astrometric frame. The offset applied, the matches, the probabilities and the source counts are unchanged. The entry now cites Paper G v1.35.
