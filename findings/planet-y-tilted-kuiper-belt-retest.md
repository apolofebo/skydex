---
id: planet-y-tilted-kuiper-belt-retest
name: "Planet Y's tilted Kuiper belt fades when each object is put where it was found"
short_description: "Reported tilt drops from 11° to 5°, and 250 other objects lack it. Flat belt undecided, planet not excluded"
claim: >-
  A 2025 study found the mean plane of 46 distant Kuiper belt objects (orbits averaging 80 to 400 au from the Sun)
  tilted at 98 percent confidence and named a hidden planet, "Planet Y", as a possible cause. It does not say which
  date's places it used. We get its tilt (11 degrees from the plane of the known planets) with the places of May 2025,
  not with the places where the objects were found. They had moved on by 23 degrees (median), and this alone makes a
  flat belt look tilted by 4.9 ± 3.6 degrees, on average in the published direction. Placed where they were found, the
  46 show 5 degrees, as a flat belt does in half of all cases. The 250 other objects with well-known orbital planes
  rule the published plane out (chance below 1 in 30,000). They lean weakly another way (chance 0.8 percent), so by
  the rule fixed beforehand it stays undecided whether the belt is flat. A hidden planet is not ruled out.
claim_type: reanalysis
kind: distant Kuiper belt, hidden planets
uat:
  - Kuiper belt
  - Trans-Neptunian objects
  - Orbital resonances
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: null
  survey: auto
  fov_arcsec: 240
  figure: findings/assets/planet-y-tilted-kuiper-belt-retest/tilt_fades.webp
  figure_caption: >-
    Yellow: measured plane of the distant belt, seen from the side that shows the published tilt best. White: plane of
    the known planets. The tilt falls when each object is moved back to where it was found, and is gone once 250 others
    are added. A weaker lean of 4° in another direction remains (chance 5%).
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: the 46, places of May 2025
    value: 11° tilt
    dim: "2.6 sigma, reproduces the 2025 study (2.7 sigma)"
  - label: a flat belt, placed the same way
    value: 4.9 ± 3.6°
    dim: "false tilt, on average in the published direction"
  - label: the 46, where they were found
    value: 5° tilt
    dim: "a flat belt shows as much in 48% of cases"
  - label: 250 others, tilt that way
    value: −3.3 ± 2.7°
    dim: "published plane ruled out, chance below 1 in 30,000"
  - label: planned verdict
    value: undecided
    dim: "published tilt absent, but the others lean 6.5° another way (chance 0.8%)"
  - label: a hidden planet
    value: not ruled out
    dim: "the paper's example planet would tilt the belt by only 0.15 ± 0.13°"
viewer_data: {}
reproduce:
  command: python3 findings/code/planet-y-tilted-kuiper-belt-retest/tilt_test.py
  files:
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/tilt_test.py
      label: All tilt numbers of this entry (needs only numpy and scipy)
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/catalog.csv
      label: Orbits, errors and resonant shares of all objects, with the control sample
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/results.txt
      label: Output of the full run
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/place_effect.py
      label: The false tilt of a flat belt, from simulated belts
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/sort_objects.py
      label: Resonance sorting with SBDynT
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/planet_y.py
      label: The example planet of the paper, simulated
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/PLAN.md
      label: Plan and decision rule, fixed after a rough first look and before the main test
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/DEVIATIONS.md
      label: Every later change
    - path: findings/code/planet-y-tilted-kuiper-belt-retest/README.md
      label: Guide to all files
  repo: null
  data_inputs: >-
    JPL Small-Body Database and Minor Planet Center orbits with error matrices (24 and 25 December 2026);
    Zenodo 25157200 (archive objects)
credit:
  observed_by: "The observers reporting to the Minor Planet Center, among them the Rubin Observatory, the Dark Energy Survey, OSSOS and Pan-STARRS"
  measured_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad and Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). The claim, the likelihood and the list of 46 objects are by Siraj, Chyba and Tremaine. Väätäinen first pointed out that the place of discovery matters."
data:
  survey: JPL Small-Body Database, Minor Planet Center
  release: 24 and 25 December 2026
  usage_rules: Public data. Cite JPL, the Minor Planet Center, SBDynT (Spencer et al. 2026; Volk & Malhotra 2025) and Siraj et al. 2025 when reusing.
known_check:
  date: "2026-12-25"
  sources:
    - "Siraj, Chyba & Tremaine 2025, MNRAS 543, L27 (arXiv:2508.14156): the claim"
    - "Väätäinen, October 2026, Zenodo 23296658: the same 46 objects give 1.3 sigma with places of discovery; a first look at 11 newer ones, which prefer a flat belt. A simulation there, with objects anywhere inside 100 au, found hardly any more false alarms from later places; in that setup we find a false tilt of 2 degrees, with the real distances (about 37 au) 5 degrees"
    - "Huang, Liu & Huang, November 2026, Zenodo 24304862 (December version by Huang & Huang, 25528735): no tilt in 195 unsorted objects at 80 to 200 au, which they put down to objects locked to Neptune; a 12 degree hint (2.0 sigma) in 29 beyond"
    - "Qin & Li, December 2026, Zenodo 25174174: the same 46 objects; planets up to the mass of the Earth tilt the belt by a few degrees at most in most of their simulations"
    - "Matheson & Malhotra 2023 (arXiv:2304.14312): no tilt in 276 objects at 50 to 150 au, 55 of them beyond 80 au. Li & Xia 2020 (arXiv:2004.06914): no significant tilt in 46 objects at 100 to 200 au. Pichierri & Batygin 2025 (arXiv:2503.07146): mean plane of the stable distant objects"
    - "Volk & Malhotra 2017 (arXiv:1704.02444): a tilt of the belt at 50 to 80 au in a direction close to our weak lean, not confirmed since"
    - "Brown & Pan 2004: the idea of comparing rising and sinking objects. Giorgi, Zenodo 25157200: archive objects"
    - "Searches of OpenAlex (papers citing the claim), arXiv, Zenodo and Skydex on 25 December 2026"
  result: "The claim, two re-tests of its 46 objects and looks at unsorted lists are known. Väätäinen began sorting 11 newer objects. We found no earlier test that sorts all objects left out or added since, and none that measures the false tilt from places of a later date."
reported_to: "not yet"
---

## Plain-language summary
In 2025 astronomers reported a hint that the distant Kuiper belt, the icy bodies far beyond Neptune, is tilted, as if an unseen "Planet Y" were pulling on it. About half of that tilt disappears when each object is placed where it was found, and 250 other objects do not show it. Whether the belt is flat stays undecided, and a hidden planet is not ruled out.

## Introduction
Siraj, Chyba and Tremaine measured the tilt from 46 objects on orbits averaging 80 to 400 au from the Sun (1 au is the Earth's distance). They left out any object that might be locked in step with Neptune, because their theory does not cover such orbits. They wrote that relaxing this rule slightly strengthens the signal and relaxing it further weakens it, and that the signal could fade as more objects are found.

## Methods
We took all 296 designated objects with well-known orbital planes, sorted them with the paper's own tool (SBDynT), and let each count by the share of its 91 possible orbits that stay free of Neptune. The fit is the paper's. For chances we used a mirror test: where an object was found, an orbit rising through the belt and its sinking twin are equally likely, wherever telescopes looked, so we swapped them at random. Plan and decision rule were fixed beforehand, though a rough first look had hinted at the answer.

## Results
![Two maps of the belt's tilt. The centre means none, further out means more. Coloured areas show what the 46 objects and the 250 others allow, with the places of May 2025 and with the places of discovery.](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/planet-y-tilted-kuiper-belt-retest/axis_map.webp)

The paper does not state the date of its places, but its tilt comes back with those of May 2025, typically 11 years and 23° after discovery. Väätäinen first noticed that the signal drops with places of discovery. The reason: the 46 were found lopsidedly, north of the plane on one side of the sky and south on the other. The fit corrects for this through each object's place. With places 23° further on, the correction is wrong, and a flat belt looks tilted by 4.9 ± 3.6°.

| Objects | Number | Tilt | Chance if flat | Chance if tilted as published |
|---|---|---|---|---|
| The 46, places of May 2025 | 46 | 11.4° | 0.09 | 0.94 |
| The 46, where found | 46 | 5.4° | 0.48 | 0.12 |
| The paper's strict rule today, where found | 52 | 1.9° | 0.88 | 0.01 |
| Left out in 2025 | 160 | 7.7° another way | 0.014 | 0.0002 |
| Added since (69 found by Rubin) | 90 | 5.5° another way | 0.31 | 0.0001 |
| **All 250 others** | 250 | 6.5° another way | 0.008 | below 0.0001 |
| Everything | 296 | 4.2° another way | 0.05 | below 0.0001 |

The published plane (about 15° from the Earth's orbit) is 13.5° from that of the planets. The 250 others tilt that way by −3.3 ± 2.7°, at most 1 to 8° (95%), depending on how nearly locked objects are treated. Only 12 of them pass the paper's strict rule, too few to decide alone.

## Discussion
By the rule fixed beforehand the verdict is "undecided": the published tilt is not there, but a flat belt had to pass at 5% and passes at 0.8%. We take the weak lean for chance: 138 further objects do not share it, and in all 388 together it shrinks to 4° (chance 10%).

None of this rules a planet out. In our simulation the paper's example planet (0.1 Earth masses) tilts the belt by only 0.15 ± 0.13° on average, too little to show. One snapshot in the paper does show a tilt; the authors call it illustrative.

Many newer orbits cover a single season, but the 182 others watched for over a year reject the published tilt too.
