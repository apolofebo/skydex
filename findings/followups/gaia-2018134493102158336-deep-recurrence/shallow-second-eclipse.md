---
parent: gaia-2018134493102158336-deep-recurrence
id: shallow-second-eclipse
title: "A shallow second eclipse lies halfway between the deep ones: an ordinary eclipsing pair with a 4.18-day orbit explains the star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "ZTF shows a shallow eclipse exactly halfway between the deep ones: 2.9% in g, 5.9% in r and 7.4% in i. That is what a hot star and a larger, cooler star on a 4.18-day orbit would give. The light budget is then met, and no unusual model is needed."
reproduce:
  command: cd findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse && python3 audit.py
  files:
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/audit.py
      label: "Shallow eclipse, controls, light budget, alternate cycles"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/fetch.sh
      label: "How the light curves were downloaded"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/results.json
      label: "All quoted numbers"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/folded.csv
      label: "Folded light curves (plotted points)"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/z_590113400041417.csv
      label: "ZTF g, field 590"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/z_591116300040208.csv
      label: "ZTF g, field 591"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/z_590213400121049.csv
      label: "ZTF r, field 590"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/z_591216300099451.csv
      label: "ZTF r, field 591"
    - path: findings/followups/gaia-2018134493102158336-deep-recurrence/code/shallow-second-eclipse/z_i.csv
      label: "ZTF i"
  data_inputs: "ZTF public light curves (IRSA), included"
plot:
  mode: scatter
  x_label: "Orbital phase on the 4.18455-day period (0 = deep eclipse)"
  y_label: "Brightness (% of normal)"
  series:
    - label: "g"
      color: "#15803d"
      style: points
      points:
        - [0.16, 99.51]
        - [0.18, 99.84]
        - [0.2, 99.31]
        - [0.22, 96.59]
        - [0.24, 99.52]
        - [0.26, 99.99]
        - [0.28, 99.18]
        - [0.3, 100.3]
        - [0.32, 101.04]
        - [0.34, 100.41]
        - [0.36, 102.05]
        - [0.38, 100.02]
        - [0.4, 101.25]
        - [0.42, 100.53]
        - [0.44, 99.55]
        - [0.46, 98.11]
        - [0.48, 96.84]
        - [0.5, 96.77]
        - [0.52, 98.14]
        - [0.54, 97.64]
        - [0.56, 99.56]
        - [0.58, 101.33]
        - [0.6, 98.98]
        - [0.62, 101.62]
        - [0.64, 100.93]
        - [0.66, 100.23]
        - [0.68, 102.9]
        - [0.7, 102.23]
        - [0.72, 100.98]
        - [0.74, 101.1]
        - [0.76, 100.36]
        - [0.78, 100.2]
        - [0.8, 99.51]
        - [0.82, 99.59]
        - [0.84, 100.39]
    - label: "r"
      color: "#b91c1c"
      style: points
      points:
        - [0.16, 98.14]
        - [0.18, 97.98]
        - [0.2, 99.34]
        - [0.22, 99.86]
        - [0.24, 99.73]
        - [0.26, 100.32]
        - [0.28, 99.77]
        - [0.3, 100.89]
        - [0.32, 99.66]
        - [0.34, 99.44]
        - [0.36, 101.11]
        - [0.38, 100.96]
        - [0.4, 101.23]
        - [0.42, 100.79]
        - [0.44, 99.79]
        - [0.46, 96.18]
        - [0.48, 93.96]
        - [0.5, 93.13]
        - [0.52, 94.57]
        - [0.54, 98.33]
        - [0.56, 99.6]
        - [0.58, 100.62]
        - [0.6, 101.4]
        - [0.62, 101.96]
        - [0.64, 100.57]
        - [0.66, 101.55]
        - [0.68, 101.63]
        - [0.7, 101.19]
        - [0.72, 101.23]
        - [0.74, 101.84]
        - [0.76, 101.26]
        - [0.78, 101.6]
        - [0.8, 99.92]
        - [0.82, 98.91]
        - [0.84, 98.99]
evidence:
  - label: "Data checked"
    value: "ZTF light curves in g, r and i (3,083 measurements in five series)"
  - label: "Shallow eclipse, r"
    value: "5.93 +/- 0.36% at phase 0.50; the deepest of 30 control windows is 0.5%"
  - label: "Shallow eclipse, g and i"
    value: "2.9 +/- 0.7% and 7.4 +/- 0.9%; controls reach 0.8% and 0.7%"
  - label: "Deep eclipse"
    value: "93.6% (g) and 88.1% (r) of the light lost at the bottom"
  - label: "Light budget"
    value: "deep plus shallow: 96% (g), 94% (r), 90% (i); the limit for two steady stars is 100%"
  - label: "Alternate deep eclipses"
    value: "same shape: -0.4 +/- 1.2% (g) and -1.1 +/- 0.5% (r) difference"
---

## Findings

**The question.** The parent entry shows that the deep eclipses repeat every 4.18455 d. It also shows that two steady stars on Gaia's 8.37-day orbit cannot explain them, because the two alternating eclipses would remove 170% of the light. Both points hold here. It leaves the explanation open, and notes that one deep eclipse every 4.18 d would fit the light budget. That case makes a prediction: a second, shallow eclipse halfway between the deep ones, stronger in red light than in green.

**The second eclipse is there.** I used the parent's period and time of minimum without refitting, and measured the light in a window of +/- 0.05 in phase around the halfway point. The controls are 30 overlapping windows of the same width at other phases.

| Band | Shallow eclipse | Scatter of 30 control windows | Deepest control |
|---|---|---|---|
| g | 2.87% | 0.69% | 0.82% |
| r | 5.93% | 0.36% | 0.49% |
| i | 7.35% | 0.77% | 0.66% |

It is centred at phase 0.50 in g and r, and about as long as the deep eclipse. The two ZTF fields agree with each other in g (2.5 and 3.2%) and in r (6.1 and 5.7%). In r it appears in both halves of the 8.37-day cycle, at 6.2 and 5.6%.

**It has the colour of a cooler star.** The deep eclipse hides the hotter star, so the light left at the bottom belongs mostly to the cooler one. If the deep eclipse is total, the shallow depth divided by that remaining light is the share of the cool star's disc that the hot star covers. That share must be the same in every band:

| Band | Light left in the deep eclipse | Shallow eclipse | Ratio |
|---|---|---|---|
| g | 6.4% | 2.9% | 0.45 |
| r | 11.9% | 5.9% | 0.50 |
| i | 17.1% | 7.4% | 0.43 |

The three agree. On this simple reading the hot star has about two thirds of the radius of the cool one. That is a common kind of binary, similar to Algol.

**The light budget is met.** The deep and shallow eclipses together remove 96% (g), 94% (r) and 90% (i) of the light, below the limit of 100%.

**The 8.37-day period is not needed.** After allowing for where each measurement falls in the eclipse, alternate deep eclipses differ by -0.4 +/- 1.2% of the light in g and -1.1 +/- 0.5% in r. The r value is 2.2 sigma, and the parent's difference between even and odd minima comes at least partly from the sampling of a steep eclipse.

## What remains weak

- The i band has only 14 measurements in the shallow eclipse and one at the bottom of the deep one, and all come from one field. The g and r results do not depend on it.
- The bottom of the deep eclipse has 3 measurements in g and 20 in r. I did not show that the eclipse is total. If it is not, the radius ratio changes.
- The field is crowded. Steady light from faint neighbours within 3-4 arcsec may be included. It would make both eclipses look slightly shallower.
- ZTF is the survey that the parent used in g and r. The shallow eclipse is a new measurement in the same data.
- No spectrum exists. Velocities over a 4.18-day orbit would confirm the model and give the masses.
