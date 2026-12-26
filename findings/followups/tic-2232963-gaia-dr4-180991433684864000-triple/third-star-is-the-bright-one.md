---
parent: tic-2232963-gaia-dr4-180991433684864000-triple
id: third-star-is-the-bright-one
title: "TIC 2232963: the hot, bright star is probably the third star itself, not a member of the eclipsing pair"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry finds a hidden partner of 2.2 to 3.3 suns with only 2 to 5% of the light. Its equation has a second solution, in which the partner is the A0 star that gives most of the light. Gaia's positions in eclipse and its velocities favour that one."
reproduce:
  command: cd findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one && python3 all.py && python3 three.py
  files:
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/all.py
      label: "Test for all eight triples (this star attached; fetch.py and gphot.py get the others)"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/all.txt
      label: "Output of all.py"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/three.py
      label: "Closer look, planted signals, masses"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/three.txt
      label: "Output of three.py"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/data.py
      label: "Reader of the Gaia positions"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/orb.py
      label: "Orbit model"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/gq.py
      label: "Gaia archive queries"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/fetch.py
      label: "Download of Gaia positions and velocities"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/2232963/ast.csv
      label: "Gaia positions"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/2232963/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/2232963/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/2232963/nss.csv
      label: "Gaia orbit"
    - path: findings/followups/tic-2232963-gaia-dr4-180991433684864000-triple/code/third-star-is-the-bright-one/2232963/e/all_8_sector_timings.csv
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
        - [1.057, 2.8]
    - label: "The seven other triples"
      color: "#2563eb"
      style: points
      points:
        - [2.284, 4.69]
        - [1.046, 0.1]
        - [3.555, 3.9]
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
    value: "+2.80 +- 0.63 from 11 Gaia positions"
  - label: "Expected"
    value: "+2.06 if the third star is brighter, -0.06 for the entry's solution"
  - label: "Lines in the spectrum"
    value: "Move opposite to the pair, by 15 +- 4 km/s"
  - label: "Light of the third star"
    value: "About 80 to 90% (entry: 2 to 5%, as two faint stars)"
  - label: "Masses that fit"
    value: "About 2.4 to 3.4 suns for the third star, 2.6 to 5.0 for the pair together"
  - label: "Weak point"
    value: "One Gaia position carries most of the weight"
---

The entry shows that a 0.94-day eclipsing pair circles a partner of 2.2 to 3.3 suns every 577 days. The light centre moves almost as if the partner were dark. So the entry rules out a normal single star at more than 12 standard errors, and suggests two faint F stars instead. There is a simpler answer.

## Findings

**The equation has two solutions.** Gaia sees the three stars as one point of light. The point circles the centre of mass. The eclipse clock gives the orbit of the pair, and Gaia gives the orbit of the point. From the ratio of the two sizes, r, follows the light of the third star. But the point can lie on either side of the centre of mass. So there are two answers: B x (1 - 1/r) if it lies on the pair's side, and B x (1 + 1/r) if it lies on the third star's side. B is the third star's share of the mass. The entry gives only the first answer.

**The eclipses can tell them apart.** While the pair is in eclipse, it is fainter, and the point moves toward the third star. The size of this shift, divided by the eclipse depth and by the point's place in its orbit, must be 1 + r on the third star's side and 1 - r on the pair's side. No mass is needed.

For a dark partner, r is 1. Here r is 1.06. The first answer is then about 2 to 3% of the light. The second is almost 2 x B, which is 80 to 90%. In that case, Gaia's point of light is nearly the third star itself.

**The light lies on the third star's side.** Eleven good Gaia positions fall in an eclipse.

| TIC | Expected, third star's side | Expected, pair's side (all entries) | Measured | Side |
|---|---|---|---|---|
| 158631654 | +2.05 | -0.05 | +0.10 +- 0.24 | pair |
| 355797947 | +2.37 | -0.37 | -0.47 +- 0.53 | pair |
| 366972961 | +2.03 | -0.03 | +0.21 +- 0.32 | pair |
| 88459227 | +1.62 | +0.38 | -0.01 +- 0.26 | pair |
| 134813099 | +3.28 | -1.28 | +4.69 +- 1.19 | third star |
| **2232963** | +2.06 | -0.06 | +2.80 +- 0.63 | third star |
| 268944177 | +4.55 | -2.56 | +3.90 +- 1.34 | third star |
| 326639768 | +2.54 | -0.53 | +2.63 +- 0.47 | third star |

The shift is measured in units of eclipse depth times orbit position.

**The spectral lines agree.** Gaia has 16 good velocities. In the 577-day orbit, the lines move by 15 +- 4 km/s, and opposite to the pair. If the lines came from the pair, they would move with it, by 23 km/s. The lines are broad (144 km/s), so the size of the motion is not reliable. Its direction is.

**The masses make sense.** The clock (535 seconds) and the tilt in Gaia's orbit give:

| Third star's share of the mass | Third star (suns) | Pair together (suns) | Light of the third star |
|---|---|---|---|
| 0.40 | 3.4 | 5.0 | 78% |
| 0.45 | 2.7 | 3.2 | 88% |
| 0.47 | 2.4 | 2.7 | 91% |

The spectrum shows a star of about 10,000 degrees, type A0. Such a star has 2.3 to 3 suns. That is just what the third star needs. The pair would then be two stars of about 1.3 to 1.6 suns, which give 10 to 20% of the light. This also explains why the eclipses are so shallow (7% and 2.6%) and why only one set of lines is seen.

**What this changes.** No hidden pair of F stars is needed as the outer partner, and the star is a triple, not a possible quadruple. The entry's limit against a normal star of 2.2 to 2.8 suns holds only for the first solution.

## Controls

- **Four other triples give the other answer.** I ran the same code on all eight triples of this author. For four of them the light lies on the pair's side, as their entries say. So the method does not always give the same result.
- **Planted signals.** I put both solutions into the real scatter of the Gaia positions, 1,000 times each. The entry's solution gave values from -1.3 to +1.4 (95%), and the other one from +0.6 to +3.4. The real value is +2.80. No copy of the entry's solution came that high.
- **Shuffled eclipses.** I gave the eclipse depths to random positions 4,000 times. A shift as large as the real one came up in 5.6% of the cases. Many of these have large errors; measured in standard errors, it is 0.7%.
- **One point left out.** This is the weak point. Without the one position in the deep eclipse (0.062), the shift falls to +1.39, between the two answers. Without any other one it stays at +2.8.

## Limits

- **One Gaia position carries most of the test.** The velocities and the masses point the same way, but each of them is weak alone. I call the result probable, not proven.
- The hot star's lines are broad, and Gaia has only 16 velocities. They scatter by 9 km/s around the fit.
- The clock ratio r has an error of 5%. The light share changes by about the same amount.
- I took the eclipse times and the clock from the entry. I did not measure them again.

## Next steps

- Take three or four spectra within one night and the next. If the strong, broad lines stay in place over the 0.94-day orbit, the hot star is the third star. If they swing by more than 100 km/s, it is in the pair. This decides the question.
- Look for two weaker sets of lines from F stars that move fast.
- Then fit the eclipses again with 80 to 90% of extra light.
