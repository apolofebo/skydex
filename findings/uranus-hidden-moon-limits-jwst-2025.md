---
id: uranus-hidden-moon-limits-jwst-2025
name: "Hidden moon predicted beside Uranus' alpha ring is not seen by Webb"
short_description: "No 4 km moonlet beside the alpha ring, and no unseen moon above 2 km in radius from the rings out to Titania"
claim: "In two deep Webb visits (2 February and 7 October 2025) there is no unseen moon larger than about 2 km in radius on a nearly round orbit close to the equator between 53,500 and 450,000 km from Uranus (about 1 km beyond 100,000 km), if it reflects light like S/2025 U1 and lies outside the listed gaps; a moonlet of 4 km in radius, as predicted beside the alpha ring, is not there either"
claim_type: null-result
status: candidate
kind: moon search limits
uat:
  - Uranian satellites
  - Planetary rings
  - Shepherd satellites
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/uranus-hidden-moon-limits-jwst-2025/moon-visit1.webp"
      label: "What a moon looks like: S/2025 U1 · Webb NIRCam F150W2 · 2025-02-02 · 10 exposures added"
    - src: "findings/assets/uranus-hidden-moon-limits-jwst-2025/moon-visit2.webp"
      label: "The same moon · Webb NIRCam F150W2 · 2025-10-07 · 6 exposures added"
    - src: "findings/assets/uranus-hidden-moon-limits-jwst-2025/empty-visit1.webp"
      label: "An empty place on the same orbit · Webb NIRCam F150W2 · 2025-02-02"
  crosshair: false
  survey: auto
  figure: "findings/assets/uranus-hidden-moon-limits-jwst-2025/limits.webp"
  figure_caption: "Smallest moon found 9 times out of 10 in the two Webb visits, against distance from Uranus."
summary_rows:
  - label: smallest moon found 9 times out of 10
    value: "2.0 km at 55,000 km, 1.2 km at 80,000 km, about 1 km from 100,000 to 450,000 km"
    dim: "radius, for the reflectivity of S/2025 U1"
  - label: moonlet predicted beside the alpha ring
    value: "below 2.4 km in radius (95 percent)"
    dim: "predicted 3 to 4 km or more"
  - label: moonlet predicted beside the beta ring
    value: "below 2.1 km in radius (95 percent)"
    dim: "predicted 2.1 to 2.4 km, or 3 km or more; only just tested"
  - label: fake moons put into the data
    value: "904 beyond the rings and 300 among them"
    dim: "both visits"
viewer_data:
  plot:
    mode: scatter
    title: "Smallest moon that the search finds 9 times out of 10"
    x_label: "distance from the centre of Uranus (km)"
    y_label: "radius of the moon (km), if it reflects light like S/2025 U1"
    x_log: true
    legend_pos: top-right
    series:
      - label: "limit, main search"
        style: points
        color: "#257de0"
        points: [[55000, 2.0], [56000, 1.76], [57000, 1.68], [58000, 1.66], [59000, 1.69], [60000, 1.68], [63000, 1.55], [66000, 1.47], [69000, 1.37], [72000, 1.29], [75000, 1.29], [78000, 1.23], [81000, 1.19], [84000, 1.17], [87000, 1.17], [90000, 1.1], [93000, 1.1], [96000, 1.08], [99000, 1.06], [102000, 1.04], [105000, 1.04], [108000, 1.0], [111000, 1.0], [114000, 1.0], [117000, 0.99], [120000, 0.98], [123000, 0.99], [126000, 0.99], [129000, 1.01], [132000, 0.99], [135000, 0.99], [138000, 0.97], [150000, 1.04], [160000, 1.03], [170000, 1.02], [180000, 1.02], [190000, 1.01], [200000, 1.0], [210000, 0.99], [220000, 0.98], [230000, 0.98], [240000, 0.98], [250000, 0.98], [260000, 0.98], [270000, 0.97], [280000, 0.96], [290000, 0.96], [300000, 0.95], [310000, 0.95], [320000, 0.95], [330000, 0.95], [340000, 0.94], [350000, 0.94], [360000, 0.94], [370000, 0.94], [380000, 0.94], [390000, 0.94], [400000, 0.94], [410000, 0.95], [420000, 0.95], [430000, 0.95], [440000, 0.97], [450000, 1.02]]
      - label: "limit among the rings"
        style: points
        color: "#7fb2ee"
        points: [[41000, 1.9], [41300, 1.98], [41600, 2.15], [41900, 2.31], [42200, 2.43], [42500, 2.34], [42800, 2.15], [43100, 2.04], [43400, 2.11], [43700, 2.19], [44000, 2.2], [44300, 2.18], [44600, 2.52], [44850, 2.51], [44900, 2.41], [45200, 2.17], [45500, 2.3], [45750, 2.35], [45800, 2.29], [46100, 2.07], [46400, 2.19], [46700, 2.43], [47000, 2.81], [47300, 3.42], [47600, 4.57], [47900, 3.4], [48200, 2.82], [48500, 2.68], [48800, 2.73], [49100, 2.56], [49400, 2.48], [49700, 2.75], [50000, 4.45], [50300, 3.96], [50600, 4.99], [50900, 6.37], [51200, 8.32], [51500, 6.55], [51800, 4.69], [52100, 3.52], [52400, 2.97], [52700, 2.6], [53000, 2.28], [53300, 2.02], [53600, 1.89], [53900, 1.89], [54200, 1.89], [54500, 1.87]]
      - label: "S/2025 U1 (known moon)"
        style: points
        color: "#191919"
        points: [[56250, 4.5, 0.5]]
      - label: "moonlets predicted beside alpha and beta"
        style: points
        color: "#e8601c"
        points: [[44825, 4.0], [45738, 2.35]]
reproduce:
  command: "python3 findings/code/uranus-hidden-moon-limits-jwst-2025/check_limits.py"
  files:
    - path: findings/code/uranus-hidden-moon-limits-jwst-2025/README.md
      label: What each script does and in which order
    - path: findings/code/uranus-hidden-moon-limits-jwst-2025/check_limits.py
      label: Limits at key distances and return of the fake moons (plain Python, one second)
    - path: findings/code/uranus-hidden-moon-limits-jwst-2025/limits.csv
      label: Limit against distance, with the share of the orbit in the images
    - path: findings/code/uranus-hidden-moon-limits-jwst-2025/fake_moons.csv
      label: The 904 fake moons and how each came back
    - path: findings/code/uranus-hidden-moon-limits-jwst-2025/pipeline/search4.py
      label: Inner orbit search (the full chain is in the same folder)
  data_inputs: "MAST, JWST programmes 6379 (observation 1) and 9482, NIRCam F150W2, uncalibrated files; JPL orbit files ura115 and ura182"
credit:
  observed_by: "JWST NIRCam; programmes GO 6379 and DD 9482, lead scientist Maryame El Moutamid (SwRI)"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). S/2025 U1 was discovered in the same images by El Moutamid et al. (CBET 5593, 2025), who wrote that moons above 2 km in radius would show"
data:
  survey: "JWST NIRCam"
  release: "MAST public archive"
  usage_rules: "Public data; cite the programmes and their lead scientist"
known_check:
  date: "2026-12-25"
  sources: ["https://skydex.org/jwst-uranus-inner-moons-jpl-ura184-perdita-s2025u1", "http://www.cbat.eps.harvard.edu/iau/cbet/005500/CBET005593.txt", "https://doi.org/10.5194/epsc-dps2025-421", "https://arxiv.org/abs/1610.02376", "https://arxiv.org/abs/2401.04634", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7658785/", "https://doi.org/10.1029/2025JE009404"]
  result: "29 moons known, none announced after S/2025 U1. The discovery team wrote that unseen moons above 2 km in radius would show in the February 2025 images. No published table of Webb limits against distance, and no published Webb limit on the moonlets predicted beside the alpha and beta rings, was found. On Skydex, David Jiménez Alba already measured the known inner moons and recovered S/2025 U1 in the same Webb images; that page gives no limits on unseen moons."
reported_to: "not yet"
---

## Plain-language summary
We searched two sets of deep Webb images of Uranus for small moons nobody has seen, and found none. A hidden moonlet of about 4 km in radius, thought to shape the alpha ring, should have been easy to see and is not there.

## Introduction
[Chancia and Hedman (2016)](https://arxiv.org/abs/1610.02376) and [French and others (2024)](https://arxiv.org/abs/2401.04634) predict unseen moonlets beside the alpha and beta rings. The team that found [S/2025 U1](https://doi.org/10.5194/epsc-dps2025-421) in the February images wrote that moons above 2 km in radius would show; we turn both statements into measured limits.

## Methods
We added up all images of each visit along every nearly round orbit close to the equator, after fitting and removing the moving patterns of the rings, and compared the two visits. We put 1,204 fake moons into the data to see which sizes come back; those of the outer search in the first visit were added only after the first cleaning steps. Orbits and pairings that cannot be real, such as backward motion, set the limits for a detection. A separate search beside the alpha and beta rings, with its own code, gave the same limits.

## Results
No unknown moon passes our limits, while S/2025 U1 comes back at about 39 sigma in each visit. That recovery is only a test here: [David Jiménez Alba](https://skydex.org/jwst-uranus-inner-moons-jpl-ura184-perdita-s2025u1) already showed it on Skydex, from the same images.

| Place | Limit on the radius |
|---|---|
| Beside alpha (44,825 km) | below 2.4 km; predicted 3 to 4 km or more |
| Beside beta (45,738 km) | below 2.1 km; predicted 2.1 to 3 km |
| 55,000 km | 2.0 km |
| 80,000 km | 1.2 km |
| 100,000 to 450,000 km | 0.9 to 1.1 km |

The first two are 95 percent limits, the others the size found 9 times out of 10. The beta moonlet is only just tested.

## Discussion
Sizes assume the reflectivity of S/2025 U1 with a radius of 4.5 km. The alpha moonlet could still hide if it is smaller than 2.4 km, or if at 4 km it reflects less than about 40 percent as much. The limits hold for eccentricity below about 0.005 (0.001 beside the rings) and inclination below about 0.5 degrees. Gaps remain near Miranda, close to known moons, and at the gamma and epsilon rings, where the limit is 5 and 8 km. One spot at 47,380 km first looked like a moon. It falls below our limit once cosmic ray hits are removed, its light changes within hours, and Webb images of 8 October 2026 show nothing at the predicted place, so we do not claim it. A longer Webb visit would settle the beta moonlet.
