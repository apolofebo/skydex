# Plan, frozen before any DR4 pair velocity was looked at (2026-12-24)

Seen before freezing: published papers (listed below), sample sizes, error sizes, the 36-pair result recomputed from the
authors' own table, and two preprints saying that HD 189760 (pair 59) accelerates in DR4 (Bayraktar; Dufoing).
Not seen: any relative velocity of any DR4 pair, for the 36 or for the fresh sample.

Question. Chae et al. 2026 (ApJ 1013, 133) find Gamma = log10 sqrt(G/G_N) = 0.102 (+0.028 -0.021) from 36 pairs, "ruling out Newton".
Others get Newton. Does that anomaly survive (A) better data for the same pairs, (B) a fresh sample chosen by the same
recipe, and (C) a check that needs no model of gravity: a real boost must be equal along all three directions.

Not claimed as new: population tests of DR4 pairs (Eckert, Bayraktar, Kupferberg, Vats, Devine, Xiao, Zimmerman and others),
and the acceleration of HD 189760 (Bayraktar, Dufoing).

## Method
Per pair, the likelihood of Gamma is integrated over Kepler orbits by direct sampling (thermal e, isotropic, random phase, flat in
log a, mass scatter 0.021 dex), i.e. the published model without a Markov chain. MOND expectation: the QUMOND curve T(g_N) printed in
Chae et al. Fig. 1 (seventh-order polynomial).

## A. The same 36 pairs
A0 published table. A1 DR4 positions, proper motions, parallaxes; their velocities along the line of sight.
A2 as A1, but line-of-sight velocities from DR4 only. A3 as A1, dropping pairs where DR4 shows a companion.
"Shows a companion" = either star has a DR4 non-single-star solution (acceleration, orbit, spectroscopic trend), RUWE>1.25,
or rv_renormalised_gof>4 with 10 or more transits.
Main result: A3. Survives if Gamma>0 by 3 sigma. Gone if within 2 sigma of 0 and 0.102 is excluded by 2 sigma. Otherwise undecided.
Also: how often do 36 Newtonian pairs with the same errors give Gamma >= 0.102 (500 simulated sets), with and without
hidden companions at 3, 5 and 10 % of pairs.

## B. Fresh sample
DR4 stars with velocities; d<250 pc; s from 0.2 to 30 kau; parallaxes agreeing within 4 sigma; both RUWE<1.25; no DR4 non-single
flag; ipd_frac_multi_peak<=2; no third star forming a candidate pair; not in a crowded co-moving group (>5 other co-moving stars within
1 pc); main sequence only (Chae-type cut on colour and magnitude, set from the ridge line: within -0.6/+1.0 mag); not among the 306 pairs of Chae et al.
Line of sight: B1 APOGEE for both stars, sigma<0.1 km/s; B2 Gaia DR4, sigma<0.3 km/s. A pair in both uses APOGEE.
Low group g_N<1e-9; control group g_N>10^-8.5 m/s2, s>=0.2 kau.
Photospheric shifts: signed velocity differences regressed on colour and absolute magnitude (sign carries no gravity information).
Velocity errors: calibrated from pairs measured by two surveys, comparing the two values of the same pair difference.
Likelihood = clean orbits + orbits broadened by a kick (three widths, 0.15, 0.5, 1.5 km/s, free fractions) + flat background.
Fits: constant Gamma in the low group; and Gamma = Gamma0 + A*T(g_N) with the control group fixing Gamma0. A=0 Newton, A=1 MOND.
Newton preferred if A within 2 sigma of 0 and A=1 excluded by 3 sigma. MOND preferred if the reverse. Otherwise undecided.

## C. Three directions
From the same pairs, Gamma from the two sky components only and from the line of sight only. Any change in the strength of gravity
moves both alike. D = Gamma_los - Gamma_sky. |D|>3 sigma means velocity errors or hidden companions, not gravity.
Applied to: Chae 36, Chae 75, fresh sample B.

## Checks before opening B
Simulated Newton (A=0) and MOND (A=1) skies using the real separations, masses and errors, with hidden companions. The chain must return
A within 2 sigma of its own scatter in the mean; any bias found is reported and removed.
## Variants to report
e prior alpha=0 and 1.3; a slope -0.6; s<20 kau; d<150 pc; stricter RUWE<1.1; near-equal pairs only.
All departures from this plan go in DEVIATIONS.txt.
