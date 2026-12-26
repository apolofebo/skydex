# Does the 16-to-1 angle stay bounded for 2003 SS422?

This file documents the original catalog calculation. See [the recovery analysis](recovery/README.md) for the later DECam measurements and orbit sensitivity.

This is a dynamical test of **an already cataloged object**. The inputs are solar system orbits. No new sky position, body, satellite, diameter or discovery priority is claimed. Only the fitted orbits can be tested here. A formal classification would require the astrometry, a realistic error model, integrations of admissible orbits and scrutiny of related arguments.

## Reproduction

Use a separate working copy for regeneration. The small check needs only Python 3, pandas and NumPy. From this directory run

```sh
python3 -B replay.py
```

This checks the five-object comparison, the range of the angle from the extrema in 2,000-year bins, two step sizes and the sensitivity grid. It reads simulation outputs, so use the following for a fresh run. The full experiment used CPython 3.12, NumPy, pandas and REBOUND 4.5.0. Pillow and DejaVu Sans are needed only for the figures.

```sh
python3 -m pip install 'rebound==4.5.0' numpy pandas Pillow
sh run_all.sh
python3 -B figures.py
python3 -B test_orbits.py screen 1 200000 100 runs
```

The six main integrations run millions of steps each and can take several minutes. The last line repeats the exploratory scan on the included 127 rows. To verify the selection from the archived source, run `python3 -B sample.py /path/to/MPCORB.DAT.gz` with the matching snapshot. Later catalog releases will differ. The screening code and the final code use equivalent rotations with small numeric differences. Reproducing the broad classifications is more meaningful than matching digits of trajectories after phase divergence. The time of escape of an unstable orbit can vary substantially across steps and platforms.

## Selection

1. I first screened public exposure logs against outer Solar System orbits. Later I examined possible integer period ratios as a separate exploratory question. Both searches used the same MPCORB export. No exposures were used to tune these orbital elements.
2. Keep elliptical MPCORB orbits at epoch K2669 (MJD 61200 TDB) with at least two oppositions, heliocentric semimajor axis at least 78 au and heliocentric perihelion at least 24 au. Convert to barycentric Cartesian states. For barycentric semimajor axes between 83 and 420 au select approximate period ratios (a/30.07 au)^(3/2) within 0.22 of an integer. These cuts define an exploratory sample, not a complete census.
3. Screen 127 trajectories for 200,000 years forward with a one-year step. Save the span of the continuously unwrapped angle sampled every 100 years. For an external N-to-1 commensurability, use φ = Nλ − λ_Neptune − (N−1)ϖ. Here λ is barycentric mean longitude and ϖ is longitude of perihelion. N is the nearest integer to the initial approximate ratio. The two catalog orbits of 2003 SS422 start at barycentric a = 190.333 and 190.374 au. The instantaneous ratios start around 15.93. The displayed Skydex orbit is the heliocentric MPC element set. Its position is a light-time-corrected model prediction at W84 at MJD 61200 UTC.
4. I chose the long-period tail after inspecting the screen. Among ratios above 14, five objects had spans below 360°. Follow all five using both MPC and JPL inputs. The ratio cut, duration and controls are exploratory. No population fraction or statistical significance follows. The additional rows for 2007 TC434 and 2014 US277 compare lower ratios, outside the five.

## Integration and controls

The initial conditions use the J2000 ecliptic, solar-system barycenter and DE440s planets at JD 2461200.5 TDB. State components in DE440.csv are equatorial au and au/day, GM in au³/day². Orient the system with obliquity 84381.448 arcsec. The Sun and inner planets are a single mass at their weighted center. Jupiter through Neptune interact under Newtonian gravity. Trans-Neptunian objects are massless. WHFast uses Jacobi coordinates for integration. Diagnostics are barycentric. The model omits small-body masses, tides, passing stars, any additional planet, planetary migration and relativity.

For each half-year-step trajectory, go forward and backward five million Julian years, recording every 100 years. Measure the running maximum minus minimum of the unwrapped angle separately from epoch in each direction. The comparison bars end at the first sampled 360° span, or at the end if no crossing occurred. They are not capture lifetimes. The phase test alone cannot distinguish all forms of intermittent resonance. The angle for 2003 SS422 stayed away from 0° and crossed 180° repeatedly. Combining the two directions gives spans of 328.52° (MPC) and 331.55° (JPL). The largest sampled step for these solutions was below 1.6°. In each direction a quarter-year timestep over two million years kept both bounded as well. No extrapolation to the age of the solar system is warranted.

The label "line t" means x_MPC + t (x_JPL − x_MPC) for the complete six-component Cartesian state. Both reference states and eleven more points kept spans below a full turn in both two-million-year directions. For "shift d" multiply position by f = 1 + d/a and divide velocity by √f, keeping initial eccentricity and angular elements fixed. Seven of twelve scale changes stayed bounded in both directions. Shifts of ±3 au both failed. These are stress tests. The catalog fits share observations and none of these samples represent formal probabilities or independent measurements.

## Files and credits

- screen.csv preserves the 127 selected MPC solutions, numerical screen and identifiers. elements.csv contains heliocentric a, e, i, argument of perihelion, node and M. Angles are degrees. The source observations of 2003 SS422 span 2000–2020 with 50 positions in this MPC release.
- nominal_0.5.csv, nominal_0.25.csv and grid_0.5.csv retain integration statistics. A blank time means no full turn. angle.csv preserves the first value and extremes of every 2,000-year interval for both nominal orbits, including the final endpoint. The animated markers use one sample per 4,000 years within ±40,000 years. The last frame loops to the start. The colored rings show the full ten-million-year ranges. The radius has no physical meaning.
- pointings.csv contains 44 leads on 22 nights from [NOIRLab](https://astroarchive.noirlab.edu/) DECam program 2024B-388081. pta and ptd are predicted JPL-based right ascension and declination in degrees at the estimated midpoint. sep is distance to the field center in arcseconds and dif is the MPC–JPL separation in arcseconds. sn is only a heuristic depth margin in magnitudes. Check the actual detector, sky position, time and calibration before use. Archive access failed before the detector checks. No detections enter these results.
- [MPCORB](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz), 24 December 2026 download, SHA-256 e899c3afb4a84b4bfcc7d4da47f8eac5baf2bec8cd9b87eda4ee4b615b2cbbe9.
- [JPL numbered](https://ssd.jpl.nasa.gov/dat/ELEMENTS.NUMBR.gz) and [unnumbered](https://ssd.jpl.nasa.gov/dat/ELEMENTS.UNNUM.gz) files, 22 December 2026 download, SHA-256 e63c78d2ebd6a004b08a30b0364ebc361fcaf42ca3f6bec49d37415dc2907420 and cfa08e3d001d30132183931efd6b5d709a2e72a867f1d3b350a1482a8d0390f6. The unnumbered 2003 SS422 record was JPL solution 9.
- [DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp), Park et al. 2021, SHA-256 c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. [REBOUND](https://rebound.readthedocs.io/) by Rein and Liu (2012), WHFast by Rein and Tamayo (2015). For background on orbital classification see Gladman, Marsden and VanLaerhoven (2008), Nomenclature in the Outer Solar System.
- Correction on 25 December 2026. The original metadata search missed [Volk and Malhotra 2022](https://arxiv.org/abs/2208.02248) and [Volk and Malhotra 2024, Fig. 7.7](https://arxiv.org/abs/2405.05185). They already studied this object's 16:1 resonance and classified 91 of 100 draws from the same JPL solution as resonant. This page adds a different calculation and subsequent observations.
