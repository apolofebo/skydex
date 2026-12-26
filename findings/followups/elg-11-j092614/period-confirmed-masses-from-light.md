---
parent: elg-11-j092614
id: period-confirmed-masses-from-light
title: "The 40.98-day period holds and the orbit is even more stretched (0.687), but the Gaia velocities do not support it"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "All seven TESS sectors, ZTF and Gaia brightness confirm the 40.98-day pair. A joint fit gives an eccentricity of 0.687, not 0.673 or 0.644. The size and brightness of the stars give about 0.69 suns each. The Gaia velocities are no support: all 51 visits are flagged invalid."
reproduce:
  command: cd findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light && python3 tess.py && python3 get.py e 1121130435856384512 141.561936 73.539783 && python3 getall.py && mv targets_rv.csv rv.csv && python3 times.py && python3 shape.py && python3 final.py && python3 size.py
  files:
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/tess.py
      label: "Light curves from the full-frame images"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/get.py
      label: "ZTF and Gaia light curves"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/getall.py
      label: "Gaia visit velocities (reads targets.csv)"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/times.py
      label: "Eclipse times, missing-eclipse test, period search"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/shape.py
      label: "Fit of both eclipse shapes"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/final.py
      label: "Eclipse lengths, entry eccentricities, star models, dates"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/size.py
      label: "Radius from colours, brightness and parallax"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/stars_lib.py
      label: "Spectra and filter code"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/targets.csv
      label: "Star list for getall.py"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/e_ztf.csv
      label: "ZTF light curves"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/e_gaia.csv
      label: "Gaia DR4 light curve"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/folded.csv
      label: "Plotted points"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/times.json
      label: "Times and period search"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/shape.json
      label: "Shape fit numbers"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/final.json
      label: "Lengths, models and dates"
    - path: findings/followups/elg-11-j092614/code/period-confirmed-masses-from-light/size.json
      label: "Radius from light"
  data_inputs: "TESScut full-frame images of sectors 14, 20, 40, 47, 53, 60 and 74; ZTF light curves (IRSA); Gaia DR4 visit velocities and epoch photometry; Gaia DR3, Pan-STARRS and 2MASS magnitudes; Castelli-Kurucz spectra (STScI); MIST v1.2 isochrones"
plot:
  mode: scatter
  x_label: "Hours from the middle of the eclipse"
  y_label: "Brightness (1 = no eclipse)"
  series:
    - label: "Short eclipse, sector 40"
      color: "#1d4ed8"
      style: points
      points:
        - [-4.23, 1.001]
        - [-4.06, 1.009]
        - [-3.89, 1.004]
        - [-3.73, 0.996]
        - [-3.56, 1.001]
        - [-3.39, 0.998]
        - [-3.23, 0.99]
        - [-3.06, 0.998]
        - [-2.89, 1.002]
        - [-2.73, 1.004]
        - [-2.56, 0.995]
        - [-2.39, 1.004]
        - [-2.23, 0.999]
        - [-2.06, 1.007]
        - [-1.89, 0.998]
        - [-1.73, 0.99]
        - [-1.56, 0.967]
        - [-1.39, 0.951]
        - [-1.23, 0.909]
        - [-1.06, 0.86]
        - [-0.89, 0.818]
        - [-0.73, 0.753]
        - [-0.56, 0.689]
        - [-0.39, 0.62]
        - [-0.23, 0.562]
        - [-0.06, 0.511]
        - [0.11, 0.546]
        - [0.27, 0.583]
        - [0.44, 0.642]
        - [0.61, 0.703]
        - [0.77, 0.786]
        - [0.94, 0.824]
        - [1.11, 0.882]
        - [1.27, 0.93]
        - [1.44, 0.969]
        - [1.61, 0.973]
        - [1.77, 1.008]
        - [1.94, 1.005]
        - [2.11, 0.996]
        - [2.27, 0.99]
        - [2.44, 1.0]
        - [2.61, 0.999]
        - [2.77, 1.005]
        - [2.94, 1.006]
        - [3.11, 0.999]
        - [3.27, 1.006]
        - [3.44, 1.006]
        - [3.61, 1.005]
        - [3.77, 0.992]
        - [3.94, 1.008]
        - [4.11, 0.99]
        - [4.27, 0.996]
    - label: "Short eclipse, sector 14"
      color: "#0f766e"
      style: points
      points:
        - [-3.96, 1.004]
        - [-3.46, 1.0]
        - [-2.96, 1.0]
        - [-2.46, 0.998]
        - [-1.96, 0.993]
        - [-1.46, 0.966]
        - [-0.96, 0.824]
        - [-0.46, 0.66]
        - [0.04, 0.532]
        - [0.54, 0.689]
        - [1.04, 0.852]
        - [1.54, 0.972]
        - [2.04, 0.998]
        - [2.54, 0.996]
        - [3.04, 1.001]
        - [3.54, 1.003]
        - [4.04, 1.006]
    - label: "Long eclipse, sector 60"
      color: "#d97706"
      style: points
      points:
        - [-7.88, 1.006]
        - [-7.71, 0.997]
        - [-7.54, 0.994]
        - [-7.38, 0.99]
        - [-7.21, 1.007]
        - [-7.04, 1.012]
        - [-6.88, 1.003]
        - [-6.71, 0.999]
        - [-6.54, 0.989]
        - [-6.38, 1.002]
        - [-6.21, 1.022]
        - [-6.04, 0.99]
        - [-5.88, 1.008]
        - [-5.71, 0.993]
        - [-5.54, 1.001]
        - [-5.38, 0.991]
        - [-5.21, 0.988]
        - [-5.04, 0.955]
        - [-4.88, 0.958]
        - [-4.71, 0.944]
        - [-4.54, 0.94]
        - [-4.38, 0.905]
        - [-4.21, 0.911]
        - [-4.04, 0.901]
        - [-3.88, 0.875]
        - [-3.71, 0.85]
        - [-3.54, 0.844]
        - [-3.38, 0.84]
        - [-3.21, 0.794]
        - [-3.04, 0.811]
        - [-2.88, 0.785]
        - [-2.71, 0.773]
        - [-2.54, 0.744]
        - [-2.38, 0.745]
        - [-2.21, 0.701]
        - [-2.04, 0.701]
        - [-1.88, 0.678]
        - [-1.71, 0.673]
        - [-1.54, 0.642]
        - [-1.38, 0.618]
        - [-1.21, 0.595]
        - [-1.04, 0.573]
        - [-0.88, 0.551]
        - [-0.71, 0.555]
        - [-0.55, 0.529]
        - [-0.38, 0.526]
        - [-0.21, 0.52]
        - [-0.04, 0.513]
        - [0.12, 0.508]
        - [0.29, 0.534]
        - [0.46, 0.528]
        - [0.62, 0.55]
        - [0.79, 0.553]
        - [0.95, 0.567]
        - [1.12, 0.599]
        - [1.29, 0.599]
        - [1.46, 0.622]
        - [1.62, 0.621]
        - [1.79, 0.683]
        - [1.96, 0.694]
        - [2.12, 0.709]
        - [2.29, 0.716]
        - [2.46, 0.743]
        - [2.62, 0.749]
        - [2.79, 0.782]
        - [2.96, 0.799]
        - [3.12, 0.834]
        - [3.29, 0.83]
        - [3.46, 0.841]
        - [3.62, 0.838]
        - [3.79, 0.863]
        - [3.96, 0.862]
        - [4.12, 0.893]
        - [4.29, 0.921]
        - [4.46, 0.931]
        - [4.62, 0.95]
        - [4.79, 0.964]
        - [4.96, 0.955]
        - [5.12, 0.957]
        - [5.29, 0.984]
        - [5.46, 0.987]
        - [5.62, 1.001]
        - [5.79, 0.987]
        - [5.96, 0.981]
        - [6.12, 0.999]
        - [6.29, 0.999]
        - [6.46, 1.003]
        - [6.62, 1.0]
        - [6.79, 0.996]
        - [6.96, 0.989]
        - [7.12, 0.99]
        - [7.29, 0.995]
        - [7.46, 0.986]
        - [7.62, 1.001]
        - [7.79, 1.01]
evidence:
  - label: "Period"
    value: "40.98265 +/- 0.00007 d; every period from 3 to 400 d searched, no other fits"
  - label: "Eccentricity"
    value: "0.687 +/- 0.002 (entry: 0.673 and 0.644)"
  - label: "Sizes"
    value: "radii add up to 0.0240 +/- 0.0001 of the orbit; ratio 0.97"
  - label: "Radius from starlight"
    value: "0.67 +/- 0.01 suns; the eclipses need 0.68 for 0.71 suns of mass"
  - label: "Mass without velocities"
    value: "about 0.69 +/- 0.05 suns each"
  - label: "Gaia velocities"
    value: "0 of 51 visits valid; 23 of 46 values beyond 100 km/s"
---

A sister entry, ELG-13, had the wrong period because some TESS sectors were left out. So I checked this one the same way. TESS has only seven sectors here and the entry used all of them. I measured them again from the raw images and added ZTF, Gaia and the star's own light.

## Findings

**The period is right.** TESS shows two short eclipses and three long ones.

| Eclipse | Middle (BTJD) |
|---|---|
| Short | 1707.2769, 2403.9815 |
| Long | 2412.1529, 2944.9280, 3313.78 (only the first half seen) |

- The four complete ones fit one clock to within a minute: 40.98265 +/- 0.00007 days.
- Every predicted eclipse that TESS covers is there. None is missing.
- I tried every period from 3 to 400 days. The only others that fit the times are 40.98 divided by a whole number. The best of those, 20.49 days, predicts 12 eclipses that are missing.
- ZTF and Gaia took about 1,500 more brightness points. All the dips deeper than 15% fall inside the predicted eclipses.

**The orbit is a little more stretched than stated.** The entry gives an eccentricity of 0.673 in one place and 0.644 in another. I fitted the shapes and times of both kinds of eclipse together.

| Eccentricity | Misfit (350 points) |
|---|---|
| 0.644 (entry) | 845 |
| 0.673 (entry) | 440 |
| 0.687 +/- 0.002 (this fit) | 375 |

The long eclipse lasts 12.1 hours from first to last contact and the short one 3.5 hours. The entry's 10.25 and 3.17 hours leave out the shallow ends.

**There is no long flat floor.** The entry reports a flat floor of 1.0 to 1.5 hours in the long eclipse. In 15-minute steps in sector 60, the light falls to 51.4% at the middle. It is already at 54.3% 40 minutes earlier and 54.6% 40 minutes later. The fit allows at most about 14 minutes with one star fully inside the other. The stars are simply almost equal in size (ratio 0.97) and pass almost exactly in front of each other (tilt 89.98 degrees).

**The masses can be found without velocities.** The eclipses fix the radii as a share of the orbit. The starlight and Gaia's distance fix the radius in suns. Together they give the size of the orbit, and so the mass.

| Step | Result |
|---|---|
| Temperature from 14 brightness bands | 4,650 K |
| Average radius from the light | 0.67 +/- 0.01 suns |
| Radii / orbit size, from the eclipses | 0.0240 (sum) |
| Mass of each star | 0.69 +/- 0.05 suns |

Normal model stars that satisfy the eclipses have 0.68 to 0.75 suns of mass and 0.66 to 0.69 suns of radius at solar metals, for ages of 1 to 10 billion years. So these are ordinary K dwarfs, as the entry says. There is no sign that they are swollen by more than a few percent.

**The Gaia velocities are not evidence.** The entry says that Gaia's velocity scatter of 6.22 km/s matches the predicted orbit. The single visits are now public. All 51 are flagged as invalid. Of the 46 with a value, 23 lie beyond 100 km/s, and they run from -870 to +960 km/s. This pair can reach only some tens of km/s. The star is very faint for that instrument, so wild errors dominate and the scatter cannot be read as orbital motion. About half of the values are sane, and with comparison stars such visits can sometimes be used together. I did not try that here: the two stars are almost equal, so their lines blend and the average would hardly move. The finding does not need the velocities.

## Limits

- Scattered light raises the depth of the sector 40 long eclipse to 57%, and it spoils the sector 74 one. I let the depth scale of sectors 14 and 40 vary, and used sector 74 only for a rough time.
- The error on the eccentricity is formal. It assumes the same edge darkening for both stars and almost no third light. The two eclipse depths add up to about 99% of the light, which leaves little room for a third star.
- The mass uses the third power of the radius, so a 2% error in radius becomes 6% in mass. The 0.05 covers three metal contents, but not faults in the model spectra.
- Real velocities are still missing.

## Next steps

I suggest removing the velocity claim and the flat floor from the entry, and using one eccentricity. Spectra on a larger telescope would test the masses above. Each star's speed should span about 96 km/s in all, with the fastest change near the short eclipse. Coming eclipses (UTC, good to about 0.2 hours):

| Short eclipse | Long eclipse |
|---|---|
| 2027-01-06 15:09 | 2027-01-14 19:16 |
| 2027-02-16 14:44 | 2027-02-24 18:51 |
| 2027-03-29 14:19 | 2027-04-06 18:26 |
| 2027-05-09 13:54 | 2027-05-17 18:01 |
