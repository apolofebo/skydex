---
parent: css-j120035-3-035530-fading-eclipses
id: third-star-not-on-36-day-orbit
title: "A third star on a 36-day orbit is ruled out by eclipse times; 66 and 159 days stay open"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry leaves three periods open for the possible third star: 159, 66 and 36 days. A 36-day star would shift the eclipses by about 50 minutes within one TESS sector. Eight measured eclipses keep time to a few minutes."
reproduce:
  command: cd findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit && python3 data.py && python3 tess.py && python3 times.py && python3 joint.py && python3 body3.py 1000 && python3 plant.py
  files:
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/fetch.py
      label: "Downloads the Gaia data"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/getall.py
      label: "Helper for the Gaia files"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/ast.csv
      label: "Gaia DR4 epoch astrometry"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/rv.csv
      label: "Gaia DR4 velocities"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/data.py
      label: "Own reduction of positions and velocities"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/tess.py
      label: "Downloads and measures the TESS cutouts"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/times.py
      label: "Eclipse times"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/times.json
      label: "Times and errors"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/joint.py
      label: "Test with the velocities"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/joint.json
      label: "Results for this"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/body3.py
      label: "Three stars under gravity"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/body3.json
      label: "Results for this"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/ctrl.py
      label: "Checks of the three-body code"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/shifts_36.csv
      label: "Shifts in sector 46, 36 days"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/shifts_66.csv
      label: "Shifts in sector 46, 66 days"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/shifts_159.csv
      label: "Shifts in sector 46, 159 days"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/plant.py
      label: "Planted third stars"
    - path: findings/followups/css-j120035-3-035530-fading-eclipses/code/third-star-not-on-36-day-orbit/plant.json
      label: "Results for these"
  data_inputs: "Gaia DR4 epoch astrometry and velocities; TESS full-frame cutouts (TESScut), sectors 46 and 72; star sizes, masses and eclipse clock of the entry"
plot:
  mode: scatter
  x_label: "Eclipse number in TESS sector 46"
  y_label: "Shift in minutes"
  series:
    - label: "Measured"
      color: "#2563eb"
      style: points
      points:
        - [0, -0.3]
        - [1, -4.5]
        - [2, -0.5]
        - [3, -3.7]
        - [5, 2.3]
        - [6, 3.9]
        - [7, 1.5]
        - [8, 0.1]
    - label: "36-day star, typical case"
      color: "#dc2626"
      style: line
      points:
        - [0, 26.2]
        - [1, -24.7]
        - [2, -14.8]
        - [3, 22.3]
        - [4, 15.1]
        - [5, 0.9]
        - [6, -9.8]
        - [7, -15.3]
    - label: "36-day star, mild case (smallest 5%)"
      color: "#f59e0b"
      style: line
      points:
        - [0, -5.1]
        - [1, -6.9]
        - [2, -6.8]
        - [3, 2.1]
        - [4, 10.2]
        - [5, 8.8]
        - [6, 2.0]
        - [7, -4.4]
    - label: "159-day star, typical case"
      color: "#6b7280"
      style: line
      points:
        - [0, -0.7]
        - [1, -0.4]
        - [2, -0.2]
        - [3, 0.0]
        - [4, 0.2]
        - [5, 0.3]
        - [6, 0.4]
        - [7, 0.4]
evidence:
  - label: "Eclipse times"
    value: "eight in TESS sector 46 (December 2021), each good to about 2 minutes, scatter 3 minutes"
  - label: "Expected for 36 days"
    value: "shifts of 51 minutes across the sector (68% range 28 to 205)"
  - label: "Expected for 66 days"
    value: "9 minutes (4 to 18); not decided"
  - label: "Expected for 159 days"
    value: "1 minute; cannot be seen"
  - label: "36 days against a steady clock"
    value: "20 to 2600 times less likely, depending on how the light is measured"
  - label: "Planted 36-day stars"
    value: "95% of them would have been favoured by a factor above 10 million"
  - label: "Gaia velocities"
    value: "no decision; 36 days about 8 times less likely, 66 days about 4 times more likely"
---

The entry shows that the eclipses of this binary fade away. It suggests that a small third star tips the orbit. Gaia's positions show a wobble that fits, but they allow three periods: 159, 66 and 36 days. The entry prefers 159 days with a model of the fading. I tested the three periods with data that the entry did not use for this: eclipse times within a month, and Gaia's velocities.

## Findings

**The eclipses keep time.** TESS sector 46 has eight main eclipses in 27 days. Each is about 3% deep and can be timed to about 2 minutes. They scatter by 3 minutes around the clock of the entry. This fits a steady clock (chi-square 8 to 15 for 7 degrees of freedom, for three ways to measure the light).

**A 36-day star would disturb them strongly.** Such a star needs about 0.56 suns to make the wobble. It passes close to the pair and pulls on it at every turn. I took 1000 orbits for each period, chosen by how well they fit Gaia's positions, and computed the motion of all three stars.

| Period | Mass of the third star (suns) | Expected shift across the sector | Result |
|---|---|---|---|
| 36 days | 0.47 to 0.68 | 51 minutes (28 to 205) | ruled out |
| 66 days | 0.27 to 0.36 | 9 minutes (4 to 18) | open |
| 159 days | 0.14 to 0.19 | 1 minute (0.4 to 2.2) | open, cannot be seen |

Only 3% of the 36-day orbits shift the eclipses by less than 15 minutes. Fewer than 1% come close to the measured times. Averaged over all orbits, 36 days is 20 to 2600 times less likely than no shifts at all. The range comes from the three ways to measure the light.

**The velocities do not decide.** Every orbit that fits the positions predicts how the average velocity of the pair should swing. That is about 25 km/s for 36 days, 13 for 66 days and 5 for 159 days. The 13 valid Gaia velocities have errors of 6 to 17 km/s, and they scatter more than that (chi-square 48 for 11 degrees of freedom).

| Period | Velocities: odds against no third star |
|---|---|
| 36 days | 1 to 8 |
| 66 days | 4 to 1 |
| 159 days | 1 to 1 |

The 4 to 1 for 66 days means little. In shuffled velocities 12% of the cases do as well.

**So the entry's favourite survives.** The choice is now between 159 and 66 days. The entry's own argument, the pace of the fading, still speaks for 159 days. My tests neither support nor weaken that.

## Controls

- **Planted stars, times.** I put a 36-day star into made-up times with the real errors, 200 times. In 95% of the cases the test then favoured the star by a log odds of more than 20. The real data give -3 to -8. Made-up steady times give -7.5 in the middle, and 5% of them lie above -3.5. The real star behaves like a steady one.
- **Planted stars, velocities.** With only 13 velocities, even a real 36-day star would be favoured only weakly (log odds 2.2 in the middle). So the velocities alone could not settle this.
- **Three-body code.** Without a third mass the shifts are zero. A second way to find the eclipses gives the same times to half a minute, which is the light travel time that it leaves out.
- **Own reduction.** My positions from the raw Gaia data agree with those of the entry to 0.02 mas.

## Limits

- The test assumes that Gaia's wobble is real and comes from a dark third star. If the third star shines, it must be heavier, and the shifts get larger.
- Outer orbits with an eccentricity up to 0.6 were used. The direction of the closest approach and the angle between the two orbits were drawn at random. In 7% of the 36-day cases the eclipses were lost in the calculation, and these were left out.
- The masses of the pair, 0.84 and 0.57 suns, and its small eccentricity are those of the entry.
- The entry also mentions weaker signals near 20 and 16 days. I did not test them.
- Sector 72 was not used. Its eclipses are only 1% deep.

## Next steps

About ten velocities with errors of 1 km/s, spread over two or three months, would separate 66 from 159 days. The average velocity should swing by 13 or 5 km/s either way. The star has 14.0 mag, so a 2 m telescope is enough. Eclipse times can no longer help, because the eclipses have almost gone.
