---
id: five-cluster-lensed-arc-candidates
name: "5 Lensed-Arc Candidates in Galaxy Clusters"
batch_count: 5
short_description: "Five clusters with thin streaks bent around the central galaxy, probably background galaxies distorted by gravity"
claim: "Five galaxy clusters show thin, tangential streaks 8 to 14 arcsec from a central galaxy, with colours or photometric redshifts that favour a background source; they are strong-lens candidates with no spectra, and no match was found in the lists checked on 26-27 December 2026."
claim_type: new discovery
status: candidate
kind: strong-lens-candidate
uat:
  - Strong gravitational lensing
  - Galaxy clusters
moving: false
discoverer: "Siddharth Bansal (@Sidsolegend)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 47
  survey: legacy
  figure: findings/assets/five-cluster-lensed-arc-candidates/figure.webp
  figure_caption: "C1-C5 in DESI Legacy Imaging Surveys DR10, 47 arcsec across, north up, east left; cyan ticks mark the streaks. Bottom right: C2 in Subaru HSC g and i (HSCLA2020)."
coords:
  ra_deg: 13.0066
  dec_deg: -20.0387
  epoch_mjd: null
identifiers:
  - "C1: ACT-CL J0034.1-3035"
  - "C3: eRASS1 J133053.0-271858"
summary_rows:
  - label: "C1 (8.5461 -30.5875)"
    value: "arc at 10.9 arcsec, z_phot 1.10"
    dim: "cluster z 0.338; bend 0.073 per arcsec in Euclid VIS (a circle gives 0.093)"
  - label: "C2 (13.0066 -20.0387)"
    value: "three streaks at 9.2, 7.8, 8.1 arcsec"
    dim: "HSC g-i 0.81 +- 0.09, 0.83 +- 0.15, 0.79 +- 0.10; lens z_phot 0.563"
  - label: "C3 (202.7218 -27.3197)"
    value: "arc at 14 arcsec, z_phot 1.13"
    dim: "cluster z_phot 0.33"
  - label: "C4 (73.6872 -37.6395)"
    value: "arc at 10.6 arcsec, five pieces at z_phot 0.86-1.02"
    dim: "lens z_phot 0.52-0.54"
  - label: "C5 (39.3253 -41.8298)"
    value: "arc at 9.2 arcsec"
    dim: "lens z_phot 0.41"
reproduce:
  command: null
  files:
    - path: findings/code/five-cluster-lensed-arc-candidates/catalog.csv
      label: "Lens and streak positions, separations and photometric redshifts"
  repo: null
  data_inputs: "DESI Legacy Imaging Surveys DR10; HSC Legacy Archive HSCLA2020 g and i coadds; Euclid VIS mosaics and photometric redshifts; COSMOS spectroscopic redshifts"
credit:
  observed_by: "DESI Legacy Imaging Surveys (DECam), Subaru Hyper Suprime-Cam, ESA Euclid"
  measured_by: "Siddharth Bansal, with AI-assisted analysis (Claude)"
  found_by: "Siddharth Bansal"
data:
  survey: "DESI Legacy Imaging Surveys, HSCLA, Euclid"
  release: "Legacy DR10, HSCLA2020, Euclid DR1"
  usage_rules: "Public archive data"
known_check:
  date: "2026-12-27"
  sources:
    - "lenscat (32,838 entries) and other saved lens lists"
    - "Euclid DR1 lens and faint-lens candidate lists"
    - "NED"
    - "ADS/SciX full text by coordinate-style names"
    - "Web search"
    - "Skydex findings and their attached lens, cluster and Euclid data tables"
  result: "No match for any of the five. SIMBAD was offline on both days and was not checked. Full-text searches can miss names that appear only in online tables."
reported_to: "C1 was described by email to a lensing researcher on 26 December 2026, no reply yet; the others have not been reported"
---

## Plain-language summary
A cluster of galaxies is heavy enough to bend light, so a galaxy far behind it can appear stretched into a curved streak. These are five clusters where I found streaks that look like that and could not find an earlier report of them.

## Introduction
Lensed arcs show how much mass a cluster holds, including its dark matter, and magnify galaxies that would otherwise be too faint to study.

## Methods
I searched the Legacy Surveys DR10 catalogue around known cluster centres for thin objects lying tangentially to the central galaxy, then checked the best ones by eye and in sharper archive images. As a control, objects whose colours put them clearly behind the cluster were tangential 191 times against 73 expected by chance, while objects in front of or inside the cluster showed no excess (62 against 53). For each streak I also asked how often COSMOS galaxies with similar brightness and colours and a measured redshift lie behind the cluster.

## Results
| ID | Lens z | Streak | Look-alikes behind | Main reason for doubt |
|---|---|---|---|---|
| C1 | 0.338 | 5.7 arcsec long, curved in Euclid VIS | 99% | One bent ordinary galaxy of similar shape turned up among 16 in the same image |
| C2 | 0.563 | Three streaks of one g-i colour, all curved the right way | not run on the HSC colours | East and west streaks differed in i-z in the shallower Legacy data |
| C3 | 0.33 | Bright (r = 21.5) and thin | 97-99% | Bend not measurable next to a bright neighbour |
| C4 | 0.52 | Curved in Euclid VIS, lopsided | 100% | Could be a warped edge-on background galaxy |
| C5 | 0.41 | Very thin, bend 0.097 per arcsec (a circle gives 0.109) | 98% | A cluster galaxy sits at its north end, so it could be a tail |

## Discussion
None of these has a spectrum, so none is confirmed. Every redshift here is photometric unless a cluster catalogue supplied it. For C2 I tried a simple lens model, but random streak positions fitted about as well in 85% of trials, so I do not count the model as evidence. A further candidate with two blue arcs was dropped because its colours match foreground galaxies. In the parent search only about half of the tangential streaks behind clusters are expected to be lensed; these five were picked as the best of it, and I have not measured how often such picks are wrong. A redshift for each streak, higher than its cluster's, is the test that would settle it.
