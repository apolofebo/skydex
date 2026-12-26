---
parent: tic-339809752-gaia-dr4-eclipse-timing
id: light-comes-from-the-pair
title: "TIC 339809752: the four-year delay is confirmed, but the light comes from the eclipsing pair, not the third star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "ASAS-SN confirms the delay on its own, and the published model holds in 2025-26. But the entry says that the third star dominates Gaia's velocities. Gaia's positions in eclipse and the 65 km/s swing of its lines show that it is the pair."
reproduce:
  command: cd findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair && python3 pos.py && python3 ctl.py
  files:
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/clock.py
      label: "Eclipse clock from ASAS-SN alone"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/axis.py
      label: "All clocks on one time axis"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/axis.txt
      label: "Output of axis.py"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/clock.csv
      label: "The 38 clock readings"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/pos.py
      label: "Shift of the light centre in eclipse, and velocities"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/pos.txt
      label: "Output of pos.py"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/ctl.py
      label: "Controls, 2025-26 test, masses"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/all.py
      label: "Shared fit of the light-centre shift"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/data.py
      label: "Reader of the Gaia positions"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/orb.py
      label: "Orbit model"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/fetch.py
      label: "Download of the Gaia data"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/gq.py
      label: "Gaia archive queries"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/tm.txt
      label: "Phase of the main eclipse"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/ast.csv
      label: "Gaia positions"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/nss.csv
      label: "Gaia orbits"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/asassn.csv
      label: "ASAS-SN brightness"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/asas.txt
      label: "ASAS-3 brightness"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/entry/tess_eclipse_times.csv
      label: "TESS eclipse times of the parent entry"
    - path: findings/followups/tic-339809752-gaia-dr4-eclipse-timing/code/light-comes-from-the-pair/zen/fit.json
      label: "Published forecast model (Zenodo 25445862)"
  data_inputs: "ASAS-SN Sky Patrol V3; ASAS-3; Gaia DR4 epoch astrometry, photometry, velocities and nss_two_body_orbit; TESS eclipse times of the parent entry; forecast model of doi:10.5281/zenodo.25445862"
plot:
  mode: scatter
  x_label: "Eclipse depth x place in the orbit (mas)"
  y_label: "Shift of the light centre along the orbit (mas)"
  series:
    - label: "Gaia positions during eclipses"
      color: "#dc2626"
      style: points
      points:
        - [0.046, -0.08]
        - [0.035, -0.02]
        - [-0.007, -0.07]
        - [-0.014, 0.03]
        - [-0.003, -0.03]
        - [0.055, -0.11]
        - [0.114, -0.21]
        - [0.104, -0.11]
        - [0.034, -0.06]
        - [0.03, -0.05]
        - [0.133, -0.15]
        - [-0.01, 0.04]
        - [-0.01, 0.02]
        - [-0.1, 0.13]
        - [-0.032, -0.03]
        - [-0.021, 0.03]
        - [-0.125, 0.22]
        - [-0.018, -0.02]
        - [-0.058, 0.09]
        - [-0.02, -0.06]
        - [-0.124, 0.15]
    - label: "Expected if the light is on the pair's side"
      color: "#2563eb"
      style: line
      points:
        - [-0.13, 0.243]
        - [0.13, -0.243]
    - label: "Expected if it is on the third star's side"
      color: "#f97316"
      style: line
      points:
        - [-0.13, -0.503]
        - [0.13, 0.503]
evidence:
  - label: "ASAS-SN alone"
    value: "Finds the wave without Gaia's period: 1,480 to 1,610 days (Gaia: 1,488)"
  - label: "Published model in 2025-26"
    value: "Off by at most 2.1 min in four new readings; a steady clock is off by 7 to 23 min"
  - label: "Shift of the light centre in eclipse"
    value: "-1.59 +- 0.21 from 21 Gaia positions"
  - label: "Expected shift"
    value: "-1.87 if the light is on the pair's side, +3.87 if it is on the third star's side"
  - label: "Spectral lines"
    value: "Swing by 65 +- 7 km/s with the 1.305-day pair"
  - label: "Light of the third star"
    value: "About a quarter of the total"
---

The entry says that the 1.305-day eclipsing pair TIC 339809752 circles a third star every four years. I tested the delay with new data. Then I tested which star Gaia sees.

## Findings

**The delay is real.** ASAS-SN has watched the star from 2015 to 2026. I used no TESS or Gaia times here. Gaia's curve improves the fit by 120 in chi2. I also searched for a simple wave with a free period from 400 to 5,000 days. The best periods are 1,612 and 1,477 days. Gaia's orbit takes 1,488 +- 20 days.

I then put 38 clock readings from ASAS-3, ASAS-SN, Gaia and TESS on one time axis, from 2003 to 2026. A steady clock gives a chi2 of 431, and Gaia's curve 72. The size of the delay is 7.0 +- 0.4 minutes. There is no clear further drift.

**The published model holds in new data.** The author fitted a model to TESS and Gaia times up to 2024. The later ASAS-SN readings were not used in it.

| Time (BJD - 2457000) | Error of the reading (min) | Off from the published model (min) | Off from a steady clock (min) |
|---|---|---|---|
| 3713 (2025) | 2.3 | +0.2 | -7.5 |
| 3884 (2025) | 1.1 | +0.7 | -12.8 |
| 4153 (2026) | 1.6 | +0.7 | -19.6 |
| 4259 (2026) | 1.1 | -2.1 | -22.6 |

The entry says that no decisive TESS test comes before 2029. ASAS-SN gives one now.

**But the light comes from the pair.** The entry says that the measured velocities are dominated by the third star. Two tests speak against this.

*Gaia's positions.* Gaia sees the three stars as one point of light. While the pair is in eclipse, it is fainter, and the point moves toward the third star. How it moves along the four-year orbit depends on where the light lies. The pair's orbit is 2.87 times as large as the orbit of the light. So the shift, in units of eclipse depth times place in the orbit, must be 1 - 2.87 = -1.87 if the light is on the pair's side. It must be 1 + 2.87 = +3.87 if it is on the third star's side. I measured -1.59 +- 0.21 from 21 positions in eclipse.

*Gaia's velocities.* The 38 good single velocities swing by 65 +- 7 km/s with the 1.305-day period. After the main eclipse the lines come toward us, as those of the eclipsed star must. So the lines come mainly from the brighter star of the pair. Gaia's own short-period solution gives 69 +- 7 km/s.

**What this means for Gaia's four-year velocity orbit.** The entry inferred the third star's lines from the sign: the delay runs opposite to Gaia's velocity curve. But that curve is weak (6.6 +- 2.1 km/s), and it sits under a swing that is ten times as large. The pair should move by 6.3 km/s, in the other direction. In the single velocities I get 4.3 +- 6.9 km/s, which cannot decide the sign. So the sign of Gaia's four-year velocity curve is probably wrong. Its size, and the mass function of 0.042 suns, should not be used.

**The stars.** The clock and the tilt of Gaia's sky orbit (142 degrees) give the masses for each mass share of the third star.

| Third star's share of the mass | Third star (suns) | Pair together (suns) | Light of the third star |
|---|---|---|---|
| 0.35 | 1.32 | 2.44 | 23% |
| 0.40 | 1.01 | 1.51 | 26% |
| 0.45 | 0.80 | 0.97 | 29% |

A share near 0.4 fits normal stars: a pair of about 1.1 and 0.5 suns, and a third star of about 1 sun. The third star is then ordinary, and gives about a quarter of the light.

## Controls

- **Planted shifts.** I put three shifts into the real scatter of the Gaia positions, 600 times each. With the light on the pair's side, 95% of the results lie from -2.2 to -1.4. On the third star's side they lie from +2.5 to +4.5. With no shift they lie from -0.4 to +0.4. Only the first range holds the real value.
- **Shuffled eclipses.** I gave the eclipse depths to random positions 3,000 times. The spread is 0.25, and none came near -1.59.
- **Main and second eclipses apart.** They give -1.59 +- 0.22 and -1.65 +- 0.76. Without any one position the shift stays between -1.66 and -1.52.
- **The same test on other triples.** In my follow-ups on eight other triples, this code found the light on the third star's side four times and on the pair's side four times. So it does not always give one answer.
- **Random periods.** I fitted the velocities with 2,000 random periods near 1.305 days. Only 0.05% do as well.

## Limits

- ASAS-SN alone gives a smaller delay, 5.4 +- 0.5 minutes, or 5.9 +- 0.6 from its separate readings. The joint size is 7.0. With 5.4 minutes the expected shift would be -1.2 instead of -1.87, and the light would still be on the pair's side.
- In ASAS-SN alone, 3 of 19 moved phases of Gaia's curve fit as well. Two of them are next to the true one, and one is half an orbit away, where the curve only changes its sign.
- The zero between ASAS-SN and the published model comes from their common years (2019 to 2024). There the readings scatter by 3.6 minutes.
- The entry notes that one Gaia eclipse time lies 14 minutes from the curve (2016). I find the same in Gaia, but the ASAS-SN readings of that time do not show it.
- The masses are rough. The velocity swing may be too small, because the third star's lines blend in.

## Next steps

- Correct the inference in the entry: the pair, not the third star, dominates Gaia's light and lines.
- Take two spectra, a quarter of the 1.305-day period after each eclipse. The strong lines should jump by about 130 km/s. A steady, weaker set would be the third star, and gives its velocity directly.
- Fit Gaia's velocities again with both periods at once.
