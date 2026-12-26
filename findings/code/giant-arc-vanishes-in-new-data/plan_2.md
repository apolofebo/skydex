# Second test plan: the older giant quasar groups, and a real wall as a control

Written after the Giant Arc results were known, but before any DESI or gas count inside the volumes below was looked at. Only expected numbers (from random points and average yields) were computed. Frozen at the time in the last line.

## Structures
Member lists from the papers' own tables, volumes by the authors' own recipe (convex hull of spheres around the members, radius = half the mean tree link), their cosmology (H0 = 70, Om = 0.27). My rebuild gives their published link lengths exactly (66.0, 65.1, 67.7, 77.5 Mpc).

| structure | members | redshift | claimed excess | expected quasars (DESI) | expected gas clouds |
|---|---|---|---|---|---|
| Huge-LQG, main + branch (Clowes+ 2013) | 56 + 17 | 1.174 to 1.371 | +1.20 and +1.54 | 167 + 38 | 48.7 + 10.2 |
| Huge-LQG, one volume | 73 | same | +0.40 | 429 | 115.0 |
| Clowes-Campusano group U1.28 (Clowes+ 2012) | 34 | 1.187 to 1.423 | +0.83 | 355 | 74.5 |
| U1.11 (Clowes+ 2012) | 38 | 1.004 to 1.201 | +0.55 | 458 | 97.7 |

DESI DR1 covers only about a third of the Huge-LQG on the sky and half of the other two. The gas sightlines cover all of them.

## Tests
- A. Gas: magnesium clouds in all DESI DR1 and SDSS DR16 sightlines (the discovery used quasars, not gas, so every sightline is new information). Same code as for the arc, calibrated outside RA 155-173, Dec -3 to 24.
- B. Quasars: DESI DR1 quasar clustering catalogue v1.5 against its random points, leaving out every quasar of the SDSS DR7 catalogue with i <= 19.1, because those made the discovery.
- C. Emission-line galaxies (z < 1.6), where covered. Secondary.
- D. The discovery sample itself (SDSS DR7 quasars, i <= 19.1) through the same code. It should give back the claimed excess.
- Scatter: the same volumes at random places, counting errors otherwise.

## Rules
- Primary number: gas excess in main + branch for the Huge-LQG, and in the single volume for the other two.
- The authors equate quasar excess with mass excess. Ruled out if the gas excess is more than 3 sigma below the claimed one. I also report the softer reading, where quasars are more clustered than matter and gas shows only 0.6 of their excess.
- Confirmed if the gas or quasar excess is above zero at 3 sigma and compatible with the claim. Otherwise inconclusive.

## Control: does a known real wall pass the same test?
- Sloan Great Wall. Groups with 10 or more galaxies from the published SDSS catalogue (Tempel+ 2017), 0.055 < z < 0.100. Link them with the same relative length as the arc (0.80 times the mean separation), take the group that holds the wall (RA about 202, Dec about -1, and RA about 184, Dec about +3), build the volume by the same recipe.
- Count DESI DR1 bright galaxies in it against their random points. The control passes if the excess is above +0.5 at more than 5 sigma.

## Not tested, and why
- Big Ring and Giant Ring: DESI DR1 has almost no data there, and the Big Ring was found with all SDSS sightlines, so few new ones exist.
- Giant GRB ring: 9 bursts, no density claimed.
- Hercules-Corona Borealis wall: 14 of 31 bursts in 11% of the sky at 1.6 < z < 2.1. If I can rebuild the circle from the public burst list I compare the DESI quasar density inside and outside it. Secondary. Fujii (Serbian Astronomical Journal) did this with SDSS quasars.
Frozen: 2026-12-25 02:58 UTC
