# An orbit test for the satellite of (532037) Chiminigagua

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

The moon, its nearly edge-on geometry and the motivation to look for mutual events were already known. This analysis estimates candidate periods and compares a predicted conjunction to a photometric anomaly in public images. The observing team designed the measurements. The relative orbit code adapts my earlier Skydex work on Makemake’s MK2.

## Replay without a network

Run from this directory using Python 3, NumPy, pandas and SciPy.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python -B replay.py
    python -B uncertainty.py
    python -B plates.py art

The first command refits six peaks from the 45 shipped 23 by 23 pixel cutouts, checks 12 local circular solutions, reprojects them, recomputes visit ratios from light.csv and tests the angle controls. It checks the recorded shuffle ranks. The second propagates local errors. The third requires Pillow with WebP and DejaVu Sans. The brightness chart uses categorical dates. The animation shows interpolated Hubble data at six dates with unequal time intervals. Each 0.68 arcsecond field uses the same linear false color mapping, from −0.045 to 0.39 electrons per second per pixel. The mask hides residuals nearest the primary.

## Reconstruct from public Hubble exposures

Use a clean working copy. These steps overwrite intermediate tables. Allow several GB of network traffic. Add requests, astropy and jplephem. The 56 exposure IDs in full.csv come from the [ESA HST TAP service](https://hst.esac.esa.int/tap-server/tap/sync) using ehst.observation with target_name = '2013FY27' and instrument_name = 'WFC3/UVIS'. Archive IDs begin with idno for program 15248, idsj for 15460 and ifoo for 18133. crop.py retrieves public MAST calibrated FLC products from the STScI open data bucket and stores 77 pixel square crops around the target WCS. Check for 56 npz files before proceeding. Compare the SHA-256 columns in used.csv and reserve.csv to the original versions if calibrations change.

Download [JPL DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) as de440s.bsp. Its SHA-256 is c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. Use the included view48.csv or run horizon.py to ask JPL Horizons for light-time corrected vectors from HST to 2013 FY27 at the mean archive times of all exposures per visit, including other bands. The Earth-center output is optional. Ephemeris revisions may cause small differences.

    python crop.py
    python measure.py
    python blind.py
    python masked.py
    python coverage.py
    python exclude.py
    python shadow.py
    python checks.py
    python photometry.py
    python passage.py
    python stamps.py
    python uncertainty.py
    python replay.py
    python plates.py art

## Reading the tables

I use F350LP only. Of 50 exposures, the five full-frame exposures in 18133 are held back from relative astrometry. reduce.py fits a robust Gaussian to a bright compact source. Each image is shifted by cubic interpolation and converted to count rate. Sky-subtracted stamps are in used.csv order, rows flattened in C order. Local WCS derivatives give east and north in arcsec per pixel. Each visit median is differenced against a median of other exposures scaled inside 1.8 pixels. I search the smoothed residual at radii 2.45 to 6.5 pixels and fit a shifted empirical point source to unsmoothed pixels outside radius two. The flux ratio is approximate. rotate.csv uses a half-turn subtraction. check.csv contains auxiliary fits to reserved exposures and a pooled reference row.

The selections reflect inspection. Six visits have separations above 115 milliarcseconds (mas), fitted ratios from 0.04 to 0.085 and residual scatter below 0.09 electrons per second. They receive per-coordinate scales of 4, 9, 4, 6, 7 and 7 mas in time order. These are heuristic weights. The May 2018 visit rests on one image. The July 11 peak is unusually bright and noisy. I omit it except for the sixth_2018 sensitivity test. Four ambiguous visits contribute soft separation constraints, with penalty equal to the squared positive part of (separation in mas − 103) / 10. I have no calibrated detection limits for them.

The initial period grid spans 1.8–40 days with a frequency increment of 0.000003 per day. It uses 0.81 east minus 0.586 north, scaled to 79 au, and a zero coordinate with a 48 mas scale for each weak visit. The sky axis was chosen from the data. Shuffles permute the six resolved scalar offsets. The two-dimensional search refines the leading 140 minima in both orientations. It projects relative motion in a fixed plane to changing sightlines and subtracts light travel time from the exposure mean MJD in UTC. The small variation in the offset to dynamical time is neglected. The score is a weighted residual sum including the weak-visit penalties. The search is incomplete and the scores lack a calibrated statistical interpretation. The angular basis is east and north at the first epoch. The mass follows Kepler’s law for the relative semimajor axis.

circular.csv ranks trial solutions. variants.csv tests equal weights, alternative subtraction, the noisy July visit, eccentric fits and omissions within each alias. sensitivity.csv drops the weak limits. geometry.csv uses the full fit and estimates the solar viewpoint with DE440s, neglecting the HST to Earth displacement in calculating the Sun direction. Positive line of sight means farther from the observer. Mirrored solutions exchange the foreground object.

## Testing December 10

masked.py removes ifoo02 from the templates. That visit stays in masked.csv for its timestamp. nodip.py and exclude.py drop it from the constraints and rerun the period search with 220 minima. This is a retrospective omission check. The cuts and projected axis were already chosen. passage.csv uses excluded.csv and a fixed viewing geometry within the visit. It reports separation in km at the mean of the first four exposures, at all five individual midpoints and at the minimum on a one-minute grid within five hours of that mean. The 465 km scale uses rounded illustrative diameters of 740 and 190 km, assuming similar reflectivity. Sizes and projected shapes are uncertain.

The 20,000 Gaussian draws per solution use the inverse of the local residual Jacobian cross-product and the adopted position scales. Distributions depend on linearization and orbital family. The fraction under 465 km is unsuitable for assigning event odds. A nonlinear transformation can put the best-fitting separation below the 16th percentile.

forecasts.csv refers to the fifth exposure of each later visit. At the three resolved dates, angles.csv samples the smoothed residual at the leading predicted offset and at rotations separated by five degrees. Samples are correlated. The test uses different exposures of the same visits, so instrumental effects may be shared.

light.csv retains all 25 later frames. Native circular apertures use 8 by 8 subsampling per pixel. The background is the median between radii 20 and 31. I multiply count rates by squared heliocentric and observer distances, divide each exposure number by its median over visits 1, 3 and 4, and take the median of the five ratios. apertures.csv includes both native and registered values, individual December 10 ratios, the four subarray frames alone, and a simple comparison without matching exposure number. This is relative photometry without a comparison star. I have not modeled rotation, detector position effects, phase corrections or contaminants. Large apertures include substantial extra flux.
