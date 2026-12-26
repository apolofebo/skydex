# Plan 4: weigh the giants with the cosmic microwave background, and count SDSS and imaging galaxies in them

Frozen 2026-12-25 05:17 UTC, before any of these maps was looked at in the giants' places.
Code at that time: weigh.py sha256 b88dd93af4237996dc775048cd62c1f56347dc22634e3f63a4b9711b5beff7b7, sdss_galaxies.py sha256 f6bebcb701375573c0969b85f98bdb32f30427989416c1635d7fae530d874eda.

## Why
Gas clouds and red galaxies are only markers. The light of the cosmic microwave background is bent by all matter on its way,
dark matter included. If a giant holds as much extra matter as its discoverers report, the lensing map of the Planck satellite
(PR4, Carron, Mirmelstein & Lewis 2022) must show it. This also covers the Big Ring and all of the Giant Ring, which DESI DR1 has
not seen. The discoverers give a mass excess for two of them: Giant Arc 1.8e18 + 0.34e18 Suns, Huge-LQG 3.4e18 Suns. Both assume
that matter is as crowded as its markers. For the others the same assumption is made here.

## What was known before this plan
- The arc: no excess in new gas or in DESI galaxies (plans 1 and 3). The Giant Ring: none in the 41% that DESI has seen.
- Prashanth BN (Zenodo 25501314, 21 December 2026) found +1.8 +- 3.5% (imaging galaxies) and +7.6 +- 5.9% (SDSS eBOSS) in a shell of the
  Giant Ring, and could not decide on the Big Ring; the centre used there is 81 Mpc from the ring's own ellipse.
- We found no earlier weighing of the arc or the rings. For quasar groups there is a preliminary look (Friday 2020, thesis) and a
  study of the Huge-LQG in CMB temperature (Romano et al. 2015).

## Volumes and claims (extra density)
Giant Arc 1.30 (hull of member spheres); Big Ring 0.75 in 21.8 million Mpc3, here a band 59 Mpc wide along the ellipse of the paper;
Giant Ring 0.40 (predicted ring; from its 3.28 sigma), 0.51 (seen by eye), 0.40 (without the arc); Huge-LQG 1.12 (main part and
branch); U1.28 0.83; U1.11 0.55. The 137 groups of the arc's own recipe: each with the excess that its discovery light shows (average
0.75).

## Sensitivity (random places and orientations only)
| Volume | Lensing: scatter, claim in scatters | SDSS eBOSS galaxies | imaging galaxies |
|---|---|---|---|
| Giant Arc | 0.240, 5.4 | 0.081, 16 (89% seen) | 0.095, 14 |
| Big Ring | 0.297, 2.5 | 0.098, 7.6 (90%) | 0.094, 8.0 |
| Giant Ring | 0.203, 2.0 | 0.057, 7.0 (98%) | 0.071, 5.6 |
| Giant Ring, seen by eye | 0.204, 2.5 | 0.060, 8.5 (95%) | 0.073, 7.0 |
| Giant Ring without the arc | 0.247, 1.6 | 0.064, 6.3 (99%) | 0.087, 4.6 |
| Huge-LQG | 0.150, 7.5 | | |
| U1.28 | 0.184, 4.5 | | |
| U1.11 | 0.179, 3.1 | | |
| all six giants together, as a share of the claims | 0.091, 11 | | |
| the same in the softer reading | 0.175, 5.7 | | |
| 137 groups together, as a share of their discovery excess | 0.028, 36 | | |

Softer reading: clouds gather 1.5 times and quasars 2.3 times more strongly than matter, so the extra matter is smaller by that factor.
Published values for such clouds are 1.1 to 1.4.
Control, already looked at: matter marked by imaging galaxies at redshift 0.6 to 1 comes back at 1.04 +- 0.05 of its expected weight.

## The rule
For each line: ruled out at the claimed strength if the result + 3 scatters is below the claim (1 for the sums); confirmed if the result
is above 3 scatters and the claim lies within 3 scatters of it; anything else is undecided. The 95% upper limit is result + 1.645
scatters. The two sums are the main lensing results. A single line that cannot reach 3 scatters even with a result of zero (Big Ring
and Giant Ring in lensing) cannot rule out anything by itself.

## Variants, reported whatever they show
The 2018 lensing map (PR3) instead of PR4, for every line.
