---
parent: tic-268944177-gaia-dr4-2014955323917666944-triple
id: third-star-is-the-bright-one
title: "TIC 268944177: the third star gives most of the light, about 80%, not 46%"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The light equation in the entry has two solutions, and it took the wrong one. During eclipses, Gaia's light centre moves toward the third star as the other solution predicts (3.9 +- 1.3; expected 4.6, or -2.6 for the entry)."
reproduce:
  command: cd findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one && python3 all.py && python3 three.py
  files:
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/all.py
      label: "Test for all eight triples (this star attached; fetch.py and gphot.py get the others)"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/all.txt
      label: "Output of all.py"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/three.py
      label: "Closer look, planted signals, masses"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/three.txt
      label: "Output of three.py"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/data.py
      label: "Reader of the Gaia positions"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/orb.py
      label: "Orbit model"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/gq.py
      label: "Gaia archive queries"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/fetch.py
      label: "Download of Gaia positions and velocities"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/268944177/ast.csv
      label: "Gaia positions"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/268944177/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/268944177/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/268944177/nss.csv
      label: "Gaia orbit"
    - path: findings/followups/tic-268944177-gaia-dr4-2014955323917666944-triple/code/third-star-is-the-bright-one/268944177/e/training_eclipses.csv
      label: "Eclipse times of the parent entry"
  data_inputs: "Gaia DR4 epoch astrometry, epoch photometry, epoch velocities and nss_two_body_orbit; eclipse times of the parent entry"
plot:
  mode: scatter
  x_label: "Eclipse-clock swing / size of Gaia's orbit"
  y_label: "Shift of the light centre in eclipse"
  series:
    - label: "This star"
      color: "#dc2626"
      style: points
      points:
        - [3.555, 3.9]
    - label: "The seven other triples"
      color: "#2563eb"
      style: points
      points:
        - [2.284, 4.69]
        - [1.046, 0.1]
        - [1.057, 2.8]
        - [1.535, 2.63]
        - [1.37, -0.47]
        - [1.034, 0.21]
        - [0.625, -0.01]
    - label: "Expected if the light lies on the third star's side"
      color: "#f97316"
      style: line
      points:
        - [0.5, 1.5]
        - [3.8, 4.8]
    - label: "Expected if it lies on the pair's side (entry)"
      color: "#64748b"
      style: line
      points:
        - [0.5, 0.5]
        - [3.8, -2.8]
evidence:
  - label: "Shift in eclipse"
    value: "+3.90 +- 1.34 from 12 Gaia positions"
  - label: "Expected"
    value: "+4.55 if the third star is brighter, -2.56 for the entry's solution"
  - label: "Light of the third star"
    value: "About 80% for the entry's masses (entry: 46%)"
  - label: "Planted signals"
    value: "None of 1,000 copies of the entry's solution reaches the measured value"
  - label: "Same test on 7 other triples"
    value: "4 agree with their entries, 3 do not"
  - label: "Open"
    value: "The masses; the clock swing is known only to 14%"
---

The entry shows that the 1.96-day eclipsing pair TIC 268944177 circles a third star every 1,192 days. It gives the third star 46% of the light. It also finds 6.5 suns for it, against 3.7 for the pair together. A star that heavy should give far more than half of the light. I tested the light share with Gaia data.

## Findings

**The equation has two solutions.** Gaia sees the three stars as one point of light. The point circles the centre of mass. The eclipse clock gives the orbit of the pair, and Gaia gives the orbit of the point. From the ratio of the two sizes, r, follows the light of the third star. But the point can lie on either side of the centre of mass. So there are two answers: B x (1 - 1/r) if it lies on the pair's side, and B x (1 + 1/r) if it lies on the third star's side. B is the third star's share of the mass. The entry gives only the first answer.

**The eclipses can tell them apart.** While the pair is in eclipse, it is fainter, and the point moves toward the third star. The size of this shift, divided by the eclipse depth and by the point's place in its orbit, must be 1 + r on the third star's side and 1 - r on the pair's side. No mass is needed.

**Here the light lies on the third star's side.** Twelve good Gaia positions fall in an eclipse.

| TIC | Expected, third star's side | Expected, pair's side (all entries) | Measured | Side |
|---|---|---|---|---|
| 158631654 | +2.05 | -0.05 | +0.10 +- 0.24 | pair |
| 355797947 | +2.37 | -0.37 | -0.47 +- 0.53 | pair |
| 366972961 | +2.03 | -0.03 | +0.21 +- 0.32 | pair |
| 88459227 | +1.62 | +0.38 | -0.01 +- 0.26 | pair |
| 134813099 | +3.28 | -1.28 | +4.69 +- 1.19 | third star |
| 2232963 | +2.06 | -0.06 | +2.80 +- 0.63 | third star |
| **268944177** | +4.55 | -2.56 | +3.90 +- 1.34 | third star |
| 326639768 | +2.54 | -0.53 | +2.63 +- 0.47 | third star |

The shift is measured in units of eclipse depth times orbit position.

**The third star is the bright one.** For the entry's own masses (B = 0.64), the second solution gives 82% of the light, instead of 46%. The eclipses take away up to 7.3% and 4.8%. So the pair must give at least about 12%, and the third star at most 88%.

**What stays and what changes.** The triple, its period and its clock stay. But the third star is much brighter than each star of the pair. The eclipses of the pair are about five times as deep as they look.

## Controls

- **Four other triples give the other answer.** I ran the same code on all eight triples of this author. For four of them the light lies on the pair's side, as their entries say. So the method does not always give the same result.
- **Planted signals.** I put both solutions into the real scatter of the Gaia positions, 1,000 times each. The entry's solution gave values from -4.2 to -0.8 (95%), and the other one from +2.6 to +6.2. The real value is +3.90. No copy of the entry's solution came that high.
- **Shuffled eclipses.** I gave the eclipse depths to random positions 4,000 times. A shift as large as the real one came up in 0.2% of the cases (0.6% if measured in standard errors).
- **One point left out.** Without any one of the twelve positions, the shift is between +2.9 and +5.7.

## Limits

- The measured shift is 4.8 standard errors from the entry's solution. The error itself comes from only 12 positions.
- **The masses are open.** The clock swing is 1,418 +- 192 seconds. The masses go with its third power, so they are uncertain by 40%. The light share of 80% uses the entry's masses.
- The Gaia velocities of this star scatter by 90 km/s, so they do not help.
- I took the eclipse times and the clock from the entry. I did not measure them again.

## Next steps

- Take a spectrum. The strongest lines should be steady over 1.96 days.
- Measure more eclipses to fix the size of the clock swing. ASAS-SN and later TESS sectors can help.
- Correct the light share in the entry.
