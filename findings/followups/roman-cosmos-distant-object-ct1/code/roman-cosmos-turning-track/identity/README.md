# Cross-checks on Roman COSMOS motion

These candidate-specific screens use the first Roman position on November 12 and December 8 and the 12-source exploratory measurement table. They test catalog identity before any subsequent astrometric refinement. The small-body comparisons use two separately maintained catalogs with overlapping observations. Models of known objects are nominal. A missing match is not proof of discovery.

For the dynamical search, keep elliptical rows with semimajor axis ≥12 au and element epochs 35000 < MJD < 61700. The exports yield 9,832 JPL and 9,805 MPC rows. Convert heliocentric elements to the barycentric equatorial frame, integrate a massless particle with DE440s Sun and 8 planets, then apply Roman observer positions and approximate light time. The off-epoch screen propagates roughly to MJD 61200 at eight-day spacing before the short forward model. The two-date RMS minimum was 1,699.9 arcsec (535021) 2014 WL509. Other epochs had a 7,495 arcsec minimum. nearBase and nearOther list the nearest 30 per test. sep2, sep3 and rms are arcseconds based on chord lengths. Dates far from the element epoch and highly uncertain orbits can have large errors. This is a coarse screening test, not a substitute for an official identity check.

The second test refits five state coordinates at fixed line-of-sight speeds from −4.5 to +4.5 km/s in 0.25 km/s steps. Compare the resulting approximate tracks with public positions. Of 8,922,460 raw MPC ITF lines, 62,058 pass the 2024–26, MJD >60500, 141–159° RA, −6 to +10° declination screen. There were no X05 reports in that field after MJD 61310 in the file and no Roman 289 rows in the field. Absence from this file is not evidence of an independent non-detection. Use geocenter for ground observations, observer coordinates for Euclid, and the short Taylor arc for propagation. The nearest ITF, three Skydex Rubin studies (218 positions) and Skydex Euclid COSMOS (382 positions) had separations over 725, 2,866 and 8,820 arcsec respectively. See closest.csv for IDs and sources. These are checks of the stated records only. Times far from the Roman arc have larger prediction errors.

## Replay from this directory in a working copy

Use Python with pandas, NumPy, SciPy, astropy and jplephem. Retrieve the following sources or matching cached releases. The URLs are mutable. The 25 Dec 2026 input digests are in inputs.sha256. The three Rubin and one Euclid tables are credited by the exact Skydex finding slugs in that file. Copy those paths under repo/ from macrogrants/skydex at db903312e0ea14616c307b38fb1b1d6c7f41f26d.

- num.gz https://ssd.jpl.nasa.gov/dat/ELEMENTS.NUMBR.gz
- unnum.gz https://ssd.jpl.nasa.gov/dat/ELEMENTS.UNNUM.gz
- mpc.gz https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz
- itf.gz https://minorplanetcenter.net/iau/ITF/itf.txt.gz
- de440s.bsp https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp

Run sha256sum -c inputs.sha256. Run python full.py and compare near.csv with nearBase.csv. Run python old.py for the other epochs. Run python itf.py then python match.py. Compare the closest row per source of other_catalogs.csv with closest.csv. Retain the distinction between paired catalog solutions and independent sky measurements.
