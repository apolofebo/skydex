# Limits on unseen moons of Uranus, Webb 2025

## Quick check
`python3 check_limits.py` needs plain Python only and no download. It prints the smallest moon that would be found at some distances and counts how many fake moons came back.

## Tables
**limits.csv**: distance from the centre of Uranus, radius of the smallest moon found half the time and 9 times out of 10, share of the orbit that lies in the images, and the search used. `ring zone`: 41,000 to 54,500 km, moon and ring patterns fitted together. `inner`: 55,000 to 140,000 km. `outer`: beyond 140,000 km. An empty cell means that this level is not reached, because part of the orbit is outside the images.

**fake_moons.csv**: 904 fake moons beyond 54,000 km. `flux_rel_U1`: brightness relative to S/2025 U1. `response`: signal gained per unit of brightness. `SN_recovered`, `SN_without_fake`: signal divided by its error at the same place with and without the fake moon. `coverage`: share of the exposures used. `set` says at which stage the fake moon was added: inner ones and those of the outer search in visit 2 before the second cleaning, those of the outer search in visit 1 only after the light of the large moons was removed. Fake moons in the ring zone are a separate test and are not in this table.

Sizes assume that a moon reflects light like S/2025 U1, taken as 4.5 km in radius (its discoverers give 4 to 5 km for a reflectivity of 10 to 5 percent). For another reflectivity p, multiply the radius by the square root of (p of S/2025 U1 / p).

A moon counts as found above 5.6 sigma in one visit or 7.0 sigma in both together (inner), 6.3 and 7.5 (outer), and 7.0 in both together (ring zone, where the highest of 74 impossible pairings reached 6.99).

## The full chain
The scripts in `pipeline/` are the working scripts, kept as they were run. They expect a folder `work/` with the scripts in `work/code/`, the data in `work/data/` and results in `work/out/`; `work/wA/` holds the fake moon runs and `work/wD/` the ring zone. Packages: numpy, scipy, numba, astropy, jplephem.

Data: MAST, JWST programmes 6379 (observation 1) and 9482, NIRCam F150W2, `_uncal` files and the matching CRDS reference files; JPL orbit files ura115 and ura182 (short extracts are enough).

1. `s3get.py`, `ramp.py`, `step1.py`, `step2.py`: read the raw files, correct them, take out the fixed background.
2. `astro1.py`, `astro2.py`, `orbfit.py`, `orbone.py`: find the known moons; pointing and orbits. `geom.py`: geometry used by all.
3. `epsf.py`, `decomp.py`, `decomp3.py`, `refit.py`, `pass2.py`, `decomp4.py`: measured star shape, light of the large moons and the sky, second cleaning.
4. Inner search: `prep4.py`, `search4.py`, `pairs.py` (sums along every nearly round orbit, then pairs between the visits).
5. Outer search: `outer1.py`, `outer2.py`, `outer2b.py`, `outer3.py`, `outer4.py`, `outer5.py`.
6. Ring zone: `cfg.py`, `red90.py`, `fit90.py`, `cq.py`, `csolve.py`; fake moons there: `inj2.py`, `injsolve.py`. Final numbers after removing cosmic ray hits: `flib.py`, `refill.py`, `refill2.py`, then `klib.py`, `kA.py`, `kN.py`, `kB.py`, `kC.py`, `kD.py`, `kE.py`, `kP.py`, `kF.py`, `kL.py`, `kG.py`, `kH.py`, `kI.py`.
7. Fake moons: `inj.py`, `run_inj.py`, `run_o1.py`, `late.py`, `ana_inner.py`, `ana_outer.py`.
8. False alarms on impossible orbits: `fa.py`, `faouter.py`, `fapairs.py`, `fapairs_outer.py`.
9. Limits: `limits.py`, `limits_outer.py`; loss for orbits that are not round or not flat: `eloss.py`; brightness scale: `fluxscale.py`.
