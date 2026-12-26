---
parent: gaia-dr4-3878686077691287936-ellipsoidal-compact-companion
id: mass-lock-error-budget
title: "The companion is dark, but its mass is about 1.2 Suns with a wide range, 1.0-1.6: the 0.2-degree lock on 1.35 Suns does not hold"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "My TESS photometry confirms the tidal wave and the Doppler boosting of a dark companion. But small errors in the star radius and in the tidal formula move the companion mass a lot. With them included it is 1.22 Suns (95% range 0.99-1.63), so a white dwarf is favoured."
reproduce:
  command: cd findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget && python3 get.py && python3 audit.py && python3 mass.py
  files:
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/get.py
      label: "Gaia velocities and TESS photometry"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/audit.py
      label: "Orbit, tidal wave, boosting, eclipse search with controls"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/mass.py
      label: "Companion mass with every error carried through"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/results.json
      label: "Orbit, wave and eclipse numbers"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/mass.json
      label: "Mass and tilt ranges"
    - path: findings/followups/gaia-dr4-3878686077691287936-ellipsoidal-compact-companion/code/mass-lock-error-budget/mass_chances.csv
      label: "Chance per mass step (plotted points)"
  data_inputs: "Gaia DR4 visit velocities, TESScut full-frame images of sectors 45, 46, 72 and 1751, Gaia DR3 positions"
plot:
  mode: scatter
  x_label: "Companion mass (Sun = 1)"
  y_label: "Chance per 0.05 solar masses (%)"
  series:
    - label: "Tidal wave alone"
      color: "#1d4ed8"
      style: line
      points:
        - [0.925, 0.643]
        - [0.975, 7.903]
        - [1.025, 18.867]
        - [1.075, 15.755]
        - [1.125, 11.857]
        - [1.175, 9.98]
        - [1.225, 7.965]
        - [1.275, 6.629]
        - [1.325, 5.202]
        - [1.375, 3.98]
        - [1.425, 3.146]
        - [1.475, 2.313]
        - [1.525, 1.723]
        - [1.575, 1.244]
        - [1.625, 0.874]
        - [1.675, 0.624]
        - [1.725, 0.406]
        - [1.775, 0.305]
        - [1.825, 0.198]
        - [1.875, 0.112]
        - [1.925, 0.089]
        - [1.975, 0.068]
        - [2.025, 0.031]
        - [2.075, 0.026]
        - [2.125, 0.014]
        - [2.175, 0.01]
    - label: "Spin alone"
      color: "#15803d"
      style: line
      points:
        - [0.925, 0.501]
        - [0.975, 3.907]
        - [1.025, 8.248]
        - [1.075, 8.626]
        - [1.125, 8.909]
        - [1.175, 9.31]
        - [1.225, 9.282]
        - [1.275, 8.838]
        - [1.325, 8.071]
        - [1.375, 7.032]
        - [1.425, 6.062]
        - [1.475, 4.941]
        - [1.525, 3.969]
        - [1.575, 3.124]
        - [1.625, 2.402]
        - [1.675, 1.82]
        - [1.725, 1.335]
        - [1.775, 0.97]
        - [1.825, 0.734]
        - [1.875, 0.522]
        - [1.925, 0.384]
        - [1.975, 0.28]
        - [2.025, 0.202]
        - [2.075, 0.146]
        - [2.125, 0.105]
        - [2.175, 0.075]
    - label: "Both together"
      color: "#b91c1c"
      style: line
      points:
        - [0.925, 0.314]
        - [0.975, 3.726]
        - [1.025, 9.248]
        - [1.075, 10.146]
        - [1.125, 10.812]
        - [1.175, 11.494]
        - [1.225, 10.873]
        - [1.275, 10.182]
        - [1.325, 8.737]
        - [1.375, 6.86]
        - [1.425, 5.487]
        - [1.475, 3.985]
        - [1.525, 2.896]
        - [1.575, 1.958]
        - [1.625, 1.232]
        - [1.675, 0.847]
        - [1.725, 0.489]
        - [1.775, 0.308]
        - [1.825, 0.18]
        - [1.875, 0.083]
        - [1.925, 0.058]
        - [1.975, 0.037]
        - [2.025, 0.015]
        - [2.075, 0.015]
        - [2.125, 0.004]
        - [2.175, 0.004]
evidence:
  - label: "Orbit, refitted from 29 Gaia velocities"
    value: "1.347237 +/- 0.000012 d, 109.3 +/- 1.7 km/s"
  - label: "Tidal wave in four TESS sectors"
    value: "7.50, 7.48, 7.54 and 7.68 parts per thousand (cosine part)"
  - label: "Doppler boosting"
    value: "1.10 +/- 0.03 parts per thousand; 1.07 expected for a dark companion"
  - label: "Companion mass, all errors included"
    value: "1.22 solar masses; 68% 1.06-1.41, 95% 0.99-1.63 (entry: 1.35)"
  - label: "Orbit tilt"
    value: "60 degrees; 68% 52-73 (entry: 54.0-54.2)"
  - label: "Chance the mass is above 1.38 Suns"
    value: "about 20% (12-30% depending on the method)"
---

## Findings

**What holds up.** I refitted the orbit from the Gaia velocities and measured the star again on the TESS full-frame images.

- *Orbit:* 1.347237 +/- 0.000012 d and 109.3 +/- 1.7 km/s, as in the entry.
- *Tidal wave:* the cosine part is 7.50, 7.48, 7.54 and 7.68 parts per thousand in the four sectors. The entry gives 5.93 for the short last sector (1751). I get 7.68 there, so there is no sign of a change.
- *Doppler boosting:* the star is brighter when it approaches, by 1.10 +/- 0.03 parts per thousand. A dark companion predicts 1.07. A companion as bright as the star would nearly cancel the effect. This limits its light to about 9% of the star's (95%).
- *No eclipses:* the dip with the companion behind the star is 42 +/- 65 parts per million. The largest of 32 control phases is 106.

**What does not hold up.** The entry finds a tilt of 54.0 degrees from the tidal wave and 54.2 from the star's spin. It reads the 0.2-degree match as fixing the companion at 1.35-1.36 solar masses. Those two numbers are single best values without errors. The wave height depends on the cube of the star's radius, so small errors grow. The table changes one input at a time and uses the wave alone.

| Input changed | Companion mass | Tilt |
|---|---|---|
| None (my central values) | 1.22 | 60 degrees |
| Star radius 4% smaller | 1.06 | 74 degrees |
| Star radius 4% larger | 1.40 | 52 degrees |
| Star mass 5% smaller | 1.28 | 56 degrees |
| Star mass 5% larger | 1.16 | 66 degrees |
| Gravity darkening 0.2 instead of 0.3 | 1.11 | 68 degrees |
| Gravity darkening 0.4 instead of 0.3 | 1.33 | 55 degrees |

**The mass with all errors included.** I drew 400,000 random systems with random tilts and kept them according to how well they match the wave and the spin.

| Errors assumed | 68% range | 95% range | Chance above 1.38 |
|---|---|---|---|
| Catalogue errors only | 1.21-1.40 | 1.13-1.51 | 22% |
| Realistic | 1.06-1.41 | 0.99-1.63 | 20% |
| Cautious | 1.03-1.43 | 0.96-1.78 | 21% |

"Realistic" means 4% on the star's radius, 5% on its mass, 0.08 on gravity darkening, 5% on the tidal formula, 4 km/s on the measured line width and 5% on the assumption that the star's spin is locked to the orbit. Even with the catalogue errors alone, the tilt is known only to about 4 degrees, not 0.2.

**What this means.** The entry places the companion "right at the white-dwarf / neutron-star boundary". The data allow that, but they favour a white dwarf of about 1.0-1.4 solar masses. A neutron star is possible, at roughly one chance in five before counting how common each kind is. White dwarfs are far more common, which would lower that chance further.

**The ultraviolet does not decide it.** The entry's GALEX magnitude of 20.13 sets a ceiling on a white dwarf's temperature, even if all of that light came from it. The ceiling is about 21,000 K for 1.2 solar masses and 31,000 K for 1.35. A cooler white dwarf would not have been noticed.

## Limits

- The error sizes in the "realistic" and "cautious" rows are my judgement. The three rows show how much the answer depends on them.
- I used the first-order tidal formula. Higher-order terms are covered only by its 5-8% error.
- All of these masses assume the star is a normal dwarf of about 1.33 solar masses. A star that has lost mass to its companion could be lighter.
- The TESS light is the same as in the entry, though measured separately. The pair of small ordinary stars that the entry discusses is not tested here beyond the 9% light limit.
- The temperature ceilings treat the white dwarf as a simple glowing body.

## Next steps

A high-resolution spectrum would give the line width to about 1 km/s and a better radius and mass for the star. The radius matters most.
