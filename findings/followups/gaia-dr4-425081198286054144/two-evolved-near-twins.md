---
parent: gaia-dr4-425081198286054144
id: two-evolved-near-twins
title: "TESS confirms the 19.35-day pair: both stars have left the main sequence, and they fit near-twins about 3 billion years old"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Nine eclipses in five unused TESS sectors confirm the pair and give 19.34894 days. The orbit is slightly oval. The two radii add up to 0.153 of the orbit, so both stars are swollen. Two near-twins of about 1.4 suns and one age, about 3 billion years, fit all the data."
reproduce:
  command: cd findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins && python3 get.py a 425081198286054144 11.81768867 58.05028551 && python3 tess.py && python3 times.py && python3 orbit.py && python3 fold.py && python3 profile.py && python3 coeval.py && LOOSE=1 python3 coeval.py
  files:
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/get.py
      label: "ZTF and Gaia light curves"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/getall.py
      label: "Finds the public Gaia file for a star"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/tess.py
      label: "TESS brightness changes and eclipse times"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/times.py
      label: "Clock from the TESS times"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/orbit.py
      label: "Fit of both eclipses in seven bands"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/profile.py
      label: "Best fit at each size ratio"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/fold.py
      label: "Makes the plotted points"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/stars_lib.py
      label: "Spectra and filter code"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/coeval.py
      label: "Test against model stars of one age"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/a_ztf.csv
      label: "ZTF light curves"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/a_gaia.csv
      label: "Gaia DR4 light curve"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/tess.csv
      label: "TESS brightness changes"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/folded.csv
      label: "Plotted points"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/orbit.json
      label: "Best fit"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/profile.json
      label: "Fits at each size ratio"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/coeval.json
      label: "Age test"
    - path: findings/followups/gaia-dr4-425081198286054144/code/two-evolved-near-twins/coeval_loose.json
      label: "Age test with larger errors"
  data_inputs: "TESScut full-frame images of sectors 17, 18, 24, 58 and 85; ZTF light curves (IRSA); Gaia DR4 epoch photometry; Gaia DR3, Pan-STARRS and 2MASS magnitudes; Castelli-Kurucz spectra (STScI); filter curves (SVO); MIST v1.2 isochrones"
plot:
  mode: scatter
  x_label: "Days from the middle of the eclipse"
  y_label: "Brightness (1 = no eclipse)"
  series:
    - label: "Main eclipse, TESS"
      color: "#1d4ed8"
      style: line
      points:
        - [-1.29, 0.9973]
        - [-1.23, 1.0084]
        - [-1.17, 0.9931]
        - [-1.11, 1.0004]
        - [-1.05, 1.0015]
        - [-0.99, 0.999]
        - [-0.93, 1.0003]
        - [-0.87, 0.9928]
        - [-0.81, 0.9965]
        - [-0.75, 0.9985]
        - [-0.69, 0.9963]
        - [-0.63, 1.0043]
        - [-0.57, 1.0084]
        - [-0.51, 1.004]
        - [-0.45, 1.0001]
        - [-0.39, 0.9867]
        - [-0.33, 0.9377]
        - [-0.27, 0.8599]
        - [-0.21, 0.7901]
        - [-0.15, 0.7147]
        - [-0.09, 0.6633]
        - [-0.03, 0.6358]
        - [0.03, 0.6357]
        - [0.09, 0.6637]
        - [0.15, 0.7184]
        - [0.21, 0.7992]
        - [0.27, 0.8646]
        - [0.33, 0.9336]
        - [0.39, 0.9795]
        - [0.45, 0.9933]
        - [0.51, 0.9969]
        - [0.57, 0.9922]
        - [0.63, 0.9951]
        - [0.69, 0.9988]
        - [0.75, 0.9988]
        - [0.81, 0.9998]
        - [0.87, 1.0049]
        - [0.93, 1.0021]
        - [0.99, 0.9993]
        - [1.05, 1.0031]
        - [1.11, 0.9936]
        - [1.17, 0.9987]
        - [1.23, 0.9974]
        - [1.29, 1.0]
        - [1.35, 1.0112]
    - label: "Second eclipse, TESS"
      color: "#d97706"
      style: line
      points:
        - [-1.29, 0.9961]
        - [-1.23, 0.9987]
        - [-1.17, 1.0026]
        - [-1.11, 1.0034]
        - [-1.05, 0.998]
        - [-0.99, 1.0]
        - [-0.93, 0.9953]
        - [-0.87, 0.9976]
        - [-0.81, 1.0029]
        - [-0.75, 1.0007]
        - [-0.69, 1.0039]
        - [-0.63, 0.9968]
        - [-0.57, 1.0117]
        - [-0.51, 1.0022]
        - [-0.45, 1.0034]
        - [-0.39, 0.9917]
        - [-0.33, 0.9691]
        - [-0.27, 0.9343]
        - [-0.21, 0.8827]
        - [-0.15, 0.8448]
        - [-0.09, 0.811]
        - [-0.03, 0.7876]
        - [0.03, 0.7841]
        - [0.09, 0.8227]
        - [0.15, 0.8487]
        - [0.21, 0.886]
        - [0.27, 0.9164]
        - [0.33, 0.966]
        - [0.39, 0.9925]
        - [0.45, 1.0088]
        - [0.51, 1.003]
        - [0.57, 1.0034]
        - [0.63, 1.0025]
        - [0.69, 1.008]
        - [0.75, 0.9978]
        - [0.81, 0.9917]
        - [0.87, 0.9988]
        - [0.93, 1.0008]
        - [0.99, 0.997]
        - [1.05, 1.0038]
        - [1.11, 0.9944]
        - [1.17, 1.0008]
        - [1.23, 0.9968]
        - [1.29, 1.001]
        - [1.35, 1.0005]
evidence:
  - label: "New data"
    value: "five TESS sectors (17, 18, 24, 58, 85): five main and four second eclipses"
  - label: "Period"
    value: "19.34894 +/- 0.00004 d, main eclipse at HJD 2458740.8771 +/- 0.0024"
  - label: "Second eclipse"
    value: "at 0.5120 +/- 0.0002 of the cycle, 5.6 hours after the half-way point"
  - label: "Sizes"
    value: "the two radii add up to 0.153 +/- 0.002 of the orbit; size ratio 0.8 to 1.65 (95%)"
  - label: "Two normal stars of one age"
    value: "fit: misfit 21.8, against 18.5 when any two ages are allowed (solar metals)"
  - label: "Model stars"
    value: "about 1.40 and 1.43 solar masses, 2.7 and 3.8 solar radii"
---

The entry found this pair in ZTF. It listed five TESS sectors that it had not used, and gave no sizes. I measured all five sectors and fitted them together with ZTF and Gaia.

## Findings

**The pair and its period are confirmed.** TESS caught nine complete eclipses, each near the time the entry predicts.

| Eclipse | Middle (BTJD) |
|---|---|
| Main | 1779.575, 1798.925, 1973.061, 2901.816, 3617.723 |
| Second | 1770.125, 1808.845, 1963.614, 2892.374 |

Every main eclipse is 38% to 43% deep and every second one 22% to 26%. The alternation holds in every sector that shows both, so 19.35 days is the full period.

**A better clock.** Main eclipses fall at HJD 2458740.8771 + 19.34894 E, with errors of 0.0024 d and 0.00004 d. The nine times fit it with a misfit of 9.4 for 6 degrees of freedom. The entry's clock was one hour late in 2019 and about right in 2024.

**The orbit is slightly oval.** The second eclipse comes at 0.5120 +/- 0.0002 of the cycle. That is 5.6 hours after the half-way point, so the orbit is not exactly circular: e cos(omega) = 0.019. The entry had about 0.02 from ZTF.

**Both stars are swollen.** The two radii add up to 0.153 +/- 0.002 of the orbit size. For a total mass of 2.8 suns that is 6.6 solar radii. Two main-sequence stars of that mass would add up to about 3 to 3.5.

The eclipses are partial, so they do not fix the ratio of the two sizes well. The cooler star has 0.8 to 1.65 times the radius of the hotter one (95%), with a best value near 1.3.

**Two normal stars of one age explain everything.** I compared the binary with pairs from the MIST star models. The test used the sizes, each star's share of the light in six bands, the total colours and Gaia's parallax. The amount and type of dust were free. Values for solar metals:

| | Star hidden in the main eclipse | Other star |
|---|---|---|
| Mass (suns) | 1.40 +/- 0.09 | 1.43 +/- 0.08 |
| Radius (suns) | 2.7 +/- 0.2 | 3.8 +/- 0.1 |
| Temperature | 5,850 +/- 130 K | 4,990 +/- 70 K |

- The age is about 3 billion years and the distance about 3.85 kpc. Other metal contents from -0.5 to +0.25 move the masses between 1.24 and 1.53.
- The misfit is 21.8. Dropping the rule of equal ages lowers it only to 18.5. So nothing calls for an unusual history.
- The masses must be within a few percent of each other (1% to 2% in the best models). Stars cross this stage quickly, so two stars seen in it together must have started almost equal.

The hotter star is just leaving the main sequence behind. The cooler one is slightly heavier and further on, at the foot of the giant branch. This agrees with the entry's description of a subgiant, and shows that its partner is evolved too.

## Limits

- **No velocities exist, so no mass is measured.** The masses, radii in suns and age come from models. Only the clock, the oval shape and the sizes relative to the orbit are measured directly.
- The errors in the table cover one metal content and one set of star models.
- The parallax was part of the age test, so the distance is not an independent check.
- The published magnitudes from different surveys disagree by up to 0.2 mag for this star, perhaps from spots or from eclipses inside the averages. I allowed 0.07 mag for each. With 0.12 mag and larger errors on the light shares, the answers stay the same within their errors.
- The star is in a crowded field and TESS pixels are large. I used only changes in brightness at the star's position, and let the depth scale vary in each sector. The ZTF and Gaia depths set the true scale.

## Next steps

This is a useful pair to weigh. Two stars of one age, caught at different points of a short stage, test star models well. Each star should move at about 56 km/s, so the lines should separate clearly. The best time is about 5 days from any eclipse. Dates in UTC, good to about 0.2 hours:

| Main eclipse | Second eclipse |
|---|---|
| 2027-01-05 12:44 | 2027-01-15 10:30 |
| 2027-01-24 21:06 | 2027-02-03 18:52 |
| 2027-02-13 05:29 | 2027-02-23 03:15 |
| 2027-03-04 13:51 | 2027-03-14 11:37 |
