---
parent: three-triples-gaia-dr4-outer-orbit-timing
id: eclipse-clock-confirmed
title: "ASAS-SN and an unused TESS sector confirm the delays in TIC 302811582 and TIC 52254063; TIC 390061183 gets stronger"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "New data follow Gaia's orbits. ASAS-SN alone (up to 2026) shows the delay in two of the three stars clearly, and an unused 2019 TESS sector hits the prediction within 2 minutes. The odd 8.7-minute ZTF offset of the third star goes away."
reproduce:
  command: cd findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed && python3 score.py && python3 asn.py 302811582 && python3 rvt.py
  files:
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/tess.py
      label: "Eclipse times from TESS (needs the cutouts from get.py)"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/get.py
      label: "Download of the TESS cutouts"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/tess_times.csv
      label: "Eclipse time per TESS sector, all six stars"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/score.py
      label: "Test on the TESS sectors that the entries did not use"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/score.txt
      label: "Output of score.py"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/asn.py
      label: "Eclipse clock from ASAS-SN alone"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/slow.py
      label: "The same with a slow bend added"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/asn.txt
      label: "Output of asn.py and slow.py"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/three-triples/catalog.csv
      label: "Gaia orbits (from the parent entry)"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/three-triples/eclipse_times.csv
      label: "Eclipse times of the parent entry"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/three-more-triples/catalog.csv
      label: "Gaia orbits (from the sister entry)"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/three-more-triples/eclipse_times.csv
      label: "Eclipse times of the sister entry"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/zen/fit.json
      label: "Published forecast model (Zenodo 25445862)"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/zoff.py
      label: "Offset of ASAS-SN and ZTF against TESS (needs the cutouts)"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/rvt.py
      label: "Test of Gaia's single velocities"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/rvt.txt
      label: "Output of rvt.py"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/rv.csv
      label: "Gaia single velocities"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/asassn_302811582.csv
      label: "ASAS-SN brightness, TIC 302811582"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/asassn_52254063.csv
      label: "ASAS-SN brightness, TIC 52254063"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/asassn_390061183.csv
      label: "ASAS-SN brightness, TIC 390061183"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/390061183/ztf_g.csv
      label: "ZTF brightness, green"
    - path: findings/followups/three-triples-gaia-dr4-outer-orbit-timing/code/eclipse-clock-confirmed/390061183/ztf_r.csv
      label: "ZTF brightness, red"
  data_inputs: "ASAS-SN Sky Patrol V3; TESS full-frame images (TESScut); ZTF light curves (IRSA); Gaia DR4 rvs_two_body_orbit and epoch velocities; eclipse times of the parent entry; forecast model of doi:10.5281/zenodo.25445862"
plot:
  mode: scatter
  x_label: "Time (BJD - 2457000)"
  y_label: "TIC 302811582: eclipse late by (minutes)"
  series:
    - label: "Predicted from Gaia's orbit"
      color: "#f97316"
      style: line
      points:
        - [300.0, -10.43]
        - [330.0, -8.46]
        - [360.0, -6.26]
        - [390.0, -3.87]
        - [420.0, -1.35]
        - [450.0, 1.23]
        - [480.0, 3.75]
        - [510.0, 6.05]
        - [540.0, 7.99]
        - [570.0, 9.37]
        - [600.0, 10.09]
        - [630.0, 10.07]
        - [660.0, 9.35]
        - [690.0, 8.04]
        - [720.0, 6.28]
        - [750.0, 4.22]
        - [780.0, 1.97]
        - [810.0, -0.35]
        - [840.0, -2.67]
        - [870.0, -4.9]
        - [900.0, -7.02]
        - [930.0, -8.98]
        - [960.0, -10.75]
        - [990.0, -12.32]
        - [1020.0, -13.66]
        - [1050.0, -14.76]
        - [1080.0, -15.62]
        - [1110.0, -16.22]
        - [1140.0, -16.55]
        - [1170.0, -16.62]
        - [1200.0, -16.41]
        - [1230.0, -15.92]
        - [1260.0, -15.16]
        - [1290.0, -14.11]
        - [1320.0, -12.78]
        - [1350.0, -11.17]
        - [1380.0, -9.31]
        - [1410.0, -7.2]
        - [1440.0, -4.89]
        - [1470.0, -2.41]
        - [1500.0, 0.16]
        - [1530.0, 2.71]
        - [1560.0, 5.13]
        - [1590.0, 7.24]
        - [1620.0, 8.87]
        - [1650.0, 9.88]
        - [1680.0, 10.16]
        - [1710.0, 9.73]
        - [1740.0, 8.65]
        - [1770.0, 7.06]
        - [1800.0, 5.1]
        - [1830.0, 2.92]
        - [1860.0, 0.62]
        - [1890.0, -1.71]
        - [1920.0, -3.99]
        - [1950.0, -6.16]
        - [1980.0, -8.19]
        - [2010.0, -10.04]
        - [2040.0, -11.69]
        - [2070.0, -13.13]
        - [2100.0, -14.33]
        - [2130.0, -15.29]
        - [2160.0, -16.0]
        - [2190.0, -16.45]
        - [2220.0, -16.63]
        - [2250.0, -16.53]
        - [2280.0, -16.16]
        - [2310.0, -15.51]
        - [2340.0, -14.58]
        - [2370.0, -13.36]
        - [2400.0, -11.87]
        - [2430.0, -10.12]
        - [2460.0, -8.11]
        - [2490.0, -5.87]
        - [2520.0, -3.46]
        - [2550.0, -0.92]
        - [2580.0, 1.66]
        - [2610.0, 4.15]
        - [2640.0, 6.41]
        - [2670.0, 8.26]
        - [2700.0, 9.54]
        - [2730.0, 10.13]
        - [2760.0, 9.99]
        - [2790.0, 9.17]
        - [2820.0, 7.78]
        - [2850.0, 5.95]
        - [2880.0, 3.85]
        - [2910.0, 1.58]
        - [2940.0, -0.74]
        - [2970.0, -3.05]
        - [3000.0, -5.27]
        - [3030.0, -7.36]
        - [3060.0, -9.29]
        - [3090.0, -11.03]
        - [3120.0, -12.56]
        - [3150.0, -13.86]
        - [3180.0, -14.92]
        - [3210.0, -15.74]
        - [3240.0, -16.29]
        - [3270.0, -16.58]
        - [3300.0, -16.6]
        - [3330.0, -16.35]
        - [3360.0, -15.81]
        - [3390.0, -15.0]
        - [3420.0, -13.9]
        - [3450.0, -12.53]
        - [3480.0, -10.88]
        - [3510.0, -8.97]
        - [3540.0, -6.83]
        - [3570.0, -4.48]
        - [3600.0, -1.98]
        - [3630.0, 0.59]
        - [3660.0, 3.13]
        - [3690.0, 5.51]
        - [3720.0, 7.55]
        - [3750.0, 9.09]
        - [3780.0, 9.98]
        - [3810.0, 10.14]
        - [3840.0, 9.59]
        - [3870.0, 8.42]
        - [3900.0, 6.76]
        - [3930.0, 4.75]
        - [3960.0, 2.54]
        - [3990.0, 0.22]
        - [4020.0, -2.1]
        - [4050.0, -4.36]
        - [4080.0, -6.51]
        - [4110.0, -8.51]
        - [4140.0, -10.33]
        - [4170.0, -11.95]
        - [4200.0, -13.35]
        - [4230.0, -14.51]
        - [4260.0, -15.43]
        - [4290.0, -16.09]
        - [4320.0, -16.5]
        - [4350.0, -16.63]
        - [4380.0, -16.49]
        - [4410.0, -16.07]
        - [4440.0, -15.37]
    - label: "ASAS-SN, one point per year (new)"
      color: "#2563eb"
      style: points
      points:
        - [715.11, 15.97]
        - [1117.9, -13.56]
        - [1456.18, -10.84]
        - [1752.69, 9.66]
        - [2173.74, -15.81]
        - [2528.14, -1.27]
        - [2853.05, 2.18]
        - [3272.51, -12.91]
        - [3609.63, -4.7]
        - [3995.14, -4.21]
        - [4267.14, -5.02]
    - label: "TESS sectors used in the entry (measured again)"
      color: "#64748b"
      style: points
      points:
        - [2404.9, -11.65]
        - [2433.29, -9.03]
        - [2782.45, 8.0]
        - [3326.53, -15.61]
        - [3519.72, -8.49]
    - label: "TESS sector 14, not used in the entry"
      color: "#dc2626"
      style: points
      points:
        - [1694.87, 8.27]
evidence:
  - label: "ASAS-SN alone, TIC 302811582"
    value: "13.6 +- 1.7 min (Gaia: 13.4 +- 2.0), opposite to the velocities as in the entry"
  - label: "ASAS-SN alone, TIC 52254063"
    value: "6.5 +- 0.3 min (Gaia: 9.1 +- 3.2)"
  - label: "ASAS-SN alone, TIC 390061183"
    value: "4.4 +- 1.7 min (Gaia: 6.1 +- 1.9), weak"
  - label: "Unused TESS sector 14, TIC 302811582"
    value: "13.9 min late against a steady clock; 0.4 +- 1.6 min from the published model"
  - label: "ZTF offset, TIC 390061183"
    value: "-1.4 +- 0.7 min (entry: -8.7)"
  - label: "Lines of TIC 390061183"
    value: "Swing by 46 km/s with the 1.26-day pair, so they come from the pair"
---

The entry says that three eclipsing pairs circle a third star, because their eclipses run early and late in step with Gaia's orbits. It uses TESS and ZTF. I tested this with data that it did not use.

## Findings

**ASAS-SN sees the delays on its own.** ASAS-SN has good data from 2013 (TIC 302811582: 2015) to 2026, which is about four outer orbits. I used no TESS data here. The shape of the light curve, the period and the size of the delay were all free. Only the form of the curve came from Gaia.

| TIC | Size from Gaia (min) | Size from ASAS-SN (min) | Size from TESS, measured again (min) | Gain in chi2, ASAS-SN | Moved phases as good |
|---|---|---|---|---|---|
| 302811582 | 13.4 +- 2.0 | 13.6 +- 1.7 | 12.1 +- 0.6 | 64 | 0 of 24 |
| 52254063 | 9.1 +- 3.2 | 6.5 +- 0.3 | 8.0 +- 0.5 | 438 | 0 of 24 |
| 390061183 | 6.1 +- 1.9 | 4.4 +- 1.7 | 6.4 +- 1.1 | 7 | 8 of 24 |

The entry gives the Gaia sizes without errors. They are uncertain by 15 to 35%, because Gaia's velocities are. The eclipse times now give the sizes better than Gaia does. For TIC 302811582 the delay has the opposite sign to the velocities, as the entry says.

**An unused TESS sector fits.** TESS also saw TIC 302811582 in sector 14 (summer 2019), almost two years before the first eclipse in the entry. The eclipses come 13.9 minutes late against the entry's steady clock. The author's published model misses them by only 0.4 +- 1.6 minutes. Gaia's curve with nothing fitted misses them by 1.8 +- 1.7.

**TIC 390061183 is better than the entry thought.** The entry calls it the least certain of the three, for two reasons. Both become weaker.

- *The ZTF offset.* The entry needs a shift of -8.7 minutes between ZTF and TESS. I matched the whole shape of the eclipse in both. Then the shift is only -1.4 +- 0.7 minutes (ASAS-SN: +2.1 +- 1.0). My eclipse centres in TESS lie 8.4 minutes earlier than the entry's on average. So the offset most likely comes from how the entry defines the centre of an eclipse.
- *The poor fit.* The entry's times leave more scatter than their errors allow. With my times for the same eight sectors, Gaia's curve gives a chi2 of 1.5, against 33 for a steady clock. The largest change is in sector 14, where the two sets differ by 5 minutes from the usual shift.

**Its lines come from the pair.** Gaia's 41 good velocities of TIC 390061183 swing by about 46 km/s with the 1.26-day period. This cuts their scatter from 45 to 21 km/s. None of 500 random periods nearby does as well. After the main eclipse the star comes toward us, as the eclipsed star must. So Gaia follows the brighter star of the pair. The delay should then have the same sign as the velocities, and it does. The entry did not have this check.

## Controls

- **Moved phases.** I moved Gaia's curve through 24 other phases in ASAS-SN. For the first two stars, none fits as well. For TIC 390061183, 8 do, so ASAS-SN alone does not prove its delay.
- **Unused sector.** I also moved the phase in the TESS test of TIC 302811582. Only 1 of 49 moved phases fits both the used sectors and sector 14, and phases next to the true one count too.
- **Slow drift.** I added a slow bend to the clock of each star. It is zero within the errors for TIC 302811582 and 52254063. The same test finds strong bends in two stars of the author's other entry, so it can find them.

## Limits

- For TIC 390061183, the case still rests mostly on TESS. ASAS-SN shows a weak extra bend (3 standard errors), which I do not claim.
- For TIC 52254063, ASAS-SN and TESS give sizes that differ by 1.5 +- 0.6 minutes. TESS has only four usable sectors. In sector 90 the star falls off the detector.
- My first ASAS-SN run used 8 waves for the shape of the light curve. That was too coarse for the narrow eclipse of TIC 390061183, and gave 0.4 +- 2.1 minutes. The results above use 16, the same as for TESS.
- Gaia's velocities of the other two stars are too noisy to tell whose lines they are.

## Next steps

- Use the free sizes, not Gaia's, for the masses.
- Take a few spectra of TIC 390061183. The lines should swing by 46 km/s in 1.26 days. A second, steady set of lines would be the third star.
- TESS sector 126 (January 2028) remains the best future test for TIC 302811582.
