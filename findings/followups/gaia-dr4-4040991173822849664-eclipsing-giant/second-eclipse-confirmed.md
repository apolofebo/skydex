---
parent: gaia-dr4-4040991173822849664-eclipsing-giant
id: second-eclipse-confirmed
title: "The second eclipse of this giant pair is real: ASAS-SN data up to 2026 fix the period at 457.63 days and the next eclipse at 2027 April 20"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry had three deep eclipses and one night that hinted at a second kind. New ASAS-SN data show three more deep eclipses and four more of the second kind. ASAS data from 2001 to 2007 fit too. The next deep eclipse is known to about 2 hours, not 15 days."
reproduce:
  command: cd findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed && curl -fL --compressed -o v3.csv "https://asassn-v3.ifa.hawaii.edu/v3/stars/61180485/lc?format=csv" && python3 nights.py && python3 look.py && python3 joint.py 2500 && python3 final.py && python3 neigh.py && python3 plot.py
  files:
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/nights.py
      label: "Nightly brightness from the ASAS-SN file"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/nights.csv
      label: "Nightly brightness, 2012 to 2026"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/joint.py
      label: "Joint fit of eclipses and velocities"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/final.py
      label: "Results, controls and dates"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/results.txt
      label: "Output of final.py"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/look.py
      label: "Reader of the ASAS-3 data"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/asas.txt
      label: "ASAS-3 data as downloaded"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/asas_clean.csv
      label: "ASAS-3 data used"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/neigh.py
      label: "Same test for eight neighbours"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/neighbours.txt
      label: "Output of neigh.py"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/gq.py
      label: "Gaia archive queries"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/gphot.py
      label: "Download of the Gaia brightness data"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/gphot.csv
      label: "Gaia brightness data"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/fetch.py
      label: "Download of the Gaia velocities"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/getall.py
      label: "Finds the Gaia files of a star"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/rv.csv
      label: "Gaia velocities"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/plot.py
      label: "Plot data"
    - path: findings/followups/gaia-dr4-4040991173822849664-eclipsing-giant/code/second-eclipse-confirmed/plot.json
      label: "Plot data"
  data_inputs: "ASAS-SN Sky Patrol V3, star 61180485 (https://asassn-v3.ifa.hawaii.edu/v3/stars/61180485/lc?format=csv, saved as v3.csv, too large to attach); ASAS-3, 174243-3556.7; Gaia DR4 epoch photometry and velocities"
plot:
  mode: scatter
  x_label: "Part of the orbit after the deep eclipse"
  y_label: "Fainter by (mag)"
  series:
    - label: "ASAS-SN V"
      color: "#2563eb"
      style: points
      points:
        - [0.1302, 0.021]
        - [0.1674, -0.042]
        - [0.1848, 0.01]
        - [0.3287, -0.005]
        - [0.3526, 0.005]
        - [0.3897, 0.0]
        - [0.4116, -0.026]
        - [0.4225, 0.032]
        - [0.4338, 0.182]
        - [0.4442, -0.001]
        - [0.4509, 0.006]
        - [0.4597, -0.0]
        - [0.4794, -0.015]
        - [0.4944, -0.008]
        - [0.5184, -0.018]
        - [0.5557, -0.005]
        - [0.5796, 0.008]
        - [0.6081, -0.007]
        - [-0.1464, 0.03]
        - [-0.1246, 0.001]
        - [-0.0918, -0.002]
        - [-0.0701, -0.003]
        - [-0.0569, -0.009]
        - [-0.0416, -0.005]
        - [-0.033, 0.028]
        - [-0.0197, -0.012]
        - [-0.0175, 0.011]
        - [-0.0155, 0.008]
        - [-0.0132, -0.028]
        - [-0.0068, 0.041]
        - [-0.0025, 0.423]
        - [-0.0, 0.474]
        - [0.0219, -0.021]
        - [0.0283, -0.049]
        - [0.0414, 0.004]
        - [0.0633, 0.054]
        - [0.0871, -0.007]
        - [0.1089, 0.005]
        - [0.1505, -0.017]
        - [0.1766, -0.006]
        - [0.2005, -0.009]
        - [0.2312, -0.012]
        - [0.2727, 0.019]
        - [0.3206, -0.001]
        - [0.3403, -0.006]
        - [0.3555, -0.019]
        - [0.3926, -0.006]
        - [0.4078, 0.028]
        - [0.4166, -0.003]
        - [0.4188, 0.001]
        - [0.421, 0.003]
        - [0.4231, 0.035]
        - [0.684, -0.009]
        - [0.6992, 0.002]
        - [-0.2856, -0.004]
        - [-0.2679, -0.018]
        - [-0.2592, -0.013]
        - [-0.2505, -0.028]
        - [-0.2375, 0.007]
        - [-0.2288, 0.003]
        - [-0.2157, 0.025]
        - [-0.1914, -0.024]
        - [-0.1721, -0.009]
        - [-0.1455, 0.004]
        - [-0.015, 0.002]
        - [-0.0038, 0.227]
        - [-0.0017, 0.411]
        - [0.0027, 0.327]
        - [0.0049, 0.151]
        - [0.0086, -0.0]
        - [0.0159, 0.023]
        - [0.0181, 0.02]
        - [0.0507, 0.004]
        - [0.0639, 0.01]
        - [0.0767, 0.011]
        - [0.1118, -0.02]
        - [0.1249, 0.002]
        - [0.1335, -0.008]
        - [0.1575, -0.024]
    - label: "ASAS-SN g"
      color: "#16a34a"
      style: points
      points:
        - [-0.0643, -0.024]
        - [-0.0194, 0.029]
        - [-0.0127, -0.011]
        - [-0.0084, -0.011]
        - [0.0087, -0.008]
        - [0.0181, 0.052]
        - [0.0354, 0.019]
        - [0.1553, -0.006]
        - [0.2251, 0.014]
        - [0.451, -0.022]
        - [0.475, -0.015]
        - [0.5273, 0.004]
        - [0.5556, 0.02]
        - [0.5929, -0.001]
        - [0.6367, 0.013]
        - [0.6758, -0.014]
        - [-0.2723, -0.032]
        - [-0.222, -0.015]
        - [-0.1738, -0.002]
        - [-0.1325, 0.018]
        - [-0.0976, 0.014]
        - [-0.0513, 0.026]
        - [-0.0255, -0.011]
        - [-0.0144, 0.036]
        - [-0.0123, 0.006]
        - [-0.0079, -0.002]
        - [-0.0063, 0.046]
        - [-0.0018, 0.441]
        - [0.0025, 0.381]
        - [0.0048, 0.155]
        - [0.0071, 0.012]
        - [0.0096, -0.021]
        - [0.0118, 0.018]
        - [0.014, -0.005]
        - [0.0162, -0.027]
        - [0.2942, -0.007]
        - [0.327, -0.051]
        - [0.4727, 0.004]
        - [0.5445, 0.026]
        - [0.6171, -0.036]
        - [-0.2565, -0.032]
        - [0.0658, -0.06]
        - [0.1072, 0.005]
        - [0.1794, 0.018]
        - [0.2122, -0.022]
        - [0.2816, 0.017]
        - [0.3254, -0.035]
        - [0.3645, -0.02]
        - [0.406, -0.016]
        - [0.4105, -0.022]
        - [0.4213, 0.005]
        - [0.4261, 0.209]
        - [0.4277, 0.273]
        - [0.4305, 0.262]
        - [0.4325, 0.183]
        - [0.4339, 0.177]
        - [0.4367, 0.006]
        - [0.4391, 0.001]
        - [0.4436, -0.044]
        - [0.446, -0.0]
        - [0.4498, -0.008]
        - [0.4517, -0.01]
        - [0.4976, 0.001]
        - [0.5414, 0.005]
        - [0.5765, -0.039]
        - [0.622, -0.019]
        - [-0.0931, -0.076]
        - [-0.0625, -0.01]
        - [-0.0275, -0.016]
        - [-0.0211, -0.012]
        - [-0.0189, -0.023]
        - [-0.0165, -0.023]
        - [-0.0143, -0.04]
        - [-0.0102, -0.025]
        - [-0.0059, 0.103]
        - [-0.0036, 0.308]
        - [0.0007, 0.468]
        - [0.003, 0.388]
        - [0.0052, 0.221]
        - [0.0162, 0.025]
        - [0.0182, -0.017]
        - [0.0207, -0.035]
        - [0.0558, 0.003]
        - [0.1004, 0.01]
        - [0.1451, -0.003]
        - [0.184, -0.014]
        - [0.2345, 0.003]
        - [0.2845, -0.024]
        - [0.3166, 0.022]
        - [0.3543, 0.026]
        - [0.3914, -0.011]
        - [0.4089, -0.018]
        - [0.4111, 0.026]
        - [0.4133, -0.033]
        - [0.4176, -0.006]
        - [0.4198, -0.026]
        - [0.4348, 0.181]
        - [0.4394, -0.052]
        - [0.4416, -0.075]
        - [0.685, -0.002]
        - [-0.2741, -0.062]
        - [-0.2387, -0.038]
        - [-0.1926, -0.035]
        - [-0.16, 0.003]
        - [-0.1054, -0.017]
        - [-0.0583, 0.037]
        - [-0.0203, 0.056]
        - [-0.0141, 0.012]
        - [-0.0119, -0.006]
        - [-0.0072, 0.045]
        - [-0.005, 0.175]
        - [-0.0027, 0.396]
        - [-0.0006, 0.508]
        - [0.0101, -0.035]
        - [0.0117, 0.058]
        - [0.0143, -0.003]
        - [0.0426, 0.029]
        - [0.1602, 0.11]
        - [0.189, -0.014]
        - [0.248, 0.033]
        - [0.4842, 0.065]
        - [0.5438, 0.024]
        - [0.6048, 0.003]
        - [0.6547, 0.023]
        - [-0.2882, 0.055]
        - [-0.2381, 0.003]
        - [-0.2118, -0.021]
        - [-0.1748, -0.005]
        - [-0.1419, 0.017]
        - [-0.0919, 0.012]
        - [-0.0308, -0.022]
        - [-0.0206, -0.003]
        - [-0.0096, -0.119]
        - [0.0035, 0.305]
        - [0.0063, 0.072]
        - [0.0106, -0.013]
        - [0.0128, -0.032]
        - [0.0147, -0.006]
        - [0.0188, -0.008]
        - [0.0276, 0.027]
        - [0.2599, -0.095]
        - [0.3062, -0.001]
        - [0.3454, -0.018]
        - [0.3738, 0.037]
        - [0.4088, -0.002]
        - [0.411, -0.026]
        - [0.413, 0.002]
        - [0.4169, 0.04]
        - [0.4196, 0.013]
        - [0.423, 0.073]
        - [0.4262, 0.191]
        - [0.4306, 0.269]
        - [0.4326, 0.275]
        - [0.4351, 0.089]
        - [0.4368, 0.044]
        - [0.4392, 0.022]
        - [0.4413, -0.01]
        - [0.448, 0.002]
        - [0.4503, -0.018]
        - [0.4915, -0.018]
        - [0.5528, -0.002]
        - [0.5901, -0.032]
        - [0.6219, -0.002]
        - [0.6816, 0.02]
        - [-0.2791, 0.01]
        - [-0.2354, -0.032]
        - [-0.1744, 0.031]
        - [0.0493, 0.012]
        - [0.0884, 0.05]
        - [0.1321, 0.03]
        - [0.1583, 0.033]
        - [0.1933, 0.021]
        - [0.2239, 0.008]
        - [0.2629, 0.012]
        - [0.3301, 0.017]
        - [0.3745, 0.056]
        - [0.4111, 0.138]
        - [0.4263, 0.241]
        - [0.4282, 0.305]
        - [0.4615, 0.02]
        - [0.5165, 0.112]
        - [0.5746, 0.066]
    - label: "Gaia G"
      color: "#f97316"
      style: points
      points:
        - [-0.0652, 0.006]
        - [0.0092, -0.001]
        - [0.0094, 0.001]
        - [0.3082, -0.0]
        - [0.4207, -0.002]
        - [-0.2171, 0.002]
        - [-0.1716, 0.0]
        - [0.2005, -0.005]
        - [0.645, -0.004]
        - [-0.1531, -0.003]
        - [-0.1316, -0.005]
        - [0.0402, 0.0]
        - [0.0409, 0.001]
        - [0.042, 0.002]
        - [0.0429, 0.001]
        - [0.0437, 0.003]
        - [0.0446, 0.001]
        - [0.0453, 0.0]
        - [0.0462, 0.001]
        - [0.0469, 0.001]
        - [0.2496, -0.002]
        - [0.2503, -0.001]
        - [0.2785, -0.002]
        - [0.4512, -0.003]
        - [0.4517, -0.004]
        - [0.4528, -0.005]
        - [0.6615, -0.002]
        - [-0.2296, -0.007]
        - [0.1122, -0.004]
        - [0.4796, -0.001]
        - [0.591, 0.0]
        - [-0.0611, 0.006]
        - [0.0001, 0.463]
        - [0.0002, 0.465]
    - label: "ASAS 2001 to 2009, near eclipses only"
      color: "#9333ea"
      style: points
      points:
        - [0.4325, 0.265]
        - [0.4397, 0.136]
        - [0.0001, 0.6]
        - [0.4325, 0.27]
        - [-0.0005, 0.464]
        - [-0.0109, -0.115]
        - [0.4419, -0.011]
        - [-0.0109, 0.003]
        - [0.4266, 0.068]
        - [0.4376, 0.023]
        - [-0.0087, 0.109]
        - [0.0066, 0.141]
        - [0.4211, 0.079]
        - [0.4341, 0.37]
        - [-0.004, 0.179]
        - [0.0048, 0.14]
        - [0.0092, 0.062]
        - [-0.0077, -0.064]
    - label: "Joint model (V)"
      color: "#dc2626"
      style: line
      points:
        - [-0.3, -0.0]
        - [-0.015, -0.0]
        - [-0.0142, -0.0]
        - [-0.0134, -0.0]
        - [-0.0126, -0.0]
        - [-0.0118, -0.0]
        - [-0.011, -0.0]
        - [-0.0102, -0.0]
        - [-0.0094, -0.0]
        - [-0.0086, -0.0]
        - [-0.0078, 0.006]
        - [-0.007, 0.035]
        - [-0.0062, 0.077]
        - [-0.0054, 0.128]
        - [-0.0046, 0.187]
        - [-0.0038, 0.25]
        - [-0.003, 0.316]
        - [-0.0022, 0.377]
        - [-0.0014, 0.426]
        - [-0.0006, 0.455]
        - [0.0002, 0.461]
        - [0.001, 0.444]
        - [0.0018, 0.404]
        - [0.0026, 0.348]
        - [0.0034, 0.284]
        - [0.0042, 0.219]
        - [0.005, 0.157]
        - [0.0058, 0.102]
        - [0.0066, 0.055]
        - [0.0074, 0.018]
        - [0.0082, -0.0]
        - [0.009, -0.0]
        - [0.0098, -0.0]
        - [0.0106, -0.0]
        - [0.0114, -0.0]
        - [0.0122, -0.0]
        - [0.013, -0.0]
        - [0.0138, -0.0]
        - [0.0146, -0.0]
        - [0.413, -0.0]
        - [0.4138, -0.0]
        - [0.4146, -0.0]
        - [0.4154, -0.0]
        - [0.4162, -0.0]
        - [0.417, -0.0]
        - [0.4178, -0.0]
        - [0.4186, -0.0]
        - [0.4194, -0.0]
        - [0.4202, -0.0]
        - [0.421, 0.002]
        - [0.4218, 0.014]
        - [0.4226, 0.036]
        - [0.4234, 0.064]
        - [0.4242, 0.099]
        - [0.425, 0.138]
        - [0.4258, 0.18]
        - [0.4266, 0.223]
        - [0.4274, 0.263]
        - [0.4282, 0.296]
        - [0.429, 0.317]
        - [0.4298, 0.322]
        - [0.4306, 0.312]
        - [0.4314, 0.287]
        - [0.4322, 0.252]
        - [0.433, 0.211]
        - [0.4338, 0.168]
        - [0.4346, 0.127]
        - [0.4354, 0.089]
        - [0.4362, 0.056]
        - [0.437, 0.029]
        - [0.4378, 0.01]
        - [0.4386, 0.0]
        - [0.4394, -0.0]
        - [0.4402, -0.0]
        - [0.441, -0.0]
        - [0.4418, -0.0]
        - [0.4426, -0.0]
        - [0.4434, -0.0]
        - [0.4442, -0.0]
        - [0.445, -0.0]
        - [0.4458, -0.0]
        - [0.4466, -0.0]
        - [0.7, -0.0]
evidence:
  - label: "Period"
    value: "457.63 +- 0.02 days (entry: about 457.7)"
  - label: "Second eclipse"
    value: "5 orbits in ASAS-SN, 0.32 mag deep, at 0.430 of the orbit after the deep one"
  - label: "Deep eclipse"
    value: "6 orbits in ASAS-SN, 0.46 mag deep, 7.4 days long"
  - label: "Orbit"
    value: "Eccentricity 0.12 (0.11 to 0.13), seen 0.9 degrees from edge-on"
  - label: "Stars"
    value: "The smaller star has 0.68 (0.59 to 0.83) of the larger one's radius and gives about 0.6 of its light"
  - label: "Test with ASAS, 2001 to 2009"
    value: "No moved clock of 1,000 fits as well"
  - label: "Next deep eclipse"
    value: "2027 April 20, 10 UT (+- 2 hours)"
---

The entry reports a pair of giants that eclipse each other about every 457.7 days. It had three deep eclipses, and one single night in 2016 that could be the second kind of eclipse. It left out the newer ASAS-SN data and the Gaia velocities, because the servers did not answer. Both can be read now.

## Findings

**The second eclipse is real.** The new ASAS-SN server gives data from 2012 to 2026. I found these eclipses:

| Kind | Middle, from the fit | Nights that are faint | In the entry? |
|---|---|---|---|
| Second | 2016 July | 1 | yes, as a candidate |
| Deep | 2017 April | 2 | yes |
| Deep | 2018 July | 4 | yes |
| Deep | 2019 October | 3, and Gaia | only Gaia |
| Second | 2021 July | 5 | no |
| Deep | 2022 April | 5 | no |
| Second | 2022 October | 1 | no |
| Deep | 2023 July | 3 | no |
| Deep | 2024 October | 2 | no |
| Second | 2025 May | 5 | no |
| Second | 2026 August | 2 | no |

**One orbit fits all.** I fitted both kinds of eclipse, the Gaia brightness and the Gaia velocities together.

| | Value | 95% range |
|---|---|---|
| Period (days) | 457.63 | 457.60 to 457.67 |
| Second eclipse, part of the orbit after the deep one | 0.430 | 0.429 to 0.430 |
| Eccentricity | 0.12 | 0.11 to 0.13 |
| Tilt (90 = edge-on) | 89.1 | 88.9 to 89.3 |
| Both radii together / size of the orbit | 0.056 | 0.050 to 0.059 |
| Radius of the smaller star / larger star | 0.68 | 0.59 to 0.83 |
| Light of the smaller star / larger star (V) | 0.63 | 0.51 to 0.87 |

**Which star is hidden.** In the deep eclipse, the smaller star goes behind the larger one. Its surface is 1.2 to 1.6 times as bright as that of the larger star, so it is a little hotter. Both eclipses are probably partial, but almost complete.

**The velocities agree.** The 14 Gaia velocities follow this orbit with the right sign and timing. The star that gives most of the light is the one in front in the deep eclipse. It moves away from us after that eclipse, as it must. The fit has chi-square 11; a constant velocity has 65. None of 1,000 shuffled sets does as well.

**The next eclipses are now well timed.** The entry gives a window of 15 days on either side.

| Kind | Middle (UT) | Error (1 sigma) | From first to last contact |
|---|---|---|---|
| Deep | 2027 April 20, 10 h | 2 hours | April 16 to 24 |
| Second | 2027 November 3, 1 h | 3 hours | October 30 to November 7 |
| Deep | 2028 July 21, 1 h | 2 hours | July 17 to 24 |

## Controls

- **A test with old data.** ASAS-3 observed the star from 2001 to 2009. I did not use these data in the fit. The deep eclipses of 2003 June 30 (0.46 mag) and 2004 September 30 (0.60) are there, within 6 hours of the predicted middle, where the fit gives 0.46. The second eclipse of 2001 July 13 is there too (0.26 and 0.27, predicted 0.24). I then moved the clock by 1,000 random amounts. None fitted the ASAS data as well.
- **Neighbour stars.** I measured eight stars of similar brightness in the same way. On the nights of the deep eclipses they change by at most 0.015 mag (this star: 0.40). For the second eclipse the largest change is 0.032 mag (this star: 0.26), in the noisiest neighbour.
- **Shorter periods.** For 457.63 days no normal night falls inside an eclipse. For one half of the period there are 24 such nights, for one third 45.

## Limits

- **I give no masses.** The size of the orbit follows from the size of the stars. From colour, brightness and distance I get about 18 solar radii for the larger star. That would mean a total mass of 7 to 14 suns, which is too much for two giants this faint. So one of the inputs must be off: the dust (2.3 mag assumed), the distance, or the ratio of radius to orbit, which enters with its third power.
- **The velocities are a blend of two stars.** The lines of both stars overlap in Gaia's spectra. So the measured swing of 18 km/s is only a lower limit for the larger star.
- The data have gaps of days within each eclipse. The exact shape, and so the ratio of the radii, is loosely known.
- ASAS-3 has an error of about 0.12 mag per point for this star. Its test is good because many points agree, not because of any single one.
- I used only ASAS-SN data without a quality flag.

## Next steps

- Observe the eclipse of 2027 April 16 to 24 every night, in two colours. The star is well placed from the southern hemisphere. The steep parts would give the radii.
- Take one spectrum with high resolution near 2027 July 24, when the two sets of lines are far apart. Two or three such spectra give both masses.
- Then compare the masses with the brightness. That will show if the distance or the dust is wrong.
