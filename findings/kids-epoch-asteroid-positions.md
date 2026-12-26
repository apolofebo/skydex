---
id: kids-epoch-asteroid-positions
name: When a KiDS timestamp puts a known asteroid outside a one-arcminute search
short_description: At the published epochs read as Julian years, 23 of 24 known asteroids fell outside
  the search radius.
claim: Using exposure duration to adjust the KiDS DR3 asteroid epochs brought all 24 test positions within
  one arcsecond of JPL predictions.
claim_type: catalog audit
kind: Asteroid catalog timing
moving: false
discoverer: Aaron Ng (@aaronn)
discovered_date: '2026-12-24'
viewer: data-plot
identifiers:
- J/A+A/610/A21
summary_rows:
- label: Known asteroids
  value: '24'
- label: Within 60″ before
  value: 1 of 24
- label: Within 60″ after
  value: 24 of 24
viewer_data:
  plot:
    mode: scatter
    x_label: Offset at Julian-year epoch (arcsec)
    y_label: Offset after adjustment (arcsec)
    series:
    - label: Known asteroids
      points:
      - - 168.31232
        - 0.30889
      - - 42.6896
        - 0.21849
      - - 139.77166
        - 0.1599
      - - 143.03493
        - 0.42105
      - - 255.89054
        - 0.21652
      - - 275.36051
        - 0.15155
      - - 171.97741
        - 0.41761
      - - 509.10221
        - 0.48237
      - - 519.18091
        - 0.63726
      - - 423.02527
        - 0.20322
      - - 317.52386
        - 0.10743
      - - 494.30874
        - 0.19852
      - - 361.119
        - 0.13723
      - - 291.50056
        - 0.16023
      - - 277.82467
        - 0.10836
      - - 446.3665
        - 0.35459
      - - 226.04296
        - 0.19523
      - - 137.50246
        - 0.31748
      - - 371.40751
        - 0.3591
      - - 691.64189
        - 0.27188
      - - 488.61124
        - 0.24231
      - - 451.65896
        - 0.3188
      - - 393.31484
        - 0.50688
      - - 379.52932
        - 0.24466
reproduce:
  command: CODE="$PWD/findings/code/kids-epoch-asteroid-positions" && WORK="$(mktemp -d)" && cd "$WORK"
    && python3 "$CODE/kids_epoch.py" --download inputs --pairs matches.csv && python3 "$CODE/sample.py"
    && python3 "$CODE/horizons.py" 24 > requests.log && python3 "$CODE/compare.py"
  files:
  - path: findings/code/kids-epoch-asteroid-positions/README.md
    label: README.md
  - path: findings/code/kids-epoch-asteroid-positions/compare.py
    label: compare.py
  - path: findings/code/kids-epoch-asteroid-positions/horizons.py
    label: horizons.py
  - path: findings/code/kids-epoch-asteroid-positions/kids_epoch.py
    label: kids_epoch.py
  - path: findings/code/kids-epoch-asteroid-positions/offsets.csv
    label: offsets.csv
  - path: findings/code/kids-epoch-asteroid-positions/plan.md
    label: plan.md
  - path: findings/code/kids-epoch-asteroid-positions/sample.py
    label: sample.py
  data_inputs: VizieR J/A+A/610/A21, ESO OmegaCAM exposure metadata and JPL Horizons, observer 309.
credit:
  observed_by: KiDS survey, ESO VST/OmegaCAM
  measured_by: Mahlke et al. (2018), catalog astrometry and SkyBoT associations
  found_by: Aaron Ng, catalog timing comparison and Horizons test with AI assistance
data:
  survey: KiDS
  release: DR3 asteroid catalog
  usage_rules: Derived offsets and original code. Retrieve the catalog, exposure metadata and ephemerides
    from their providers. Catalog via VizieR at CDS, Strasbourg, France (doi:10.26093/cds/vizier.36100021).
known_check:
  date: '2026-12-25'
  sources:
  - Mahlke et al. (2018) and VizieR
  - Skydex findings, open PRs and related station 309 follow-ups
  - ESO archive and JPL Horizons
  result: The station 309 reports concern MPC records. The present test addresses the published VizieR
    Epoch column. The original ASCII ReadMe was unavailable. No priority claim.
reported_to: not yet
---

## Plain-language summary

Where would you look for a known asteroid in an archival image? For 24 asteroids in the KiDS catalog, changing the time used for the prediction reduced the median distance from the measured position from 339 to 0.24 arcseconds.

## Introduction

[Mahlke et al. (2018)](https://doi.org/10.1051/0004-6361/201730924) published the [observation epochs in years](https://doi.org/10.26093/cds/vizier.36100021). Reports by [Brian Jordan](https://skydex.org/mpc-itf-kids-309-ra-hour-overflow) and [Karan Singh](https://skydex.org/mpc309-itf-bug-and-rescued-tnos) on coordinates and timing in Minor Planet Center records prompted us to check a separate field, Epoch in VizieR. Those studies addressed right ascension in MPC records. Here we keep the measured positions fixed.

## Methods

We read Epoch as a Julian year and compared it with [ESO exposure midpoints](https://archive.eso.org/tap_obs) in the same filter within 0.72° of the pointing center. With exposure duration in seconds, the adjusted time in modified Julian days is

    51544.5 + (Epoch − 2000) × 365.25 − 364.25 × duration / 172800

We developed the rule using part of the catalog and then tested it on additional exposure records. Before querying JPL, we selected three distinct known asteroids per filter in each table. We used the durations from Table 1 of Mahlke et al. and requested [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) positions as seen from Paranal.

## Results

All 116,902 measurements matched exactly one of 5,277 exposures within 17 seconds after adjustment. None matched without it. The unadjusted Julian times were about 9 to 18 hours late.

| Time used for 24 predictions | Within 1″ | Within 5″ | Within 60″ |
| --- | ---: | ---: | ---: |
| Published year read as Julian | 0 | 0 | 1 |
| Published year read as calendar | 0 | 0 | 2 |
| Adjusted using filter duration | 24 | 24 | 24 |
| ESO exposure start | 15 | 24 | 24 |
| ESO midpoint | 24 | 24 | 24 |
| ESO exposure end | 12 | 24 | 24 |

## Discussion

Mahlke et al. already identified these objects using SkyBoT with a 10″ radius. We took 60″ as a comparison scale from [a later search](https://skydex.org/seven-eso-paranal-kids-dr5-multi-opposition-tno-locks). We have no evidence that its results change. Our 24 objects share 23 exposures on 20 UTC dates. Their orbits may include observations from the same surveys. Even the start and end times work within 5″, so this test distinguishes hours more readily than minutes. Our selected sample cannot estimate the failure rate for unidentified objects or show that a published orbit changed. The largest adjusted offset was 0.64″. Rounding the tabulated year alone permits about 16 seconds of timing error.

The original processing records could explain the relation. We have not established its cause. AI tools assisted with analysis, code and writing.
