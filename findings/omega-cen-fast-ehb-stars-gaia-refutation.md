---
id: omega-cen-fast-ehb-stars-gaia-refutation
name: "Fast extreme-horizontal-branch stars in Omega Centauri, re-tested"
batch_count: 74
short_description: "Gaia shows most of omega Cen's reported 'runaway' hot stars move at ordinary cluster speeds"
claim: "Gaia does not confirm the 45 extreme-horizontal-branch stars in omega Centauri reported at 93-313 km/s from photographic proper motions (Gao, Xu & Chen 2015). In a reconstruction of 74 candidates, the 39 testable stars inside 11 arcmin have a median Gaia DR3 speed of 25 km/s, and only one, LEID 57101 at 151 km/s, stays fast at more than 3 sigma."
claim_type: refutation
kind: high-velocity-star-audit
uat:
  - "Extreme horizontal branch stars"
  - "Proper motions"
  - "Globular star clusters"
  - "High-velocity stars"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-10-20"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 600
  survey: auto
coords:
  ra_deg: 201.697
  dec_deg: -47.479472
identifiers:
  - "NGC 5139"
  - "LEID 57101"
  - "Gao, Xu & Chen 2015 (RAA 15, 1639)"
  - "van Leeuwen et al. 2000 (A&A 360, 472)"
  - "Research note, doi:10.5281/zenodo.25539838"
summary_rows:
  - label: Candidates rebuilt
    value: "74"
    dim: "53 with full Gaia DR3 motions"
  - label: Median Gaia speed
    value: "25 km/s"
    dim: "39 stars inside 11 arcmin"
  - label: Still fast
    value: "1 star"
    dim: "LEID 57101, 151 km/s"
  - label: Central stars in DR4
    value: "0 of 21 above 60 km/s"
    dim: "crowding limits this result"
viewer_data:
  plot:
    mode: scatter
    x_label: "Photographic proper motion relative to cluster (mas/yr)"
    y_label: "Gaia DR3 proper motion relative to cluster (mas/yr)"
    series:
      - label: "39 candidates inside 11 arcmin"
        color: "#2563eb"
        style: points
        points: [[10.52, 0.52], [4.13, 1.4], [4.44, 0.97], [4.31, 1.13], [4.29, 0.72], [6.95, 0.97], [5.72, 1.78], [7.42, 1.33], [7.43, 0.51], [5.5, 0.93], [4.15, 0.55], [7.14, 0.72], [3.97, 1.06], [5.14, 1.32], [3.84, 0.88], [4.16, 0.83], [9.59, 0.68], [4.96, 1.07], [4.01, 1.01], [11.93, 0.24], [8.2, 1.27], [7.67, 2.34], [4.74, 2.38], [4.54, 1.66], [6.98, 0.69], [4.17, 0.55], [5.84, 0.7], [7.41, 1.49], [4.55, 1.56], [3.84, 1.07], [4.66, 0.64], [3.84, 1.67], [4.92, 2.65], [3.89, 0.95], [7.6, 0.89], [4.93, 0.63], [4.45, 0.77], [4.56, 0.75], [5.95, 5.8]]
      - label: "14 candidates outside 11 arcmin"
        color: "#ea580c"
        style: points
        points: [[6.65, 0.32], [10.61, 9.82], [7.74, 0.05], [3.95, 0.44], [8.16, 0.34], [3.6, 0.82], [9.24, 9.29], [9.89, 0.4], [8.34, 7.8], [7.83, 0.65], [15.23, 15.69], [6.52, 0.47], [8.18, 9.07], [10.06, 6.55]]
      - label: "equal motions"
        color: "#6b7280"
        style: line
        points: [[3.5, 3.5], [13, 13]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-fast-ehb-stars-gaia-refutation/candidates_74.csv'))); import statistics as s; t=[x for x in r if x['v_gaia_kms']]; c=[float(x['v_gaia_kms']) for x in t if float(x['r_arcmin'])<11]; print(len(r), len(t), len(c), s.median(c), sum(v>60 for v in c))\""
  files:
    - path: findings/code/omega-cen-fast-ehb-stars-gaia-refutation/candidates_74.csv
      label: "The 74 rebuilt candidates: photographic motions (van Leeuwen et al. 2000) and Gaia DR3 motions; speeds at 5.49 kpc"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "van Leeuwen et al. (2000) catalogue (VizieR J/A+A/360/472); Gaia DR3 gaia_source; Gaia DR4 gaia_source and dr3_neighbourhood."
credit:
  observed_by: "ESA Gaia; photographic plates measured by van Leeuwen et al. (2000)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia DR3 and DR4"
  release: "Gaia DR3; Gaia DR4 (2026-12-02)"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (macrogrants/skydex main f9f2e39c, all entries in findings/, 2026-12-22; entries added up to fce0d87, 2026-12-24)"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-22, repeated 2026-12-24)"
    - "Semantic Scholar citations of Gao et al. 2015 (2026-12-20): one citing paper, Koch-Hansen et al. 2021, which does not re-test the stars"
  result: "No Skydex entry or paper found that re-tests these stars. The Skydex entry omega-cen-gaia-dr4-fast-core-stars-spurious concerns six different stars within 20 arcsec of the centre."
reported_to: "Zenodo doi:10.5281/zenodo.25539838 (2026-12-24); no journal submission yet"
---

## Plain-language summary
A 2015 study reported 45 hot, evolved stars in the globular cluster Omega Centauri moving fast enough to escape it, based on old photographic plates. Gaia's far more accurate measurements show that most of the stars we could check move at ordinary speeds for the cluster.

## Introduction
Gao, Xu & Chen (2015) compared speeds of 93-313 km/s with a central escape speed of 60-105 km/s and argued for a recent acceleration. Their paper has no star table, so the sample has to be rebuilt before it can be tested.

## Methods
Applying their published cuts to the van Leeuwen et al. (2000) catalogue gives 71 candidates above 3.6 mas/yr (72 in the paper) and 74 above 3.5 mas/yr; we tested the 74. We matched them to Gaia DR3 and computed speeds relative to the cluster at 5.49 kpc. The 21 stars without DR3 proper motions, all within 3 arcmin of the centre, were checked in DR4.

## Results
Of the 53 stars with full DR3 solutions, 32 disagree with the photographic motion by more than 3 sigma and 1 mas/yr. Inside 11 arcmin, four of 39 exceed 60 km/s, and only LEID 57101 (151 km/s, RUWE 1.05, parallax 0.19 +/- 0.04 mas) does so at more than 3 sigma. None of the 21 central stars exceeds 60 km/s in DR4 (median 21.7, maximum 47.6 km/s). Photographic errors alone would put about 22 to 42 stars above the original cut.

## Discussion
The candidate list is a reconstruction and may differ from the original by a few stars. The 11 arcmin limit is our choice: LEID 60026, at 11.001 arcmin, moves at 242 km/s but has zero catalogue membership probability. The DR4 result is weaker than the DR3 one, because seven of the 21 solutions are flagged unreliable and 13 have RUWE above 2.4. A radial velocity of LEID 57101 would show whether it is a member.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
