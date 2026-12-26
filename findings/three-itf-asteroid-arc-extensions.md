---
id: three-itf-asteroid-arc-extensions
name: Three asteroid identifications in the MPC tracklet archive
batch_count: 3
short_description: Older survey records match the published orbit of 2021 JH9. Two other links could trace asteroids for over 13 years.
claim: The MPC has published the six proposed 2016 positions for 2021 JH9. Candidate links for 2025 OF743 and 2001 RX17 span 14.41 and 13.36 years respectively, with significant tension in the latter.
claim_type: identification of unassigned observations
kind: Asteroid tracklet linkages
uat:
- Asteroids
- Orbit determination
- Astrometry
moving: true
discoverer: B. Tossell (@bentossell)
discovered_date: '2026-12-19'
viewer: solar-orbit
images:
  figure: findings/assets/three-itf-asteroid-arc-extensions/duration.svg
  figure_caption: Observed time span before and after adding the positions. Proposed extensions remain conditional.
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- 2001 RX17
- 2021 JH9
- 2025 OF743
summary_rows:
- label: Published association
  value: 2021 JH9 · 39.61 days to 5.19 years
- label: Pending
  value: 2025 OF743 · 18 positions on five earlier dates
- label: Disputed fit
  value: 2001 RX17 · three original positions pull against the proposed link
- label: Orbit test
  value: 143 positions used, none clipped
viewer_data:
  orbits:
  - a: 2.6126872
    e: 0.530623
    i: 10.43783
    node: 167.4339
    peri: 218.41232
    label: 2001 RX17
    color: '#47cfc8'
  - a: 1.7431801
    e: 0.6516125
    i: 31.65622
    node: 187.97677
    peri: 160.6224
    label: 2021 JH9
    color: '#ffba65'
  - a: 2.5741428
    e: 0.1243227
    i: 8.19901
    node: 317.42574
    peri: 141.91158
    label: 2025 OF743
    color: '#a49bff'
reproduce:
  command: python3 findings/code/three-itf-asteroid-arc-extensions/check.py
  files:
  - path: findings/code/three-itf-asteroid-arc-extensions/summary.csv
    label: Arc lengths, row counts, residuals and assignment status
  - path: findings/code/three-itf-asteroid-arc-extensions/date-omissions.csv
    label: Prediction errors after removing each added UTC date
  - path: findings/code/three-itf-asteroid-arc-extensions/check.py
    label: Verify row counts, residuals and time spans offline
  - path: findings/code/three-itf-asteroid-arc-extensions/positions.csv
    label: Positions and signed residuals, without clipping
  - path: findings/code/three-itf-asteroid-arc-extensions/orbits.json
    label: Fitted states, observatory constants and omission results
  - path: findings/code/three-itf-asteroid-arc-extensions/orbit_check.py
    label: Compute directions and refit with JPL DE440s
  - path: findings/code/three-itf-asteroid-arc-extensions/sensitivity.py
    label: Test the influence of station 291 and whole-year omissions
  - path: findings/code/three-itf-asteroid-arc-extensions/README.md
    label: Sources, assumptions, reproducibility and credits
  data_inputs: MPC Isolated Tracklet File and designated astrometry, JPL DE440s
credit:
  observed_by: Subaru Telescope, Pan-STARRS 1 and 2, Vera C. Rubin Observatory and the observatories in the MPC record
  measured_by: The original survey and observatory teams credited by the Minor Planet Center
  found_by: B. Tossell (Parallax), proposed associations. The MPC circular does not establish individual identification credit.
data:
  survey: Subaru, Pan-STARRS and Rubin, with the MPC archive of ground-based observations
  release: MPC Isolated Tracklet File, unnumbered observations and published astrometry through 24 December 2026
  usage_rules: Public survey records with source attribution. Only derived results are included. See the attached source notes.
known_check:
  date: '2026-12-24'
  sources:
  - MPC observation archive and Isolated Tracklet File
  - MPEC 2026-Y73
  - MPCORB and Skydex
  result: All six April 2016 positions match 2021 JH9 in the circular. The other 22 remain unassigned in the MPC lookup. A search for competing identities is incomplete for poorly constrained short arcs.
reported_to: MPC identification proposals, 19 December 2026. Six positions agree with MPEC 2026-Y73 and 22 remain unassigned as of 24 December.
---

## Plain-language summary

Survey telescopes had already seen these three asteroids on other nights, if the proposed identifications are correct. The Minor Planet Center has since published the six positions proposed for 2021 JH9 under that designation, while the other two links remain open.

## Introduction

A short run of measurements can leave an asteroid's position years later very uncertain. The question was whether groups of unassigned observations could lengthen the record without spoiling the fit to the original observations.

## Methods

I compared short sequences from the [MPC Isolated Tracklet File](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) with candidate orbits and checked for competing catalogued objects. I refitted each selected orbit with all positions retained, allowing for the observer's location, light travel time and planetary perturbations. As a cross-check I removed each added UTC date in turn, refitted the remaining observations and predicted the omitted positions.

## Results

The table gives the original and combined time spans, the root mean square residual per coordinate and the worst angular error on a removed date. The six April 2016 observations for 2021 JH9 match [MPEC 2026-Y73](https://minorplanetcenter.net/mpec/K26/K26Y73.html). That agreement establishes the published association, while the circular leaves the role of this proposal undetermined.

| Asteroid | Original + added positions | Days before → after | RMS | Worst omitted |
|---|---:|---:|---:|---:|
| 2021 JH9 | 36 + 6 | 39.61 → 1,894.63 | 0.219″ | 0.463″ |
| 2025 OF743 | 17 + 18 | 40.14 → 5,263.98 | 0.122″ | 0.601″ |
| 2001 RX17 | 62 + 4 | 118.96 → 4,880.34 | 0.644″ | 0.551″ |

## Discussion

**2001 RX17 is the least secure.** Adding both 2015 dates moves the semimajor axis by 4.15 formal standard errors relative to the original orbit. Omitting three Spacewatch II measurements from 8 January 2002 reduces that shift to 0.50, but no independent evidence justifies discarding them. The table retains every point. A third observing season could resolve the tension.

For 2025 OF743, removing both 2017 dates together increases the largest error to 1.62″. Removing all 17 Rubin observations gives 3.59″. These tests revisit the selected solution and cannot rule out every alternative. The two pending links would benefit from independent astrometry outside the fitted dates.

The survey teams made the measurements. B. Tossell (Parallax) proposed the associations, with Codex assisting in calculation, verification and writing.
