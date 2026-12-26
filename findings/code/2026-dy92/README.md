# Could two earlier Subaru tracks belong to 2026 DY92?

This tests a proposed correspondence between existing measurements. No new pixels, astrometry, designation or official orbit are reported.

## Offline replay

Use Python 3 with NumPy and pandas, a C++17 compiler named c++ and a Linux environment. From this directory run the following.

```sh
export OPENBLAS_NUM_THREADS=1
python -B replay.py
```

This checks the archived OBS80 sky positions and the initial object state, refits every local group in both weighting schemes, compares 3,190 paired predictions with crossnight.csv, and reruns the five night omissions and sensitivity checks. To regenerate tables run python assess.py and python stress.py in a copy. Run python plates.py with Pillow, WebP support and DejaVu Sans for the animation and figure. The points show measured coordinates. The orange circles show where the other four nights put each detection. The two fields use different scales and a separate origin at the first measurement. The display times separate observations without showing the actual cadence.

## Inputs and attribution

The National Astronomical Observatory of Japan operates Subaru on Maunakea. All 25 proposed measurements are Subaru observations at T09 reported to the Minor Planet Center. The original observers retain credit. No independent instrument is included. Five r measurements, 24.7 to 25.3 mag, are labeled H359706. Three i measurements, 24.8 to 25.1 mag, are labeled H360027. The 2026 r reports range from 24.3 to 24.8 mag. The bands and observing conditions differ. Photometry did not establish the match.

* apiobs.json contains the [MPC observations](https://data.minorplanetcenter.net/api/get-obs) returned on 25 December 2026 for a GET with JSON body `{"desigs":["2026 DY92"],"output_format":["OBS80"]}`. The API rejected both ITF tags as designation labels, so use the ITF instead. history.txt includes those two tags and the alternative H359532 in MPC format.
* catalog.txt is the MPCORB record. [JPL SBDB](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20DY92&cov=mat&full-prec=true) in sbdb.json cites E2026Y69 with 17 positions and no covariance. The record and [MPEC 2026-Y69](https://minorplanetcenter.net/mpec/K26/K26Y69.html) give a 60-day span. The [MPCORB flag](https://minorplanetcenter.net/iau/info/MPOrbitFormat.html) 200A has bit 13 set for an object seen at an earlier opposition. JPL repeats this caveat. The sources do not identify any earlier track by tag here. The two sets of elements in elements.csv at MJD 61200 agree and have a shared origin. I used no synthetic positions in the published orbit fits.
* [Observatory codes](https://minorplanetcenter.net/iau/lists/ObsCodes.html) supply the first 30 columns in obscodes.txt. DE440.csv stores epoch states and adopted gravitational parameters in au and days. Planetary positions use JPL DE440s (Park et al. 2021).
* Searches for 2026 DY92, H359706 and H360027 in OpenAlex, arXiv and Zenodo on 25 December 2026 returned no exact-name hits in the queries run. The Skydex and GitHub searches did not identify this pairing. Different labels, private associations and catalog lag make a priority claim unsafe.

## How the targets were selected

The exploratory scan of 8,922,460 ITF lines grouped consecutive valid reports by date, tag and site. With at least two points, nonzero time variance, speed under 75 arcsec per hour and line-fit RMS under 5 arcsec, 2,451,822 groups remained. Restricting to MJD above 40000, duration over 0.035 hour, speed under 12 arcsec per hour and RMS under 0.85 arcsec gave 160,654. I compared the reported positions against 17,385 elliptical JPL and MPC catalog rows at MJD 61200 with semimajor axis at least 12 au. Catalog entries overlap. Exploratory alternative right ascensions for stations 705 and 309 were irrelevant to these T09 positions and excluded from the replay.

find.cpp propagates the test particles with eight-day steps, applies a coarse 0.003-radian angular gate, then estimates light time, position and velocity. shortlist.py requires a usable site, separation below 550 arcsec, speed-vector discrepancy times duration below 1.4 arcsec, MJD before 60500, a 2025 or 2026 designation, distance above 18 au and mean reported magnitude above 15. Keep the closest qualifying solution per track. short.csv has 359 rows for 256 designations. The rows are leads without validation. In that table east, north and sep are arcseconds, v and w are measured east and north rates in arcsec per hour, pv and pw the predicted values, dv the rate discrepancy, dist the range in au, t the mean MJD, h the duration in hours, line the one-based ITF row and n the point count. The nominal offsets were 228.7 and 163.0 arcsec. The rate discrepancies were 0.081 and 0.070 arcsec per hour.

I chose the two dates and square fields after inspecting the matches. The initial screen used the catalog and a preliminary proxy sampled along the catalog curve before the 2026 records became available. extract.py fixes the box centers from that preliminary joint fit at the start of each date. It selects all ITF rows within half a degree in each coordinate on each date. It recovers 610 rows, 145 tags in 2016 and 22 in 2019, including one singleton. None of the 167 tags crosses dates in field.csv. All reported predictions and scores were recomputed using the actual observations. This exercise cannot exclude a different candidate elsewhere or yield a search-wide chance probability.

## Fits

gen.py forms topocentric observer vectors from DE440s and ground coordinates, converts UTC to TDB and neglects polar motion. The 2026 data are on 19 and 20 February and 20 April. seed.py converts the catalog elements to an initial barycentric equatorial state. orbit.py fits six state components by iterated least squares. engine.cpp propagates under the Sun and eight planetary systems with a ten-day step, a midpoint integration stage, Hermite interpolation and iterated light time. Residuals are predicted minus measured coordinates on the tangent plane. I assumed 0.20 arcsec per axis in 2016 and 2019, and 0.10 in 2026. RMS here uses radial distances. These are trial weights, not measured error budgets.

In controls.csv each fitted group has two lines for the two closest groups on the other date. equal.csv gives equal weight to each report. H359706 predicts H360027 with 0.99 arcsec RMS. Its next option is 99.62 arcsec away. In reverse, the two errors are 1.91 and 118.63 arcsec. Changing both tags at once gives a best competing pair with 14.95 and 25.69 arcsec errors. These scores use separate fits for each direction. The alternative H359532 misses H360027 by 361 arcsec.

sensitivity.csv changes the 2026 error from 0.03 to 0.50 arcsec. Orbital elements there are barycentric, in au and degrees, with n in degrees per day. The historical points alone lead to an unbound least-squares state, so they do not establish this orbit on their own. withheld.csv drops whole dates. stress.csv adds independent Gaussian offsets shared within each night on each axis. At 0.20 arcsec shared uncertainty, the earlier predictions miss by 0.93 and 1.87 arcsec. The local linearized error in the joint semimajor axis rises from 0.0021 to 0.0085 au. It excludes model and association uncertainty. The five-night RMS is 0.123 arcsec. The eight earlier positions alone in that fit give 0.192 arcsec and the 17 later positions give 0.071 arcsec.

## Separate archive rebuild

Work in a scratch copy with gzip, Astropy, PyERFA and jplephem added. Obtain the files below. inputs.txt gives the original SHA-256 values. The catalogs change and later snapshots may already incorporate additional data. Regenerating the two local fields needs only itf.gz. Regenerating the ephemeris tables needs only de440s.bsp and the bundled tables.

* [num.gz](https://ssd.jpl.nasa.gov/dat/ELEMENTS.NUMBR.gz)
* [unnum.gz](https://ssd.jpl.nasa.gov/dat/ELEMENTS.UNNUM.gz)
* [mpc.gz](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz)
* [itf.gz](https://minorplanetcenter.net/iau/ITF/itf.txt.gz)
* [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp)

```sh
sha256sum -c inputs.txt
python extract.py
python gen.py
c++ -std=c++17 -O3 prep.cpp -o prep
gzip -dc itf.gz | ./prep > compact.csv
python geom.py
python prepare.py
c++ -std=c++17 -O3 find.cpp -o find
./find > pairs.csv
python shortlist.py
python -B replay.py
```
