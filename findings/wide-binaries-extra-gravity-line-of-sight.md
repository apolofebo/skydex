---
id: wide-binaries-extra-gravity-line-of-sight
name: Extra gravity in 36 wide star pairs, tested by direction
short_description: The reported 60% gravity boost in wide binaries shows up mainly along our line of sight, not across the sky
claim: >-
  The 60% gravity boost reported for 36 wide star pairs shows up mainly in motion along the line of sight (2.4 times
  Newton), not across the sky (1.11 ± 0.15). In 21 pairs the study left in the shift of starlight at the stars'
  surfaces, and in 18 of them the fainter star seems to recede faster, on average by what the study's own formula
  predicts. Taking that shift out, and one pair with signs of a hidden companion (found by others), gives 1.21 ± 0.15
  times Newton. Reducing the correction of 7 further pairs to its measured size gives 1.09 ± 0.12, or 1.19 ± 0.14 if
  orbits thin out with size as observed. That cannot tell Newton from MOND, the best-known rival theory (1.18). A
  fresh set of 134 pairs cannot either.
claim_type: reanalysis
kind: wide binaries, tests of gravity
uat:
  - Wide binary stars
  - Modified Newtonian dynamics
  - Radial velocity
  - Astrometry
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  survey: auto
  fov_arcsec: 240
  figure: findings/assets/wide-binaries-extra-gravity-line-of-sight/three_directions.webp
  figure_caption: >-
    Relative velocities of the 36 pairs, in units of their circular speed. The circle is the fastest speed Newton's
    gravity can hold. Seen as on the sky, all pairs stay inside. Along the line of sight two break out clearly; once the shift of
    starlight is removed, one is left, by less than its error.
coords:
  ra_deg: 158.0468
  dec_deg: 5.2490
  epoch_mjd: null
identifiers:
  - TYC 259-236-1
  - TYC 259-906-1
  - Gaia DR4 3861880665230888960
  - Gaia DR4 3858878375716469120
  - HD 189739
  - HD 189760
summary_rows:
  - label: across the sky
    value: 1.11 × Newton
    dim: "0.97 to 1.28; the 36 pairs with Gaia DR4 motions"
  - label: line of sight
    value: 2.43 × Newton
    dim: "1.92 to 3.14; same pairs, published velocities"
  - label: difference
    value: 2.5 sigma
    dim: "below the 3 sigma set in advance"
  - label: planned verdict
    value: undecided
    dim: "1.38 ± 0.19 × Newton after dropping 5 pairs with companion signs in DR4"
  - label: starlight shift removed
    value: 1.09 × Newton
    dim: "0.99 to 1.22, without HD 189739/189760; found after publication; 1.21 if the 7 APOGEE pairs keep the study's correction"
  - label: 134 fresh pairs
    value: 1.00 × Newton
    dim: "± 0.12; control pairs 0.90 ± 0.05; MOND strength 0.2 ± 0.6 (0 Newton, 1 MOND)"
viewer_data: {}
reproduce:
  command: python3 findings/code/wide-binaries-extra-gravity-line-of-sight/analyze.py
  files:
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/analyze.py
      label: Main numbers of this entry
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/results.txt
      label: What the scripts printed on 2026-12-25
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/starlight.py
      label: Starlight shift from colour, magnitude and mass, by the study's formula
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/simulate_shift.py
      label: Simulated pairs with the starlight shift left in
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/simulate_fresh.py
      label: Fresh pairs with an exact integral, and simulated skies for their errors
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/simulate.py
      label: Simulated Newtonian and MOND copies of the 36 pairs, with and without hidden companions
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/engine.py
      label: Orbit integral with random orbits
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/exact.py
      label: The same integral without random orbits
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/mixture.py
      label: Fit of the fresh pairs with room for contaminated ones, and the MOND curve
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/select_fresh_pairs.py
      label: Selection cuts of the fresh sample (needs the Gaia DR4 catalogue)
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/make_velocities.py
      label: From radial velocities to line-of-sight motion, with the corrected sign
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/pairs36.csv
      label: Published, Gaia DR4 and shift-corrected velocities of the 75 pairs, the 36 marked
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/fresh_pairs.csv
      label: 134 fresh pairs at low acceleration and 381 control pairs
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/shift_pairs.csv
      label: 253 APOGEE pairs used to measure the starlight shift
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/PLAN.md
      label: Plan fixed before the new velocities were looked at
    - path: findings/code/wide-binaries-extra-gravity-line-of-sight/DEVIATIONS.txt
      label: Every departure from the plan, and the recheck of 2026-12-25
  repo: null
  data_inputs: >-
    Chae et al. 2026 data (Zenodo 22803893); Gaia DR4 gaia_source, nss_acceleration_astro and dr3_neighbourhood;
    SDSS APOGEE DR17 and DR19 velocities
credit:
  observed_by: "ESA Gaia (DPAC), SDSS APOGEE, and the observers of the published velocities (LCO, HARPS, MAROON-X, FIES)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). The 36-pair sample, its velocities and the original claim are by Chae et al. Silva Gasca first reported the one-sided line-of-sight velocities of these pairs and tied them to starlight shifts. Signs of a hidden companion of HD 189760 were reported by Bayraktar and by Dufoing."
data:
  survey: Gaia, SDSS APOGEE
  release: Gaia DR4 (December 2026), SDSS DR17 and DR19
  usage_rules: Public data. Cite Gaia, SDSS and Chae et al. 2026 when reusing.
known_check:
  date: "2026-12-25"
  sources:
    - "Chae et al. 2026, ApJ 1013, 133 (arXiv:2601.21728): the claim"
    - "Silva Gasca, Zenodo 20672128 (June 2026): same 36 pairs; one-sided line-of-sight velocities tied to convection; predicted shift subtracted in 30 pairs, with a warning that single predictions are too uncertain for that; near-equal against unequal pairs; separate sky and line-of-sight values with an excess in both (we do not reproduce the one on the sky)"
    - "Bayraktar, Zenodo 25572511 (v1.2; v1.1 is 25466851): companion of HD 189760; also tried the starlight correction on APOGEE pairs and found that it depends on the sample"
    - "Dufoing, Zenodo 25527777: companion of HD 189760, acceleration check of the other pairs, and the weight of the starlight correction in the TYC pair"
    - "Pasquini et al., arXiv:2610.28220: 64 of 69 pairs with precise velocities fit Newtonian orbits, no anomaly; warns that uncorrected shifts matter if they have a preferred sign and that convective corrections do not carry over reliably to other data without calibration"
    - "Li, Huang & Dong 2023 (arXiv:2307.05291) and Huang et al. 2018 (arXiv:1806.06475): APOGEE velocities minus optical ones rise by 0.29 and 0.26 km/s per 1000 K (partly the same reference stars); by our estimate this offsets most of the correction"
    - "Saad & Ting, arXiv:2603.11015 (no boost in the same data); the reply by Chae, Park & Yoon, arXiv:2610.40388, finds a coding error and gets the boost back; we found no answer yet"
    - "Gaia DR4 population tests on Zenodo, December 2026: 25219861, 25572641, 24962685, 24885330, 24904469 (near Newton); 24798823, 24848141 (undecided)"
    - "Skydex: gaia-mond-wide-binaries, gaia-dr4-12table-wide-binary-mond-test, gaia-dr4-epoch-astrometry-rv-wide-binary-mond-verdict, gaia-dr4-wide-binary-angular-harmonics-holdout (large samples; the first two and the fourth favour Newton, the planned number of the third, 1.10 ± 0.02, lies between Newton and MOND)"
  result: "Known before: the debate, the HD 189760 companion, the one-sided line-of-sight velocities and their link to convection, subtraction of the shift in 30 of the pairs, and a first starlight test in APOGEE pairs. Not found elsewhere: the 36 pairs refitted by direction with the shift handled in all of them, and the fresh sample."
reported_to: "not yet"
---

## Plain-language summary
Some astronomers think very weak gravity is stronger than Newton's law says. Wide star pairs are a good place to look. The 60% excess reported for 36 pairs comes mostly from motion toward and away from us. Most of it goes away once the shift that stars give their own light is corrected at its measured size in all pairs, and one pair with signs of an unseen third star is left out.

## Introduction
Chae et al. (2026) measured gravity from the 3D motion of 36 wide pairs and reported that Newton is ruled out. Their abstract adds that two pairs dominate; the others give 1.21 times Newton. Pasquini et al. and Saad & Ting (both 2026) find no excess; the study's authors dispute the second. Stronger gravity should act alike, on average, along and across our line of sight. The study found its velocity components consistent; we fit gravity to each direction.

## Methods
By a plan fixed in advance, we rebuilt the measurement, replaced the sky motions with Gaia DR4, fitted sky and line of sight separately, and chose a fresh sample of 134 pairs.

The rest was not planned. A star's gravity and the rising gas at its surface shift its light. The study used corrected velocities for 15 pairs; in the other 21 it expected the effect to average out and enlarged the errors. We applied the study's formula to those 21, with temperatures and sizes from colour and brightness. In the 7 APOGEE pairs we shrank the correction to the size seen in 253 other APOGEE pairs and enlarged the errors, as repeated visits demand.

## Results

![Gravity from sky and line-of-sight motion](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/wide-binaries-extra-gravity-line-of-sight/chart.webp)

| Gravity compared with Newton | all directions | sky only | line of sight only |
|---|---|---|---|
| 36 pairs, as published (study: 1.60) | 1.57 (1.41 to 1.76) | 1.12 | 2.43 |
| 36 pairs, Gaia DR4 sky motions | 1.58 (1.43 to 1.76) | 1.11 | 2.43 |
| 31 pairs without companion signs (planned main result) | 1.38 (1.21 to 1.59) | 1.06 | 2.32 |
| 36 pairs, starlight shift handled in all | 1.40 (1.27 to 1.54) | 1.11 | 1.64 |
| The same without HD 189739/189760 | 1.09 (0.99 to 1.22) | 1.11 | 0.97 |
| 134 fresh pairs | 1.00 (0.89 to 1.13) | 0.97 | 0.70 (0.45 to 1.09) |

As published, sky and line of sight differ by 2.5 sigma, below the 3 sigma we had set as the bar. A gap this large appears in 0.1% of simulated Newtonian sets, in 3.4% if the starlight shift is left in, and in 4 to 8% if 5 to 20% of the pairs hide a companion.

In 18 of the 21 uncorrected pairs the fainter star seems to recede faster; random orbits would split evenly. The shift has 1.0 ± 0.2 times the predicted size, and 0.9 ± 0.3 in Gaia DR4's own velocities. The study's 22 other uncorrected pairs, which failed its quality cuts, do not show it (10 of 22). Left in, it raises gravity in simulated Newtonian pairs by 8% overall and by about 40% along the line of sight. APOGEE, which observes in the infrared, shows only 0.20 ± 0.14 of it. Without HD 189739/189760, correcting only the 21 pairs gives 1.21 (1.08 to 1.38), changing only the APOGEE pairs 1.19, both 1.09.

TYC 259-236-1 and TYC 259-906-1 move at 1.6 times the Newtonian limit as published, 1.1 with no correction and 1.2 with the measured one, 0.9 sigma above the limit (error 0.15 km/s, enlarged from 0.10).

## Discussion
By the rules fixed in advance the verdict stays undecided for both samples. The starlight analysis came after publication, with the results known. It carries a formula from one instrument to others, which Pasquini et al. warn against; but half the shift still gives 1.11.

All rows assume, as the study's method implies, equal numbers of pairs per factor of orbit size. Real pairs thin out (El-Badry & Rix 2018, arXiv:1807.06011), which raises the rows by 7 to 10%: 1.09 becomes 1.19 ± 0.14, and 1.00 for the fresh pairs 1.09. The study's MOND curve averages 1.18 here, so these pairs cannot tell the theories apart.

The closer control pairs give 0.90 ± 0.05 instead of 1. Measured against them, the fresh pairs disfavour a 60% boost at 3.1 sigma. This leans on the model for hidden companions: their plain sky speeds are 14 ± 6% above those of the control pairs.

AI-assisted, not peer reviewed; the study's authors have not been contacted.

## Corrections
2026-12-25, after a recheck:

- Superseded: "With both dealt with, the pairs give 1.20 ± 0.13 times Newton". That fit changed only the 7 APOGEE pairs, overlooked the shift in 21 others, and used enlarged APOGEE errors without saying so.
- Superseded: fresh pairs 1.00 (0.85 to 1.19), line of sight 0.78; starlight shift 0.21 ± 0.15. A small perspective term had the wrong sign, the fit range was too narrow, and the errors held numerical noise.
- Wrong: that nobody had tested these pairs by direction, or the starlight correction in APOGEE data. Silva Gasca had done the first, Bayraktar the second.
- Withdrawn: that the published velocities are not in doubt, and a test that was true by construction.

DEVIATIONS.txt has the details.
