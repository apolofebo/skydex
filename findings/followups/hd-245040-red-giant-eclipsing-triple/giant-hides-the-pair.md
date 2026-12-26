---
parent: hd-245040-red-giant-eclipsing-triple
id: giant-hides-the-pair
title: "Confirmed: in November 2025 the giant passed in front of the pair, and TESS saw the eclipses switch off and come back"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The entry did not claim a passage of the giant in front of the pair, because of scattered light. TESS pixels show it clearly. The eclipses have zero depth until 15 November 2025, then return, while the light rises by 3% in two steps. The triple is real."
reproduce:
  command: cd findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair && python3 predict.py && python3 get.py 6 43 45 71 72 98 1751 && python3 clock.py 1.5 1.5
  files:
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/predict.py
      label: "Models of the entry: steady clock, steady change, Gaia orbit"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/predict.txt
      label: "Output of predict.py"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/get.py
      label: "Download of the TESS pixels"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/clock.py
      label: "Eclipse clock from pixel light (run with: 1.5 1.5)"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/clock.txt
      label: "Output of clock.py, three settings"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/ctl.py
      label: "Masses and moved orbits"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/ctl.txt
      label: "Output of ctl.py"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/qget.py
      label: "Download of the QLP light curve (sector 98)"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/occ.py
      label: "Shared code: single eclipses in sector 98"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/occ2.py
      label: "Missing eclipses in five versions of the light; planted eclipses"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/occ2.txt
      label: "Output of occ2.py"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/eclipses.py
      label: "Depth of every single eclipse"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/eclipses.csv
      label: "Depth of every single eclipse, table"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/egress.py
      label: "Model of the two stars coming out from behind the giant"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/egress.txt
      label: "Output of egress.py"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/egress.csv
      label: "Light and model"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/steps.py
      label: "Control: false rises elsewhere"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/steps.txt
      label: "Output of steps.py"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/gclock.py
      label: "Eclipses in the Gaia brightness"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/gclock.txt
      label: "Output of gclock.py"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/gphot.csv
      label: "Gaia brightness"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/nss.csv
      label: "Gaia orbit solution"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/e/check.py
      label: "Script of the entry, unchanged"
    - path: findings/followups/hd-245040-red-giant-eclipsing-triple/code/giant-hides-the-pair/e/eclipse_times.csv
      label: "Eclipse times of the entry"
  data_inputs: "TESScut pixels, sectors 6, 71, 72, 98 and 1751; QLP light curve of sector 98; Gaia DR4 orbit solution and epoch photometry; eclipse times of the entry"
plot:
  mode: scatter
  x_label: "Time (BTJD, days)"
  y_label: "Eclipse depth (1 = normal)"
  series:
    - label: "Main eclipses"
      color: "#dc2626"
      style: points
      points:
        - [3991.336, -0.205]
        - [3992.521, -0.028]
        - [3993.707, -0.019]
        - [3994.893, -0.04]
        - [3996.079, 0.692]
        - [3997.264, 0.977]
        - [3998.45, 0.928]
        - [3999.636, 1.037]
        - [4000.821, 0.971]
        - [4002.007, 0.909]
        - [4003.193, 1.034]
        - [4004.379, 0.977]
        - [4005.564, 1.021]
        - [4006.75, 0.908]
        - [4007.936, 0.962]
        - [4009.121, 0.962]
        - [4010.307, 1.041]
        - [4011.493, 0.964]
        - [4012.679, 0.956]
        - [4013.864, 0.984]
        - [4015.05, 0.978]
        - [4016.236, 0.974]
        - [4017.421, 1.024]
        - [4018.607, 1.022]
        - [4019.793, 0.962]
        - [4020.979, 0.949]
        - [4022.164, 0.982]
        - [4023.35, 1.047]
        - [4024.536, 0.956]
        - [4025.721, 0.973]
        - [4026.907, 1.049]
        - [4028.093, 0.968]
        - [4029.279, 0.963]
        - [4030.464, 1.014]
        - [4032.836, 0.982]
        - [4034.021, 0.933]
        - [4035.207, 1.112]
        - [4036.393, 0.96]
        - [4039.95, 1.096]
        - [4041.136, 1.014]
        - [4042.321, 1.003]
        - [4043.507, 0.951]
        - [4044.693, 1.133]
    - label: "Second eclipses"
      color: "#2563eb"
      style: points
      points:
        - [3990.743, -0.116]
        - [3993.114, 0.028]
        - [3994.3, -0.001]
        - [3995.486, 0.376]
        - [3996.671, 1.029]
        - [3997.857, 1.094]
        - [3999.043, 0.985]
        - [4000.229, 1.033]
        - [4001.414, 1.021]
        - [4002.6, 0.978]
        - [4003.786, 1.044]
        - [4004.971, 1.01]
        - [4007.343, 1.008]
        - [4008.529, 1.086]
        - [4009.714, 1.054]
        - [4010.9, 1.026]
        - [4012.086, 1.06]
        - [4013.271, 1.013]
        - [4014.457, 1.032]
        - [4015.643, 1.018]
        - [4018.014, 1.044]
        - [4019.2, 1.044]
        - [4021.571, 0.997]
        - [4022.757, 1.058]
        - [4023.943, 1.135]
        - [4025.129, 0.988]
        - [4026.314, 1.059]
        - [4027.5, 1.146]
        - [4028.686, 1.011]
        - [4029.871, 1.164]
        - [4031.057, 0.892]
        - [4032.243, 1.143]
        - [4033.429, 0.947]
        - [4034.614, 0.948]
        - [4035.8, 1.075]
        - [4039.357, 1.108]
        - [4040.543, 1.077]
        - [4041.729, 1.139]
        - [4042.914, 1.119]
        - [4044.1, 1.205]
    - label: "Edge of the giant passes the pair"
      color: "#64748b"
      style: line
      points:
        - [3995.66, -0.2]
        - [3995.66, 1.2]
evidence:
  - label: "Five eclipses, days 3992.5 to 3994.9"
    value: "Depth -0.01 +- 0.02 of normal (each +- 0.03 to 0.05)"
  - label: "Planted eclipses in the same light"
    value: "Found again at 0.91 to 0.98 of full depth"
  - label: "Return of the pair"
    value: "Two-step rise of about 3.0% in light around day 3995.7; false rises elsewhere: 1.3% at most"
  - label: "Eclipse clock from my own pixel light"
    value: "chi2 4 with Gaia's orbit, 44 with a steady change, 277 with a steady clock (9 points)"
  - label: "Masses from my clock and Gaia's velocities"
    value: "Pair about 2.2, giant about 1.9 suns (entry: 2.29 and 1.98)"
  - label: "Next passage"
    value: "Middle about 20 March 2028, end about 22 March 2028"
---

The entry says that the heavy, dim companion of the giant HD 245040 is a pair of stars that eclipse each other every 1.19 days. It rests on the clock of the eclipses. The author also noticed five missing eclipses in TESS sector 98, near the date when the giant should pass in front of the pair. But scattered light hides the start of the sector, so the entry does not claim a passage. I looked at the pixels.

## Findings

**The eclipses are switched off, and then come back.** This is the depth of each single eclipse. A normal eclipse has 1.

| Day (BTJD) | Kind | Depth | Background light |
|---|---|---|---|
| 3992.52 | main | -0.03 +- 0.03 | 500 |
| 3993.11 | second | 0.03 +- 0.04 | 346 |
| 3993.71 | main | -0.02 +- 0.03 | 250 |
| 3994.30 | second | 0.00 +- 0.05 | 197 |
| 3994.89 | main | -0.04 +- 0.04 | 174 |
| 3995.49 | second | 0.38 +- 0.10 | 165 |
| 3996.08 | main | 0.69 +- 0.09 | 165 |
| 3996.67 | second | 1.03 +- 0.04 | 165 |
| 3997.26 | main | 0.98 +- 0.03 | 165 |

The normal background is 165. So for the last missing eclipses the scattered light was already almost gone. It is not the cause. All later eclipses of the sector are there.

**The light rises when the pair comes out.** Something that is hidden gives no light. After it comes out, the total must be brighter. The light does rise, by about 3.0%, around day 3995.7. It rises in two steps, less than a day apart. A model of two stars that pass the edge of the giant one after the other fits this at the level of the noise (chi2 about 640 for 676 points). Without hidden stars, chi2 is about 4,000.

So the pair moves behind the giant at the date when Gaia's orbit puts the companion there. The pair is the companion of the giant. A chance star in the same pixels, or a compact object, could not do this.

**The eclipse clock is confirmed by my own light.** I measured the clock again from the pixels, with one eclipse shape from sectors 71 and 72.

| Model | chi2 (9 half sectors) |
|---|---|
| Steady clock | 277 |
| Steadily changing period | 44 |
| Gaia's orbit | 4 |

The size of the delay gives a mass ratio (giant to pair) of 0.83 +- 0.05. The entry has 0.845 +- 0.028. With Gaia's velocities this gives about 2.2 suns for the pair and 1.9 for the giant.

**Next passage.** The pair came out on 16 November 2025 (day 3995.66). It should come out again one outer period later, on about 22 March 2028 (+- 1 day). The middle should be about 20 March. The entry gives 19 March +- 5 days.

**Size of the giant.** The hidden time was at least 3.1 days, and probably at least 4.9. With Gaia's tilt of the orbit, the giant must then have a radius of roughly 22 to 30 suns. This is only a rough value, because TESS did not see the pair go in.

## Controls

- **Planted eclipses.** I put normal eclipses into the empty stretch. All five come back with 0.91 to 0.98 of their depth. So real ones would have been seen.
- **Five versions of the light.** Two aperture sizes, two other ways to remove the background, and the QLP light curve all show the same missing eclipses.
- **False rises.** The giant flickers by itself. I looked for the same rise at 19 other places in the sector. The scatter is 0.5%, and the largest is 1.3%.
- **Random outer orbits.** I tried 1,500 with periods from 200 to 3,000 days. At most 0.3% fit my clock as well as Gaia's orbit.
- **Gaia's own light.** The eclipses are clear in Gaia's brightness from 2014 to 2020 (chi2 falls from 191 to 40). They are 1.3 +- 0.1 times deeper than in TESS. Gaia sees bluer light, so the pair is bluer than the giant.

## Limits

- Gaia's brightness cannot tell the models of the clock apart. A steady clock fits it as well as the orbit (39.6 against 40.4).
- The clock depends a little on how I remove the flicker of the giant. With shorter pieces, the mass ratio falls to 0.70 +- 0.04, and Gaia's orbit has chi2 10.
- Two eclipses before day 3992 also look missing. But the background there is 10 to 20 times higher, so I do not count them.
- The share of light of each star is not certain. Two solutions fit almost equally well (1.4% and 1.7%, or 1.9% and 1.1%). Only the sum of about 3% is firm.
- My pixel light and the QLP light come from the same camera. They are not fully independent.
- TESS sectors 43 and 45 (2021) list this star, but it falls off the lit part of the detector. They cannot be used.

## Next steps

- Call this a confirmed triple.
- Watch it from 14 to 24 March 2028. The eclipses are only 0.7% deep, but the pair going in and coming out changes the total light by 3%. This would give the true size of the giant.
- Look for the light of the pair in blue spectra.
