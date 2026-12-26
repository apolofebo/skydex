---
parent: hd-341496-gaia-astrometric-giant-transit
id: older-eclipses-and-star-sizes
title: "HD 341496: Gaia saw an earlier transit, both kinds of eclipse are real, and the companion is an ordinary 1.2-sun star"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry has one transit from 2024 and asks for a second. Gaia caught one in 2018. Gaia and ASAS also caught the other eclipse, with the companion behind the giant, in 2003, 2008 and 2019. The giant is 9.4 suns wide, its companion 1.2, not 7.1 and 2.0."
reproduce:
  command: cd findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes && python3 fetch.py && python3 gphot.py && python3 ctl.py && python3 joint.py base 6000 && python3 joint.py base_asas 6000 && python3 joint.py base_nogaia 6000 && python3 asasctl.py && python3 final.py && python3 plot.py
  files:
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/joint.py
      label: "Joint fit of velocities, TESS, Gaia and ASAS"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/final.py
      label: "Oscillations, sizes, masses and next dates"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/asasctl.py
      label: "ASAS data against moved phases"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/ctl.py
      label: "Neighbour stars in Sector 80"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/seis.py
      label: "Light curves for the oscillations"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/tess.py
      label: "TESS light curves from cutouts"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/fetch.py
      label: "Download of the Gaia velocities"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/gq.py
      label: "Gaia archive queries"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/plot.py
      label: "Plot data"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/plot.json
      label: "Plot data"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/asas.txt
      label: "ASAS-3 data"
    - path: findings/followups/hd-341496-gaia-astrometric-giant-transit/code/older-eclipses-and-star-sizes/results.txt
      label: "Output of the fits"
  data_inputs: "Gaia DR4 (epoch velocities, epoch photometry, nss_two_body_orbit, nss_masses); ASAS-3 V light curve 180113+2056.2; TESS full-frame images (TESScut), Sectors 40, 53, 79, 80; 2MASS"
plot:
  mode: scatter
  x_label: "Days from the middle of the event"
  y_label: "Brightness change (%); eclipse of the companion shifted down by 6"
  series:
    - label: "TESS 2024, transit"
      color: "#2563eb"
      style: points
      points:
        - [-1.974, -0.02]
        - [-1.894, -0.03]
        - [-1.814, -0.01]
        - [-1.734, 0.01]
        - [-1.654, 0.02]
        - [-1.574, 0.01]
        - [-1.493, -0.0]
        - [-1.413, 0.01]
        - [-1.334, 0.0]
        - [-1.254, -0.0]
        - [-1.174, 0.02]
        - [-1.094, -0.17]
        - [-1.014, -0.57]
        - [-0.933, -1.0]
        - [-0.853, -1.3]
        - [-0.773, -1.46]
        - [-0.694, -1.56]
        - [-0.614, -1.66]
        - [-0.533, -1.71]
        - [-0.454, -1.78]
        - [-0.374, -1.81]
        - [-0.294, -1.82]
        - [-0.213, -1.81]
        - [-0.133, -1.83]
        - [-0.054, -1.86]
        - [0.026, -1.86]
        - [0.106, -1.81]
        - [0.186, -1.82]
        - [0.266, -1.8]
        - [0.346, -1.77]
        - [0.426, -1.73]
        - [0.507, -1.73]
        - [0.587, -1.7]
        - [0.666, -1.64]
        - [0.746, -1.54]
        - [0.826, -1.4]
        - [0.906, -1.07]
        - [0.986, -0.68]
        - [1.067, -0.28]
        - [1.147, -0.06]
        - [1.227, -0.03]
        - [1.306, -0.01]
        - [1.386, -0.02]
        - [1.466, -0.02]
        - [1.546, -0.02]
        - [1.626, -0.01]
        - [1.706, 0.02]
        - [1.787, 0.02]
        - [1.856, 0.06]
    - label: "Gaia"
      color: "#f97316"
      style: points
      points:
        - [0.599, -1.87]
        - [0.673, -1.6]
        - [0.673, -1.59]
        - [1.934, -6.03]
        - [2.008, -6.0]
        - [1.219, -9.68]
    - label: "ASAS"
      color: "#16a34a"
      style: points
      points:
        - [-2.8, -7.46]
        - [0.18, -11.98]
        - [2.212, -6.18]
        - [-1.209, -10.68]
    - label: "Model, transit"
      color: "#dc2626"
      style: line
      points:
        - [-3.5, 0.0]
        - [-3.45, 0.0]
        - [-3.4, 0.0]
        - [-3.35, 0.0]
        - [-3.3, 0.0]
        - [-3.25, 0.0]
        - [-3.2, 0.0]
        - [-3.15, 0.0]
        - [-3.1, 0.0]
        - [-3.05, 0.0]
        - [-3.0, 0.0]
        - [-2.95, 0.0]
        - [-2.9, 0.0]
        - [-2.85, 0.0]
        - [-2.8, 0.0]
        - [-2.75, 0.0]
        - [-2.7, 0.0]
        - [-2.65, 0.0]
        - [-2.6, 0.0]
        - [-2.55, 0.0]
        - [-2.5, 0.0]
        - [-2.45, 0.0]
        - [-2.4, 0.0]
        - [-2.35, 0.0]
        - [-2.3, 0.0]
        - [-2.25, 0.0]
        - [-2.2, 0.0]
        - [-2.15, 0.0]
        - [-2.1, 0.0]
        - [-2.05, 0.0]
        - [-2.0, 0.0]
        - [-1.95, 0.0]
        - [-1.9, 0.0]
        - [-1.85, 0.0]
        - [-1.8, 0.0]
        - [-1.75, 0.0]
        - [-1.7, 0.0]
        - [-1.65, 0.0]
        - [-1.6, 0.0]
        - [-1.55, 0.0]
        - [-1.5, 0.0]
        - [-1.45, 0.0]
        - [-1.4, 0.0]
        - [-1.35, 0.0]
        - [-1.3, 0.0]
        - [-1.25, 0.0]
        - [-1.2, 0.0]
        - [-1.15, -0.02]
        - [-1.1, -0.15]
        - [-1.05, -0.36]
        - [-1.0, -0.62]
        - [-0.95, -0.89]
        - [-0.9, -1.16]
        - [-0.85, -1.37]
        - [-0.8, -1.46]
        - [-0.75, -1.53]
        - [-0.7, -1.58]
        - [-0.65, -1.63]
        - [-0.6, -1.67]
        - [-0.55, -1.7]
        - [-0.5, -1.73]
        - [-0.45, -1.75]
        - [-0.4, -1.77]
        - [-0.35, -1.79]
        - [-0.3, -1.81]
        - [-0.25, -1.82]
        - [-0.2, -1.83]
        - [-0.15, -1.83]
        - [-0.1, -1.84]
        - [-0.05, -1.84]
        - [-0.0, -1.84]
        - [0.05, -1.84]
        - [0.1, -1.84]
        - [0.15, -1.83]
        - [0.2, -1.83]
        - [0.25, -1.82]
        - [0.3, -1.8]
        - [0.35, -1.79]
        - [0.4, -1.77]
        - [0.45, -1.75]
        - [0.5, -1.73]
        - [0.55, -1.7]
        - [0.6, -1.67]
        - [0.65, -1.63]
        - [0.7, -1.58]
        - [0.75, -1.52]
        - [0.8, -1.45]
        - [0.85, -1.36]
        - [0.9, -1.15]
        - [0.95, -0.88]
        - [1.0, -0.6]
        - [1.05, -0.35]
        - [1.1, -0.14]
        - [1.15, -0.01]
        - [1.2, 0.0]
        - [1.25, 0.0]
        - [1.3, 0.0]
        - [1.35, 0.0]
        - [1.4, 0.0]
        - [1.45, 0.0]
        - [1.5, 0.0]
        - [1.55, 0.0]
        - [1.6, 0.0]
        - [1.65, 0.0]
        - [1.7, 0.0]
        - [1.75, 0.0]
        - [1.8, 0.0]
        - [1.85, 0.0]
        - [1.9, 0.0]
        - [1.95, 0.0]
        - [2.0, 0.0]
        - [2.05, 0.0]
        - [2.1, 0.0]
        - [2.15, 0.0]
        - [2.2, 0.0]
        - [2.25, 0.0]
        - [2.3, 0.0]
        - [2.35, 0.0]
        - [2.4, 0.0]
        - [2.45, 0.0]
        - [2.5, 0.0]
        - [2.55, 0.0]
        - [2.6, 0.0]
        - [2.65, 0.0]
        - [2.7, 0.0]
        - [2.75, 0.0]
        - [2.8, 0.0]
        - [2.85, 0.0]
        - [2.9, 0.0]
        - [2.95, 0.0]
        - [3.0, 0.0]
        - [3.05, 0.0]
        - [3.1, 0.0]
        - [3.15, 0.0]
        - [3.2, 0.0]
        - [3.25, 0.0]
        - [3.3, 0.0]
        - [3.35, 0.0]
        - [3.4, 0.0]
        - [3.45, 0.0]
    - label: "Model, eclipse of the companion"
      color: "#9333ea"
      style: line
      points:
        - [-3.5, -6.0]
        - [-3.45, -6.0]
        - [-3.4, -6.0]
        - [-3.35, -6.0]
        - [-3.3, -6.0]
        - [-3.25, -6.0]
        - [-3.2, -6.0]
        - [-3.15, -6.0]
        - [-3.1, -6.0]
        - [-3.05, -6.0]
        - [-3.0, -6.0]
        - [-2.95, -6.0]
        - [-2.9, -6.0]
        - [-2.85, -6.0]
        - [-2.8, -6.0]
        - [-2.75, -6.0]
        - [-2.7, -6.0]
        - [-2.65, -6.0]
        - [-2.6, -6.0]
        - [-2.55, -6.0]
        - [-2.5, -6.0]
        - [-2.45, -6.0]
        - [-2.4, -6.0]
        - [-2.35, -6.0]
        - [-2.3, -6.0]
        - [-2.25, -6.0]
        - [-2.2, -6.0]
        - [-2.15, -6.0]
        - [-2.1, -6.0]
        - [-2.05, -6.0]
        - [-2.0, -6.0]
        - [-1.95, -6.0]
        - [-1.9, -6.0]
        - [-1.85, -6.0]
        - [-1.8, -6.0]
        - [-1.75, -6.0]
        - [-1.7, -6.0]
        - [-1.65, -6.09]
        - [-1.6, -6.39]
        - [-1.55, -6.8]
        - [-1.5, -7.27]
        - [-1.45, -7.78]
        - [-1.4, -8.31]
        - [-1.35, -8.84]
        - [-1.3, -9.38]
        - [-1.25, -9.9]
        - [-1.2, -10.39]
        - [-1.15, -10.85]
        - [-1.1, -11.26]
        - [-1.05, -11.61]
        - [-1.0, -11.88]
        - [-0.95, -12.01]
        - [-0.9, -12.01]
        - [-0.85, -12.01]
        - [-0.8, -12.01]
        - [-0.75, -12.01]
        - [-0.7, -12.01]
        - [-0.65, -12.01]
        - [-0.6, -12.01]
        - [-0.55, -12.01]
        - [-0.5, -12.01]
        - [-0.45, -12.01]
        - [-0.4, -12.01]
        - [-0.35, -12.01]
        - [-0.3, -12.01]
        - [-0.25, -12.01]
        - [-0.2, -12.01]
        - [-0.15, -12.01]
        - [-0.1, -12.01]
        - [-0.05, -12.01]
        - [-0.0, -12.01]
        - [0.05, -12.01]
        - [0.1, -12.01]
        - [0.15, -12.01]
        - [0.2, -12.01]
        - [0.25, -12.01]
        - [0.3, -12.01]
        - [0.35, -12.01]
        - [0.4, -12.01]
        - [0.45, -12.01]
        - [0.5, -12.01]
        - [0.55, -12.01]
        - [0.6, -12.01]
        - [0.65, -12.01]
        - [0.7, -12.01]
        - [0.75, -12.01]
        - [0.8, -12.01]
        - [0.85, -12.01]
        - [0.9, -12.01]
        - [0.95, -12.01]
        - [1.0, -11.85]
        - [1.05, -11.58]
        - [1.1, -11.22]
        - [1.15, -10.8]
        - [1.2, -10.34]
        - [1.25, -9.84]
        - [1.3, -9.32]
        - [1.35, -8.79]
        - [1.4, -8.25]
        - [1.45, -7.72]
        - [1.5, -7.22]
        - [1.55, -6.75]
        - [1.6, -6.36]
        - [1.65, -6.07]
        - [1.7, -6.0]
        - [1.75, -6.0]
        - [1.8, -6.0]
        - [1.85, -6.0]
        - [1.9, -6.0]
        - [1.95, -6.0]
        - [2.0, -6.0]
        - [2.05, -6.0]
        - [2.1, -6.0]
        - [2.15, -6.0]
        - [2.2, -6.0]
        - [2.25, -6.0]
        - [2.3, -6.0]
        - [2.35, -6.0]
        - [2.4, -6.0]
        - [2.45, -6.0]
        - [2.5, -6.0]
        - [2.55, -6.0]
        - [2.6, -6.0]
        - [2.65, -6.0]
        - [2.7, -6.0]
        - [2.75, -6.0]
        - [2.8, -6.0]
        - [2.85, -6.0]
        - [2.9, -6.0]
        - [2.95, -6.0]
        - [3.0, -6.0]
        - [3.05, -6.0]
        - [3.1, -6.0]
        - [3.15, -6.0]
        - [3.2, -6.0]
        - [3.25, -6.0]
        - [3.3, -6.0]
        - [3.35, -6.0]
        - [3.4, -6.0]
        - [3.45, -6.0]
evidence:
  - label: "Second transit"
    value: "Gaia, 2018 September 12, 0.018 to 0.020 mag deep"
  - label: "Eclipse of the companion"
    value: "Gaia, 2019 November 13, 0.041 mag; ASAS, 2003 and 2008, 0.067 and 0.052 mag"
  - label: "Period"
    value: "263.625 +- 0.006 days (Gaia orbit: 263.558 +- 0.045)"
  - label: "Giant"
    value: "2.2 +- 0.2 solar masses, 9.4 +- 0.3 solar radii"
  - label: "Companion"
    value: "1.27 +- 0.06 solar masses, 1.23 +- 0.05 solar radii"
  - label: "Oscillations of the giant"
    value: "81 microhertz, as expected for this size"
  - label: "Next events"
    value: "Eclipse 2027 January 30, transit 2027 May 11"
---

HD 341496 is a red giant with a companion on a 264-day orbit, known from Gaia. The entry found one 53-hour transit of the companion in TESS data of June 2024. It asks for a second transit, or for the other eclipse, when the companion passes behind the giant. Both were already recorded.

## Findings

**A second transit.** Gaia measured the star's brightness 185 times. Three of these fall eight orbits before the TESS transit, on 2018 September 12. The star was 0.017 to 0.020 mag fainter. The normal scatter is 0.0015 mag.

**The other eclipse.** The Gaia orbit also says when the companion goes behind the giant. Three measurements caught it:

| Date | Survey | Days from the middle | Fainter by (mag) | Model (mag) |
|---|---|---|---|---|
| 2003 April 7 | ASAS (V) | +0.2 | 0.067 +- 0.012 | 0.067 |
| 2008 April 24 | ASAS (V) | -1.2 | 0.052 +- 0.012 | 0.048 |
| 2019 November 13 | Gaia (G) | +1.2 | 0.041 +- 0.001 | 0.041 |

The Gaia dip is deeper in blue (0.048 mag) than in red (0.038 mag). So the hidden star is hotter than the giant, as it should be.

**One model fits all.** I fitted 70 Gaia velocities, the TESS transit, the Gaia brightness and the ASAS data together.

| | Gaia orbit | This fit |
|---|---|---|
| Period (days) | 263.558 +- 0.045 | 263.625 +- 0.006 |
| Tilt (degrees, 90 = edge-on) | 92.21 +- 0.68 | 88.82 +- 0.10, or its mirror 91.18 |
| Light of the companion / giant (G) | 0.053 +- 0.005 | 0.057 +- 0.008 |

The light ratio comes from the depth of the eclipse. Gaia's value comes from the masses. The two methods agree.

**The sizes in the entry cannot be right.** It gives 7.1 and 2.0 solar radii. A disc of 2.0 in front of one of 7.1 would hide about 8% of the light. The transit is only 2.15% deep. The entry assumed a central path. The true path is off the centre, at 0.41 of the giant's radius. The companion is 0.129 times as wide as the giant.

**Masses.** The light curve gives the giant's size as a share of the orbit (0.0354). The scale comes from two independent methods:

| Method | Giant (mass, radius) | Companion (mass, radius) |
|---|---|---|
| Oscillations | 1.97 +- 0.20, 9.0 +- 0.4 | 1.19 +- 0.07, 1.16 +- 0.06 |
| Colour and distance | 2.74 +- 0.37, 9.8 +- 0.3 | 1.43 +- 0.11, 1.27 +- 0.05 |
| Both | 2.21 +- 0.15, 9.4 +- 0.2 | 1.27 +- 0.05, 1.23 +- 0.04 |

Gaia's masses are 2.04 (1.96 to 2.13) and 1.21 (1.18 to 1.25). They agree. The companion is a normal star on the main sequence. Its surface gravity follows from the orbit alone, without any assumed mass: log g = 4.39 +- 0.02.

**The giant oscillates.** Its light in TESS shows a hump of power at 81 microhertz (a period of 3.4 hours). It appears in all four sectors, between 79 and 83. For Gaia's masses and my size ratio I expected 82 before I looked.

## Controls

- **Neighbour stars.** Sector 80 has problems with stray light in some fields. I measured five bright stars within 2 degrees in the same way. During the transit they change by less than 0.1%. HD 341496 drops by 1.8% in this simple measure.
- **ASAS at wrong phases.** I moved the model to 200 made-up times. None matched the ASAS data as well as the real time.
- **Without ASAS.** The Gaia and TESS data alone give a period of 263.618 +- 0.008 days, and put the ASAS points inside the eclipse. They leave the companion's light open (0.05 to 0.29), because the one Gaia eclipse point lies on the slope.
- **Without the Gaia brightness.** The velocities and TESS alone give 263.629 +- 0.013 days. They predict the middle of the 2019 eclipse to 0.5 days. The Gaia dip is inside the predicted eclipse.

## Limits

- No survey has covered a whole eclipse of the companion. Its shape is a prediction: about 80 hours long, 47 hours of it flat.
- **ASAS has only a few points in the events, and one does not fit well.** It lies in the middle of the transit of 2008 August 4 and shows 0.001 instead of 0.021 mag. That is 1.7 times the scatter. The star is also close to the bright limit of ASAS. Four of its 207 points are fainter by more than 0.045 mag; two of them are in the eclipses, and two are not near any event.
- The size of the companion depends on its light, and so on the ASAS points. Without them, the size ratio is 0.128 to 0.145.
- The two scales for the masses differ by about 1.8 standard errors. The dust in front of the star is a guess (0.2 +- 0.1 mag).
- The errors in the last row of the mass table are formal. I give slightly larger ones above.

## Next steps

- **Eclipse of the companion: 2027 January 30, middle at 19:30 UT +- 3 hours.** The star is low before dawn then. It should be 0.06 mag fainter in V from January 29 to 31.
- **Transit: 2027 May 11, middle at 07:30 UT +- 1 hour.** The star is well placed. The dip is 2%.
- **Eclipse of the companion: 2027 October 21, middle at 10:30 UT +- 3 hours.**
- One full eclipse with a small telescope, in two colours, would fix the light, the temperature and the size of the companion.
- A spectrum with the companion's lines would give both masses directly. It has about 5% of the light, so this is possible.
