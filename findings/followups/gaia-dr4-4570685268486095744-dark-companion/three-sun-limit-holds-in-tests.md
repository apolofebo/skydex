---
parent: gaia-dr4-4570685268486095744-dark-companion
id: three-sun-limit-holds-in-tests
title: "The limit of about 3 solar masses holds: my own code repeats it, and tests on 200 real stars support both the method and the data"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Separate code gives the same limit, 3.0 suns. The entry worries about the first and last months of Gaia, but 101 steady stars nearby show no extra errors then. In 100 known orbits with part hidden, the true mass never fell outside the limit. Spectra are still needed."
reproduce:
  command: cd findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests && python3 profile.py && python3 target.py
  files:
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/getast.py
      label: "Downloads the Gaia DR4 epoch astrometry"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/red.py
      label: "One position per transit"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/neigh.py
      label: "Errors by date in steady stars nearby"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/limit.py
      label: "Test of the mass limit on real orbits with part hidden"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/profile.py
      label: "Fit quality for each companion mass"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/bayes.py
      label: "Orbit solver and probability calculation"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/target.py
      label: "Probability calculation for this star, with variations"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/truth.py
      label: "Same calculation on real orbits with part hidden"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/gaia_transits.csv
      label: "The 114 Gaia transits, from the entry"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/near_used.csv
      label: "Steady stars nearby (240 selected, 102 downloaded)"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/orb_used.csv
      label: "Stars with known orbits (150 selected, 102 downloaded)"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/profile.csv
      label: "Plotted curves"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/shared.csv
      label: "Mean error of the nearby stars on each scan"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/neigh.json
      label: "Results of neigh.py"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/limit.json
      label: "Results of limit.py"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/profile.json
      label: "Results of profile.py"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/target.json
      label: "Results of target.py"
    - path: findings/followups/gaia-dr4-4570685268486095744-dark-companion/code/three-sun-limit-holds-in-tests/truth.json
      label: "Results of truth.py"
  data_inputs: "Gaia DR4 epoch astrometry, source table and two-body orbit table (ESA Gaia archive); the reduced transits of the target are the ones published with the entry"
plot:
  mode: scatter
  x_label: "Mass of the dark companion (suns)"
  y_label: "How much worse it fits than the best mass (chi-square)"
  series:
    - label: "All Gaia data"
      color: "#dc2626"
      style: line
      points:
        - [2.0, 56.96]
        - [2.3, 37.73]
        - [2.6, 25.45]
        - [3.0, 15.41]
        - [3.5, 8.54]
        - [4.0, 4.96]
        - [5.0, 1.98]
        - [6.0, 0.96]
        - [8.0, 0.32]
        - [10.0, 0.13]
        - [15.0, 0.01]
        - [20.0, 0.0]
    - label: "Without the first and last months"
      color: "#2563eb"
      style: line
      points:
        - [1.2, 43.4]
        - [1.4, 23.34]
        - [1.6, 12.05]
        - [1.8, 5.73]
        - [2.0, 2.32]
        - [2.3, 0.27]
        - [2.6, 0.03]
        - [3.0, 0.4]
        - [3.5, 0.72]
        - [4.0, 0.89]
        - [5.0, 1.06]
        - [6.0, 1.14]
        - [8.0, 1.23]
        - [10.0, 1.27]
        - [15.0, 1.31]
        - [20.0, 1.33]
    - label: "Limit used (16)"
      color: "#6b7280"
      style: line
      points:
        - [1.2, 16]
        - [20, 16]
evidence:
  - label: "Lightest dark companion, all data"
    value: "2.97 suns (chi-square rise of 16) and 3.46 (rise of 9); the entry has 3.0 and 3.5"
  - label: "Without the first and last months"
    value: "1.53 and 1.69 suns; the entry has 1.5 and 1.7"
  - label: "Errors in the first and last months"
    value: "1.03 and 1.00 times the stated errors (101 steady stars nearby)"
  - label: "Test on real orbits"
    value: "768 cuts of 100 known orbits: the true mass was never worse by 16, and once by 9"
  - label: "Most likely mass"
    value: "not measurable yet; estimates come out several times too high when little of the orbit is seen"
---

The entry finds that this star is swung around by something dark of at least 3 suns. It names one main weakness: the limit falls to 1.5 suns when the first and last months of Gaia data are left out. A neutron star would then fit. It also says that its simulations cannot rule out a rare fault in real data. I tested both points on real stars.

## Findings

**The limit comes out the same.** I wrote my own orbit solver and ran it on the 114 published Gaia transits.

| Data | Rise of 16, mine | Entry | Rise of 9, mine | Entry |
|---|---|---|---|---|
| All | 2.97 | 3.0 | 3.46 | 3.5 |
| Without first and last months | 1.53 | 1.5 | 1.69 | 1.7 |

Masses are in suns, for a star of 0.85 suns. The best orbit has the same misfit as in the entry, 81 for 114 transits.

**The first and last months are good data.** I reduced 102 stars within 0.6 degrees, of similar brightness, that sit on the same Gaia scans. 101 of them are steady. For each I fitted a plain path and looked at what was left, by date.

| Period | Transits | Real scatter / stated error |
|---|---|---|
| Before 2015.3 | 945 | 1.03 |
| 2015.3 to 2019.6 | 9,566 | 0.96 to 1.03 |
| After 2019.6 | 1,009 | 1.00 |

Neighbours measured in the same scan also show no shared shift. The typical shared shift is 0.02 to 0.03 mas in every period, about what chance gives. The target's errors are near 0.13 mas per transit.

The target agrees with this. Adding its 17 transits from those months raises the misfit of the best orbit by 16.6, which is what 17 good transits should do. So I see no reason to leave these months out, and the limit from all data is the one to use.

**The method holds on real stars.** Gaia DR4 has thousands of stars whose full orbit is known. I took 100 with periods of 2.8 to 4.1 years, hid part of each orbit, and asked how badly the true mass then fits. The entry counts a mass as excluded when the misfit rises by 9 or 16.

| Part of the orbit left | Cuts | True mass worse by more than 9 | By more than 16 |
|---|---|---|---|
| 30% to 50% | 76 | 0 | 0 |
| 60% to 90% | 692 | 1 (by 9.1) | 0 |
| All | 768 | 1 | 0 |

This is what a sound rule should give. The limit of 3 suns uses the stricter value of 16.

**There is no useful "most likely" mass.** I also computed the full probability of each mass. For this star the middle value is about 50 suns, with a 95% range of 11 to 175. That should not be quoted. I ran the same calculation on the real stars with part of the orbit hidden. With 40% of the orbit left, in the four stars with a strong enough signal, the middle value was 3 to 26 times the true mass. With 85% left it was right to 4% in the typical star. Gaia has probably seen less than half of this orbit. The entry was right not to quote a best mass.

**What this means.** With all data, one white dwarf or one neutron star is too light. Two neutron stars of 1.4 suns each (2.8 in total) fit worse by about 20, so they are disfavoured, but they stay possible if the visible star is lighter (the entry gives 2.7 suns for a star of 0.6). A black hole is the simplest reading.

## Controls

- **Independent code.** The solver treats the problem in a different way from the entry (exact solution of the linear part, then a search), and reaches the same best fit and limits.
- **False bends.** In the steady stars, a slow bend in the path improves the fit by 3.4 in the typical star, as chance should give, and by 41 at most. In the target the orbit improves it by 5,800.
- **Half the data.** Odd and even transits alone each give the same picture.

## Limits

- The target's transits are the ones reduced by the entry. I did not reduce them again. The comparison stars were reduced with the same rules in my own code.
- The known orbits have light companions of 0.1 to 0.7 suns, shorter periods and weaker signals than the target. No star with a known heavy companion and such a long orbit was available as a test.
- Only 76 cuts leave half of the orbit or less, which is the case closest to the target.
- Steady neighbours can show faults shared by the field. They cannot rule out a fault of this one star, such as a close faint star that Gaia did not separate.
- I did not recheck the SDSS, PTF, ZTF and Pan-STARRS positions, or the mass of the visible star.

## Next steps

Spectra remain the deciding test, as the entry says. One now and one a year later would show a change of several km/s for most of the orbits that fit. The first spectrum should also be searched for a second set of lines. In the entry, "the main weakness" can be softened: the first and last months look as reliable as the rest.
