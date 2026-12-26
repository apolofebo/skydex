# Testing the relative orbit of u24112b and S/2023 U 1

The comparison is conditional on R3 belonging to u24112b. The original investigators retain credit for the discoveries, candidate link and measurements. No astrometry was submitted or remeasured here.

## Quick check

Use Python 3, NumPy, pandas and a C++17 compiler named c++ on Linux. From this directory run `python3 -B replay.py`. It builds the integrator in a temporary directory, checks the first 100,000 days in both directions, recalculates the average rates from the full runs, and tests the sensitivity tables. The long integrations take several minutes separately.

## Starting data

* The [u24112b source tables](https://github.com/macrogrants/skydex/tree/7698f435e361965c3b7d61dcb05d050b2b4bc051/findings/code/uranus-subaru-2008-2024) are James Mifflin’s. The three CSV files in sources retain the header and rows starting with u24112b. Six Subaru positions in September 2008 plus four in December 2024 define the adopted state. The final two rows are tentative CFHT positions from 2004. They enter only the extended fit. The response map from 2007 is illustrative and does not enter these fits.
* The [U1 orbit and stack grids](https://github.com/macrogrants/skydex/tree/7698f435e361965c3b7d61dcb05d050b2b4bc051/findings/code/s2023-u1-subaru-2008) are also from Mifflin. The state and covariance use his 20-position fit including three Subaru nights from September 2008 and 17 MPC measurements. S/2023 U 1 was discovered by Scott S. Sheppard.
* Observatory coordinates T09 and T14 are from the [MPC](https://minorplanetcenter.net/iau/lists/ObsCodes.html). GM.csv contains gravitational parameters in au³/day² from the DE440 table used for [2003 SS422](https://github.com/macrogrants/skydex/tree/7698f435e361965c3b7d61dcb05d050b2b4bc051/findings/code/neptune-16-1). The adopted Uranus system GM is 5,794,556.4 km³/s². An au is 149,597,870.7 km.

For the optional initialization only, obtain [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) here, SHA-256 c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. Use scipy, jplephem, astropy and pyerfa. The bundled starting vectors suffice for the remaining steps.

```sh
python3 -c 'import run; run.initialize()'
python3 jac.py
```

For R3 the nominal fit retains the published state. The two extra dates are added by three iterations using a fixed numerical Jacobian. The residual uses geocentric DE440s Earth plus rotated MPC station coordinates, UT1 from bundled IERS, no polar motion and one light-time correction after iterating to the planet. The historical propagation uses DOP853 with Sun, Jupiter, Saturn and Neptune on a three-day spline grid. State differences in jac.py are 3e-8 au and 3e-10 au/day. I approximate the R3 covariance by inverting the weighted normal matrix for independent coordinate errors and use the original U1 covariance directly. Central differences propagate their Cholesky columns to MJD 54710.5 TDB. Each block of basis.csv gives the central Uranus-relative ICRF state and six perturbations in au and au/day. Systematic errors or a different track association could exceed the entire range tested.

## Dynamics

Use a writable copy. From this directory run

```sh
for step in 0.5 -0.5 1 -1 2 -2
do
  python3 ensemble.py "$step"
done
python3 extra.py
python3 masses.py
python3 quad.py
python3 replay.py
python3 plates.py
```

The last command needs Pillow and DejaVu Sans. It reads the original response tables, crops the two maps vertically and stretches each between its own median and peak. Masks are dark. The dial uses the change in relative longitude sampled from the forward integration. The chart uses both time directions. The generated 1 and 2 day series are optional intermediates.

In planets.csv the five rows represent the inner Solar System combined at its barycentre, Jupiter, Saturn, Uranus and Neptune, each with GM and six barycentric coordinates. dyn.cpp uses classical fourth-order Runge Kutta with differential accelerations for Uranus-relative satellites. For each signed time step I take samples every 100 days over 20,000 Julian years from the same epoch. Simultaneous samples do not resolve the minimum physical separation in close encounters. The fixed reference plane uses the initial angular momentum of the Uranus system about the solar system barycentre. The retrograde longitude is Ω − ω − M. I unwrap the two longitudes separately at 100-day cadence. The effective period is the elapsed days times 360 divided by the absolute unwrapped angle change in degrees. It includes precession. P0 is the instantaneous Keplerian period. Mean axes are in millions of km and angles in degrees.

For the two-day runs, rows 0, 13 and 26 are the nominal 10-position, 12-position and U1 states. The following six rows in each group add the columns, the final six subtract them. For a linear sensitivity I take the root sum of squares of the half-differences and combine the two orbits in quadrature. This measures local sensitivity around one fit. The coarser step shifts absolute periods, so only its derivatives are used. Half-day and one-day nominal integrations compare the rate difference directly. extra.py repeats the pair with the tentative 2004 CFHT positions. The saved series are thinned by 100, ending 13.69 years before each full integration ends.

The separate mass test adds direct and indirect mutual gravity, assuming equal masses and 8.681 × 10²⁵ kg for Uranus. It omits the satellites’ effect on the external planets. This stress test gives no mass estimates. The separate quadrupole test adds an axisymmetric J2 times radius squared of 15 or 30 million km² to the massless case, as trial values for flattening and inner satellite rings. It uses a fixed pole at right ascension 257.311°, declination −15.175° (IAU orientation model). These are sensitivity tests with unchanged initial states. They do not refit short-arc observations under each force law or integrate the individual inner moons. No conclusion about long-term stability or common origin follows.

Based on Subaru Telescope observations, NAOJ, STARS, SMOKA, the CADC Suprime-Cam Legacy Archive, the CFHT and MPC contributors. See both linked records for the original observing teams and processing details.
