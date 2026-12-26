---
parent: bd-29-2346-brown-dwarf-mass
id: periastron-seen-in-2016
title: "BD+29 2346: the close passage of 2016 was already observed, and it lowers the brown dwarf's mass to 65 Jupiter masses"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry asks for velocities at the next close passage in 2030. A 2016 thesis already shows 70 velocities through the last one. Read from its plot, they fit the orbit and give 65.1 +- 1.4 Jupiter masses, below every common limit for hydrogen burning."
reproduce:
  command: cd findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016 && python3 digit.py thesis.pdf && python3 alone.py && python3 joint.py && python3 date.py && python3 plot.py
  files:
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/digit.py
      label: "Reads the velocities from the thesis PDF"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/quinn_points.csv
      label: "The 70 velocities against orbital phase"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/quinn_curve.csv
      label: "The curve of the thesis"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/alone.py
      label: "Thesis velocities alone, and against the orbits of the entry"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/joint.py
      label: "Fit of all data, built on the code of the entry"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/joint.json
      label: "Results for seven choices of data"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/date.py
      label: "Check of the dates"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/plot.py
      label: "Checks and plot data"
    - path: findings/followups/bd-29-2346-brown-dwarf-mass/code/periastron-seen-in-2016/plot.json
      label: "Plot data"
  data_inputs: "S. N. Quinn 2016, PhD thesis, Georgia State University, doi:10.57709/8851138, Figure 6.5 (PDF page 115); tables of the parent entry (Gaia DR4 positions, APOGEE, SOPHIE, ELODIE)"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Velocity of the star (km/s, constant part removed)"
  series:
    - label: "Thesis, read from its plot (TRES)"
      color: "#2563eb"
      style: points
      points:
        - [2013.159, -0.272]
        - [2013.1613, -0.234]
        - [2013.1636, -0.262]
        - [2013.2773, -0.322]
        - [2013.2808, -0.316]
        - [2014.1306, -0.459]
        - [2014.1385, -0.489]
        - [2014.209, -0.46]
        - [2014.241, -0.453]
        - [2014.2796, -0.451]
        - [2014.3092, -0.513]
        - [2014.3934, -0.556]
        - [2014.4093, -0.519]
        - [2014.4389, -0.531]
        - [2014.4662, -0.519]
        - [2014.4776, -0.537]
        - [2014.4912, -0.55]
        - [2014.9451, -0.624]
        - [2014.9531, -0.653]
        - [2014.9884, -0.617]
        - [2015.0077, -0.674]
        - [2015.0293, -0.662]
        - [2015.0726, -0.662]
        - [2015.0862, -0.724]
        - [2015.0999, -0.676]
        - [2015.1237, -0.718]
        - [2015.167, -0.677]
        - [2015.1727, -0.719]
        - [2015.1977, -0.715]
        - [2015.2056, -0.713]
        - [2015.2455, -0.766]
        - [2015.2489, -0.733]
        - [2015.2705, -0.783]
        - [2015.2762, -0.725]
        - [2015.2808, -0.732]
        - [2015.3217, -0.771]
        - [2015.3274, -0.753]
        - [2015.3512, -0.766]
        - [2015.3649, -0.755]
        - [2015.4025, -0.764]
        - [2015.4161, -0.777]
        - [2015.4491, -0.768]
        - [2015.4844, -0.773]
        - [2015.506, -0.817]
        - [2015.5197, -0.779]
        - [2015.5743, -0.826]
        - [2015.5982, -0.837]
        - [2015.9929, -0.122]
        - [2016.0089, 0.047]
        - [2016.0441, 0.676]
        - [2016.0475, 0.734]
        - [2016.0657, 1.157]
        - [2016.1089, 1.945]
        - [2016.1203, 2.01]
        - [2016.126, 2.124]
        - [2016.1305, 2.162]
        - [2016.1396, 2.13]
        - [2016.1499, 2.252]
        - [2016.1579, 2.219]
        - [2016.1635, 2.14]
        - [2016.1693, 2.204]
        - [2016.1749, 2.156]
        - [2016.1829, 2.14]
        - [2016.2181, 2.047]
        - [2016.2341, 1.954]
        - [2016.2375, 1.978]
        - [2016.2501, 1.926]
        - [2016.283, 1.858]
        - [2016.3126, 1.7]
        - [2016.3399, 1.619]
    - label: "APOGEE"
      color: "#f97316"
      style: points
      points:
        - [2016.3221, 1.767]
        - [2016.3282, 1.591]
        - [2016.3302, 1.661]
        - [2016.396, 1.436]
        - [2016.3987, 1.447]
        - [2017.9958, 0.302]
        - [2017.9985, 0.306]
        - [2018.1191, 0.127]
        - [2018.217, 0.237]
        - [2018.2197, 0.247]
        - [2018.3371, 0.058]
        - [2018.3398, 0.104]
        - [2018.34, 0.151]
        - [2018.3427, 0.085]
        - [2018.351, 0.091]
        - [2019.1728, -0.089]
    - label: "Orbit from all data"
      color: "#dc2626"
      style: line
      points:
        - [2013.1194, -0.264]
        - [2013.2381, -0.286]
        - [2013.3567, -0.309]
        - [2013.4754, -0.331]
        - [2013.594, -0.354]
        - [2013.7126, -0.377]
        - [2013.8313, -0.4]
        - [2013.9499, -0.424]
        - [2014.0686, -0.448]
        - [2014.1872, -0.472]
        - [2014.3058, -0.498]
        - [2014.4245, -0.523]
        - [2014.5431, -0.55]
        - [2014.6618, -0.578]
        - [2014.7804, -0.607]
        - [2014.899, -0.637]
        - [2015.0177, -0.668]
        - [2015.1363, -0.701]
        - [2015.255, -0.734]
        - [2015.3736, -0.768]
        - [2015.4922, -0.802]
        - [2015.6109, -0.829]
        - [2015.7295, -0.836]
        - [2015.8482, -0.771]
        - [2015.9668, -0.363]
        - [2015.9805, -0.251]
        - [2015.9843, -0.215]
        - [2015.9881, -0.178]
        - [2015.9919, -0.138]
        - [2015.9957, -0.096]
        - [2015.9995, -0.051]
        - [2016.0033, -0.004]
        - [2016.0071, 0.045]
        - [2016.0109, 0.098]
        - [2016.0147, 0.153]
        - [2016.0185, 0.211]
        - [2016.0223, 0.272]
        - [2016.0261, 0.335]
        - [2016.0299, 0.402]
        - [2016.0337, 0.471]
        - [2016.0375, 0.543]
        - [2016.0413, 0.617]
        - [2016.0451, 0.694]
        - [2016.0489, 0.773]
        - [2016.0527, 0.853]
        - [2016.0565, 0.935]
        - [2016.0603, 1.018]
        - [2016.0641, 1.101]
        - [2016.068, 1.184]
        - [2016.0718, 1.267]
        - [2016.0756, 1.348]
        - [2016.0794, 1.428]
        - [2016.0832, 1.505]
        - [2016.087, 1.579]
        - [2016.0908, 1.65]
        - [2016.0946, 1.717]
        - [2016.0984, 1.78]
        - [2016.1022, 1.839]
        - [2016.106, 1.893]
        - [2016.1098, 1.942]
        - [2016.1136, 1.986]
        - [2016.1174, 2.026]
        - [2016.1212, 2.061]
        - [2016.125, 2.092]
        - [2016.1288, 2.118]
        - [2016.1326, 2.14]
        - [2016.1364, 2.158]
        - [2016.1402, 2.173]
        - [2016.144, 2.184]
        - [2016.1478, 2.192]
        - [2016.1516, 2.198]
        - [2016.1554, 2.2]
        - [2016.1592, 2.201]
        - [2016.163, 2.199]
        - [2016.1668, 2.196]
        - [2016.1706, 2.191]
        - [2016.1744, 2.184]
        - [2016.1782, 2.176]
        - [2016.182, 2.167]
        - [2016.1858, 2.157]
        - [2016.1995, 2.114]
        - [2016.2247, 2.021]
        - [2016.25, 1.923]
        - [2016.2752, 1.827]
        - [2016.3004, 1.737]
        - [2016.3256, 1.654]
        - [2016.3508, 1.577]
        - [2016.376, 1.507]
        - [2016.4013, 1.442]
        - [2016.4265, 1.383]
        - [2016.4517, 1.328]
        - [2016.4769, 1.277]
        - [2016.5021, 1.229]
        - [2016.5273, 1.185]
        - [2016.5526, 1.144]
        - [2016.5778, 1.105]
        - [2016.603, 1.069]
        - [2016.6282, 1.035]
        - [2016.6534, 1.002]
        - [2016.6786, 0.971]
        - [2016.7334, 0.91]
        - [2016.8631, 0.786]
        - [2016.9928, 0.686]
        - [2017.1225, 0.601]
        - [2017.2522, 0.529]
        - [2017.3818, 0.465]
        - [2017.5115, 0.408]
        - [2017.6412, 0.356]
        - [2017.7709, 0.309]
        - [2017.9006, 0.266]
        - [2018.0303, 0.225]
        - [2018.16, 0.188]
        - [2018.2897, 0.152]
        - [2018.4193, 0.118]
        - [2018.549, 0.086]
        - [2018.6787, 0.055]
        - [2018.8084, 0.025]
        - [2018.9381, -0.003]
        - [2019.0678, -0.031]
        - [2019.1975, -0.058]
evidence:
  - label: "New data"
    value: "70 velocities from 2013 to 2016, 22 m/s each, read from the vector plot in a 2016 thesis"
  - label: "Climb seen"
    value: "3.04 km/s; the entry predicts 3.3 +- 0.2"
  - label: "Companion"
    value: "65.1 +- 1.4 Jupiter masses (entry: 68.4 +- 2.5)"
  - label: "Mass error without the host star's"
    value: "+- 0.3 Jupiter masses"
  - label: "Eccentricity"
    value: "0.8206 +- 0.0014 (entry: 0.840 +- 0.015)"
  - label: "Velocity amplitude"
    value: "1.519 +- 0.005 km/s (entry: 1.63 +- 0.10)"
  - label: "Next close passage"
    value: "2030 May 16, or 2030 June to December without the ELODIE spectrum"
---

The entry weighs the companion of BD+29 2346 at 68.4 +- 2.5 Jupiter masses. It says that velocities at the next close passage, in 2030, would settle the mass. But the last passage, in early 2016, was observed. S. Quinn's thesis of 2016 shows it in a plot. The entry knows the thesis but did not use the plot.

## Findings

**The plot can be read almost without loss.** The figure is stored as lines, not as an image. So the place of every point can be taken from the file, to better than 1 m/s and half a day. I found 70 velocities, with error bars of 22 m/s in the middle. They run from February 2013 to May 2016. Nine of them lie on the steep climb between late December 2015 and mid-February 2016.

**They match the orbit.** The thesis velocities alone, with no other data, fit one orbit with chi-square 66 for 64 degrees of freedom.

| | Entry | Thesis alone | All data |
|---|---|---|---|
| Period (days) | 2,606 +- 14 | 2,728 +- 108 | 2,609 +- 14 |
| Eccentricity | 0.840 +- 0.015 | 0.827 +- 0.005 | 0.8206 +- 0.0014 |
| Velocity amplitude (km/s) | 1.63 +- 0.10 | 1.519 +- 0.005 | 1.519 +- 0.005 |
| Mass (Jupiter masses) | 68.4 +- 2.5 | | 65.1 +- 1.4 |

**The companion is lighter.** The orbit is a little rounder than the entry thought, and the climb a little smaller: 3.04 km/s instead of 3.3 +- 0.2. This lowers the mass by 1.3 of the entry's standard errors. The new value agrees with the entry's own result for its wider choice of Gaia data (65.2 +- 1.7).

**It is a brown dwarf in all common models.** The entry lists limits for hydrogen burning from 70.2 to 78.5 Jupiter masses, and gave 76% for a mass below the lowest one. The new mass lies 3.7 standard errors below it.

**The host star now sets the error.** With a host of exactly 0.93 suns, the mass is 65.1 +- 0.3. Nearly all of the error comes from the +- 0.03 suns of the host. More velocities would not help much; a better mass of the host would.

## Controls

- **Date.** The plot gives orbital phase, not dates. I left the date free, and the fit with Gaia puts the last spectrum on 2016 May 4, +- 2 days. The thesis says that its observations of this cluster ended on UT 2016 May 4. That was not used in the fit.
- **Close passage.** If May 4 is taken as the last night, the thesis alone puts the passage 518.0 +- 0.4 days before mid-2017. Gaia's positions alone give 512.7 +- 3.4, which is 1.6 standard errors away.
- **Scale of the plot.** The scatter of my points is 1,176 m/s. The table of the thesis gives 1,174.8 m/s. The time scale comes from the length of the data in the same table, 1,161.8 days.
- **Without the climb.** I left out all points within 0.04 of the period around the passage. The rest predicts an amplitude of 1.60 +- 0.08 km/s. The climb itself gives 1.52.
- **Other choices of data.** Seven fits give 64.5 to 66.8 Jupiter masses. The highest is the one without the climb. The wider choice of Gaia data, which moved the entry's mass by 3, now moves it by less than 0.4.
- **Light of the companion.** If the size of the star's own orbit is free, it comes out at 0.974 +- 0.012 of the size of the light's orbit. A companion that shines would make it larger than 1. So no light is seen, but the value is 2 standard errors low. That hints at a small error in the Gaia data. The wider choice gives 0.985 +- 0.011.

## Limits

- The velocities come from a plot, not from a table. The author may have better values now.
- I count 70 points; the thesis says 69 spectra. I could not find out which one is extra. No single point carries much weight in the fit.
- The thesis does not say if star spots were treated. The points scatter by 24 m/s around the orbit, so spots cannot matter much.
- The host mass of 0.93 +- 0.03 suns is taken from the entry. A change of 0.03 suns shifts the companion by 1.4 Jupiter masses.
- **The date in 2030 still rests on one ELODIE spectrum of 2002.** With it, the next passage is on 2030 May 16 (April 21 to June 16). Without it, it is between 2030 June 5 and December 30 (68% range).

## Next steps

- Ask S. Quinn for the original table, and for any spectra after May 2016.
- A few velocities in 2027 with the same spectrograph (TRES), good to 20 m/s, would narrow the period and so the date of the passage, without waiting for 2030.
- Measure the host: its radius and temperature, or its place among the stars of the cluster, to 1% in mass.
- The Keck image of 2025, once published, can give the brightness. With the mass and the age of the cluster, that would test how brown dwarfs cool.
