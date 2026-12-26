# Test plan: is the Giant Arc there in DESI?

Written before any DESI or new-SDSS count inside the arc was looked at. Frozen at the time in the last line.

## The claim (Lopez, Clowes & Williger 2022, MNRAS 516, 1557)
- 44 + 11 magnesium absorbers at redshift 0.742 to 0.862, found in the Zhu & Menard list (SDSS DR7 and DR12 quasars).
- Point excess 1.3 +- 0.3 (tree method, the one the authors prefer) or 0.9 +- 0.6 (convex hull). They set mass excess = point excess and get 1.8e18 + 3.4e17 Suns.
- They ask for "independent corroboration by an independent tracer".

## What we already knew when writing this
- First look (24 Dec): red galaxies within 1 degree of the arc's points on the sky are 2.3% above the field, random places scatter by 9.2%.
- A Zenodo note of 21 Dec 2026 (Prashanth BN) finds no strong red-galaxy excess on the Big Ring and Giant Ring with photometric redshifts. It does not test the arc.
- Only design numbers have been computed since: volumes, coverage, number of sightlines, average rates.

## Volumes (fixed by the authors' own recipe, nothing tuned)
- Primary, "hull": convex hull of spheres around the members, radius = half the mean tree link, for the 44 and the 11 separately. 4.2e7 Mpc3. This is the volume behind the authors' mass.
- Secondary, "tube": everything within that same radius of the tree links. 1.0e7 Mpc3.
- Distances use the paper's cosmology (H0 = 70, Om = 0.27).

## Test 1. Same gas, new sightlines (primary)
- Sightlines: DESI DR1 main/dark quasars and SDSS DR16Q quasars at 0.882 < z < 3.0 that the Zhu & Menard list never searched, leaving out any within 60 arcsec of an arc member. One spectrum per quasar: the one with the higher expected yield.
- Absorbers: DESI DR1 absorber catalogue v1.0 and Anand et al. 2021, all entries, repeats on one quasar within dz 0.003 merged.
- Expected number: survey-wide yield per sightline by spectrum quality (20 classes for DESI, S/N classes for SDSS) and redshift, calibrated outside RA 195-232, Dec 31-47, summed over each sightline's path through the volume.
- Result: excess = observed / expected - 1. Scatter from counting plus the same volume dropped at random places on the sky.
- Claim ruled out if an excess of 1.0 (the claim minus its own error) would give so few absorbers in under 1 case in 1,000. Claim confirmed if the excess is above zero at 3 sigma and compatible with 1.0 or more. Anything else is inconclusive.

## Test 2. Galaxies (primary)
- DESI DR1 red galaxies (LRG clustering catalogue v1.5, 0.742 < z < 0.862) against its random points, same volume, weights as released.
- Scatter: 25 public AbacusSummit DESI mocks at the same place, and random placements in data and mocks.
- If the mass excess is 1.3 the galaxy excess must be at least 1.3 (more if red galaxies are clustered more strongly than matter, which they are). Ruled out if the measured value is more than 5 sigma below 1.0. Confirmed if it is 1.0 or more within errors.
- Emission-line galaxies and quasars (z > 0.8 part only) are secondary.

## Test 3. Could DESI have seen it?
- Plant arcs of the same shape with mass excess 1.3, 1.0, 0.5, 0.2 and 0.1 in the mocks and at random places in the data, and in the sightline test. Report the share recovered at 3 sigma. The null result counts only if at least 99% of arcs at strength 1.0 are recovered.

## Test 4. Does the gas follow the galaxies at all?
- Over the rest of the survey, same redshift slice: are absorbers more common where red galaxies are more common, on the scale of the tube radius (31 Mpc) and larger? If there is no relation at 5 sigma, Test 2 loses its force and only Test 1 counts.

## Test 5. Same recipe elsewhere
- Run the authors' 95 Mpc linking on the same absorber list over the rest of the sky and slices that DESI covers. Measure the DESI galaxy excess of the other large groups the same way. This shows what a chance group looks like.

## Checks
- DESI spectra of the original arc quasars: are the original absorbers there? (If not, we are testing the wrong place.)
- Repeat with: hull and tube, DESI only, SDSS only, strong lines only (rest width above 0.6 A), other cosmology, alternative member on the double sightline, LRG randoms file 0 and 1.
- A second, separately written analysis.

## Reporting
- Every test above is reported whatever it shows. Both volumes are reported. Limits are given as 95% upper limits.
- Other claimed structures get their own plan before their counts are looked at.
Frozen: 2026-12-25 02:33 UTC
