---
parent: gaia-dr4-3613605854438077568-dark-companion
id: archive-position-test
title: "Old survey positions do not fit this star's predicted orbit; 7 of 16 stars pass the same test"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: '2026-12-25'
summary: "Positions from 2009-2014 and 2018-2025 fit the orbit predicted from Gaia far better than a straight line (chi2 82 against 438), but a good fit would give about 28. By my rule this counts against the entry. Of 15 other stars, 7 pass and none fails."
reproduce:
  command: cd findings/followups/gaia-dr4-3613605854438077568-dark-companion/code/archive-position-test && cat README.md
  files:
    - path: findings/followups/gaia-dr4-3613605854438077568-dark-companion/code/archive-position-test/pos.py
      label: "Yearly positions tied to Gaia field stars"
    - path: findings/followups/gaia-dr4-3613605854438077568-dark-companion/code/archive-position-test/joint.py
      label: "Orbit prediction against old positions"
    - path: findings/followups/gaia-dr4-3613605854438077568-dark-companion/code/archive-position-test/score.py
      label: "Verdict rules"
    - path: findings/followups/gaia-dr4-3613605854438077568-dark-companion/code/archive-position-test/results.csv
      label: "All 16 results, first and final version"
  data_inputs: "Gaia DR4 epoch astrometry, Gaia DR3 field stars, Pan-STARRS1 DR2 detections, ZTF light-curve positions"
plot:
  mode: scatter
  x_label: "Straight-line misfit (chi2 per number)"
  y_label: "Orbit misfit (chi2 per number; about 1 is a good fit)"
  x_log: true
  series:
    - label: "Support"
      color: "#15803d"
      style: points
      points:
        - [5.77, 0.76]
        - [5.54, 0.66]
        - [5.36, 1.59]
        - [6.35, 1.72]
        - [2.82, 1.62]
        - [4.60, 1.32]
        - [3.87, 1.35]
    - label: "Unclear, or too few years"
      color: "#64748b"
      style: points
      points:
        - [2.25, 1.35]
        - [1.03, 0.90]
        - [11.12, 1.89]
        - [5.94, 4.12]
        - [5.00, 0.83]
        - [8.80, 1.24]
        - [8.31, 3.29]
        - [2.47, 0.40]
    - label: "Against (this star)"
      color: "#b91c1c"
      style: points
      points:
        - [15.63, 2.94]
evidence:
  - label: "This star, orbit predicted from Gaia alone"
    value: "chi2 82.4 for 28 numbers (chance 2.9e-07)"
  - label: "This star, straight line from Gaia alone"
    value: "chi2 437.6 for 28 numbers"
  - label: "Nearby comparison stars that fit as badly"
    value: "0 of 14"
  - label: "All 16 stars"
    value: "7 support, 4 unclear, 1 against, 4 with too few years"
  - label: "Review"
    value: "Work done with an AI model; no astronomer has checked it"
---

## Findings

**The test counts against this entry.** Gaia watched the star for only part of its orbit. If the orbit is right, it also says where the star was in older and newer pictures. I predicted those places from the Gaia measurements alone and compared them with yearly mean positions from Pan-STARRS (2009-2014) and ZTF (2018-2025), measured relative to nearby Gaia stars.

- The predicted orbit gives chi2 82.4 for 28 numbers. A good fit would be near 28.
- A straight line is much worse, at 437.6.
- None of 14 nearby comparison stars fits its own straight path as badly as this star fits its orbit.

So the star does curve, roughly as predicted, but the orbit on this page is not confirmed in detail. The companion mass on the parent page should be read with that in mind.

**Two possible reasons, both found after seeing the result.** They do not change the verdict.

- The star is redder (BP-RP 2.37) than every ZTF comparison star (reddest 1.98). Air shifts red and blue stars by different amounts, so the correction, 22 mas in declination, is a guess beyond the measured range.
- Even a free straight line through the old positions alone fits badly (chi2 86.1), so their errors may be too small for this star. A faint neighbor blended with it could also do this. The scan-angle follow-up on this page reports a raised Gaia image-shape number.

### All 16 stars

I ran the same test on 14 of my entries and on two unposted candidates (34107640967918720 and 2131687960876472704), and list every result.

| Star (Gaia DR4) | Years | Straight-line chi2 | Orbit chi2 | Numbers | Chance (p) | Controls as bad | Verdict |
|---|---|---|---|---|---|---|---|
| 3650696298653138432 | 13 | 150.1 | 19.7 | 26 | 0.81 | 10 of 13 | support |
| 2038130658229961984 | 13 | 144.1 | 17.1 | 26 | 0.91 | 2 of 7 | support |
| 833357383526148864 | 13 | 139.3 | 41.4 | 26 | 0.028 | 0 of 4 | support |
| 6849842748239227008 | 13 | 165.2 | 44.7 | 26 | 0.013 | 7 of 24 | support |
| 1708536306722167424 | 13 | 73.4 | 42.0 | 26 | 0.025 | 5 of 24 | support |
| 569056434844861440 | 11 | 101.3 | 29.0 | 22 | 0.14 | 11 of 24 | support |
| 2769988000201399168 | 11 | 85.2 | 29.6 | 22 | 0.13 | 8 of 15 | support |
| 5098635773927579904 | 13 | 58.4 | 35.2 | 26 | 0.11 | 3 of 13 | unclear |
| 5752490050199587328 | 14 | 28.9 | 25.2 | 28 | 0.62 | 7 of 19 | unclear |
| 1627721240008525184 | 12 | 266.9 | 45.3 | 24 | 0.0054 | 3 of 16 | unclear |
| 34107640967918720 | 10 | 118.8 | 82.3 | 20 | 1.6e-09 | 4 of 24 | unclear |
| 3613605854438077568 | 14 | 437.6 | 82.4 | 28 | 2.9e-07 | 0 of 14 | against |
| 1555858435622996864 | 5 | 50.0 | 8.3 | 10 | 0.6 | 10 of 13 | too few years (support by the other rules) |
| 2063403654534294784 | 4 | 70.4 | 9.9 | 8 | 0.27 | 92 of 257 | too few years (support by the other rules) |
| 3720802809307364736 | 5 | 83.1 | 32.9 | 10 | 0.00028 | 1 of 18 | too few years (unclear by the other rules) |
| 2131687960876472704 | 5 | 24.7 | 4.0 | 10 | 0.95 | 94 of 112 | too few years (unclear by the other rules) |

**Rules, written before the final run.** Support: the orbit's chance is above 0.01 and its chi2 beats the straight line by more than 25. Against: the chance is below 0.001 and no comparison star is as bad. At least 8 yearly points are needed. Everything else is unclear. The 8-year minimum was in the first rules, but I overlooked it when I first counted 1555858435622996864 as support. "Numbers" counts two coordinates per year.

### The first version gave different answers

The first version did not correct for the color of the star. It covered these stars:

| Star | Straight-line chi2 | Orbit chi2 | Numbers |
|---|---|---|---|
| 3650696298653138432 | 166.1 | 26.5 | 26 |
| 2038130658229961984 | 128.3 | 52.6 | 28 |
| 833357383526148864 | 264.4 | 72.0 | 28 |
| 6849842748239227008 | 272.6 | 108.6 | 26 |
| 1708536306722167424 | 121.8 | 38.3 | 26 |
| 569056434844861440 | 118.0 | 33.7 | 22 |
| 5098635773927579904 | 58.5 | 7.3 | 26 |
| 5752490050199587328 | 22.4 | 19.5 | 28 |
| 1555858435622996864 | 65.0 | 9.6 | 10 |
| 3720802809307364736 | 109.2 | 49.5 | 22 |

By the rule at that time (chance below 0.001), three of them failed: 833357383526148864, 3720802809307364736 and 6849842748239227008. I then dropped the bluest filter, added a color correction measured on nearby stars, and made the "against" rule require that no comparison star is as bad. In the final version the first and third pass and the second has too few years left. The change was made after seeing the failures, so those passes are weaker evidence than the others. The change also cost one pass: 5098635773927579904 beat the straight line by 51 in the first version and by 23 in the final one, just under the 25 needed.

## What remains weak

- Passing shows that the star moves on a long curved path. It does not show that the companion is dark or measure its mass well.
- The rules were first written after two stars (5098635773927579904 and 3650696298653138432) had been looked at.
- Some passes rest on few comparison stars: 4 for 833357383526148864 and 7 for 2038130658229961984.
- Parallax, at most a few mas, is left out of the yearly positions.
- Better positions from a large telescope, or repeated velocities, would settle this star.
