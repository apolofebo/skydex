---
parent: gaia-dr4-tess-four-ellipsoidal-compact-binaries
id: starspots-change-the-wave
title: "The nearest system (38.7 pc): its tidal wave nearly doubles between sectors, so starspots matter and 44 sigma is too strong"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "For Gaia DR4 3719202126535830912 the half-orbit wave is 7.0 parts per thousand in one TESS sector and 13.6 in the other, and it falls by a third within 19 days. A steady tide cannot do that. A tide is still likely, and the companion is 0.96 Suns (95% range 0.85-2.06)."
reproduce:
  command: cd findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave && python3 get.py && python3 get2.py && python3 audit.py && python3 windows.py && python3 spotq.py && python3 spots.py && python3 mass.py && python3 linewidth.py
  files:
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/get.py
      label: "Gaia velocities and TESS full-frame photometry"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/get2.py
      label: "Sector 23 two-minute light curve"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/audit.py
      label: "Orbit, waves per sector, eclipse search with controls"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/windows.py
      label: "Wave in stretches of about five orbits"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/spotq.py
      label: "Choice of control stars"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/spots.py
      label: "Spot waves of the control stars"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/mass.py
      label: "Companion mass with spots allowed"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/linewidth.py
      label: "Line widths of other close binaries"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/results.json
      label: "Orbit, wave and eclipse numbers"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/windows.csv
      label: "Wave per stretch (plotted points)"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/spot2.csv
      label: "Control stars measured"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/spots_out.csv
      label: "Waves of all control stars"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/controls_used.csv
      label: "Controls kept"
    - path: findings/followups/gaia-dr4-tess-four-ellipsoidal-compact-binaries/code/starspots-change-the-wave/mass.json
      label: "Mass ranges and control statistics"
  data_inputs: "Gaia DR4 visit velocities, Gaia DR3 positions and rotation table, TESS sector 23 two-minute light curve, TESScut full-frame images"
plot:
  mode: scatter
  x_label: "Days from the start of the sector"
  y_label: "Half-orbit wave, cosine part (parts per thousand)"
  series:
    - label: "Sector 23 (2020)"
      color: "#1d4ed8"
      style: line
      points:
        - [2.56, 7.85]
        - [5.35, 7.48]
        - [8.51, 7.17]
        - [11.22, 7.18]
        - [19.32, 6.54]
        - [22.21, 5.94]
        - [25.19, 7.53]
    - label: "Sector 50 (2022)"
      color: "#b91c1c"
      style: line
      points:
        - [2.07, 15.68]
        - [5.01, 14.85]
        - [7.87, 14.0]
        - [18.39, 11.79]
        - [21.07, 10.89]
    - label: "Entry: 8.92 for both"
      color: "#6b7280"
      style: line
      points:
        - [0, 8.92]
        - [27, 8.92]
evidence:
  - label: "Orbit, refitted from 18 Gaia velocities"
    value: "0.6616056 +/- 0.0000015 d, 154.0 +/- 1.4 km/s"
  - label: "Half-orbit wave (cosine part)"
    value: "7.0 parts per thousand in sector 23, 13.6 in sector 50"
  - label: "Change inside sector 50"
    value: "15.7 to 10.9 parts per thousand in 19 days"
  - label: "Spots alone, 12 control stars"
    value: "half-period wave is typically 11% of the main spot wave; largest 5.9 parts per thousand"
  - label: "Companion mass with spots allowed"
    value: "0.96 solar masses; 68% 0.89-1.24, 95% 0.85-2.06 (entry: 1.07, 0.93-1.41)"
  - label: "Smallest possible companion mass"
    value: "0.88 +/- 0.02 solar masses, from the velocities"
---

This follow-up covers only the first of the entry's four new systems, Gaia DR4 3719202126535830912. It is the nearest and brightest (38.7 pc, G = 9.15).

## Findings

**The orbit holds up.** The 18 Gaia velocities give 0.6616056 +/- 0.0000015 d and 154.0 +/- 1.4 km/s, as in the entry. For a 0.77 solar-mass star the companion is at least 0.88 +/- 0.02 solar masses. This does not depend on the light curve.

**The half-orbit wave is not steady.** A tide has the same height on every orbit. I fitted the wave in each sector, with the main spot wave and slow trends fitted at the same time.

| TESS sector | Main spot wave | Half-orbit wave, cosine part | Entry's value |
|---|---|---|---|
| 23 (2020) | 64 | 7.0 | 8.3 +/- 0.06 |
| 50 (2022) | 43 | 13.6 | 12.8 +/- 0.11 |

All values are in parts per thousand. The full-frame images of sector 23 give the same wave as the two-minute data (8.1 for the total height in both). The entry's own two values also differ by far more than their errors, yet it combines them as 8.92 +/- 0.20 and quotes 44 sigma.

The wave also changes inside one sector. In sector 50 it falls steadily from 15.7 to 10.9 in 19 days (see the plot). Something other than the tide must be adding to it. This star has large spots, and spots make a half-period wave too.

**How much can spots add?** I measured fast-rotating dwarfs of similar colour from the Gaia rotation table that carry no Gaia binary flag. After removing blended and badly fitted cases, 17 sector light curves of 12 stars were left.

- The half-period wave is typically 11% of the main spot wave (68% range 6-16%). The largest is 5.9 parts per thousand.
- The target's ratio is 13% in sector 23, which 7 of the 17 controls reach or exceed. It is 32% in sector 50, which none of them reaches.
- For the target's spots this means a spot error of about 6 parts per thousand in sector 23 and 4 in sector 50. The entry uses about 0.2.

**A tide is still likely.** Sector 50 is stronger than any control. The wave also has its low points near the times when the two bodies line up, as a tide should, in both sectors (29 and 6 degrees off, out of 360). Two random phases would both be that close about 3% of the time. The tide is therefore supported, but at nothing like 44 sigma.

**The companion mass.** I drew 400,000 random systems with random tilts and kept them according to how well they match the wave.

| Errors on the wave | Companion mass | 68% range | 95% range |
|---|---|---|---|
| 0.2 parts per thousand, no spots | 0.92 | 0.87-1.01 | 0.85-1.16 |
| Spots as in the controls | 0.96 | 0.89-1.24 | 0.85-2.06 |
| Wave ignored, velocities only | 1.11 | 0.90-2.65 | 0.86-23 |

The entry gives 1.07 (0.93-1.41). That agrees with the middle row, so its main mass result survives. The no-spot case does not fit the two sectors at all. A white dwarf remains the natural reading if the companion is a single dark body. The chance of more than 1.38 solar masses is about 10%, before counting how common each kind of object is.

**Two other checks.**

- *Eclipses:* none seen. With the companion behind the star, the light changes by +223 +/- 95 parts per million, which is a slight rise. The largest of 32 control phases is 435.
- *Doppler boosting:* it cannot be tested here. A dark companion predicts 2.0 parts per thousand, but the spots contribute +62 and -29 at the same phase in the two sectors. So, for this star, boosting does not show that the companion is dark. That rests on the entry's brightness argument, which I did not test.

## Limits

- There are only two TESS sectors, so the spot error comes mostly from other stars. Only 4 of the 17 control light curves have a main wave above 30 parts per thousand, and most of the controls spin more slowly than the target.
- The choice of controls matters. One light curve that I dropped, because a neighbour adds as much light as the star itself, has a half-period wave of 11.7 parts per thousand, half its main wave.
- Some controls may have undetected companions. That would make the spot wave look larger than it is.
- I assumed the spot wave grows in step with the main spot wave.
- I used the first-order tidal formula, with a 5% error on it, 4% on the star's radius and 5% on its mass. A star swollen by activity, or one with extra light from another star, could fall outside these.
- Gaia DR4 gives a line width of 85 +/- 2 km/s, while a 0.72 solar-radius star locked to the orbit should show at most 55. I do not read this as evidence against the entry: in 100 other small close binaries, 38% have an excess at least as large. It does mean the width cannot be used to fix the tilt.
- The other three systems were not tested.

## Next steps

A few high-resolution spectra around one orbit would show whether a second set of lines is present, which tests the pair-of-small-stars option directly. More TESS sectors would average the spots down.
