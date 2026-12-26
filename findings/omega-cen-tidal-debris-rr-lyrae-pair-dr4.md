---
id: omega-cen-tidal-debris-rr-lyrae-pair-dr4
name: "Two RR Lyrae stars in the tidal-debris region of Omega Centauri"
batch_count: 2
short_description: "New DR4 metallicity for an RR Lyrae star 2.1 deg from omega Cen; neither of two candidates is confirmed as debris"
claim: "Two RR Lyrae stars at 126.65 and 132.62 arcmin from omega Centauri, beyond its 48 arcmin Jacobi radius, have proper motions, distances and metallicities compatible with debris from the cluster. A fit to Gaia DR4 epoch photometry gives [Fe/H] = -1.52 +/- 0.38 for the first-overtone star, which has no metallicity in Gaia DR3 or DR4. Membership is unresolved for both: the chance of at least one unrelated field RR Lyrae star passing the same cuts is 0.30 to 0.54."
claim_type: measurement
kind: rr-lyrae-membership-test
uat:
  - "RR Lyrae variable stars"
  - "Globular star clusters"
  - "Stellar streams"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-18"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 200.801656   # first-overtone star, Gaia epoch 2016.0
  dec_deg: -45.460671
identifiers:
  - "Gaia DR4 6087150294136685696 (first overtone, RRc)"
  - "Gaia DR4 6087791412495649152 (fundamental mode, RRab)"
  - "NGC 5139"
  - "Research note, doi:10.5281/zenodo.25539848"
summary_rows:
  - label: New metallicity
    value: "-1.52 +/- 0.38"
    dim: "[Fe/H], first-overtone star"
  - label: Distances
    value: "4.96 and 5.42 kpc"
    dim: "errors 0.40 and 0.45; cluster 5.49"
  - label: Separations
    value: "126.65 and 132.62 arcmin"
    dim: "Jacobi radius 48 arcmin"
  - label: Field chance
    value: "0.30 to 0.54"
    dim: "below 0.05 needed for membership"
viewer_data:
  plot:
    mode: scatter
    x_label: "Pulsation phase (0 = brightest epoch)"
    y_label: "Gaia G (mag, brighter is lower)"
    series:
      - label: "First overtone, P = 0.3101 d (68 epochs)"
        color: "#2563eb"
        style: points
        points: [[0.0, 14.179], [0.002, 14.234], [0.02, 14.254], [0.023, 14.251], [0.044, 14.211], [0.067, 14.285], [0.125, 14.233], [0.191, 14.278], [0.198, 14.266], [0.205, 14.339], [0.21, 14.276], [0.227, 14.308], [0.241, 14.37], [0.241, 14.382], [0.249, 14.351], [0.259, 14.304], [0.267, 14.354], [0.274, 14.311], [0.283, 14.326], [0.353, 14.454], [0.376, 14.393], [0.398, 14.488], [0.41, 14.495], [0.427, 14.452], [0.432, 14.5], [0.434, 14.48], [0.443, 14.513], [0.443, 14.516], [0.449, 14.499], [0.458, 14.515], [0.473, 14.511], [0.476, 14.493], [0.488, 14.459], [0.488, 14.536], [0.505, 14.544], [0.572, 14.535], [0.602, 14.527], [0.637, 14.511], [0.648, 14.513], [0.665, 14.524], [0.67, 14.454], [0.673, 14.445], [0.681, 14.514], [0.697, 14.46], [0.697, 14.463], [0.705, 14.518], [0.708, 14.487], [0.709, 14.431], [0.71, 14.498], [0.712, 14.522], [0.725, 14.496], [0.727, 14.433], [0.735, 14.436], [0.764, 14.406], [0.784, 14.446], [0.807, 14.384], [0.828, 14.424], [0.841, 14.379], [0.842, 14.399], [0.909, 14.26], [0.944, 14.24], [0.944, 14.297], [0.945, 14.216], [0.947, 14.29], [0.949, 14.277], [0.953, 14.218], [0.981, 14.292], [0.988, 14.184]]
      - label: "Fundamental mode, P = 0.6503 d (66 epochs)"
        color: "#ea580c"
        style: points
        points: [[0.0, 14.312], [0.082, 14.373], [0.083, 14.397], [0.113, 14.411], [0.116, 14.396], [0.117, 14.399], [0.164, 14.428], [0.171, 14.45], [0.193, 14.444], [0.196, 14.453], [0.227, 14.483], [0.228, 14.462], [0.23, 14.461], [0.271, 14.51], [0.307, 14.514], [0.316, 14.517], [0.342, 14.532], [0.346, 14.531], [0.36, 14.543], [0.388, 14.546], [0.409, 14.579], [0.419, 14.584], [0.425, 14.597], [0.434, 14.571], [0.439, 14.57], [0.442, 14.602], [0.461, 14.579], [0.471, 14.598], [0.474, 14.59], [0.5, 14.598], [0.5, 14.624], [0.507, 14.626], [0.523, 14.616], [0.53, 14.605], [0.533, 14.634], [0.544, 14.634], [0.548, 14.616], [0.559, 14.642], [0.56, 14.627], [0.573, 14.628], [0.573, 14.637], [0.589, 14.631], [0.602, 14.628], [0.613, 14.659], [0.614, 14.64], [0.621, 14.658], [0.637, 14.656], [0.641, 14.668], [0.657, 14.665], [0.658, 14.673], [0.674, 14.678], [0.687, 14.673], [0.698, 14.677], [0.703, 14.675], [0.75, 14.704], [0.755, 14.691], [0.77, 14.693], [0.811, 14.636], [0.844, 14.534], [0.845, 14.552], [0.884, 14.468], [0.892, 14.451], [0.895, 14.438], [0.918, 14.444], [0.927, 14.427], [0.969, 14.386]]
reproduce:
  command: "python3 -c \"import csv; r=next(csv.DictReader(open('findings/code/omega-cen-tidal-debris-rr-lyrae-pair-dr4/star_values.csv'))); print('[Fe/H] =', round(-8.54*float(r['period_d'])+0.23*float(r['phi31'])-9.34*float(r['a2_mag'])+0.80, 2))\""
  files:
    - path: findings/code/omega-cen-tidal-debris-rr-lyrae-pair-dr4/star_values.csv
      label: "Positions, periods, Fourier terms, metallicities, distances and velocities of the two stars"
    - path: findings/code/omega-cen-tidal-debris-rr-lyrae-pair-dr4/epoch_g_rrc.csv
      label: "Gaia DR4 G-band epochs of the first-overtone star"
    - path: findings/code/omega-cen-tidal-debris-rr-lyrae-pair-dr4/epoch_g_rrab.csv
      label: "Gaia DR4 G-band epochs of the fundamental-mode star"
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "Gaia DR4 epoch photometry and variability tables; Muraveva et al. (2018, 2025) RR Lyrae relations; Schlafly & Finkbeiner (2011) dust map."
credit:
  observed_by: "ESA Gaia"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Both stars are RR Lyrae stars in the Gaia DR3 catalogue; membership test by Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Gaia DR4"
  release: "Gaia DR4 (2026-12-02)"
  usage_rules: "Public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (macrogrants/skydex main 8c8a1af5, 2026-12-24)"
    - "arXiv and Zenodo title/abstract searches (2026-12-24)"
    - "Kuzma & Ishigaki 2025 catalogue (157,481 stars, by Gaia ID and within 10 arcsec)"
    - "Printed rows of the Kuzma et al. 2026 member table"
  result: "Neither star is in the lists that could be opened, and no published [Fe/H] for the first-overtone star was found. Kuzma et al. (2021) report three RR Lyrae stars beyond the Jacobi radius with a member list available on request only; the fundamental-mode star has a similar dereddened magnitude and may be one of them. ADS was not searched by star identifier."
reported_to: "Zenodo doi:10.5281/zenodo.25539848 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Omega Centauri is losing stars to the Milky Way's pull. Two pulsating stars about two degrees away move and look like stars that came from the cluster. An unrelated star would pass the same tests often enough that neither can be called a former member yet.

## Introduction
Stars stripped from omega Centauri form a stream beyond its Jacobi radius of 48 arcmin. RR Lyrae stars are useful there because their brightness gives a distance. Gaia gives no metallicity for the first-overtone star, which left one membership test open.

## Methods
We compared distance, proper motion, metallicity with radial velocity, and field contamination against limits set before this test, though after earlier counts of field stars were known. For the first-overtone star we fitted a three-harmonic Fourier series to 68 Gaia DR4 G-band epochs and applied the first-overtone relation of Muraveva et al. (2025). Applied to the other star, the weighted fit missed the catalogued phase phi31 by 0.074 rad, outside our tolerance of 0.02 but inside the catalogue error of 0.18; an unweighted fit was within tolerance.

## Results
The first-overtone star has [Fe/H] = -1.52 +/- 0.38, against a cluster range of -2.04 to -0.67. The fundamental-mode star has a catalogued -1.39 +/- 0.28. The distances are 4.96 +/- 0.40 and 5.42 +/- 0.45 kpc (cluster: 5.49), and the radial velocities are 243.1 +/- 13.3 and 238.0 +/- 3.8 km/s (cluster: 232.8).

## Discussion
Our rule requires a field probability below 0.05 for membership. Eight control fields contain three RR Lyrae stars that pass the same cuts, which gives 0.30 to 0.54 depending on the fields used, so both stars stay ambiguous. A wider search area raises the value to 0.64 to 0.90, which would favour a field origin. The velocities are not corrected for pulsation, and the fundamental-mode star has an unexplained low amplitude of about 0.33 mag. Phase-corrected velocities, high-resolution spectra or the full published member lists could settle both cases.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
