---
parent: gaia-dr4-3340527779312131584
id: companion-is-brown-dwarf-sized
title: "TESS confirms the 67-minute eclipsing binary, and the companion is the size of a brown dwarf"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "Seven TESS sectors show the same eclipses every 67.17 minutes. A model of the eclipses makes the dark companion 0.086 +- 0.003 solar radii. That is too small for a star and fits an old brown dwarf. Its mass is not measured yet."
reproduce:
  command: cd findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized && python3 tess.py && python3 fold.py && python3 phys.py all 8000 main .25 1.30
  files:
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/tess.py
      label: "Downloads and measures the TESS cutouts"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/fold.py
      label: "Period search and folds"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/tess_folded_input.csv
      label: "Folded TESS light by sector"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/par.csv
      label: "Photometry table of the entry (ZTF and Gaia)"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/model.py
      label: "Eclipse model"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys.py
      label: "Joint fit"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys_main.json
      label: "Main fit"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys_tess.json
      label: "TESS alone"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys_notess.json
      label: "ZTF and Gaia alone"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys_u15.json
      label: "Weaker limb darkening"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys_u35.json
      label: "Stronger limb darkening"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/phys_coslaw.json
      label: "Other rule for the lit side"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/roche.py
      label: "Check of the stretched-star term"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/day.py
      label: "Temperature of the lit side"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/day.json
      label: "Results for the lit side"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/mr.py
      label: "Sizes of small stars and brown dwarfs"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/cool_bodies.txt
      label: "Sizes from the BHAC15 models"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/lam.py
      label: "Velocities from two LAMOST spectra"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/lam.json
      label: "LAMOST results"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/wings.py
      label: "Velocities from line wings only"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/wings.json
      label: "Line wing results"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/plot.py
      label: "Makes the plot data"
    - path: findings/followups/gaia-dr4-3340527779312131584/code/companion-is-brown-dwarf-sized/plot.json
      label: "Plot data"
  data_inputs: "TESS full-frame cutouts (TESScut), sectors 6, 43, 44, 45, 71, 72 and 98; ZTF and Gaia DR4 photometry as tabulated by the entry; two LAMOST DR10 spectra (obsid 506005080 and 939005017); BHAC15 models (BHAC15_iso.GAIA, saved as bhac15.dat for mr.py)"
plot:
  mode: scatter
  x_label: "Orbital phase (0 = dark companion in front)"
  y_label: "Relative light in TESS"
  series:
    - label: "TESS, six sectors (errors about 0.3%)"
      color: "#2563eb"
      style: points
      points:
        - [0.017, 0.8374]
        - [0.05, 0.8745]
        - [0.083, 0.921]
        - [0.117, 0.9422]
        - [0.15, 0.9653]
        - [0.183, 0.9689]
        - [0.217, 0.9897]
        - [0.25, 1.0018]
        - [0.283, 1.0085]
        - [0.317, 1.0135]
        - [0.35, 1.0236]
        - [0.383, 1.0344]
        - [0.417, 1.022]
        - [0.45, 1.0064]
        - [0.483, 0.9845]
        - [0.517, 0.9832]
        - [0.55, 0.9991]
        - [0.583, 1.0272]
        - [0.617, 1.0303]
        - [0.65, 1.0269]
        - [0.683, 1.0156]
        - [0.717, 1.006]
        - [0.75, 1.0042]
        - [0.783, 0.9921]
        - [0.817, 0.9818]
        - [0.85, 0.958]
        - [0.883, 0.9499]
        - [0.917, 0.9253]
        - [0.95, 0.8791]
        - [0.983, 0.8367]
    - label: "Eclipse model"
      color: "#dc2626"
      style: line
      points:
        - [0.0, 0.8172]
        - [0.0125, 0.8215]
        - [0.025, 0.8338]
        - [0.0375, 0.8525]
        - [0.05, 0.875]
        - [0.0625, 0.898]
        - [0.075, 0.9178]
        - [0.0875, 0.9329]
        - [0.1, 0.9434]
        - [0.1125, 0.9499]
        - [0.125, 0.9541]
        - [0.1375, 0.9583]
        - [0.15, 0.9627]
        - [0.1625, 0.9673]
        - [0.175, 0.972]
        - [0.1875, 0.9767]
        - [0.2, 0.9815]
        - [0.2125, 0.9862]
        - [0.225, 0.9909]
        - [0.2375, 0.9954]
        - [0.25, 0.9998]
        - [0.2625, 1.004]
        - [0.275, 1.0081]
        - [0.2875, 1.0119]
        - [0.3, 1.0154]
        - [0.3125, 1.0187]
        - [0.325, 1.0218]
        - [0.3375, 1.0247]
        - [0.35, 1.0272]
        - [0.3625, 1.0296]
        - [0.375, 1.0317]
        - [0.3875, 1.0335]
        - [0.4, 1.0335]
        - [0.4125, 1.0307]
        - [0.425, 1.0247]
        - [0.4375, 1.0154]
        - [0.45, 1.0036]
        - [0.4625, 0.9916]
        - [0.475, 0.9814]
        - [0.4875, 0.9746]
        - [0.5, 0.9722]
        - [0.5125, 0.9746]
        - [0.525, 0.9814]
        - [0.5375, 0.9916]
        - [0.55, 1.0036]
        - [0.5625, 1.0154]
        - [0.575, 1.0247]
        - [0.5875, 1.0307]
        - [0.6, 1.0335]
        - [0.6125, 1.0335]
        - [0.625, 1.0317]
        - [0.6375, 1.0296]
        - [0.65, 1.0272]
        - [0.6625, 1.0247]
        - [0.675, 1.0218]
        - [0.6875, 1.0187]
        - [0.7, 1.0154]
        - [0.7125, 1.0119]
        - [0.725, 1.0081]
        - [0.7375, 1.004]
        - [0.75, 0.9998]
        - [0.7625, 0.9954]
        - [0.775, 0.9909]
        - [0.7875, 0.9862]
        - [0.8, 0.9815]
        - [0.8125, 0.9767]
        - [0.825, 0.972]
        - [0.8375, 0.9673]
        - [0.85, 0.9627]
        - [0.8625, 0.9583]
        - [0.875, 0.9541]
        - [0.8875, 0.9499]
        - [0.9, 0.9434]
        - [0.9125, 0.9329]
        - [0.925, 0.9178]
        - [0.9375, 0.898]
        - [0.95, 0.875]
        - [0.9625, 0.8525]
        - [0.975, 0.8338]
        - [0.9875, 0.8215]
        - [1.0, 0.8172]
evidence:
  - label: "TESS period"
    value: "strongest signal at 21.438 cycles per day (67.17 minutes), found without using the entry"
  - label: "Every second orbit"
    value: "the same: chi-square 9.8 for 12 points, so the orbit is not 134 minutes"
  - label: "Size of the companion"
    value: "0.086 +- 0.003 solar radii (hot star of 0.47 suns); TESS alone 0.084, ZTF and Gaia alone 0.088"
  - label: "Smallest stars"
    value: "at least 0.099 solar radii at 0.08 suns in standard models"
  - label: "Gravity of the hot star"
    value: "log g 5.55 +- 0.02 from the eclipses; LAMOST spectrum gives 5.59"
  - label: "LAMOST velocities"
    value: "pipeline values differ by 97 km/s, but glowing gas spoils the lines; not usable"
---

The entry finds a hot subdwarf star that is eclipsed every 67 minutes by a dark companion. It used 219 brightness values from ZTF and Gaia. It argues that the companion must be near or below the limit between stars and brown dwarfs, because a larger body would not fit into the orbit. I checked the eclipses with TESS, which the entry did not use, and measured the size of the companion.

## Findings

**TESS sees the same binary.** The star is in seven TESS sectors from 2018 to 2025. A search without the entry's period gives 21.438 cycles per day, the same value. The signal has the same strength in every sector. Odd and even orbits look the same, so the true orbit is 67 minutes and not 134.

**The companion is small.** I fitted a physical model to all data together: a hot star, a dark body that is lit by it, and their eclipses. It fits every data set about as well as the errors allow.

| Quantity | All data | TESS alone | ZTF and Gaia alone |
|---|---|---|---|
| Companion radius (suns) | 0.086 +- 0.003 | 0.084 +- 0.003 | 0.088 +- 0.003 |
| Hot star radius (suns) | 0.190 +- 0.005 | 0.188 +- 0.006 | 0.191 +- 0.005 |
| Tilt of the orbit (degrees) | 68.9 +- 0.5 | 69.6 +- 0.7 | 68.5 +- 0.6 |
| Gravity of the hot star (log g) | 5.55 +- 0.02 | 5.56 +- 0.02 | 5.55 +- 0.02 |

The hot star is taken to have 0.47 +- 0.03 solar masses, the usual value. The last two columns share no brightness data, and they agree. The gravity was not put in. The LAMOST spectrum gives 5.59, so the model passes an outside check.

**This size fits a brown dwarf, not a star.** In standard models the smallest stars (0.08 suns) have 0.099 solar radii. Old brown dwarfs of 0.06 to 0.07 suns have 0.086 to 0.090. The measured size is 4 sigma or more below the smallest star. A hot star of 0.40 suns would make it 0.082, and one of 0.55 suns 0.091. This supports the entry, and it is a stronger argument than the one it used. The companion fills only about 75% to 90% of the room it has.

**The mass is still open.** The stretched shape of the hot star gives a hint of the companion's mass, but the answer depends on how the lit side is described.

| Rule for the lit side | Companion mass | Radius | Quality of fit |
|---|---|---|---|
| Evenly scattering ball | 0.093 +- 0.012 suns | 0.086 | same |
| Simple cosine | 0.051 +- 0.008 suns | 0.085 | same |

The data cannot tell the two rules apart. So the mass is somewhere from 0.04 to 0.12 suns, and only the size counts as measured.

**The lit side is very hot.** It returns 9% of the hot star's light in green and 12% in TESS. That means about 20,000 to 22,000 degrees K. Simple heating gives 18,000 on average and 20,000 at the point below the star. The colour trend is right, and the values are slightly high, which is not unusual for such simple estimates.

**Existing spectra cannot give the mass.** LAMOST took two spectra. The first covers nearly a full orbit, so its velocity averages out. The second covers 30 minutes on the side where the star approaches. The LAMOST pipeline values, +38 and -60 km/s, look like a strong orbital motion. They should not be used. The star lies behind glowing gas, and the hydrogen lines hold leftover gas light in 2016 and a hole from too much sky removed in 2021. Sodium lines from gas in space, which must not move, shift by -150 +- 50 km/s in the same comparison. The line wings alone give -15 +- 25 and -12 +- 31 km/s. That is too coarse for the expected change of 30 to 55 km/s.

## Controls

- **Separate data.** TESS alone and ZTF with Gaia alone give the same sizes.
- **Edge darkening.** Weaker or stronger darkening of the star's edge moves the companion's radius by less than 0.001.
- **Stretched shape.** I checked the strength of this effect with a full calculation of the star's shape. It agrees with the simple formula to 5%.
- **TESS brightness.** The scale of the signal was free in each sector. It came out within 10% of what the star's known brightness gives.

## Limits

- The radius rests on the assumed mass of the hot star. It grows only with the cube root of that mass.
- The size of a heated brown dwarf can be somewhat larger than in models without heating. That would allow a lighter or younger one.
- Both bodies were treated as round for the eclipses. The companion may be slightly stretched.
- TESS eclipses come 0.5 to 0.8 minutes early against the entry's timetable in four of six sectors, and on time in two. TESS clock corrections are made for the centre of the detector and not for each star, which can cause shifts of this size. I left the times free and draw no conclusion from them.
- Sector 6 has 30-minute exposures and was used only as a check.
- The ZTF and Gaia values are the ones tabulated by the entry.

## Next steps

Spectra over one orbit with a larger telescope would give the mass. The hot star should move by 43 km/s each way for a companion of 0.05 suns, and by 77 km/s for 0.095 suns. Exposures should be 5 minutes or shorter. The gas light must be removed with sky taken close to the star.
