---
id: milky-way-satellite-plane-symmetry-test
name: "Climbing or Descending: a Symmetry Test of the Milky Way's Satellite Plane"
short_description: "A coin-flip test finds no clear sign that the Milky Way's small satellite galaxies orbit together"
claim: "If satellite orbits are independent and unordered, each satellite is equally likely to be climbing or descending at its position. The nine classical Milky Way satellites other than the Magellanic Clouds are consistent with that (p = 0.33 with the most precise motions, 0.13 with Gaia alone), as are 25 fainter satellites tested with a plan fixed in advance (p = 0.17). Leo II alone moves the first value between 0.01 and 0.33."
claim_type: null-result
kind: satellite-plane-test
uat:
  - "Milky Way Galaxy"
  - "Dwarf galaxies"
  - "Galaxy kinematics"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-12-22"
viewer: data-plot
identifiers:
  - "Vast Polar Structure"
  - "Pawlowski & Kroupa 2020"
  - "Local Volume Database v1.1.3 (Pace 2025)"
  - "Research note, doi:10.5281/zenodo.25539858"
summary_rows:
  - label: "Nine classical satellites"
    value: "p = 0.33"
    dim: "0.13 with Gaia motions alone"
  - label: "25 fainter satellites"
    value: "p = 0.17"
    dim: "plan fixed in advance"
  - label: "Power, half in a plane"
    value: "98%"
    dim: "35-45% for a quarter"
  - label: "Effect of Leo II alone"
    value: "p = 0.01 to 0.33"
    dim: "published motions disagree"
viewer_data:
  plot:
    mode: scatter
    x_label: "Angle from orbital pole to the plane's pole (degrees)"
    y_label: "Same angle for the equally likely mirror orbit (degrees)"
    series:
      - label: "nine classical satellites"
        color: "#ea580c"
        style: points
        points: [[92.4, 75.5], [15.6, 144.9], [14.2, 143.0], [166.0, 49.4], [58.4, 67.2], [16.3, 162.4], [25.1, 107.4], [62.5, 17.1], [40.7, 61.9]]
      - label: "25 fainter satellites"
        color: "#2563eb"
        style: points
        points: [[47.8, 111.3], [102.9, 22.0], [111.5, 106.8], [108.2, 133.0], [167.4, 28.8], [27.2, 160.9], [13.5, 168.9], [109.5, 67.4], [96.6, 65.4], [88.2, 132.7], [33.4, 148.8], [27.0, 135.7], [57.1, 119.0], [31.0, 123.6], [42.5, 168.2], [52.3, 146.7], [26.9, 174.3], [138.7, 90.8], [114.6, 68.4], [117.4, 73.3], [53.3, 34.7], [76.8, 167.5], [111.0, 142.3], [111.7, 70.4], [62.9, 38.1]]
      - label: "equal angles"
        color: "#94a3b8"
        style: line
        points: [[0, 0], [180, 180]]
reproduce:
  command: "python3 findings/code/milky-way-satellite-plane-symmetry-test/symmetry_test.py"
  files:
    - path: findings/code/milky-way-satellite-plane-symmetry-test/symmetry_test.py
      label: "The test, written separately from the note's own scripts (needs numpy)"
    - path: findings/code/milky-way-satellite-plane-symmetry-test/satellite_poles.csv
      label: "Unit positions and orbital poles for three sets of classical motions and for the fainter sample"
  repo: "https://doi.org/10.5281/zenodo.25539858"
  data_inputs: "Pace et al. (2022), Bennet et al. (2024), Piatek et al. (2016) and Local Volume Database v1.1.3 positions, distances and motions."
credit:
  observed_by: "Gaia and Hubble proper motions as published by Pace et al. (2022), Bennet et al. (2024) and Piatek et al. (2016)"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed below"
data:
  survey: "Local Volume Database"
  release: "v1.1.3, with Bennet et al. (2024) motions for Leo I and Leo II"
  usage_rules: "Derived from published values; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (skydex.org/llms.txt) and GitHub code search of macrogrants/skydex, 2026-12-24"
    - "arXiv, OpenAlex and Zenodo title/abstract searches (2026-12-24)"
    - "Pawlowski & Kroupa 2020; Sawala et al. 2023; Taibi et al. 2024; Martinez-Garcia 2026; Xu et al. 2026 (arXiv:2612.07677)"
  result: "No Skydex entry found on satellite planes, and no paper found that uses this symmetry test. Two deposits this week address the same plane with Gaia DR4 motions: Canli (doi:10.5281/zenodo.25582476) counts faint satellites near it, and Bayraktar (doi:10.5281/zenodo.25577194) compares the classical poles with simulations."
reported_to: "Zenodo doi:10.5281/zenodo.25539858 (2026-12-24); no journal submission yet"
---

## Plain-language summary
Several of the Milky Way's small companion galaxies seem to circle it in one flat plane, and astronomers disagree about how unusual that is. We used a simple symmetry, like checking whether a set of coins is fair, and found no clear sign that these galaxies move together.

## Introduction
The satellites we see are the ones that survived, so an apparent plane could partly reflect which orbits last. A test that does not depend on such losses, or on where surveys have looked, avoids that problem.

## Methods
At a given position and orbital tilt, a satellite has two possible orbits, one climbing and one descending relative to the Galactic disc. Without group infall both are equally likely, and any loss that ignores this choice leaves the odds unchanged. For the nine we listed all 512 combinations; for the 25 we drew 50,000 at random, after fixing the sample, statistic and cuts in a written plan.

## Results
Neither sample rejects equal odds. The fainter sample had about 98% power to detect a co-rotating plane holding half of its members, so a plane that large is disfavoured, but only 35 to 45% for one holding a quarter.

## Discussion
Published motions of Leo II disagree in sign, and that one satellite decides the first result. A second statistic, adopted after we had seen the classical results, gives smaller values there (0.08 with the most precise motions, 0.03 with Gaia). The other variants of the faint test give p = 0.05 to 0.45, depending on which galaxies are kept. The test has not been calibrated on cosmological simulations, and it says nothing about how thin the plane is. It uses motions from before Gaia DR4. A count with DR4 motions (Canli 2026) finds a weak excess of faint satellites near the plane (p = 0.03 to 0.04) and assigns it a share of about 0.15, which our test would probably miss. Repeating the test with DR4 motions is the natural next step.

*AI assistance: archive queries, coding, checks and drafting were done with substantial help from a large language model (Claude, Anthropic) under the author's direction; the author takes responsibility for all claims.*
