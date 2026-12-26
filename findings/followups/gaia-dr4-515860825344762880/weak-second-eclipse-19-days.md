---
parent: gaia-dr4-515860825344762880
id: weak-second-eclipse-19-days
title: "A weak second eclipse at mid-cycle in TESS and ZTF favours the 19.234-day period over 38.468 days"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Six TESS sectors and ZTF r light both show a shallow dip half-way between the deep eclipses, 17% and 9% as deep. Together it reaches 4.1 sigma, against 2.7 for the best of 73 control phases. That favours 19.234 days with a cooler second star, not 38.468 days with twins."
reproduce:
  command: cd findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days && python3 get.py && python3 ztffit.py && python3 tess.py && python3 decide.py && python3 half.py && python3 confirm.py
  files:
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/get.py
      label: "ZTF and Gaia light curves"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/getall.py
      label: "Finds the public Gaia file for a star"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/tess.py
      label: "TESS light curves from difference images"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/ztffit.py
      label: "Period, and odd against even eclipses in ZTF"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/decide.py
      label: "Odd against even eclipses in TESS"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/half.py
      label: "Dip depth at mid-cycle and at control phases"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/confirm.py
      label: "Combined score, split tests, temperature and size estimates"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/ztf.csv
      label: "ZTF light curves"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/gaia_epoch.csv
      label: "Gaia DR4 light curve"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/tess_dips.csv
      label: "TESS brightness near the deep eclipses"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/half.csv
      label: "Dip depth at each phase"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/ztffit.json
      label: "ZTF fit numbers"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/decide.json
      label: "TESS eclipse numbers"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/half.json
      label: "Control numbers"
    - path: findings/followups/gaia-dr4-515860825344762880/code/weak-second-eclipse-19-days/confirm.json
      label: "Combined numbers"
  data_inputs: "TESScut full-frame images of sectors 18, 19, 58, 59, 85 and 86; ZTF light curves (IRSA); Gaia DR4 epoch photometry; Gaia DR3 positions"
plot:
  mode: scatter
  x_label: "Phase of the 19.234-day cycle"
  y_label: "Dip depth (fraction of the main eclipse)"
  series:
    - label: "TESS"
      color: "#1d4ed8"
      style: points
      points:
        - [0.08, 0.058]
        - [0.1, -0.076]
        - [0.12, -0.044]
        - [0.14, 0.022]
        - [0.16, -0.004]
        - [0.18, -0.024]
        - [0.2, 0.069]
        - [0.22, 0.038]
        - [0.24, 0.038]
        - [0.26, -0.033]
        - [0.28, -0.074]
        - [0.3, 0.017]
        - [0.32, -0.021]
        - [0.34, -0.035]
        - [0.36, 0.075]
        - [0.38, 0.025]
        - [0.4, 0.074]
        - [0.42, -0.099]
        - [0.44, -0.105]
        - [0.46, 0.011]
        - [0.48, -0.008]
        - [0.5, 0.171]
        - [0.52, 0.179]
        - [0.54, 0.009]
        - [0.56, -0.077]
        - [0.58, -0.084]
        - [0.6, 0.033]
        - [0.62, -0.018]
        - [0.64, -0.095]
        - [0.66, -0.027]
        - [0.68, 0.025]
        - [0.7, 0.058]
        - [0.72, 0.119]
        - [0.74, 0.074]
        - [0.76, -0.015]
        - [0.78, -0.102]
        - [0.8, -0.14]
        - [0.82, 0.017]
        - [0.84, 0.076]
        - [0.86, 0.063]
        - [0.88, 0.085]
        - [0.9, -0.016]
        - [0.92, -0.047]
    - label: "ZTF r"
      color: "#b91c1c"
      style: points
      points:
        - [0.08, 0.003]
        - [0.1, 0.016]
        - [0.12, -0.035]
        - [0.14, 0.022]
        - [0.16, 0.02]
        - [0.18, 0.016]
        - [0.2, -0.007]
        - [0.22, -0.012]
        - [0.24, 0.005]
        - [0.26, -0.024]
        - [0.28, 0.019]
        - [0.3, 0.031]
        - [0.32, -0.017]
        - [0.34, -0.02]
        - [0.36, 0.034]
        - [0.38, 0.022]
        - [0.4, -0.039]
        - [0.42, -0.036]
        - [0.44, -0.042]
        - [0.46, -0.072]
        - [0.48, 0.001]
        - [0.5, 0.091]
        - [0.52, 0.066]
        - [0.54, 0.009]
        - [0.56, 0.004]
        - [0.58, -0.051]
        - [0.6, 0.006]
        - [0.62, -0.014]
        - [0.64, -0.002]
        - [0.66, -0.034]
        - [0.68, -0.013]
        - [0.7, 0.044]
        - [0.72, 0.013]
        - [0.74, 0.035]
        - [0.76, 0.088]
        - [0.78, -0.033]
        - [0.8, -0.036]
        - [0.82, -0.067]
        - [0.84, 0.046]
        - [0.86, 0.041]
        - [0.88, 0.001]
        - [0.9, 0.012]
        - [0.92, -0.021]
evidence:
  - label: "New data"
    value: "six TESS sectors (18, 19, 58, 59, 85, 86), with six deep eclipses"
  - label: "Mid-cycle dip, TESS"
    value: "17% +/- 6% of the main eclipse depth, from five passes"
  - label: "Mid-cycle dip, ZTF"
    value: "r: 4.7% +/- 1.6% of the light; g: 1.0% +/- 3.1% (not seen)"
  - label: "Combined"
    value: "4.1 sigma; highest of 73 control phases 2.7 sigma"
  - label: "Period"
    value: "19.23422 +/- 0.00019 d, T0 = HJD 2458652.033 +/- 0.009"
  - label: "Odd and even eclipses"
    value: "equal: depth differs by 4% +/- 9% in TESS"
---

The entry could not choose between two periods. Either the star has one deep eclipse every 19.234 days and a second one too weak to see, or it is a pair of twins with a period of 38.468 days. It asked for better photometry half-way between the deep eclipses. TESS already has it: six sectors that the entry did not use.

## Findings

**There is a weak dip at mid-cycle.** I measured the depth of a dip with the same width as the main eclipse at mid-cycle, and at control phases across the rest of the cycle.

| Data | Depth at mid-cycle | Scatter at control phases |
|---|---|---|
| TESS (share of the main eclipse) | 17% | 6% |
| ZTF r (share of the light) | 4.7% | 1.6% |
| ZTF g (share of the light) | 1.0% | 3.1% |

Neither TESS nor ZTF r is convincing alone, at just under 3 sigma each. But they are separate telescopes, and both dip at the same place. In ZTF r alone, a chance dip at phase 0.76 is almost as deep (4.6%), but TESS shows nothing special there. Added together, the score is 4.1 sigma. The best of 73 control phases reaches 2.7.

- All five TESS passes at mid-cycle show a drop. The sizes are 1.5, 0.5, 1.1, 1.8 and 3.6 electrons per second, with errors of 0.6 to 0.9.
- In ZTF r, the first half of the data gives 5.4% +/- 1.8% and the second half 3.0% +/- 1.9%. The two overlapping ZTF fields give 6.8% +/- 1.7% and 4.4% +/- 2.1%.
- The dip is centred between phase 0.50 and 0.52, so the orbit is close to circular.

**This favours 19.234 days.** With a 38.468-day period the dips would fall half-way between the twin eclipses, at phases 0.25 and 0.75, where a pair of stars has no eclipse. With 19.234 days it is where the second eclipse belongs.

**The deep eclipses are all alike.** That is expected if they are the same eclipse, although exact twins would also do it.

| Odd minus even eclipses | TESS (3 and 3) | ZTF (20 and 21) |
|---|---|---|
| Depth | 4% +/- 9% of the depth | r: -0.09 +/- 0.04 of the light |
| Time | 0.002 +/- 0.020 d | 0.035 +/- 0.030 d |

The ZTF depth difference is not significant. I sorted the eclipses at random into two groups 300 times, and 32% of those sortings gave a difference as large overall.

**The second star is cooler.** For a circular orbit, the ratio of the two depths is the ratio of surface brightness: 0.09 +/- 0.03 in r and 0.17 +/- 0.06 in TESS. A cool star is fainter at bluer colours, which also fits the missing dip in g. If the hotter star is at 5,660 K, as Gaia estimates, the cooler one is near 3,500 to 3,700 K. The light is heavily reddened, so both could be hotter.

**Refined clock.** Deep eclipses fall at HJD 2458652.033 + 19.23422 E, with errors of 0.009 d and 0.00019 d.

## Limits

- The mid-cycle dip is likely, not certain. A score of 4.1 sigma from two noisy light curves needs one clean confirmation.
- **The stars must be large.** The deep eclipse lasts about 0.8 days. On a 19.234-day circular orbit the two radii then add up to at least 4.6 solar radii for a total mass of 1.5 suns, and 6.4 for 4 suns. So at least one star has swollen beyond the main sequence. That is possible, but I have no separate proof of it. The distance is too poorly known to check it from the brightness.
- A spotted variable star lies 14 arcsec away and blends with this one in TESS. I fitted it separately in every image, and the control phases include whatever remains. ZTF separates the two stars.
- Gaia has no visit during the mid-cycle dip, so it cannot help here.
- The ZTF data are the same survey the entry used. TESS is the new part.

## Next steps

One night of r, i or z photometry at mid-cycle, accurate to 1%, would settle the period: the drop should be about 5% in r and more in i or z. Nearby nights are needed for comparison. Dates in UTC, good to about 0.7 hours for the deep eclipses:

| Deep eclipse | Weak eclipse |
|---|---|
| 2026-12-28 00:37 | 2027-01-06 15:26 |
| 2027-01-16 06:14 | 2027-01-25 21:03 |
| 2027-02-04 11:52 | 2027-02-14 02:40 |
| 2027-02-23 17:29 | 2027-03-05 08:17 |

The weak one may come up to 0.4 days later than listed, because its centre is less well known. A few spectra would also decide: the velocities should repeat every 19.234 days, and the stars' masses would show whether one has evolved.
