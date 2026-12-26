---
id: roman-1400-three-lens-candidates
name: "Three gravitational lens candidates in early Roman survey images (J022010.8-173235 and two more)"
batch_count: 3
short_description: "Roman found arcs of light at three galaxies and DECam shows light at the same places, all gravitational lens candidates."
claim: "Roman images of 17 December 2026 show arcs beside the galaxies J022010.8-173235 (redshift 0.5047, from DESI), J022723.0-205813 and J022151.0-223340, and DECam images show light at the arcs of all three, at 5.8, 4.7 and 4.5 sigma (at J022151.0-223340 for its two arcs together) in the best band of the weaker of two fits, which use the arc shapes seen by Roman. All three are gravitational lens candidates, not confirmed lenses: no arc has a redshift, the further images predicted at J022723.0-205813 and J022151.0-223340 are seen by Roman alone, and a second, bluer arc at J022010.8-173235 stays unexplained."
claim_type: candidate
kind: strong-gravitational-lens-candidates
uat:
  - Strong gravitational lensing
  - Gravitational lensing
  - Elliptical galaxies
hunt: strong-lenses-roman
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-23"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: legacy
  figure: "findings/assets/roman-1400-three-lens-candidates/figure.webp"
  figure_caption: "North is up, east is left, and each bar is 1 arcsec. Left: Roman F158. Middle: the same with the galaxy's smooth light removed. Right: DECam in the band named, with the galaxy and its neighbours removed. Roman shows the shapes; DECam shows light at the arcs, but can't separate the spots marked 'second image?' and 'third image?' from the galaxies. Images: NASA/STScI/MAST (Roman), Legacy Surveys / D. Lang (Perimeter Institute) (DECam)."
coords:
  ra_deg: 35.04515
  dec_deg: -17.54299
  epoch_mjd: null
identifiers:
  - "J022010.8-173235"
  - "WH J022010.8-173235"
  - "WISEA J022010.81-173235.1"
  - "DES J022010.83-173234.7"
  - "Legacy Surveys DR10 10995358707491514"
  - "J022723.0-205813"
  - "WISEA J022723.03-205813.8"
  - "2MASS J02272308-2058140"
  - "Gaia DR3 5129812559276793984"
  - "Legacy Surveys DR10 10995338738410454"
  - "J022151.0-223340"
  - "WH24 J022151.0-223340"
  - "WISEA J022151.02-223340.0"
  - "DES J022151.03-223340.0"
  - "Legacy Surveys DR10 10995330312046739"
summary_rows:
  - label: Roman F158
    value: "arcs at three galaxies"
    dim: "Programme 1400, High Latitude Wide Area Survey, 17 December 2026"
  - label: DECam
    value: "5.8, 4.7 and 4.5 sigma"
    dim: "Light at the arcs in the best band, weaker of two fits"
  - label: Lens model
    value: "two of three"
    dim: "Puts a further image 0.11 to 0.22 arcsec from a spot that only Roman shows"
  - label: Unexplained
    value: "upper arc of J022010.8-173235"
    dim: "Much bluer than the main arc; no lens model we tried makes both"
  - label: Missing
    value: "redshifts of the arcs"
    dim: "Until then all three are candidates, and the masses are estimates"
viewer_data:
  export_pill: "Three gravitational lens candidates, seen by Roman and DECam"
reproduce:
  command: "python3 findings/code/roman-1400-three-lens-candidates/verify.py"
  files:
    - path: findings/code/roman-1400-three-lens-candidates/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, a second)"
    - path: findings/code/roman-1400-three-lens-candidates/lenses.csv
      label: "Positions, lens redshifts, arc and ring radii, assumed source redshifts"
    - path: findings/code/roman-1400-three-lens-candidates/decam_fluxes.csv
      label: "Light of each arc in DECam g, r, i and z, in two fits"
    - path: findings/code/roman-1400-three-lens-candidates/decam_controls.csv
      label: "The same fits with the arc turned to other angles, which set the errors"
    - path: findings/code/roman-1400-three-lens-candidates/predicted_and_seen.csv
      label: "Where the lens models put further images, and where spots are seen"
    - path: findings/code/roman-1400-three-lens-candidates/model_controls.csv
      label: "The same lens fit on five ordinary galaxies with a chance neighbour"
    - path: findings/code/roman-1400-three-lens-candidates/dr10_catalogue.csv
      label: "Legacy Surveys DR10 sources at J022010.8-173235: the galaxy and the main arc"
    - path: findings/code/roman-1400-three-lens-candidates/results.json
      label: "Quoted numbers"
    - path: findings/code/roman-1400-three-lens-candidates/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/roman-1400-three-lens-candidates/README.md
      label: "Data, method, limits and full acknowledgements"
  data_inputs: "Roman WFI F158 level 3 images of programme 1400 (MAST, file sets r01400_p_v01142022001015_035m18x44y55_f158, r01400_p_v01142023001007_038m21x66y51_f158, r01400_p_v01142024001012_038m21x66y51_f158, r01400_p_v01142024001016_035m21x39y29_f158); Legacy Surveys DR10 g, r, i, z images; DESI DR1; VizieR VII/292"
credit:
  observed_by: "NASA Nancy Grace Roman Space Telescope, programme 1400 (High Latitude Wide Area Survey); Dark Energy Camera (Legacy Surveys DR10); DESI (redshift of J022010.8-173235)"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Josh Ludan, with AI agents (Claude)"
data:
  survey: "Roman High Latitude Wide Area Survey; Legacy Surveys; DESI"
  release: "Roman programme 1400, public at MAST since 17 December 2026; Legacy Surveys DR10; DESI DR1"
  usage_rules: "Roman: public at MAST without login; MAST lists NASA mission data as CC0. This work is based in part on observations made with the NASA Nancy Grace Roman Space Telescope. Roman is supported by NASA's Science Mission Directorate. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the High Latitude Wide Area Survey, PID 1400. DECam images: Legacy Surveys / D. Lang (Perimeter Institute), CC BY 4.0. DESI DR1: CC BY 4.0. The full Legacy Surveys, DECam, NOIRLab and DESI acknowledgements are in the README."
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "NED", "VizieR (all catalogues)", "known-lens compilations", "NASA ADS", "arXiv", "Zenodo", "Skydex", "ESA, ESO and NASA picture archives", "Bluesky", "web search"]
  result: "We found no earlier report of an arc or lens at any of the three positions. The galaxies themselves are catalogued, and two are the centres of listed clusters (WH J022010.8-173235, WH24 J022151.0-223340). The published Roman lens lists (arXiv:2612.29317, arXiv:2612.33956) cover other fields. An approved Roman archive programme (19045) plans to look for all strong lenses in this survey, and others are working on the same public images. Not reached: X, Discord, Reddit, SLED, two lens lists behind logins, unpublished lists. Full log: findings/code/roman-1400-three-lens-candidates/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Three galaxies each have a thin arc of light beside them that may be a more distant galaxy, bent and stretched by gravity. Such lenses let astronomers weigh galaxies, dark matter included.

## Introduction

Roman's High Latitude Wide Area Survey (arXiv:2505.10574) is sharp enough to show arcs only 1 or 2 arcsec from a galaxy. Its programme 1400 imaged a strip of sky on 17 December 2026, public at MAST. Other Roman lens work on Skydex lies in other fields, for example roman-j165559-335337, roman-j110406-714003, roman-j210514-072018 and tyche-2026-roman-pid1043-strong-lens-null.

## Methods

We looked by eye at Roman F158 images of 939 bright galaxies and cluster centres in the strip. For these three we removed the galaxy's light, fitted a simple lens (one elliptical mass plus outside shear) to the arcs, and compared the further images it predicts with spots we had seen but left out of the fit.

We then measured the arcs in DECam images (Legacy Surveys DR10) with two different fits, both using the arc's shape from Roman. The error is the scatter of the same fit with the arc turned to other angles.

## Results

**With Roman's arc shapes, DECam shows light at all three arcs,** at 4.5 sigma or more in the best band of both fits. Without them only J022010.8-173235's main arc is detected, as a separate source in the DR10 catalogue; the others reach 2.4 and 3.2 sigma. For J022151.0-223340 the table combines the arc and the west image; in g, the weaker fit gives them 3.1σ and 4.6σ separately.

| | J022010.8-173235 | J022723.0-205813 | J022151.0-223340 |
|---|---|---|---|
| RA, Dec (°) | 35.0452, −17.5430 | 36.8460, −20.9705 | 35.4626, −22.5611 |
| Lens redshift | 0.5047 (DESI DR1, dark time) | 0.295 ± 0.046 (from colours) | 0.263 ± 0.013 (from colours) |
| Arc radius | 2 to 4″ | 1.5″ | 1.8″ (arc), 2.0″ (west image) |
| DECam g, weaker and stronger fit | 1.6σ, 2.9σ | 0.9σ, 3.3σ | 4.2σ, 17.5σ |
| DECam r | 2.2σ, 8.1σ | 1.6σ, 2.3σ | 3.1σ, 7.0σ |
| DECam i | 3.0σ, 6.2σ | 3.7σ, 4.5σ | 3.6σ, 4.7σ |
| DECam z | **5.8σ**, 8.6σ | **4.7σ**, 9.6σ | **4.5σ**, 5.5σ |
| Ring radius in the model | 1.27″, from the main arc only | 1.24″ | 1.77″ |
| Model against image | upper arc not reproduced | second image 0.11 to 0.22″ from the predicted place | third image 0.13 to 0.20″ from the predicted place |
| Mass inside the ring (10¹¹ Suns), for an assumed source redshift | 4.0 to 6.7 (z 2.0 to 0.9) | 2.2 to 3.2 (z 2.0 to 0.7) | 3.9 to 5.2 (z 2.5 to 0.8) |
| Main limit | upper arc unexplained | second image too faint, Roman only | third image too faint, Roman only, near dust |

- **J022010.8-173235:** a smooth arc below the central galaxy of a listed cluster, and much redder than that galaxy.
- **J022723.0-205813:** the arc alone predicts the point-like second image across the galaxy. The spot shows in both Roman visits, three hours apart.
- **J022151.0-223340:** the arc and the west image have similar blue colours. Two kinds of lens fit them about equally well: one puts a third image close to the spot we see, the other needs two more bright images where Roman shows none.

## Discussion

- **No arc has a redshift.** All three stay candidates, and the masses depend on a guessed source distance.
- **J022010.8-173235:** the upper arc is much bluer than the main one and stays unexplained: no lens model we tried makes both. The main arc's model predicts only a faint second image inside the galaxy's core, which can't be checked, so this candidate rests on the arc's shape and colour.
- **J022723.0-205813:** the second image is 0.3 to 0.5 mag fainter than predicted. A star cluster or small satellite could look the same.
- **J022151.0-223340:** the third image is about 0.6 mag fainter than predicted and sits at the end of a dust lane, so it could be a knot in the galaxy. The south arc alone doesn't predict it. The blue arcs could also be a ring of young stars in this dusty galaxy.
- **Chance.** For two of five ordinary galaxies with a chance neighbour, the same model predicted a clear second image where nothing is seen.
- **Early images.** Roman's science operations formally start only on 1 January 2027. DECam can't show the extra images.

A spectrum of each arc would settle it, because a lensed galaxy must lie well behind the lens.
