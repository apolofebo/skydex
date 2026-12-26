---
parent: gaia-dr4-3112602038233556736
id: binary-signs-hold-in-harder-test
title: "The 101-minute binary passes a harder test: three small signs of a companion appear together"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "A star stretched by a dark companion must show three tiny signals at the 101-minute orbit, each with a known sign. In ZTF and Gaia all three appear. None of 1,477 made-up periods does as well. Spectra are still needed."
reproduce:
  command: cd findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test && python3 pred.py && python3 test.py && python3 null.py
  files:
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/roche.py
      label: "Light curve of a star stretched by a companion"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/pred.py
      label: "Expected signals for 120 binaries"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/pred.json
      label: "Expected signals"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/nb.py
      label: "Downloads ZTF light curves of neighbours"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/corr.py
      label: "Corrects each ZTF image with the neighbours"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/star.csv
      label: "Corrected ZTF photometry of the star"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/par.csv
      label: "Photometry table of the entry (used for Gaia)"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/test.py
      label: "Joint fit, made-up periods and added signals"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/test.json
      label: "Results of the main test"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/null.py
      label: "Shuffle test and each telescope alone"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/null.json
      label: "Results of the shuffle test"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/drift.py
      label: "Does the clock keep time"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/drift.json
      label: "Results by year"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/size.py
      label: "Expected distance"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/temp.py
      label: "Color of a hot pulsating star"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/fold.py
      label: "Folded curve of the plot"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/fold.json
      label: "Points of the plot"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/harm.py
      label: "First look at all bands and TESS"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/tess.py
      label: "TESS cutouts"
    - path: findings/followups/gaia-dr4-3112602038233556736/code/binary-signs-hold-in-harder-test/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
  data_inputs: "ZTF light curves of the star and 51 neighbours (IRSA); Gaia DR4 G photometry as tabulated by the entry; TESS cutouts, sectors 7, 33, 87 and 111; Castelli-Kurucz model atmospheres"
plot:
  mode: scatter
  x_label: "Orbital phase (0 = dark companion in front)"
  y_label: "Brightness left after removing the main signal (mmag, positive = fainter)"
  series:
    - label: "ZTF and Gaia, 10 bins (errors about 1.1 mmag)"
      color: "#2563eb"
      style: points
      points:
        - [0.05, 2.11]
        - [0.15, -2.46]
        - [0.25, -0.77]
        - [0.35, -0.36]
        - [0.45, -0.79]
        - [0.55, -1.04]
        - [0.65, 3.28]
        - [0.75, 2.22]
        - [0.85, 0.59]
        - [0.95, 2.12]
    - label: "Binary model (0.47 + 0.8 suns, tilt 50 degrees)"
      color: "#6b7280"
      style: line
      points:
        - [0.0, 2.931]
        - [0.02, 2.643]
        - [0.04, 2.138]
        - [0.06, 1.462]
        - [0.08, 0.682]
        - [0.1, -0.12]
        - [0.12, -0.862]
        - [0.14, -1.47]
        - [0.16, -1.89]
        - [0.18, -2.093]
        - [0.2, -2.081]
        - [0.22, -1.883]
        - [0.24, -1.554]
        - [0.26, -1.166]
        - [0.28, -0.794]
        - [0.3, -0.511]
        - [0.32, -0.372]
        - [0.34, -0.41]
        - [0.36, -0.629]
        - [0.38, -1.003]
        - [0.4, -1.482]
        - [0.42, -1.995]
        - [0.44, -2.465]
        - [0.46, -2.816]
        - [0.48, -2.985]
        - [0.5, -2.931]
        - [0.52, -2.643]
        - [0.54, -2.138]
        - [0.56, -1.462]
        - [0.58, -0.682]
        - [0.6, 0.12]
        - [0.62, 0.862]
        - [0.64, 1.47]
        - [0.66, 1.89]
        - [0.68, 2.093]
        - [0.7, 2.081]
        - [0.72, 1.883]
        - [0.74, 1.554]
        - [0.76, 1.166]
        - [0.78, 0.794]
        - [0.8, 0.511]
        - [0.82, 0.372]
        - [0.84, 0.41]
        - [0.86, 0.629]
        - [0.88, 1.003]
        - [0.9, 1.482]
        - [0.92, 1.995]
        - [0.94, 2.465]
        - [0.96, 2.816]
        - [0.98, 2.985]
        - [1.0, 2.931]
evidence:
  - label: "Signals at the orbit"
    value: "-1.4 +- 0.5, +0.5 +- 0.5 and +1.5 +- 0.5 mmag; binary models give -0.7 to -2.5, +1.0 to +3.6 and +1.1 to +2.1"
  - label: "Against no companion"
    value: "binary models favoured by about 900 to 1; 0 of 1,477 made-up periods and 0 of 1,000 shuffles do as well"
  - label: "Color test"
    value: "green/red strength 0.99 +- 0.04; a binary gives 1.02 to 1.04, a hot pulsating star about 1.1"
  - label: "Distance"
    value: "models put it at 1,700 to 3,100 pc; Gaia gives about 2,500 pc"
  - label: "TESS"
    value: "of no use here: a star 11 times brighter lies within one pixel"
  - label: "Not shown"
    value: "no velocity has been measured; a small fourth signal expected from a binary is not seen"
---

The entry reports a hot star that brightens and dims by 8% every 50.5 minutes. It reads this as a star stretched by a heavy unseen white dwarf, seen from two sides in each 101-minute orbit. The other option is a single star that pulsates every 50.5 minutes. The entry's main hint for a binary was one tiny signal at 2.7 sigma. I worked out what else a binary must show, and looked for all of it at once.

## Findings

**A binary makes a prediction.** I computed the light of a star stretched by a dark companion, for 120 combinations of masses, tilt and temperature. 100 of them can make the observed 8% signal. All of those also give three small signals that a pulsating star has no reason to show.

| Signal | Cause | Binary models | Measured |
|---|---|---|---|
| Once per orbit, side on | the star moving towards us looks brighter | -0.7 to -2.5 mmag | -1.4 +- 0.5 |
| Once per orbit, end on | the pointed end is darker | +1.0 to +3.6 | +0.5 +- 0.5 |
| Three times per orbit | the stretched shape is not even | +1.1 to +2.1 | +1.5 +- 0.5 |
| Three times, side on | nothing | 0 | +0.2 +- 0.5 |

All three have the right sign, and the one that should be zero is zero. A binary with the dark companion on the wrong side fits far worse.

**Chance is unlikely.** I compared the 100 models with "no signal" and averaged over all of them. The data favour a binary by about 900 to 1.

| Test | How often as good as the real data |
|---|---|
| 1,477 made-up periods | 0 |
| 1,000 shuffles at the real period | 0 |

Gaia alone gives about 60 to 1 and ZTF alone about 5 to 1, so both telescopes point the same way.

**The colour test is weaker than stated.** The entry rejects pulsation at 8 sigma because the signal is equally strong in green and red. That compares with cool pulsating stars, where the ratio is about 1.33. For a hot star, model atmospheres give only about 1.09 to 1.10 when just the temperature changes. I measure 0.99 +- 0.04 with corrected ZTF images, and 1.04 +- 0.04 without the correction. A binary gives 1.02 to 1.04. So a hot pulsating star is disfavoured by 1.5 to 3 sigma from colour, not 8. The new signals above are the stronger argument.

**The distance fits.** To be stretched this much the star must have a radius of 0.17 to 0.27 suns. A hot star of that size, with dust set by its colour, would be 1,700 to 3,100 pc away. Gaia gives about 2,500 pc (2,200 to 2,900) after its usual correction.

**What kind of orbit.** The brightening from motion gives a speed of 260 +- 110 km/s. Models with a tilt near 50 to 60 degrees fit best, with speeds of 280 to 370 km/s.

**The clock is steady.** Over 11 years the period changes by less than 3 parts in 10 million per year. The shrinking expected from gravitational waves is about 100 times too small to see.

## Controls

- **Neighbours.** I corrected each ZTF image with up to 51 stars nearby. Without the correction, and with only the cleanest images, the odds fall to about 100 to 1.
- **Clean images only, with the correction:** about 1,000 to 1.
- **Error sizes.** At made-up periods the scatter is about 14% larger than the stated errors. The counts in the table above already include this. The odds do not, so read them as rough.
- **Added signals.** A typical binary signal added at 120 made-up periods was found nearly every time. The real gain in fit (19) is on the low side of what these give (15 to 59, middle 33).
- **Entry's data.** My ZTF download has the same 1,115 clean images, and my times agree to a few milliseconds.

## Limits

- **One expected signal is missing.** Most models also give -0.3 to -1.7 mmag four times per orbit. I find +0.3 +- 0.5. Counting it, the odds drop to about 230 to 1.
- **The end-on signal is weak.** It is only 1 sigma on its own. The case rests on all signals together.
- **Other explanations.** The odds compare binary models with a pure single pulsation. A pulsating star with a second, exactly half-speed rhythm was not modelled.
- **Model limits.** The companion gives no light and does not heat the star. The star rotates in step with the orbit.
- **TESS cannot help.** It has four sectors, but a star 11 times brighter lies 0.8 pixels away and one 46 times brighter 1.4 pixels away.
- The Gaia brightness values are the ones tabulated by the entry.

## Next steps

Two spectra 50.5 minutes apart remain the deciding test, as the entry says. They should be taken at phases 0.25 and 0.75, where the star moves fastest. The speed should differ by about 560 to 730 km/s. The timetable of the entry is still good to under a minute in 2027. In the entry, "8 sigma" against pulsation should be limited to cool pulsating stars.
