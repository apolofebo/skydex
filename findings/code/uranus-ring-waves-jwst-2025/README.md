# Waves in the rings of Uranus, Webb 2025

## Quick check
`python3 check_waves.py` needs plain Python only and no download. It counts the waves, works out the speeds of free waves in the gamma ring from the gravity field of Uranus, repeats this with wrong crest numbers, and compares the two cameras.

## Tables
**waves.csv**: the 123 waves seen in both visits.
- `m`: number of crests. `family_k`: -1 free wave slower than the ring, +1 free wave faster than the ring, 0 rides with the ring, -2 and +2 mixed waves (products of two others).
- `expected_speed`: speed used in the fit, in degrees per day. `visit1_speed`: speed measured inside visit 1 alone, where it could be measured. `two_visit_speed`: speed from linking both visits; whole turns are taken from the expected speed.
- `amp_percent`: height in percent of the ring's mean brightness. `SN`: height divided by its error. `phase_deg`: brightness = height x cos(m x longitude - m x speed x time - phase). Time runs from the epoch of the visit: JD 2460708.568074 and JD 2460955.765057 (TDB, corrected for light travel). Longitude runs from the ascending node of Uranus' equator on the J2000 equator of the Earth.

The quoted errors are statistical. The second visit is short, so allow at least 10 to 20 degrees for its phases. Rings 6, 5 and 4 are partly blended, and so are eta and gamma.

**second_camera.csv**: the 64 strongest waves of each visit, fitted in the short and in the long wavelength camera with the same crest number and speed. This list comes from a search in one visit at a time, so its speeds are rough. It includes the epsilon ring.

## The full chain
The scripts in `pipeline/` are the working scripts, kept as they were run. They expect a folder `work/` with the scripts in `work/code/`, the data in `work/data/` and results in `work/out/`; `work/wB/` and `work/wC/` hold the results of the second camera and of the wave fit. Packages: numpy, scipy, numba, astropy, jplephem, matplotlib.

Data: MAST, JWST programmes 6379 (observation 1) and 9482, NIRCam F150W2 and F322W2, `_uncal` files and the matching CRDS reference files; JPL orbit files ura115 and ura182 (short extracts are enough).

1. `s3get.py`, `ramp.py`, `step1.py`, `step2.py`: read the raw files, correct them, take out the fixed background.
2. `astro1.py`, `astro2.py`, `orbfit.py`, `orbone.py`: find the known moons; pointing and orbits. `geom.py`: geometry used by all.
3. `epsf.py`, `decomp.py`, `refit.py`, `pass2.py`: measured star shape, light of the large moons and the sky, second cleaning.
4. `ringfit.py`, `ringred.py`: ring images turned into brightness around each ring.
5. `ringwave.py`: first search without assumed speeds.
6. `wf.py`, `refine.py`, `modes.py`: joint fit of all waves of a visit, speeds, table.
7. `speeds.py`, `modetest.py`: link between the visits; match with the star occultations of 1977 to 2006. Note: `modetest.py` places the waves driven by moons by the moon positions measured in 2025, so only the free waves test a prediction from the occultations. The chance it prints multiplies single chances and is far too small; do not use it.
8. `curves.py`, `radius.py`, `hi.py`, `eta_corr.py`: radius of the two gamma ring families (rough: single waves scatter more than their errors), waves with many crests, eta ring.
9. Controls: `fake.py` (fake waves), `jack.py` (half the data), `sub6.py` (visit 1 cut to the length of visit 2).
10. `lwcom.py`, `lwpsf.py`, `lwring.py`, `lwring2.py`, `wv.py`, `compare.py`: the same in the long wavelength camera.
11. `moonfilter.py`, `moonfilter2.py`, `limits.py`: search for one unseen moon that drives waves in several rings (finds Cordelia and Ophelia, nothing else).
