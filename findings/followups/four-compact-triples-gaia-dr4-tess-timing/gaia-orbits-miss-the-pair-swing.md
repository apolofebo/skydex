---
parent: four-compact-triples-gaia-dr4-tess-timing
id: gaia-orbits-miss-the-pair-swing
title: "Two of the four triples fit badly because Gaia's orbits miss the swing of the pair; refitting the velocities repairs them"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "In TIC 192089589 and 219406758, Gaia's lines swing with the eclipse period, which its long orbits ignore. With both motions fitted, the third star is clear in both. ASAS-SN also confirms TIC 329854172 on its own."
reproduce:
  command: cd findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing && python3 last.py && python3 rv2.py && python3 joint.py
  files:
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/clock.py
      label: "Eclipse clock from ASAS-SN alone"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/clock.txt
      label: "Output of clock.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/harm.py
      label: "Waves in the TESS eclipse times"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/harm.txt
      label: "Output of harm.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/who.py
      label: "Whose lines and light Gaia sees"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/who.txt
      label: "Output of who.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/last.py
      label: "Free search for the outer period in the velocities"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/last.txt
      label: "Output of last.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/rv2.py
      label: "Velocities with both motions, blind prediction of the eclipse times"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/rv2.txt
      label: "Output of rv2.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/joint.py
      label: "Velocities and eclipse times in one model"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/joint.txt
      label: "Output of joint.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/joint.json
      label: "Fitted values and plot data"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/ctl.py
      label: "Controls"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/orb.py
      label: "Orbit model"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/getall.py
      label: "Download of the Gaia velocities"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/rv.csv
      label: "Gaia single velocities, all four stars"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/pub.json
      label: "Published forecast model (Zenodo 25445862)"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/asassn_152625504.csv
      label: "ASAS-SN brightness, TIC 152625504"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/asassn_329854172.csv
      label: "ASAS-SN brightness, TIC 329854172"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/asassn_192089589.csv
      label: "ASAS-SN brightness, TIC 192089589"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/asassn_219406758.csv
      label: "ASAS-SN brightness, TIC 219406758"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/entry/catalog.csv
      label: "Gaia orbits (parent entry)"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/entry/eclipse_times.csv
      label: "Eclipse times (parent entry)"
    - path: findings/followups/four-compact-triples-gaia-dr4-tess-timing/code/gaia-orbits-miss-the-pair-swing/entry/check.py
      label: "Delay curve of the parent entry"
  data_inputs: "Gaia DR4 epoch velocities; eclipse times and catalogue of the parent entry; ASAS-SN Sky Patrol V3; forecast model of doi:10.5281/zenodo.25445862"
plot:
  mode: scatter
  x_label: "Phase of the 198-day outer orbit (0 = closest approach, new fit)"
  y_label: "TIC 192089589: eclipse late by (minutes)"
  series:
    - label: "Eclipse times of the entry, on the new fit"
      color: "#dc2626"
      style: points
      points:
        - [0.15, 8.621]
        - [0.168, 8.143]
        - [0.185, 6.8]
        - [0.203, 9.489]
        - [0.238, 9.395]
        - [0.255, 9.781]
        - [0.273, 7.862]
        - [0.29, 6.231]
        - [0.308, 4.6]
        - [0.325, 8.73]
        - [0.36, 6.044]
        - [0.378, 5.853]
        - [0.881, -9.26]
        - [0.899, -5.995]
        - [0.951, -5.415]
        - [0.969, -4.742]
        - [0.577, -3.144]
        - [0.595, -4.487]
        - [0.612, -8.134]
        - [0.647, -9.091]
        - [0.683, -5.153]
        - [0.256, 10.938]
        - [0.274, 7.004]
        - [0.309, 9.214]
        - [0.326, 4.415]
        - [0.344, 7.681]
        - [0.361, 7.202]
        - [0.379, 1.539]
        - [0.396, 3.652]
        - [0.92, -9.777]
        - [0.938, -0.175]
        - [0.955, -6.99]
        - [0.008, 1.366]
        - [0.025, 1.751]
        - [0.304, 7.985]
        - [0.339, 5.587]
        - [0.357, 7.412]
        - [0.374, 5.494]
        - [0.392, 3.863]
        - [0.409, 3.096]
        - [0.427, 2.617]
        - [0.444, 1.275]
        - [0.462, 3.676]
        - [0.479, 0.029]
        - [0.497, 1.854]
        - [0.514, -0.352]
        - [0.532, -7.743]
        - [0.549, 5.314]
        - [0.567, -5.821]
        - [0.584, -6.012]
    - label: "New fit: velocities with both motions, and eclipse times"
      color: "#2563eb"
      style: line
      points:
        - [0.0, 0.275]
        - [0.008, 1.451]
        - [0.017, 2.593]
        - [0.025, 3.674]
        - [0.034, 4.67]
        - [0.042, 5.569]
        - [0.05, 6.364]
        - [0.059, 7.055]
        - [0.067, 7.646]
        - [0.076, 8.144]
        - [0.084, 8.557]
        - [0.092, 8.892]
        - [0.101, 9.159]
        - [0.109, 9.366]
        - [0.118, 9.518]
        - [0.126, 9.623]
        - [0.134, 9.686]
        - [0.143, 9.712]
        - [0.151, 9.705]
        - [0.16, 9.669]
        - [0.168, 9.607]
        - [0.176, 9.522]
        - [0.185, 9.416]
        - [0.193, 9.292]
        - [0.202, 9.15]
        - [0.21, 8.994]
        - [0.218, 8.824]
        - [0.227, 8.642]
        - [0.235, 8.448]
        - [0.244, 8.244]
        - [0.252, 8.031]
        - [0.261, 7.81]
        - [0.269, 7.581]
        - [0.277, 7.344]
        - [0.286, 7.101]
        - [0.294, 6.853]
        - [0.303, 6.598]
        - [0.311, 6.339]
        - [0.319, 6.075]
        - [0.328, 5.807]
        - [0.336, 5.536]
        - [0.345, 5.26]
        - [0.353, 4.982]
        - [0.361, 4.7]
        - [0.37, 4.416]
        - [0.378, 4.129]
        - [0.387, 3.84]
        - [0.395, 3.55]
        - [0.403, 3.257]
        - [0.412, 2.963]
        - [0.42, 2.667]
        - [0.429, 2.37]
        - [0.437, 2.073]
        - [0.445, 1.774]
        - [0.454, 1.475]
        - [0.462, 1.175]
        - [0.471, 0.875]
        - [0.479, 0.574]
        - [0.487, 0.274]
        - [0.496, -0.027]
        - [0.504, -0.327]
        - [0.513, -0.627]
        - [0.521, -0.926]
        - [0.529, -1.225]
        - [0.538, -1.523]
        - [0.546, -1.82]
        - [0.555, -2.115]
        - [0.563, -2.41]
        - [0.571, -2.703]
        - [0.58, -2.994]
        - [0.588, -3.284]
        - [0.597, -3.571]
        - [0.605, -3.857]
        - [0.613, -4.14]
        - [0.622, -4.42]
        - [0.63, -4.698]
        - [0.639, -4.972]
        - [0.647, -5.244]
        - [0.655, -5.511]
        - [0.664, -5.775]
        - [0.672, -6.035]
        - [0.681, -6.29]
        - [0.689, -6.54]
        - [0.697, -6.785]
        - [0.706, -7.025]
        - [0.714, -7.258]
        - [0.723, -7.485]
        - [0.731, -7.705]
        - [0.739, -7.917]
        - [0.748, -8.12]
        - [0.756, -8.314]
        - [0.765, -8.499]
        - [0.773, -8.673]
        - [0.782, -8.834]
        - [0.79, -8.983]
        - [0.798, -9.118]
        - [0.807, -9.236]
        - [0.815, -9.338]
        - [0.824, -9.42]
        - [0.832, -9.481]
        - [0.84, -9.519]
        - [0.849, -9.529]
        - [0.857, -9.511]
        - [0.866, -9.458]
        - [0.874, -9.369]
        - [0.882, -9.237]
        - [0.891, -9.058]
        - [0.899, -8.825]
        - [0.908, -8.531]
        - [0.916, -8.17]
        - [0.924, -7.732]
        - [0.933, -7.21]
        - [0.941, -6.595]
        - [0.95, -5.883]
        - [0.958, -5.068]
        - [0.966, -4.153]
        - [0.975, -3.143]
        - [0.983, -2.053]
        - [0.992, -0.904]
        - [1.0, 0.275]
    - label: "Curve of the entry"
      color: "#64748b"
      style: line
      points:
        - [0.0, 4.508]
        - [0.008, 5.415]
        - [0.017, 6.212]
        - [0.025, 6.901]
        - [0.034, 7.488]
        - [0.042, 7.981]
        - [0.05, 8.388]
        - [0.059, 8.719]
        - [0.067, 8.983]
        - [0.076, 9.186]
        - [0.084, 9.338]
        - [0.092, 9.443]
        - [0.101, 9.508]
        - [0.109, 9.537]
        - [0.118, 9.535]
        - [0.126, 9.504]
        - [0.134, 9.448]
        - [0.143, 9.37]
        - [0.151, 9.273]
        - [0.16, 9.157]
        - [0.168, 9.025]
        - [0.176, 8.879]
        - [0.185, 8.72]
        - [0.193, 8.549]
        - [0.202, 8.367]
        - [0.21, 8.175]
        - [0.218, 7.974]
        - [0.227, 7.765]
        - [0.235, 7.548]
        - [0.244, 7.324]
        - [0.252, 7.094]
        - [0.261, 6.858]
        - [0.269, 6.616]
        - [0.277, 6.369]
        - [0.286, 6.118]
        - [0.294, 5.862]
        - [0.303, 5.603]
        - [0.311, 5.339]
        - [0.319, 5.073]
        - [0.328, 4.803]
        - [0.336, 4.53]
        - [0.345, 4.254]
        - [0.353, 3.976]
        - [0.361, 3.695]
        - [0.37, 3.413]
        - [0.378, 3.128]
        - [0.387, 2.842]
        - [0.395, 2.554]
        - [0.403, 2.265]
        - [0.412, 1.974]
        - [0.42, 1.683]
        - [0.429, 1.39]
        - [0.437, 1.096]
        - [0.445, 0.802]
        - [0.454, 0.507]
        - [0.462, 0.211]
        - [0.471, -0.085]
        - [0.479, -0.381]
        - [0.487, -0.677]
        - [0.496, -0.973]
        - [0.504, -1.269]
        - [0.513, -1.564]
        - [0.521, -1.859]
        - [0.529, -2.154]
        - [0.538, -2.448]
        - [0.546, -2.741]
        - [0.555, -3.033]
        - [0.563, -3.323]
        - [0.571, -3.613]
        - [0.58, -3.9]
        - [0.588, -4.186]
        - [0.597, -4.47]
        - [0.605, -4.752]
        - [0.613, -5.031]
        - [0.622, -5.308]
        - [0.63, -5.582]
        - [0.639, -5.852]
        - [0.647, -6.12]
        - [0.655, -6.383]
        - [0.664, -6.642]
        - [0.672, -6.896]
        - [0.681, -7.146]
        - [0.689, -7.39]
        - [0.697, -7.628]
        - [0.706, -7.859]
        - [0.714, -8.083]
        - [0.723, -8.299]
        - [0.731, -8.506]
        - [0.739, -8.704]
        - [0.748, -8.89]
        - [0.756, -9.065]
        - [0.765, -9.227]
        - [0.773, -9.374]
        - [0.782, -9.504]
        - [0.79, -9.616]
        - [0.798, -9.708]
        - [0.807, -9.776]
        - [0.815, -9.819]
        - [0.824, -9.832]
        - [0.832, -9.811]
        - [0.84, -9.752]
        - [0.849, -9.649]
        - [0.857, -9.498]
        - [0.866, -9.289]
        - [0.874, -9.017]
        - [0.882, -8.671]
        - [0.891, -8.243]
        - [0.899, -7.724]
        - [0.908, -7.104]
        - [0.916, -6.376]
        - [0.924, -5.536]
        - [0.933, -4.585]
        - [0.941, -3.532]
        - [0.95, -2.393]
        - [0.958, -1.194]
        - [0.966, 0.031]
        - [0.975, 1.249]
        - [0.983, 2.423]
        - [0.992, 3.525]
        - [1.0, 4.534]
evidence:
  - label: "TIC 192089589, eclipse times (50)"
    value: "chi2 126 with the entry's curve, 83 with the refitted orbit (steady clock: 490)"
  - label: "TIC 192089589, velocities alone"
    value: "Middle prediction for the eclipse times has chi2 108; none were used"
  - label: "TIC 219406758, period of the third star"
    value: "84.0 days in the velocities, 83.9 days in the eclipse times (Gaia: 84.1)"
  - label: "Swing of the lines with the pair"
    value: "21 and 42 km/s; Gaia's long orbits have only 10 and 22 km/s"
  - label: "Third stars"
    value: "About 0.65 and 0.5 suns"
  - label: "ASAS-SN alone, TIC 329854172"
    value: "Size 1.1 +- 0.2 of the published model; none of 60 other outer periods fits as well"
---

The entry finds four eclipsing pairs whose eclipses run early and late in step with an orbit from Gaia. It calls two of them strong, one a partial match (TIC 192089589) and one uncertain (TIC 219406758). I looked for the reason why the last two do not fit.

## Findings

**Gaia's lines swing with the pair.** Gaia measured 51 and 38 good single velocities of these two stars. They follow the eclipse period.

| TIC | Swing with the pair (km/s) | chi2 with the outer orbit only | chi2 with both motions | Random periods as good |
|---|---|---|---|---|
| 192089589 | 21 +- 1 | 847 | 60 | 0 of 1,000 |
| 219406758 | 42 +- 2 | 1608 | 89 | 1 of 1,000 |

After the main eclipse the lines come toward us, as those of the eclipsed star must. So they come from the brighter star of the pair. This agrees with the entry, which says that Gaia follows the pair here.

But Gaia's long orbits hold only one motion. The larger swing with the pair was left in the data as noise. This spoils their sizes and shapes. The entry builds its curves for the eclipse times on such orbits.

**TIC 192089589: the partial match becomes a good one.** I fitted the velocities with both motions. The outer speed rises from 10.0 to 15.5 +- 1.1 km/s. I then predicted the eclipse times, without using them in the fit. The masses set the size of the delay.

| Model | chi2 of the 50 eclipse times |
|---|---|
| Steady clock | 490 |
| Curve of the entry | 126 |
| Predicted from the velocities alone (middle of all fits) | 108 |
| Velocities and eclipse times fitted together | 83 |

The prediction from the velocities alone is still loose. Single fits give 98 to 215 (68% range), and only 43% of them beat the entry's curve. But 99% beat the steady clock.

The joint fit does not make the velocities worse (chi2 41, against 39 alone). It gives an oval orbit (eccentricity 0.45 +- 0.03, 197.9 +- 0.2 days) and three stars of about 1.4, 0.20 and 0.65 suns. The entry notes that its curve fits better if it is moved by 7 days. The closest approach in the joint fit comes 7 +- 4 days later than in Gaia's orbit. So this puzzle goes away.

**TIC 219406758: the third star is real.** The entry's curve is worse than a steady clock (229 against 221). Two searches that do not use Gaia's orbit find the same period.

- *Eclipse times.* I searched for a wave with any period from 12 to 400 days. The best one has 83.9 days and a size of 2.0 minutes. It brings chi2 from 221 to 124.
- *Velocities.* I took out the swing with the pair, and searched from 20 to 500 days. The best period is 84.0 days, with 15 km/s. It brings chi2 from 88 to 38.

Gaia's outer orbit has 84.1 days. So this star is no longer uncertain. The masses are about 1.06, 0.41 and 0.48 suns.

**TIC 329854172 is confirmed by ASAS-SN alone.** I used no TESS data for this. The entry's curve improves the fit by 44 in chi2. The size of the delay is 1.4 +- 0.2 times the entry's curve, and 1.1 +- 0.2 times the model that the author published later. None of 60 random outer periods does as well.

**In the two strong stars, the lines do not swing with the pair.** I find only about 4 km/s for TIC 152625504. For TIC 329854172, 22% of random periods do as well. The entry says that Gaia follows the third star in both. This fits.

## Controls

- **Moved phases.** I moved the eclipse delays to other phases of the outer orbit and repeated the joint fit. For TIC 192089589, all nine moved phases are worse. The true one gives a total chi2 of 125. The next ones give 137 and 153, and most are above 170.
- **The same control fails for TIC 219406758.** Its outer orbit is almost round, and the velocities do not fix its direction. So the joint fit can follow any phase (total 152 to 159, true phase 154). The good joint fit of this star (116 for 116 times) is therefore no evidence. Only the equal periods are.
- **Delay switched off or reversed.** For TIC 192089589, no delay gives 490. A reversed delay gives 168, and spoils the velocities (181 instead of 41).
- **Moved phases in ASAS-SN.** For TIC 329854172, 1 of 19 moved phases fits as well, and it is next to the true one.

## Limits

- The eclipses of TIC 192089589 are only 2% deep. ASAS-SN hardly sees them. There, the size of the delay comes out as -0.8 +- 0.7 times my model, where 1 is expected. This is 2.7 standard errors off. I trust the TESS times more, but it should be checked.
- ASAS-SN cannot test TIC 152625504, because its light changes by less than 1% there. For TIC 219406758 it rejects the entry's curve, but cannot tell my model from a steady clock.
- The joint fit of TIC 192089589 still leaves a chi2 of 83 for 50 times. So small effects are missing, or the errors are too small.
- I assumed that both orbits lie in one plane and that the pair's orbit is round. In TIC 219406758 there is a hint of a second wave with half the outer period (1.1 +- 0.2 minutes). An outer orbit that is tilted by about 20 degrees would do this. I do not claim it.
- The masses use Gaia's mass for the brightest star.

## Next steps

- Correct the outer orbits of TIC 192089589 and 219406758 before using their masses or times. The author's method with the new orbits should then give usable forecasts for them.
- Check other triples in which Gaia follows the pair. The first sign is a large scatter of the single velocities around the long orbit.
- Take spectra of TIC 219406758 over one 84-day orbit, to fix its shape and direction.
