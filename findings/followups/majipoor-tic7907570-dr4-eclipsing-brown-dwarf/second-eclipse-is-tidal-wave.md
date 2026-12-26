---
parent: majipoor-tic7907570-dr4-eclipsing-brown-dwarf
id: second-eclipse-is-tidal-wave
title: "The 685 ppm second eclipse is the tidal wave of the star, which supports a brown dwarf of about 60 Jupiter masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "The claimed second eclipse at phase 0.563 is part of a smooth wave that the companion raises on its star. With the wave included, no dip is left there: -25 +/- 43 ppm. That removes the main doubt about the brown dwarf. The wave also gives a mass: 49 (41-59) Jupiter masses."
reproduce:
  command: cd findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave && python3 get.py && python3 orbit.py && python3 waves.py && python3 extra.py
  files:
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/get.py
      label: "Gaia velocities and orbit, TESS light curves"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/orbit.py
      label: "Circular and eccentric orbits, simulations"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/waves.py
      label: "Waves and dips at every phase, controls, added eclipses"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/extra.py
      label: "Entry's method repeated, model comparison, transit, tide mass"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/getall.py
      label: "Reader for the public Gaia velocity files"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/nss.csv
      label: "Gaia DR4 orbit"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/fold.csv
      label: "Folded light and wave model (plotted)"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/dip_scan.csv
      label: "Dip depth at each phase, with and without waves"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/entry_measure.csv
      label: "Entry's measure at each phase"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/orbit.json
      label: "Orbit numbers"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/waves.json
      label: "Wave numbers"
    - path: findings/followups/majipoor-tic7907570-dr4-eclipsing-brown-dwarf/code/second-eclipse-is-tidal-wave/extra.json
      label: "Transit, tide mass and temperature numbers"
  data_inputs: "TESS QLP light curves, sectors 8, 34, 61 and 88 (MAST); Gaia DR4 visit velocities and two-body orbit; Gaia DR3 star data"
plot:
  mode: scatter
  x_label: "Orbital phase (transit at zero, not shown)"
  y_label: "Change in brightness (parts per million)"
  series:
    - label: "TESS, four sectors"
      color: "#1d4ed8"
      style: points
      points:
        - [0.06, -305]
        - [0.08, -293]
        - [0.1, -233]
        - [0.12, -107]
        - [0.14, 71]
        - [0.16, 240]
        - [0.18, 378]
        - [0.2, 610]
        - [0.22, 511]
        - [0.24, 579]
        - [0.26, 793]
        - [0.28, 540]
        - [0.3, 659]
        - [0.32, 475]
        - [0.34, 282]
        - [0.36, 333]
        - [0.38, 65]
        - [0.4, 21]
        - [0.42, -184]
        - [0.44, -358]
        - [0.46, -459]
        - [0.48, -466]
        - [0.5, -619]
        - [0.52, -609]
        - [0.54, -466]
        - [0.56, -327]
        - [0.58, -252]
        - [0.6, -13]
        - [0.62, -12]
        - [0.64, 163]
        - [0.66, 213]
        - [0.68, 365]
        - [0.7, 466]
        - [0.72, 620]
        - [0.74, 470]
        - [0.76, 481]
        - [0.78, 356]
        - [0.8, 280]
        - [0.82, 193]
        - [0.84, 53]
        - [0.86, -235]
        - [0.88, -218]
        - [0.9, -246]
        - [0.92, -427]
        - [0.94, -496]
    - label: "Wave model"
      color: "#b91c1c"
      style: line
      points:
        - [0.06, -443]
        - [0.08, -317]
        - [0.1, -171]
        - [0.12, -16]
        - [0.14, 139]
        - [0.16, 287]
        - [0.18, 417]
        - [0.2, 523]
        - [0.22, 598]
        - [0.24, 638]
        - [0.26, 642]
        - [0.28, 609]
        - [0.3, 541]
        - [0.32, 445]
        - [0.34, 325]
        - [0.36, 189]
        - [0.38, 47]
        - [0.4, -93]
        - [0.42, -222]
        - [0.44, -332]
        - [0.46, -417]
        - [0.48, -471]
        - [0.5, -491]
        - [0.52, -477]
        - [0.54, -430]
        - [0.56, -352]
        - [0.58, -251]
        - [0.6, -132]
        - [0.62, -4]
        - [0.64, 124]
        - [0.66, 245]
        - [0.68, 349]
        - [0.7, 429]
        - [0.72, 480]
        - [0.74, 499]
        - [0.76, 483]
        - [0.78, 432]
        - [0.8, 351]
        - [0.82, 242]
        - [0.84, 114]
        - [0.86, -26]
        - [0.88, -170]
        - [0.9, -308]
        - [0.92, -432]
        - [0.94, -533]
    - label: "Claimed eclipse: 685 ppm at 0.563"
      color: "#6b7280"
      style: line
      points:
        - [0.05, 0]
        - [0.528, 0]
        - [0.53, -685]
        - [0.596, -685]
        - [0.598, 0]
        - [0.95, 0]
evidence:
  - label: "Claimed second eclipse"
    value: "685 ppm at phase 0.563; I get 676 ppm with the same method"
  - label: "Tidal wave"
    value: "570 +/- 37 ppm either side of the mean, the same in all four TESS sectors"
  - label: "Dip left at phase 0.563 with the wave included"
    value: "-25 +/- 43 ppm; an added 685 ppm eclipse is recovered at 660"
  - label: "Mass from Gaia velocities, circular orbit"
    value: "60 +/- 5 Jupiter masses"
  - label: "Mass from the tidal wave"
    value: "49 Jupiter masses (68% 41-59, 95% 34-71)"
  - label: "Eccentricity"
    value: "not detected; 79% of simulated circular orbits look at least as eccentric"
---

The entry finds a transiting object of about 64 Jupiter masses. It also reports a second eclipse 685 parts per million (ppm) deep at phase 0.563. It lists that depth as its main doubt, because it is very bright for a brown dwarf. I tested whether it is an eclipse.

## Findings

**It is not an eclipse. It is part of a smooth wave.** A heavy, close companion stretches its star. As the star turns, we see its wide side twice per orbit, so the light rises and falls twice. The low points fall at phases 0 and 0.5. The window at 0.563 lies near the second low point.

I repeated the entry's method and then moved its window to other phases.

| Phase of the window | "Eclipse depth" by the entry's method |
|---|---|
| 0.563 (the entry's choice) | 676 ppm |
| 0.50 | 899 ppm |
| 0.25 | -636 ppm (brighter) |
| 0.75 | -571 ppm (brighter) |

An eclipse would give a dip at one phase and nothing elsewhere.

**With the wave in the model, nothing is left at 0.563.**

| Model | Chi-square for 3,599 points |
|---|---|
| No signal | 5,116 |
| Only an eclipse at 0.563 | 5,005 |
| Only a tidal wave | 3,696 |

The remaining dip at 0.563 is -25 +/- 43 ppm. When I add a real 685 ppm eclipse to the data, the same fit gives 660 ppm there, so it would have been seen.

**The wave is real.** Its half-height is 570 +/- 37 ppm. The four sectors, over six years, give 588, 564, 554 and 589. The error is the scatter of the same fit at 30 other periods. I also find a small wave from the star's motion towards and away from us, 75 +/- 26 ppm. About 72 is expected.

**This helps the brown dwarf.** At the entry's size, an object causing a 685 ppm eclipse would need to be about 4,400 K. The star can heat it to at most about 3,000 K, which gives about 110 ppm. The hot object is no longer needed. At phase 0.5, where the eclipse of a circular orbit falls, I find 99 +/- 44 ppm. That fits a heated brown dwarf but is not a detection.

**The mass can be checked twice.**

| Method | Companion mass (Jupiter masses) |
|---|---|
| Entry, Gaia's eccentric orbit | 63.7 +/- 5.0 |
| 27 Gaia velocities, circular orbit, transit clock | 60 +/- 5 |
| Height of the tidal wave, Gaia's radius for the star | 49 (68%: 41-59; 95%: 34-71) |

The velocities and the wave are independent and agree. Both favour a mass below the limit for a star, about 75-80.

**The orbit is probably circular.** The entry used the claimed eclipse to support Gaia's eccentricity of 0.115. Gaia's own error is 0.077. With the transit clock fixed, my best value is 0.04. In 1,000 simulated circular orbits with the same errors, 79% look at least that eccentric.

**The companion may be slightly smaller.** The wave has a low point at the transit too, which makes the transit look deeper if it is not removed. With it removed I get a size ratio of 0.051 (95%: 0.049-0.054), against 0.0558. That means about 0.94 Jupiter radii instead of 1.03.

## Limits

- The tide mass depends on the cube of the star's radius. I used Gaia's 1.90 +/- 0.06 solar radii. The transit shape alone fits a somewhat smaller star better, which would raise the tide mass to about 84 (95%: 37-122). It is too loose to decide.
- The strength of a tide for a given mass comes from theory. I allowed 10% error on it.
- The velocities also depend on the star's mass, 1.47 solar masses in Gaia's models. Between 1.35 and 1.55 the companion's mass runs from 57 to 63.
- The light curves and the Gaia measurements are the ones behind the entry. This is a new analysis and not new data.
- I did not repeat the entry's test of which star the transit is on. The matching boosting and tidal waves support the bright star.

## Next steps

A few precise velocities (0.1 km/s) would fix the mass and the eccentricity. An infrared eclipse at phase 0.5 would give the real temperature of the companion.

I suggest removing the second eclipse from the entry, along with the statement that it supports an eccentric orbit.
