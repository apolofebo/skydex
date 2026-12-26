---
parent: tic-121288508-eclipsing-companion
id: companion-is-a-small-star
title: "The eclipsing companion is a small star of about a quarter of a solar mass: Gaia speeds and a tidal wave both follow the 3.03-day dips"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Single Gaia DR4 visits swing by 30 +/- 5 km/s in step with the dips, and TESS shows the tidal wave such a companion should raise. Both point to a normal red dwarf of about 0.24 suns. A planet or brown dwarf is very unlikely, and two equal stars at 6.05 days fit badly."
reproduce:
  command: cd findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star && python3 vel2.py && python3 veltwin.py && python3 final.py
  files:
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/getall.py
      label: "Reads the Gaia DR4 visit velocities"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/targets.csv
      label: "Gaia source id"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/targets_rv.csv
      label: "The 25 Gaia visits"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/vel2.py
      label: "Orbit fit that allows for bad visits, with clock and shuffle controls"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/velctl.py
      label: "1,000 random periods as control"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/veltwin.py
      label: "One bright star against two equal stars"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/tess.py
      label: "TESS light from full-frame images"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/dips.py
      label: "Every dip, two sets, half-way dip"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/tide.py
      label: "Tidal wave with other periods as control"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/host.py
      label: "Host star from magnitudes and isochrones (needs the public MIST v1.2 isochrones in ./mist)"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/shape.py
      label: "Dip shape fit"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/loss.py
      label: "Light hidden in an eclipse"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/twin.py
      label: "Dip fit for two equal stars"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/ztf.py
      label: "ZTF dip depth by colour (needs the four ZTF light curves from IRSA as z_*.csv)"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/final.py
      label: "Companion mass from each clue"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/lc.csv
      label: "TESS light near the dips and half-way"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/dips.csv
      label: "Depth of each dip"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/chain.csv
      label: "Dip shape fit samples"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/host_nospec.csv
      label: "Host star samples"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/bhac.csv
      label: "Normal small-star sizes (BHAC15, 5 billion years)"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/ztf_points.csv
      label: "ZTF points"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/visits.csv
      label: "Plotted visits"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/curve.csv
      label: "Plotted orbit"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/vel2.json
      label: "Results of vel2.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/velctl.json
      label: "Results of velctl.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/veltwin.json
      label: "Results of veltwin.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/dips.json
      label: "Results of dips.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/tide.json
      label: "Results of tide.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/host.json
      label: "Results of host.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/shape.json
      label: "Results of shape.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/twin.json
      label: "Results of twin.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/ztf.json
      label: "Results of ztf.py"
    - path: findings/followups/tic-121288508-eclipsing-companion/code/companion-is-a-small-star/final.json
      label: "Results of final.py"
  data_inputs: "Gaia DR4 epoch radial velocities; TESScut full-frame images of sectors 7, 34, 61, 88 and 99; ZTF light curves, Pan-STARRS DR2, Gaia DR3 and 2MASS magnitudes; MIST and BHAC15 models"
plot:
  mode: scatter
  x_label: "Part of the 3.027-day cycle (0 = dip)"
  y_label: "Speed along the line of sight (km/s)"
  series:
    - label: "Gaia visits marked valid"
      color: "#2563eb"
      style: points
      points:
        - [0.352, 7.4]
        - [0.599, 43.0]
        - [0.682, 66.9]
        - [0.671, 59.2]
        - [0.898, 60.2]
        - [0.144, 15.4]
    - label: "Gaia visits not marked valid"
      color: "#9ca3af"
      style: points
      points:
        - [0.824, 95.2]
        - [0.378, 17.9]
        - [0.872, 73.9]
        - [0.377, 97.7]
        - [0.658, 62.9]
        - [0.647, 64.2]
        - [0.148, -58.2]
        - [0.297, -52.9]
        - [0.033, 56.2]
        - [0.106, 36.5]
        - [0.14, 25.2]
        - [0.121, 28.2]
        - [0.132, 21.5]
        - [0.035, 39.9]
    - label: "Best orbit, 30 km/s"
      color: "#dc2626"
      style: line
      points:
        - [0.0, 42.5]
        - [0.025, 37.81]
        - [0.05, 33.23]
        - [0.075, 28.88]
        - [0.1, 24.87]
        - [0.125, 21.29]
        - [0.15, 18.23]
        - [0.175, 15.77]
        - [0.2, 13.97]
        - [0.225, 12.87]
        - [0.25, 12.5]
        - [0.275, 12.87]
        - [0.3, 13.97]
        - [0.325, 15.77]
        - [0.35, 18.23]
        - [0.375, 21.29]
        - [0.4, 24.87]
        - [0.425, 28.88]
        - [0.45, 33.23]
        - [0.475, 37.81]
        - [0.5, 42.5]
        - [0.525, 47.19]
        - [0.55, 51.77]
        - [0.575, 56.12]
        - [0.6, 60.13]
        - [0.625, 63.71]
        - [0.65, 66.77]
        - [0.675, 69.23]
        - [0.7, 71.03]
        - [0.725, 72.13]
        - [0.75, 72.5]
        - [0.775, 72.13]
        - [0.8, 71.03]
        - [0.825, 69.23]
        - [0.85, 66.77]
        - [0.875, 63.71]
        - [0.9, 60.13]
        - [0.925, 56.12]
        - [0.95, 51.77]
        - [0.975, 47.19]
        - [1.0, 42.5]
evidence:
  - label: "Speed of the bright star"
    value: "30 +/- 5 km/s swing at 3.027 d (25 Gaia DR4 visits)"
  - label: "Companion mass"
    value: "0.24 +/- 0.05 suns from the speeds; 0.24 +/- 0.04 with all clues"
  - label: "Companion radius"
    value: "about 0.25 +/- 0.03 suns, if it is a normal star"
  - label: "Tidal wave"
    value: "0.62 +/- 0.23 ppt at half the period, right phase; 0.9 expected"
  - label: "Host star"
    value: "1.06 +/- 0.08 suns, radius 1.46 +/- 0.04, about 6 billion years old"
  - label: "Rival: two equal stars, 6.05 d"
    value: "fits the dips, fails the speeds (85 and 35 times less likely in two separate halves of the data) and the tidal wave"
---

The entry found V-shaped dips every 3.027 days and could not say what makes them. It listed three open cases: a small body at the edge of the star, two equal stars at twice the period, or a blend with another pair. It set the Gaia speeds aside because it only had their averages. Gaia DR4 also gives the 25 single visits. I used those, and looked in TESS for the tide that a close companion must raise.

## Findings

**The bright star moves in step with the dips.** I fixed the clock to the TESS dips and left only the size of the swing free. Many visits of such a faint star are bad, so each visit was allowed to be junk.

| Visits used | Number | Swing (km/s) | Companion mass (suns) |
|---|---|---|---|
| Marked valid by Gaia | 6 | 30 (22 to 37) | 0.25 (0.18 to 0.33) |
| Not marked valid | 19 | 32 (25 to 41) | 0.28 (0.21 to 0.39) |
| All | 25 | 29 (24 to 34) | 0.24 (0.20 to 0.30) |

The two groups share no data and agree. The swing has the right sign: the star comes towards us after a dip.

**TESS shows the tide.** A close companion stretches the star, so it looks brighter twice per orbit. With the dips removed, the light has a wave at half the period of 0.62 +/- 0.23 parts per thousand (ppt). It is faintest at the dips, as it should be. It has the right sign in all five sectors. A companion of 0.24 suns should make 0.9 ppt.

**A normal small star explains the dips.** No spectrum of the host exists, so I matched its magnitudes and distance to star models. It is a slightly evolved star of 1.06 +/- 0.08 suns and 1.46 +/- 0.04 solar radii. That explains why it sits above the main sequence without a second bright star.

| Clue | Companion |
|---|---|
| Speeds | 0.16 to 0.37 suns (95% range) |
| Tidal wave | 0.08 to 0.39 suns (95% range) |
| Dip shape | radius above about 0.25 suns (97.5% limit) |
| Together, for a normal star | 0.24 +/- 0.04 suns, radius 0.25 +/- 0.03 |

The dip shape alone allows much bigger bodies, because the companion only clips the edge of the star. The speeds and the tide set the mass.

**Two equal stars at 6.05 days fit badly.** This rival is a serious one. Two stars of 0.99 suns match the magnitudes. They also give the right depth and length of the dips with no special tuning (misfit 4,390 against 4,378 for 4,923 points). But three things go against it.

- Each star would move at 72 km/s on a 6.05-day clock. I let each Gaia visit catch either star or their blend. The valid visits still prefer the small companion by 85 to 1, and the other visits by 35 to 1.
- The tidal wave would repeat every 3.03 days. It would not appear at 1.51 days, where I see it.
- The small companion also explains the possible faint dip half-way between the main ones, below.

**A blend is unlikely.** If the dips came from a faint pair behind or beside the bright star, the bright star itself would not move on the same clock.

**Other checks.** I measured 34 dips in my own TESS light.

| Check | Result |
|---|---|
| Depth of the two alternate sets | 15.4 +/- 0.5 and 15.0 +/- 0.5 ppt |
| Dip half-way | 1.2 +/- 0.7 ppt; a normal star of this size gives about 1 |
| ZTF red (r) dip | 15 +/- 4 ppt |
| ZTF green (g) dip | 6 +/- 5 ppt |

My depths are the deepest point of a fitted triangle. The entry's 10.7 ppt is an average over the dip, and its own trapezoid gives 15.2, so the two agree.

## Controls

- **Random periods.** I ran 1,000 periods from 1.2 to 30 days through the same speed fit. None did as well as 3.027 days with all visits. For the valid visits alone, 2 of 1,000 did.
- **Shuffled speeds.** None of 300 random orders did as well, for the valid visits or for all of them.
- **Shifted clock.** The speeds like a clock shifted by about 0.06 of a cycle (4 to 5 hours) somewhat better, by about 2.7 sigma. The Gaia errors may be too small, or the orbit may be slightly oval. A shift by a quarter of a cycle fails clearly.
- **Double period.** At 6.05 days, with one bright star, the visits show no motion.
- **Other periods for the tide.** The 0.23 ppt error is the scatter of the same wave at 240 other periods, not the smaller formal error. A false 1 ppt wave put into the data came back at 1.0 ppt.
- **Three ways to measure the TESS light** and two ways to remove slow trends gave waves of 0.56 to 0.71 ppt.

## Limits

- The Gaia visits are weak. Only 6 of 25 carry Gaia's valid mark, and several others are off by hundreds of km/s. The case rests on both groups agreeing and on the controls.
- The tide is a 2.7-sigma signal by itself. TESS also shows a larger, changing wave at 3.03 days, which I read as spots or leftover trends.
- The host has no spectrum. Its metal content is a guess with a wide range, included in the errors.
- The radius of the companion is taken from star models, not measured.
- I assumed a round orbit.

## Next steps

Two spectra would settle it, one a quarter of a cycle after a dip and one three quarters after. The star should differ by about 60 km/s between them, with one set of lines. If it were two equal stars at 6.05 days, both spectra would show two sets of lines up to 144 km/s apart. The entry can be updated from "eclipsing companion candidate" to "likely eclipsing red dwarf of about 0.24 suns".
