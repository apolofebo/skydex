---
parent: wdj0629-2805
id: skymapper-panstarrs-clock-test
title: "The star faded by 22% in violet light, in step with the clock, but Pan-STARRS does not show the wave before 2014"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-24
summary: "SkyMapper images show the star 0.27 mag fainter in violet in March 2019 than in March 2018, as the 1.75-year clock predicts and several times the change in green light. Pan-STARRS (2011-2014) shows no wave on that strict clock, so the clock may drift."
reproduce:
  command: cd findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test && python3 audit.py
  files:
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/audit.py
      label: "Calibration on field stars, fixed-clock test, controls"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/robust.py
      label: "Stress tests of the Pan-STARRS result"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/posthoc.py
      label: "Gaia-only period carried back; writes visits.csv"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/fetch.py
      label: "How the input tables were downloaded"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/results.json
      label: "Half-heights and visit values"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/robust.json
      label: "Results of the stress tests"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/posthoc.json
      label: "Results for longer periods"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/visits.csv
      label: "Plotted points"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/sm.csv
      label: "SkyMapper exposures, target and comparison stars"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/sm_m.csv
      label: "SkyMapper mean magnitudes"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/ps1_detection.csv
      label: "Pan-STARRS exposures of the target"
    - path: findings/followups/wdj0629-2805/code/skymapper-panstarrs-clock-test/ps1_field_det.csv
      label: "Pan-STARRS exposures of comparison stars"
  data_inputs: "SkyMapper DR4 (TAP), Pan-STARRS DR2 (MAST), both included; lightcurves.csv of the finding"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Brightness relative to the mean of each series (%)"
  series:
    - label: "SkyMapper v (violet)"
      color: "#7c3aed"
      style: points
      points:
        - [2018.215, 12.49]
        - [2019.192, -12.49]
    - label: "SkyMapper u (ultraviolet)"
      color: "#0891b2"
      style: points
      points:
        - [2018.215, 22.29]
        - [2019.192, -21.47]
        - [2020.087, -0.82]
    - label: "SkyMapper g"
      color: "#15803d"
      style: points
      points:
        - [2014.851, -0.72]
        - [2018.215, 3.15]
        - [2018.261, 1.33]
        - [2020.707, -3.76]
    - label: "Pan-STARRS g"
      color: "#b45309"
      style: points
      points:
        - [2011.022, 1.82]
        - [2012.049, 0.6]
        - [2013.111, -3.16]
        - [2014.012, -1.4]
        - [2014.146, 2.15]
evidence:
  - label: "New data"
    value: "SkyMapper DR4 (2014-2021) and Pan-STARRS DR2 (2010-2015); neither is used in the finding"
  - label: "Violet (SkyMapper v)"
    value: "0.27 mag fainter in 2019.19 than in 2018.21; 0 of 71 comparison stars change as much"
  - label: "Ultraviolet (SkyMapper u)"
    value: "half-height 24 +/- 4% on the published clock; 0 of 28 comparison stars as large"
  - label: "Green, 2018-2020 (SkyMapper g)"
    value: "half-height 3.0 +/- 1.2%, as published, but 8 of 70 comparison stars are as large"
  - label: "Green, 2011-2014 (Pan-STARRS g)"
    value: "half-height 0.0 +/- 0.7% on the published clock, where 3.4% is expected"
  - label: "Longer period"
    value: "the 1.82 yr that Gaia alone prefers gives 1.6 +/- 1.3% in Pan-STARRS g: not excluded"
---

## Findings

I tested the published clock (period 1.748 yr, maximum at 2019.84) on two surveys the parent entry does not use. The period and phase were fixed. Every exposure was calibrated on stars in the same images, and the same fit was run on those stars as a control.

**The change is several times larger in violet and ultraviolet.** The clock puts the star near maximum in March 2018 and past minimum in March 2019.

| SkyMapper band | Visits | Half-height on the clock | Comparison stars as large |
|---|---|---|---|
| u (ultraviolet) | 3 | 23.8 +/- 3.7% | 0 of 28 |
| v (violet, about 384 nm) | 2 | 15.7 +/- 5.0% | 0 of 71 |
| g | 4 | 3.0 +/- 1.2% | 8 of 70 |
| r | 4 | 1.2 +/- 1.2% | 27 of 66 |

In violet the star faded by 0.27 mag, about 22%, between the two visits. The comparison stars scatter by 0.09 mag. The g and r values match the published 3.4% and 1.3%, but on their own they are not significant.

**This favours metals over dust.** The parent entry could not exclude dust in front of the star. Ordinary dust dims violet only slightly more than green, not by about five times. A jump that steep next to the calcium H and K lines is what an uneven surface with metals would give, and the star is classed as DZ. This is an inference from broad filters and not a spectrum.

**Pan-STARRS does not show the wave on the strict clock.** It observed the star in g on five visits from 2011 to 2014, mostly before Gaia started.

| Test (Pan-STARRS g) | Result |
|---|---|
| Half-height on the published clock | 0.0 +/- 0.7% (3.4% expected) |
| Chi-square, 4 degrees of freedom | 9.1 for no wave, 23.1 for the published wave |
| Period from 1.718 to 1.778 yr | -0.6 to +1.0% |
| Leaving out one visit at a time | -1.7 to +1.1% |
| A 3.4% wave added to 25 comparison stars | recovered at 3.4% (median), 1.9% at worst |

The r, i, z and y bands show no significant wave either, but they are expected to be weak.

**A clock that is not strict would explain both.** Gaia alone prefers 1.82 yr, which the parent entry notes as a tension of about 2 sigma. After seeing the Pan-STARRS result, I carried Gaia's own best wave back instead. It gives 1.6 +/- 1.3% at 1.82 yr and 2.8 +/- 1.6% at 1.84 yr, which agrees with a wave of normal height. So Pan-STARRS argues against one fixed period of 1.75 yr since 2011. It does not argue against the wave.

## What remains weak

- The violet result is one change between two visits, and the ultraviolet has three. They agree with the clock but do not show a repeat.
- Some of the 2018 u and v exposures carry a SkyMapper quality flag (16). Without them the violet half-height is 14.7 +/- 7.0% (0 of 20 as large). The ultraviolet then loses its 2018 visit and is not significant (14.1 +/- 10.2%).
- The two u exposures in early 2020 average close to the mean, where the clock predicts a bright star.
- Pan-STARRS has only five g visits, and no wave is itself a mediocre fit. One badly calibrated visit would matter, although leaving out any one does not restore the wave.
- The longer-period test was chosen after seeing the data.
- Catalina data (2005-2013) are too noisy to help, so I did not use them.

**Next step.** A spectrum near a predicted maximum and another near a minimum, covering the calcium H and K lines, should show a large difference. The clock should be refitted with a drifting period before choosing the dates.
