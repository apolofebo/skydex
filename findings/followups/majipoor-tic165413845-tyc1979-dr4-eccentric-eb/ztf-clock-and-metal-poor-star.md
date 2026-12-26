---
parent: majipoor-tic165413845-tyc1979-dr4-eccentric-eb
id: ztf-clock-and-metal-poor-star
title: "Confirmed with ZTF eclipses back to 2018; the bright star is metal-poor, so the red dwarf is lighter: about 0.22 solar masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "ZTF caught this star in eclipse in 2018-2023, which makes the period six times sharper: 16.6546 +/- 0.0001 d. Three LAMOST spectra show that the bright star has about an eighth of the metals of the Sun. That lowers the red dwarf from 0.25 to about 0.22 solar masses."
reproduce:
  command: cd findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star && python3 get.py && python3 phot.py && python3 ephem.py && python3 joint.py && python3 final.py
  files:
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/get.py
      label: "Gaia velocities and orbit, TESS light curve"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/phot.py
      label: "Gaia and ZTF photometry"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/ephem.py
      label: "Eclipse clock from TESS and ZTF, with control clocks"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/joint.py
      label: "Joint fit of eclipses, velocities and clock"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/final.py
      label: "LAMOST velocity check, durations, future dates"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/getall.py
      label: "Reader for the public Gaia files"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/nss.csv
      label: "Gaia DR4 orbit"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/lamost.csv
      label: "LAMOST DR5 values (VizieR V/164)"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/ztf_raw.csv
      label: "ZTF measurements"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/ztf_eclipse_points.csv
      label: "ZTF points near the eclipse"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/gaia_epoch.csv
      label: "Gaia DR4 visit brightness"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/chain.csv
      label: "Samples of the joint fit"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/eclipse_points.csv
      label: "Plotted points and model"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/ephem.json
      label: "Clock numbers"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/joint.json
      label: "Joint fit numbers"
    - path: findings/followups/majipoor-tic165413845-tyc1979-dr4-eccentric-eb/code/ztf-clock-and-metal-poor-star/final.json
      label: "Check, duration and date numbers"
  data_inputs: "TESS QLP light curve of sector 48 (MAST); ZTF light curves in g and i (IRSA); Gaia DR4 visit velocities, epoch photometry and two-body orbit; LAMOST DR5 (VizieR)"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Brightness (%)"
  series:
    - label: "TESS, two eclipses (2022)"
      color: "#1d4ed8"
      style: points
      points:
        - [-2.85, 99.73]
        - [-2.81, 100.17]
        - [-2.69, 100.02]
        - [-2.64, 100.05]
        - [-2.52, 100.12]
        - [-2.48, 100.12]
        - [-2.35, 100.03]
        - [-2.31, 99.94]
        - [-2.19, 99.9]
        - [-2.14, 99.99]
        - [-2.02, 99.97]
        - [-1.98, 100.02]
        - [-1.85, 100.16]
        - [-1.81, 100.17]
        - [-1.69, 99.85]
        - [-1.64, 99.88]
        - [-1.52, 99.5]
        - [-1.48, 99.44]
        - [-1.35, 98.32]
        - [-1.31, 98.06]
        - [-1.19, 96.6]
        - [-1.14, 96.53]
        - [-1.02, 94.78]
        - [-0.98, 94.49]
        - [-0.85, 93.37]
        - [-0.81, 93.13]
        - [-0.69, 92.41]
        - [-0.64, 92.43]
        - [-0.52, 92.25]
        - [-0.48, 92.31]
        - [-0.35, 91.95]
        - [-0.31, 92.07]
        - [-0.18, 91.83]
        - [-0.14, 91.65]
        - [-0.02, 91.8]
        - [0.02, 91.55]
        - [0.15, 91.72]
        - [0.19, 91.89]
        - [0.32, 91.79]
        - [0.36, 92.06]
        - [0.48, 92.19]
        - [0.52, 92.02]
        - [0.65, 92.33]
        - [0.69, 92.58]
        - [0.81, 92.99]
        - [0.86, 93.4]
        - [0.98, 94.38]
        - [1.02, 94.89]
        - [1.15, 96.17]
        - [1.19, 96.61]
        - [1.31, 97.99]
        - [1.36, 98.34]
        - [1.48, 99.13]
        - [1.52, 99.86]
        - [1.65, 99.85]
        - [1.69, 100.22]
        - [1.81, 100.18]
        - [1.86, 99.95]
        - [1.98, 99.91]
        - [2.02, 99.97]
        - [2.15, 100.0]
        - [2.19, 99.93]
        - [2.31, 100.0]
        - [2.36, 100.13]
        - [2.48, 99.99]
        - [2.52, 99.92]
        - [2.65, 99.87]
        - [2.69, 99.92]
        - [2.81, 99.91]
        - [2.86, 100.03]
    - label: "ZTF, 2018-2023"
      color: "#b91c1c"
      style: points
      points:
        - [-0.94, 93.47]
        - [-0.85, 93.32]
        - [-0.81, 93.17]
        - [-0.77, 93.81]
        - [-0.44, 92.47]
        - [-0.35, 92.12]
        - [0.12, 91.68]
        - [0.89, 93.02]
        - [1.6, 100.39]
        - [1.63, 101.01]
    - label: "Model fitted to TESS"
      color: "#6b7280"
      style: line
      points:
        - [-2.8, 100.0]
        - [-2.7, 100.0]
        - [-2.6, 100.0]
        - [-2.5, 100.0]
        - [-2.4, 100.0]
        - [-2.3, 100.0]
        - [-2.2, 100.0]
        - [-2.1, 100.0]
        - [-2.0, 100.0]
        - [-1.9, 100.0]
        - [-1.8, 100.0]
        - [-1.7, 100.0]
        - [-1.6, 99.88]
        - [-1.5, 99.49]
        - [-1.4, 98.79]
        - [-1.3, 97.9]
        - [-1.2, 96.88]
        - [-1.1, 95.8]
        - [-1.0, 94.72]
        - [-0.9, 93.73]
        - [-0.8, 93.0]
        - [-0.7, 92.57]
        - [-0.6, 92.31]
        - [-0.5, 92.13]
        - [-0.4, 91.99]
        - [-0.3, 91.89]
        - [-0.2, 91.83]
        - [-0.1, 91.79]
        - [0.0, 91.77]
        - [0.1, 91.78]
        - [0.2, 91.82]
        - [0.3, 91.89]
        - [0.4, 91.98]
        - [0.5, 92.11]
        - [0.6, 92.29]
        - [0.7, 92.54]
        - [0.8, 92.94]
        - [0.9, 93.65]
        - [1.0, 94.61]
        - [1.1, 95.69]
        - [1.2, 96.78]
        - [1.3, 97.81]
        - [1.4, 98.71]
        - [1.5, 99.43]
        - [1.6, 99.86]
        - [1.7, 100.0]
        - [1.8, 100.0]
        - [1.9, 100.0]
        - [2.0, 100.0]
        - [2.1, 100.0]
        - [2.2, 100.0]
        - [2.3, 100.0]
        - [2.4, 100.0]
        - [2.5, 100.0]
        - [2.6, 100.0]
        - [2.7, 100.0]
        - [2.8, 100.0]
evidence:
  - label: "New data"
    value: "ZTF brightness 2018-2025, LAMOST spectra, 35 single Gaia velocities; the TESS sector is the one in the entry"
  - label: "Period"
    value: "16.6546 +/- 0.0001 d (entry: 16.6542 +/- 0.0007)"
  - label: "Strength of the eclipses in ZTF"
    value: "167 (chi-square gain); 300 control clocks give at most 2"
  - label: "Iron in the bright star (LAMOST)"
    value: "[Fe/H] = -0.89 to -0.94 in three spectra"
  - label: "Red dwarf"
    value: "0.22 +/- 0.015 solar masses and 0.243 +/- 0.011 solar radii for a metal-poor star of 0.85"
  - label: "Surface gravity of the red dwarf"
    value: "log g = 5.01 +/- 0.04, needs no model of the bright star"
---

The entry rests on two eclipses in one TESS sector and on Gaia's orbit. I checked it with three other sources and refitted everything together.

## Findings

**The eclipses are real and go back to 2018.** ZTF has 1,086 good measurements of this star (2018-2025). Eight of them, on five dates, fall inside an eclipse, and all eight are 6-8% faint, as the TESS shape predicts.

| Test | Result |
|---|---|
| Best period, with the clock started from TESS | 16.6546 +/- 0.0001 d |
| Strength of the signal | 167 |
| Same search with the clock started at 300 random moments | at most 2 |
| Next best periods (16.6552 and 16.6540 d) | 133 and 131 |

The entry's period is right within its error. For eclipses in early 2027 the error of the forecast drops from about 1.9 hours to 0.3 hours. Gaia's 74 brightness visits all missed the eclipses.

**The bright star is metal-poor.** The entry treats it as an ordinary star like the Sun, with 1.02 +/- 0.13 solar masses. LAMOST took three spectra of it, in 2013, 2015 and 2016. All three give [Fe/H] close to -0.9, about an eighth of the Sun's iron. Gaia's own spectra agree (metals -0.77, range -1.22 to -0.52). An old, metal-poor star of this colour and brightness has roughly 0.80-0.90 solar masses.

**That makes the red dwarf lighter and slightly smaller.**

| Quantity | Entry | Bright star of 1.02 +/- 0.06 | Metal-poor, 0.85 +/- 0.05 |
|---|---|---|---|
| Red dwarf, mass (Suns) | 0.253 +/- 0.025 | 0.247 +/- 0.014 | 0.220 +/- 0.012 |
| Red dwarf, radius (Suns) | 0.265 +/- 0.015 | 0.257 +/- 0.011 | 0.243 +/- 0.010 |
| Bright star, radius (Suns) | 0.928 | 0.955 +/- 0.040 | 0.903 +/- 0.037 |

I prefer the last column. The radius of the bright star is then close to Gaia's 0.92, which my fit did not use.

One number does not depend on the bright star's mass. The surface gravity of the red dwarf follows from the velocities and the eclipse shape alone: log g = 5.01 +/- 0.04. That is normal for a red dwarf of 0.2-0.25 solar masses.

**The orbit is confirmed.** The single Gaia velocities, the clock and the eclipse shape together give an eccentricity of 0.506 +/- 0.019 and a tilt of 88.6 +/- 0.2 degrees. Gaia gave 0.524 +/- 0.031 and 85 +/- 9.

**Two corrections to the eclipse itself.**

- It lasts 3.26 +/- 0.02 hours from first to last contact, not 2.50.
- It is total, for 1.59 +/- 0.05 hours, but its floor is rounded and not flat. The bright star's disc is dimmer towards its edge, so the depth keeps changing.

**The second eclipse was missed by bad luck.** My orbit puts it 0.233 +/- 0.012 of a cycle after the first. In sector 48 that is 2622.0 +/- 0.2 (BTJD), and TESS was not observing from 2621.6 to 2623.4. The entry said the same from Gaia's orbit alone.

## Limits

- The mass of 0.85 is my estimate from the star's metals, colour and brightness. It is not a fit to stellar models. The red dwarf's mass changes by about 0.016 for each 0.1 in the bright star's mass.
- The bright star's distance and colour come from Gaia, with no dust correction.
- ZTF is close to its bright limit for this star. I used only g and i, and errors taken from the star's own scatter.
- LAMOST also gives velocities, with errors of about 5 km/s. After a constant shift of -10 km/s they follow the orbit, with leftovers of -4, +5 and 0. A shift of about -5 is usual for LAMOST. This is only a weak check.
- The TESS data and the Gaia orbit are those of the entry.

## Next steps

Few metal-poor red dwarfs have a measured mass and radius, so this pair is worth a proper study. A detailed spectrum would fix the bright star's mass. Useful eclipses, good to 0.3 hours (UTC):

| First eclipse (8% deep) | Second eclipse, not yet seen (+/- 5 hours) |
|---|---|
| 2027-01-11 07:49 | 2027-01-15 04:50 |
| 2027-01-27 23:31 | 2027-01-31 20:32 |
| 2027-02-13 15:14 | 2027-02-17 12:15 |
| 2027-03-02 06:56 | 2027-03-06 03:57 |

I suggest adding the metal content to the entry and lowering the masses.
