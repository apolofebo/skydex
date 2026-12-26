---
parent: tyc-67-354-1-eblm-eclipsing-binary
id: second-eclipse-and-radius
title: "A second eclipse shows the light of the small companion, whose radius is 0.23 Suns, not 0.19"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "TESS shows a 0.19% second eclipse exactly half an orbit after the main one. The companion therefore glows like a cool red dwarf, near 3,150 K. The eclipse shapes put the main star at 1.31 solar radii and the companion at 0.23, larger than the 0.19 in the entry."
reproduce:
  command: cd findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius && bash get.sh && python3 audit.py && python3 ffi.py && python3 stars.py
  files:
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/audit.py
      label: "Both eclipses, controls, position, joint fit"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/ffi.py
      label: "Eclipse depths from the full-frame images with our own neighbour removal"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/stars.py
      label: "Share of the second eclipse on the target and the neighbour; sizes and masses"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/get.sh
      label: "Downloads the TESS files"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/results.json
      label: "Depths, controls and fit"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/ffi.json
      label: "Full-frame image numbers"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/stars.json
      label: "Star sizes, masses and light shares"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/folded.csv
      label: "Folded eclipses and model (plotted points)"
    - path: findings/followups/tyc-67-354-1-eblm-eclipsing-binary/code/second-eclipse-and-radius/gaia_dr4_orbit.csv
      label: "Gaia DR4 orbit with its uncertainties"
  data_inputs: "TESS SPOC 2-minute files (MAST, fetched by get.sh), TESScut, Gaia DR3 and DR4"
plot:
  mode: scatter
  x_label: "Hours from half an orbit after the main eclipse"
  y_label: "Brightness (% of normal)"
  series:
    - label: "TESS, 15-minute means"
      color: "#1d4ed8"
      style: points
      points:
        - [-6.0, 99.9989]
        - [-5.75, 99.9878]
        - [-5.5, 100.0071]
        - [-5.25, 100.0086]
        - [-5.0, 99.979]
        - [-4.75, 100.0222]
        - [-4.5, 100.0269]
        - [-4.25, 99.9776]
        - [-4.0, 99.999]
        - [-3.75, 100.0452]
        - [-3.5, 99.9987]
        - [-3.25, 99.9934]
        - [-3.0, 100.0306]
        - [-2.75, 100.0523]
        - [-2.5, 99.9714]
        - [-2.25, 100.0554]
        - [-2.0, 99.9532]
        - [-1.75, 100.0351]
        - [-1.5, 99.9475]
        - [-1.25, 99.8596]
        - [-1.0, 99.804]
        - [-0.75, 99.7781]
        - [-0.5, 99.8476]
        - [-0.25, 99.8103]
        - [0.0, 99.8235]
        - [0.25, 99.8055]
        - [0.5, 99.8206]
        - [0.75, 99.8406]
        - [1.0, 99.7812]
        - [1.25, 99.8542]
        - [1.5, 99.9145]
        - [1.75, 99.9847]
        - [2.0, 100.0017]
        - [2.25, 99.9748]
        - [2.5, 99.94]
        - [2.75, 100.0051]
        - [3.0, 99.9583]
        - [3.25, 100.02]
        - [3.5, 99.9812]
        - [3.75, 99.9811]
        - [4.0, 99.9843]
        - [4.25, 100.0047]
        - [4.5, 100.0333]
        - [4.75, 99.9846]
        - [5.0, 99.9838]
        - [5.25, 99.9572]
        - [5.5, 100.0186]
        - [5.75, 99.9948]
        - [6.0, 100.0271]
    - label: "Joint fit"
      color: "#b91c1c"
      style: line
      points:
        - [-6.0, 100.0]
        - [-5.75, 100.0]
        - [-5.5, 100.0]
        - [-5.25, 100.0]
        - [-5.0, 100.0]
        - [-4.75, 100.0]
        - [-4.5, 100.0]
        - [-4.25, 100.0]
        - [-4.0, 100.0]
        - [-3.75, 100.0]
        - [-3.5, 100.0]
        - [-3.25, 100.0]
        - [-3.0, 100.0]
        - [-2.75, 100.0]
        - [-2.5, 100.0]
        - [-2.25, 100.0]
        - [-2.0, 100.0]
        - [-1.75, 99.9976]
        - [-1.5, 99.9454]
        - [-1.25, 99.854]
        - [-1.0, 99.8126]
        - [-0.75, 99.812]
        - [-0.5, 99.812]
        - [-0.25, 99.812]
        - [0.0, 99.812]
        - [0.25, 99.812]
        - [0.5, 99.812]
        - [0.75, 99.812]
        - [1.0, 99.8121]
        - [1.25, 99.8459]
        - [1.5, 99.936]
        - [1.75, 99.9956]
        - [2.0, 100.0]
        - [2.25, 100.0]
        - [2.5, 100.0]
        - [2.75, 100.0]
        - [3.0, 100.0]
        - [3.25, 100.0]
        - [3.5, 100.0]
        - [3.75, 100.0]
        - [4.0, 100.0]
        - [4.25, 100.0]
        - [4.5, 100.0]
        - [4.75, 100.0]
        - [5.0, 100.0]
        - [5.25, 100.0]
        - [5.5, 100.0]
        - [5.75, 100.0]
        - [6.0, 100.0]
evidence:
  - label: "Data checked"
    value: "TESS 2-minute data, sectors 31 and 109: 10 main and 11 second eclipses"
  - label: "Second eclipse"
    value: "0.188 +/- 0.010% deep in the joint fit; the largest of 50 control windows is 0.040%"
  - label: "Its time"
    value: "0.01 +/- 0.04 h from exactly half an orbit"
  - label: "Orbit"
    value: "e cos w = 0.0002 +/- 0.0007; the Gaia DR4 eccentricity is 0.064 +/- 0.030"
  - label: "Main star"
    value: "1.31 +/- 0.04 solar radii, for a mass of 1.06 +/- 0.06"
  - label: "Companion"
    value: "0.216 +/- 0.011 solar masses, 0.229 +/- 0.008 solar radii, about 3,150 K"
---

## Findings

**The question.** The parent entry reports a 3.1% eclipse every 3.58 days, caused by a small companion of about 0.21 solar masses. It says that no deep second eclipse appears half an orbit later, and quotes a 0.10% offset there against 0.26% scatter. That scatter is for short averages. Averaging all the TESS data gives a far tighter test.

**There is a second eclipse.** I used the parent's period and time without changing them, and fitted a smooth curve to the light on either side of each half-orbit point.

| Measurement | Depth |
|---|---|
| Mean of 11 events | 0.184 +/- 0.023% |
| Sector 31 alone | 0.196% |
| Sector 109 alone | 0.169% |
| Joint fit with the main eclipse | 0.188 +/- 0.010% |
| 50 control windows at other phases | scatter 0.022%, largest 0.040% |

It has the same length as the main eclipse and a flat bottom, as expected when the small star goes fully behind the large one. Ten of the 11 events are between 0.14 and 0.30% deep. The other, at the edge of a data gap in sector 109, shows 0.003%.

**It is on the right star.** A star of nearly equal brightness lies 36" away. I took the pixel pattern of the main eclipse as a template and fitted it to the second eclipse at both positions. Relative to the main eclipse, the second is 0.063 +/- 0.005 on the target and 0.006 +/- 0.005 on the neighbour. In sector 31 alone the neighbour value is 0.009 +/- 0.002, still only a seventh of the target's.

**The orbit is circular within the errors.** Gaia DR4 lists an eccentricity of 0.064 +/- 0.030. Taken at face value, with its listed angle, it would put the second eclipse 1.2 hours early. It is 0.01 +/- 0.04 hours from the half-way point. This gives e cos w = 0.0002 +/- 0.0007, and the eclipse lengths give e sin w = -0.02 +/- 0.02. Gaia's value is only 2.1 times its own error, so there is no conflict with a circular orbit.

**The companion is larger than stated.** The entry assumes a main star of 1.05 solar radii and gets 0.19 for the companion. The length and slope of the eclipses measure the main star's mean density directly: 0.47 +/- 0.04 of the Sun's.

| Quantity | Parent entry | This work |
|---|---|---|
| Main star radius (Sun = 1) | about 1.05 | 1.31 +/- 0.04 |
| Companion radius (Sun = 1) | about 0.19 | 0.229 +/- 0.008 |
| Companion mass (Sun = 1) | about 0.21 | 0.216 +/- 0.011 |

I used the Gaia mass of 1.06 for the main star, with an error of 0.06. The distance agrees with the larger size: G = 11.43 at 298.5 pc is about 1.9 times the Sun's light before any dust correction, which needs a radius of 1.23-1.31 for a surface at 5,900-6,100 K. The TESS input catalogue lists 1.34.

The companion's surface gravity does not depend on the assumed mass. The eclipses and the Gaia velocity give log g = 5.05 +/- 0.03. A radius of 0.19 would make the companion unusually small for its mass, while 0.23 is ordinary for a red dwarf of this mass.

**Its temperature.** The ratio of the two depths gives the companion 6.2 +/- 0.4% of the main star's surface brightness in the TESS band. Treating both as simple glowing bodies, with a main star at 5,800-6,200 K, the companion is at 3,100-3,210 K. That fits the M4 type in the entry.

## Limits

- The controls overlap one another, so they are not 50 independent tests.
- The depths rely on the TESS pipeline's correction for the 36" neighbour. My own correction on the full-frame images gives a main eclipse 2-4% shallower with the image-model method, and 4-9% shallower with simple apertures. A 4% change would lower the companion's radius by about 2%.
- Starspots on the main star change the brightness by about 0.5% and are not modelled. Spots outside the eclipsed strip make the main eclipse look deeper.
- The temperature uses simple glowing bodies instead of model spectra, so its real error is larger than the range quoted.
- Sector 5 cannot extend the timing: the star lies about 4 pixels off the edge of the detector there.

## Next steps

A few precise velocities would improve the mass, which now rests on Gaia's 3.4% velocity error. An infrared second eclipse would be clearly deeper and would fix the temperature.
