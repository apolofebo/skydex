---
parent: gaia-dr4-3347159243176899456-periodic-dipper
id: every-cycle-fades-but-clock-slips
title: "The 1.593-day fades come in every cycle, but in late 2021 they came a fifth of a cycle early"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "Blind searches in ZTF and Gaia find the same period. All 74 cycles seen by TESS have a fade, so the star is a periodic dipper. The fades do not keep a rigid clock: in late 2021 both ZTF and TESS saw them early, and by 2022 to 2023 they were back."
reproduce:
  command: cd findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips && python3 per.py && python3 clock.py && python3 tess.py && python3 tl.py && python3 phase.py && python3 edges.py
  files:
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/ztf.csv
      label: "ZTF light curves from IRSA"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/gaia_epoch.csv
      label: "Gaia DR4 epoch photometry"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/gep.py
      label: "Downloads the Gaia photometry"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/one.csv
      label: "Star for gep.py"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/getall.py
      label: "Helper for the Gaia files"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/per.py
      label: "Period search with shuffled nights"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/per.json
      label: "Results of the search"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/clock.py
      label: "Period, phase by season, colour"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/clock.json
      label: "Phase by season"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/tess.py
      label: "Downloads the TESS cutouts"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/tl.py
      label: "Light of the dipper and its neighbours in TESS"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/tper.py
      label: "TESS periods"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/tper.json
      label: "Results for these"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/phase.py
      label: "Phase in TESS and ZTF, place of the signal"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/phase.json
      label: "Results for these"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/edges.py
      label: "Start and end of the fades, cycle by cycle"
    - path: findings/followups/gaia-dr4-3347159243176899456-periodic-dipper/code/every-cycle-fades-but-clock-slips/edges.json
      label: "Results for these"
  data_inputs: "ZTF light curves (IRSA); Gaia DR4 epoch photometry; TESS full-frame cutouts (TESScut), sectors 6, 33, 44, 45, 71 and 72"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Shift of the fades, in cycles (below 0 = early)"
  series:
    - label: "ZTF, by season"
      color: "#2563eb"
      style: points
      points:
        - [2018.51, 0.053]
        - [2018.99, 0.052]
        - [2019.94, 0.037]
        - [2021.0, -0.012]
        - [2021.88, -0.163]
        - [2022.9, -0.013]
        - [2023.93, -0.017]
        - [2025.04, 0.035]
        - [2025.74, 0.076]
    - label: "TESS, by sector"
      color: "#dc2626"
      style: points
      points:
        - [2018.99, 0.082]
        - [2021.0, -0.079]
        - [2021.81, -0.234]
        - [2021.89, -0.191]
        - [2023.83, -0.061]
        - [2023.9, 0.039]
evidence:
  - label: "Period"
    value: "1.59287 +- 0.00004 days (ZTF, both filters); Gaia alone 1.5931 days"
  - label: "Chance"
    value: "signal strength 0.36 in ZTF r; the best of 40 shuffled data sets gives 0.07"
  - label: "Cycles with a fade"
    value: "74 of 74 in six TESS sectors"
  - label: "Shift in late 2021"
    value: "0.16 +- 0.04 of a cycle early in ZTF, 0.19 to 0.23 in TESS"
  - label: "Other seasons"
    value: "within about 0.1 of a cycle from 2014 to 2025"
  - label: "Length of the fades"
    value: "31% to 67% of a cycle, changing between sectors"
  - label: "Twice the period"
    value: "not supported; the next cycle looks as similar as the second next"
---

The entry finds that this small red star fades again and again with a period of 1.593 days. Gaia DR4 lists it as an aperiodic dipper. I repeated the period search with my own code, looked at every cycle that TESS covered, and tested how steady the clock is.

## Findings

**The period is real.** I searched ZTF from 0.5 to 50 days, using only the order of brightness, so that a few deep fades cannot decide the result. The strongest signal is 1.5928 days in the r filter and 1.5929 days in the g filter. Gaia alone gives 1.5931 days. All seasons together give 1.59287 +- 0.00004 days.

**Every cycle has a fade.** TESS covered 74 cycles well enough to judge. In all of them the light dropped by more than half of the usual depth for that sector. So the star is a periodic dipper, and the Gaia class "aperiodic" does not fit. The shape changes, but one cycle looks much like the next (typical correlation 0.76 to 0.91).

**The clock slips and comes back.** The table shows how early or late the fades came, in parts of a cycle.

| When | TESS | ZTF, same season |
|---|---|---|
| December 2018 | +0.08 +- 0.01 (sector 6) | +0.05 +- 0.02 |
| December 2020 | -0.08 +- 0.01 (sector 33) | -0.01 +- 0.01 |
| October 2021 | -0.23 +- 0.01 (sector 44) | -0.16 +- 0.04 |
| November 2021 | -0.19 +- 0.03 (sector 45) | -0.16 +- 0.04 |
| October 2023 | -0.06 +- 0.02 (sector 71) | -0.02 +- 0.03 |
| November 2023 | +0.04 +- 0.01 (sector 72) | -0.02 +- 0.03 |

In late 2021 the fades came about a fifth of a cycle early, which is 7 to 9 hours. Two telescopes show this independently. In the ZTF season of 2022 to 2023 they were back at the old phase. The entry says that all ZTF seasons agree within about 0.1 cycles. That is true for the others, but not for this one.

**The early fades are longer fades.** In 2021 the light began to drop about 0.55 cycles before the usual middle, against 0.2 to 0.3 in the other sectors. The end moved less. So extra dust seems to have gathered ahead of the usual cloud. The cloud as a whole did not simply speed up.

| Sector | Start of the fade | End of the fade | Time below half |
|---|---|---|---|
| 6 | -0.20 | +0.34 | 55% |
| 33 | -0.24 | +0.06 | 31% |
| 44 | -0.56 | +0.10 | 67% |
| 45 | -0.53 | +0.03 | 48% |
| 71 | -0.19 | +0.15 | 35% |
| 72 | -0.32 | +0.28 | 51% |

**What this means.** Fades that fill a third to two thirds of a cycle and change their length cannot come from an eclipsing star or planet. Dust fits. Averaged over years, the clock has kept its phase since Gaia began in 2014. Free clouds on slightly different orbits would drift away and not return. This supports the idea of the entry, that something fixed holds the dust, such as the magnetic field of the spinning star. It does not prove it.

## Controls

- **Shuffled nights.** I mixed the nights within each season 40 times and searched again. The strongest false signal was 0.07 in r and 0.08 in g. The real one has 0.36 and 0.26.
- **Night gaps.** ZTF also shows 2.667 and 0.613 days. These are side effects of observing once a night. TESS has no such gaps and shows only the 1.59-day cycle.
- **Right star.** The TESS signal lies within 0.16 pixels (3 arcseconds) of the dipper in every sector. The two brighter neighbours are 0.8 to 1.6 pixels away.
- **Two ways to measure TESS.** A fit of all stars and a plain sum of nine pixels give the same phases to 0.005.
- **Twice the period.** ATLAS lists 3.186 days. If that were right, every second cycle should look more alike than neighbours do. It does not.

## Limits

- The depth in TESS is not reliable, because brighter stars share the pixels. I used only times and shapes.
- The phase is that of a smooth wave fitted to the fades. When the shape changes, this phase moves too. The start and end times show what really changed.
- The errors of the TESS phases cover only the scatter between cycles within one sector.
- The star's own spin is still not measured. In the bright parts of sectors 33 and 71 the light is almost flat, so starspots do not show clearly.
- Sector 43 has no usable pixels at this position.
- I did not test the age or the group of the star.

## Next steps

A spin period from spectra would decide whether the dust turns with the star. Several nights in a row in two colours, for example with a 1 m telescope network, would show whether the front edge of the fade is made of finer dust.
