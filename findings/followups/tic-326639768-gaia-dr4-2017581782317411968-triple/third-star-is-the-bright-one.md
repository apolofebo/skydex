---
parent: tic-326639768-gaia-dr4-2017581782317411968-triple
id: third-star-is-the-bright-one
title: "TIC 326639768: the third star gives most of the light, about 75%, not 17%"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The light equation in the entry has two solutions, and it took the wrong one. During eclipses, Gaia's light centre moves toward the third star just as the other solution predicts (2.6 +- 0.5; expected 2.5, or -0.5 for the entry)."
reproduce:
  command: cd findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one && python3 all.py && python3 three.py
  files:
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/all.py
      label: "Test for all eight triples (this star attached; fetch.py and gphot.py get the others)"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/all.txt
      label: "Output of all.py"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/three.py
      label: "Closer look, planted signals, masses"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/three.txt
      label: "Output of three.py"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/data.py
      label: "Reader of the Gaia positions"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/orb.py
      label: "Orbit model"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/gq.py
      label: "Gaia archive queries"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/fetch.py
      label: "Download of Gaia positions and velocities"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/326639768/ast.csv
      label: "Gaia positions"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/326639768/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/326639768/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/326639768/nss.csv
      label: "Gaia orbit"
    - path: findings/followups/tic-326639768-gaia-dr4-2017581782317411968-triple/code/third-star-is-the-bright-one/326639768/e/all_9_sector_qlp_timings.csv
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
        - [1.535, 2.63]
    - label: "The seven other triples"
      color: "#2563eb"
      style: points
      points:
        - [2.284, 4.69]
        - [1.046, 0.1]
        - [1.057, 2.8]
        - [3.555, 3.9]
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
    value: "+2.63 +- 0.47 from 9 Gaia positions"
  - label: "Expected"
    value: "+2.54 if the third star is brighter, -0.53 for the entry's solution"
  - label: "Light of the third star"
    value: "About 75% (entry: 17%)"
  - label: "Planted signals"
    value: "None of 1,000 copies of the entry's solution reaches the measured value"
  - label: "Same test on 7 other triples"
    value: "4 agree with their entries, 3 do not"
  - label: "Masses that fit"
    value: "About 3.5 suns for the third star, 4.3 for the pair together"
---

The entry shows that the 2.78-day eclipsing pair TIC 326639768 circles a third star every 845 days. It gives this star 3.0 to 3.3 suns, but only 17% of the light. That is odd: a star this heavy should outshine the others. I tested the light share with Gaia data.

## Findings

**The equation has two solutions.** Gaia sees the three stars as one point of light. The point circles the centre of mass. The eclipse clock gives the orbit of the pair, and Gaia gives the orbit of the point. From the ratio of the two sizes, r, follows the light of the third star. But the point can lie on either side of the centre of mass. So there are two answers: B x (1 - 1/r) if it lies on the pair's side, and B x (1 + 1/r) if it lies on the third star's side. B is the third star's share of the mass. The entry gives only the first answer.

**The eclipses can tell them apart.** While the pair is in eclipse, it is fainter, and the point moves toward the third star. The size of this shift, divided by the eclipse depth and by the point's place in its orbit, must be 1 + r on the third star's side and 1 - r on the pair's side. No mass is needed.

**Here the light lies on the third star's side.** Nine good Gaia positions fall in an eclipse.

| TIC | Expected, third star's side | Expected, pair's side (all entries) | Measured | Side |
|---|---|---|---|---|
| 158631654 | +2.05 | -0.05 | +0.10 +- 0.24 | pair |
| 355797947 | +2.37 | -0.37 | -0.47 +- 0.53 | pair |
| 366972961 | +2.03 | -0.03 | +0.21 +- 0.32 | pair |
| 88459227 | +1.62 | +0.38 | -0.01 +- 0.26 | pair |
| 134813099 | +3.28 | -1.28 | +4.69 +- 1.19 | third star |
| 2232963 | +2.06 | -0.06 | +2.80 +- 0.63 | third star |
| 268944177 | +4.55 | -2.56 | +3.90 +- 1.34 | third star |
| **326639768** | +2.54 | -0.53 | +2.63 +- 0.47 | third star |

The shift is measured in units of eclipse depth times orbit position.

**The third star is the bright one.** The second solution gives B x 1.65 for its light, instead of B x 0.35. The eclipses take away up to 7.9% and 3.6% of the light. So the pair must give at least about 11%, and the third star at most 89%.

| Third star's share of the mass | Third star (suns) | Pair together (suns) | Light of the third star |
|---|---|---|---|
| 0.40 | 4.4 | 6.6 | 66% |
| 0.45 | 3.5 | 4.3 | 74% |
| 0.50 | 2.8 | 2.8 | 83% |

The masses follow from the eclipse clock (604 seconds) and the tilt in Gaia's orbit. For normal stars, the row with 0.45 fits best: one star of 3.5 suns gives about three times the light of two stars of 2.1 suns.

**What stays and what changes.** The triple, its period and its clock stay. The mass of the third star changes little. But the light in the spectrum and the colours is mostly the third star's. The eclipses of the pair are about four times as deep as they look.

## Controls

- **Four other triples give the other answer.** I ran the same code on all eight triples of this author. For four of them the light lies on the pair's side, as their entries say. So the method does not always give the same result.
- **Planted signals.** I put both solutions into the real scatter of the Gaia positions, 1,000 times each. The entry's solution gave values from -1.4 to +0.6 (95%), and the other one from +1.6 to +3.3. The real value is +2.63. No copy of the entry's solution came that high.
- **Shuffled eclipses.** I gave the eclipse depths to random positions 4,000 times. A shift as large as the real one came up in 0.7% of the cases.
- **One point left out.** Without any one of the nine positions, the shift is between +2.2 and +2.7.

## Limits

- The test shows on which side the light lies. The exact share (75%) also needs the masses, and these assume normal stars.
- One eclipse position, with the deepest dip, carries much of the weight. Without it the shift is +2.17, which is still far from -0.53.
- The Gaia velocities of this star scatter by 26 km/s, so they do not help.
- I took the eclipse times and the clock from the entry. I did not measure them again.

## Next steps

- Take a spectrum. The strongest lines should be steady over 2.78 days and move only with the 845-day orbit.
- Fit the eclipses again with about 75% of the light from the third star. This gives the sizes of the two stars in the pair.
- Correct the light share in the entry.
