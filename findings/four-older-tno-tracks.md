---
id: four-older-tno-tracks
name: Four positions from 2004 could extend FMG1505’s observation arc to 15 years
short_description: FMG1505 is one of three trans-Neptunian candidates with possible earlier observations at Cerro Tololo.
claim: Nineteen positions on six earlier nights fit three of Giorgi’s candidate orbits. The remaining dates predict each withheld earlier night to within 0.332 arcsecond radial RMS. A fourth candidate provides a positive control.
claim_type: precovery
kind: trans-neptunian-precovery
uat: [Trans-Neptunian objects, Orbit determination, Astrometry]
moving: true
batch_count: 4
discoverer: Wentao Li (@VictorLiwentao)
github: [VictorLiwentao]
discovered_date: '2026-12-26'
viewer: solar-orbit
coords: {ra_deg: 348.28679167, dec_deg: -6.63905556, epoch_mjd: 53202.35103}
identifiers: [FMG1505, HSC1111, FMG1503, HSC1109, FMG1463, HSC0863, FMG1540, HSC1251]
summary_rows:
- label: Longest proposed record
  value: 16 July 2004 to 1 January 2020
  dim: FMG1505 at Cerro Tololo and Maunakea
- label: Three proposed extensions
  value: 0.072″ to 0.137″ radial RMS
  dim: 39 Subaru positions and 19 earlier reports
- label: FMG1505 in September 2027
  value: 13.9″ to 0.88″ along the long axis
  dim: Modeled one-sigma uncertainty if the linkage holds
viewer_data:
  orbits_file: findings/code/four-older-tno-tracks/catalog.csv
images:
  cutout: findings/assets/four-older-tno-tracks/paths.webp
  cutout_label: Model orbits viewed from above the ecliptic. Dots advance in 25-year steps from 2017 at fixed orbital elements. The legend gives each semimajor axis. The dashed 30 au circle marks roughly the distance to Neptune.
  crosshair: false
  figure: findings/assets/four-older-tno-tracks/nights.webp
  figure_caption: Gold marks the proposed earlier dates. Teal marks the Subaru dates in Giorgi’s Table S5. Nearby dates overlap. The forecast assumes the four Cerro Tololo positions belong to FMG1505. FMG1540 is the comparison case.
credit:
  observed_by: Subaru Telescope and observers at Maunakea and Cerro Tololo, MPC sites 568, T09 and 807
  measured_by: Federico M. Giorgi’s published HSC catalog, COIAS and other MPC contributors. The prior FMG1540 orbit is from Sergiy Usatyuk (@Rasbora1337).
  found_by: Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
data:
  survey: Subaru Hyper Suprime-Cam and the Minor Planet Center Isolated Tracklet File
  release: Giorgi Tables S1, S3 and S5, Zenodo 25157200, MPC ITF and MPCORB, JPL elements and DE440s, December 2026
  usage_rules: Giorgi’s selected rows and derived tables under CC BY 4.0. See README.md for the source credits, transformations and archive links.
known_check:
  date: '2026-12-26'
  sources: [Giorgi Tables S1 and S3, MPC ITF, MPCORB, JPL elements, Skydex, GitHub]
  result: Giorgi published all four candidates and mentions 55C1087 for FMG1503. Sergiy Usatyuk already linked the three 2015 tracks for FMG1540 on Skydex as hsc-coias-itf-0010. I treat that match as a control. Priority for the other associations is unknown.
reported_to: not yet
reproduce:
  command: python3 -B findings/code/four-older-tno-tracks/replay.py
  data_inputs: Bundled tables, Python, pandas, NumPy and a C++17 compiler. See README.md for the full archive search.
  files:
    - path: findings/code/four-older-tno-tracks/README.md
      label: README.md
    - path: findings/code/four-older-tno-tracks/aliases.txt
      label: aliases.txt
    - path: findings/code/four-older-tno-tracks/allcodes.txt
      label: allcodes.txt
    - path: findings/code/four-older-tno-tracks/alternate.csv
      label: alternate.csv
    - path: findings/code/four-older-tno-tracks/anchors.csv
      label: anchors.csv
    - path: findings/code/four-older-tno-tracks/anchors.py
      label: anchors.py
    - path: findings/code/four-older-tno-tracks/build.py
      label: build.py
    - path: findings/code/four-older-tno-tracks/catalog.csv
      label: catalog.csv
    - path: findings/code/four-older-tno-tracks/controls.py
      label: controls.py
    - path: findings/code/four-older-tno-tracks/displacements.csv
      label: displacements.csv
    - path: findings/code/four-older-tno-tracks/eligible.csv
      label: eligible.csv
    - path: findings/code/four-older-tno-tracks/engine.cpp
      label: engine.cpp
    - path: findings/code/four-older-tno-tracks/find.cpp
      label: find.cpp
    - path: findings/code/four-older-tno-tracks/fit.csv
      label: fit.csv
    - path: findings/code/four-older-tno-tracks/flags.csv
      label: flags.csv
    - path: findings/code/four-older-tno-tracks/forecast.py
      label: forecast.py
    - path: findings/code/four-older-tno-tracks/geom.py
      label: geom.py
    - path: findings/code/four-older-tno-tracks/initial.csv
      label: initial.csv
    - path: findings/code/four-older-tno-tracks/inputs.txt
      label: inputs.txt
    - path: findings/code/four-older-tno-tracks/known.py
      label: known.py
    - path: findings/code/four-older-tno-tracks/linking.csv
      label: linking.csv
    - path: findings/code/four-older-tno-tracks/nearby.py
      label: nearby.py
    - path: findings/code/four-older-tno-tracks/nearest.csv
      label: nearest.csv
    - path: findings/code/four-older-tno-tracks/obscodes.txt
      label: obscodes.txt
    - path: findings/code/four-older-tno-tracks/observations.csv
      label: observations.csv
    - path: findings/code/four-older-tno-tracks/observer2027.csv
      label: observer2027.csv
    - path: findings/code/four-older-tno-tracks/orbit.py
      label: orbit.py
    - path: findings/code/four-older-tno-tracks/planets0.csv
      label: planets0.csv
    - path: findings/code/four-older-tno-tracks/planets1.csv
      label: planets1.csv
    - path: findings/code/four-older-tno-tracks/planets2.csv
      label: planets2.csv
    - path: findings/code/four-older-tno-tracks/planets2027.csv
      label: planets2027.csv
    - path: findings/code/four-older-tno-tracks/plates.py
      label: plates.py
    - path: findings/code/four-older-tno-tracks/predictions.csv
      label: predictions.csv
    - path: findings/code/four-older-tno-tracks/prep.cpp
      label: prep.cpp
    - path: findings/code/four-older-tno-tracks/prepare.py
      label: prepare.py
    - path: findings/code/four-older-tno-tracks/prior.json
      label: prior.json
    - path: findings/code/four-older-tno-tracks/prior.py
      label: prior.py
    - path: findings/code/four-older-tno-tracks/prior_planets.csv
      label: prior_planets.csv
    - path: findings/code/four-older-tno-tracks/project.py
      label: project.py
    - path: findings/code/four-older-tno-tracks/replay.py
      label: replay.py
    - path: findings/code/four-older-tno-tracks/resampling.csv
      label: resampling.csv
    - path: findings/code/four-older-tno-tracks/results.py
      label: results.py
    - path: findings/code/four-older-tno-tracks/robustness.py
      label: robustness.py
    - path: findings/code/four-older-tno-tracks/schedule.py
      label: schedule.py
    - path: findings/code/four-older-tno-tracks/season.csv
      label: season.csv
    - path: findings/code/four-older-tno-tracks/select_data.py
      label: select_data.py
    - path: findings/code/four-older-tno-tracks/selected.txt
      label: selected.txt
    - path: findings/code/four-older-tno-tracks/separations.csv
      label: separations.csv
    - path: findings/code/four-older-tno-tracks/simulate.py
      label: simulate.py
    - path: findings/code/four-older-tno-tracks/source_s1.csv
      label: source_s1.csv
    - path: findings/code/four-older-tno-tracks/source_s3.csv
      label: source_s3.csv
    - path: findings/code/four-older-tno-tracks/states.json
      label: states.json
    - path: findings/code/four-older-tno-tracks/stress.csv
      label: stress.csv
    - path: findings/code/four-older-tno-tracks/thresholds.csv
      label: thresholds.csv
    - path: findings/code/four-older-tno-tracks/withheld.csv
      label: withheld.csv
---

## Plain-language summary

In July 2004 an observer at Cerro Tololo recorded a faint point twice. A month later, two more positions followed. All four fit the path of FMG1505, a candidate beyond Neptune that Subaru tracked from 2017 to 2020. If they belong together, this object has a 15-year record.

## Introduction

[Federico M. Giorgi’s catalog](https://doi.org/10.5281/zenodo.25157200) gives orbits for objects found in archival images. Some already have short groups of measurements on file at the Minor Planet Center. I looked for earlier dates that could extend the published arcs. Three cases suggest longer records. The fourth recovers [Sergiy Usatyuk’s earlier Skydex link](https://github.com/macrogrants/skydex/blob/main/findings/hsc-coias-itf-0010.md) and allows a test of his two-season prediction against a third season.

## Methods

I compared 2,194 published trajectories with 160,654 slow groups of positions in the [Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/itf.txt.gz). Of 474 candidates in the catalog’s L1 group, 22 matched within 6″ and passed the time and motion cuts. Four had at least two matching dates more than 180 days outside their published spans. I chose these thresholds after inspecting the search. I used no brightness cut.

I fitted the published Subaru positions and the earlier reports together, allowing for planetary gravity, telescope locations and light travel time. For each date, I removed all its positions, fitted the rest and predicted the missing measurements. The last column below gives the largest root mean square angular error for an earlier night. This tests consistency after selection.

## Results

| Candidate | Earlier observations | Span in years | Worst earlier night |
| --- | --- | ---: | ---: |
| FMG1505 | 4 positions at Cerro Tololo in 2004 | 2.35 → 15.46 | 0.332″ |
| FMG1503 | 8 at Maunakea in 2010 | 2.29 → 9.23 | 0.099″ |
| FMG1463 | 7 at Subaru in 2016 | 1.94 → 3.06 | 0.255″ |
| FMG1540 (control) | 12 at Subaru in 2015 | 0.96 → 2.01 | 0.231″ |

The original orbits missed the earlier positions by 0.77″ to 4.48″ RMS. The four joint fits gave 0.072″ to 0.137″ across all dates. Tightening the search radius to 5″ retained all four. At 3″ only three remained. I also shifted each candidate’s predictions in a random direction, keeping its shift fixed across dates. In 16,384 trials each at 12–60″ and 60–400″, no shifted candidate matched on two dates. These controls reuse the same fields and cannot give the probability of a false association.

## Discussion

For FMG1505, the 2004 positions could make a recovery easier. On 20 September 2027, the estimated uncertainty along the long axis of the search area at Subaru drops from 13.9″ to 0.88″. This one-sigma estimate assumes the identification is right and includes an extra 0.10″ of error shared within each night.

Giorgi’s Table S1 already lists the 2010 track 55C1087 for FMG1503. Adding BC29BD7 and fitting without 55C1087 predicts it to 0.087″ RMS. The two tracks are just three days apart. The Maunakea measurements can share instrumental errors with the later Subaru data.

FMG1505 has the longest extension but only two positions per earlier date. The recorded R magnitudes of 22.3 and 22.5 are brighter than the catalog estimate of 23.54 in r. The bands and calibrations differ. Checking the original images and recovering the objects in a new season would test these proposed links.

### Third-season check on a prior Skydex link

Usatyuk linked the three COIAS tracks of July 2015 with H489648 and other 2016 measurements. His [25-position orbit and covariance](https://github.com/macrogrants/skydex/blob/main/findings/code/hsc-coias-itf-0010/link_0010.json) predict the three detections in Giorgi’s Table S5 on 24 June and 19 July 2017 to 2.92″ RMS without refitting. Each falls 1.21 to 1.25 standard deviations from that prediction in the modeled error ellipse. These predictions share the same orbit error. Some 2016 exposures occur in both studies, so only 2017 tests a separate season.

For FMG1540 I used the 12 detections in S5, consistent with S1. Table S3 lists 11. Dropping each in turn still reduced the formal semimajor-axis uncertainty at least 27-fold when adding the 2015 tracks to S5 under the shared-error model. That comparison uses S5 alone as its baseline. No new object, physical size or official orbit update is claimed.

## Corrections

2026-12-26 — Identified FMG1505 as the candidate with the proposed 15-year observation arc.
