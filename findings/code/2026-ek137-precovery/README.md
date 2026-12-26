# A possible 16-year observation span for 2026 EK137

Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3), with AI assistance from GPT-6.3 Astra (OpenAI).

## Reading the measurements

The Minor Planet Center lists ten Rubin X05 observations on a 36.71-day arc. Our proposed additions are the seven W84 rows in positions.csv. The earliest, on 11 April 2015, has the least support. Dropping it leaves 8.14 years of positional coverage. Including it gives 11.00 years. Pan-STARRS1 (PS1) and ZTF test light on a predicted path. They contribute zero positions to the orbit fit. The 16.17 years measure elapsed time from the first usable PS1 exposure to the last Rubin position.

## Offline checks

Run from this directory in a clean working copy on Linux. Use Python 3, a C++17 compiler named c++ and numpy, pandas, scipy, astropy, requests, jplephem, pillow and matplotlib. Install REBOUND 4.5.0 for the optional integrations.

    python3 -B replay.py
    python3 -B figures.py

The first command uses a temporary copy. It refits the orbits, checks forecasts and date omissions, reranks archive measurements and checks the saved simulation summary. The second regenerates stacks.webp from rounded numerical grids. It uses a 70% coverage cut for display. Peak measurements require 90%. On the PS1 grid a step is 0.25 arcsec and adjacent samples are correlated. Small differences from rounding and fonts are expected.

## Selection and astrometry

MPC.json and JPL.json are the public catalog snapshots from 26 December 2026. The files 2026EK137.mpc and candidate-W84.mpc keep original and proposed positions separate. Times in positions.csv are UTC MJD, angles in degrees and residuals in arcseconds. Formal fit errors can miss calibration errors or a wrong association.

Rubin Observatory discovered the designated object. The public [MPC observations service](https://data.minorplanetcenter.net/api/get-obs) supplied the ten X05 OBS80 rows in 2026EK137.mpc via GET with JSON body `{"desigs":["2026 EK137"],"output_format":["OBS80"]}`. The [MPCORB](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz) row is in mpc.csv. The [JPL SBDB](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20EK137) snapshot also uses ten observations and condition code 9. Its first-observation summary field says 5 March, whereas the MPC OBS80 first timestamp is 6 March 2026 at day fraction 0.288960. We used the MPC records for the timestamps. On 26 December 2026 exact-designation checks of arXiv, OpenAlex, Zenodo and the available Skydex index found no competing published extension. The MPC unidentified observations snapshot (8,922,460 rows) yielded no close match within ±0.02 day of the seven positions. The checks cannot cover all aliases or unpublished measurements. Priority remains uncertain.

A December 2023 DECam image supplied 62 trial peaks in prime.csv. Of these, 37 passed preliminary shape and score cuts. We screened stationary light in PS1 stacks. Row 49, counting from zero, had a stationary counterpart. Row 25 suggested two December 2018 matches after fitting with Rubin. See candidates25.csv. Three exploratory detections and Rubin set the forecast in pred.csv. Four additional dates passed the recorded tests. We also remeasured the three seeds. The 23 exposures cover 17 UTC dates. complete.csv includes failures, translated.csv includes 432 comparison paths. None passed on multiple dates. protocols.txt collects local plans and later checks. There was no external preregistration or blind selection among objects.

[NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) supplied public Blanco 4 m DECam calibrated images at CTIO (W84), including Legacy Surveys program 2014B-0404 (Schlegel) and 2019A-0305 (Drlica-Wagner). coverage.csv lists 34 selected pointings. Eight had no usable detector, one had too few reference stars and two after the Rubin arc were outside this test. The original list was extended to include 30-second frames after freezing the path. We excluded 15-second exposures and two peripheral z images whose centers lay more than 3,930 arcsec away. We used archive dateobs_center as UTC MJD. On each detector, proper-motion-propagated [Gaia DR3](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/355/gaiadr3) stars provided local offsets and an empirical point-source template.

The fixed score compares the template amplitude with the median and 1.4826 times the median absolute deviation of a 1.8 arcsec grid extending ±18 arcsec, excluding radii ≤3.5 arcsec. Require fixed score over 3, fitted score over 4.5, width 0.65–1.4 times nominal, median absolute normalized residual below 1.15 and radial displacement below 0.60 arcsec. These diagnostic scores lack a Gaussian probability calibration. complete.csv includes every measured frame. For failed fits the measured coordinates have no astrometric interpretation. Header-based magnitudes are indicative only.

The orbit model integrates a massless body using a 10-day RK4 step, cubic Hermite interpolation, light time and the Sun and eight planetary systems on a five-day JPL DE440s grid. Fits assign 0.10 arcsec to each coordinate independently. Varying the DECam-to-Rubin error ratio from 0.5 to 4 changes the fitted barycentric semimajor axis by under 0.002 au. Formal errors omit correlations, calibration systematics and selection effects. The Rubin-only short arc is highly nonlinear and its formal error is unreliable.

The DECam-only orbit predicts Rubin to 0.183 arcsec radial RMS. Rubin informed the original selection, so this tests geometry. Excluding 2018 predicts its five positions at 0.167 arcsec RMS. Excluding 2015 predicts the accepted point within 0.091 arcsec. Only one of six frames on that observing night passed. The 2015 fits in april.csv are constrained near the forecast and mix filters. At MJD 61200 the catalog heliocentric a and q are 75.64 and 35.10 au. The joint heliocentric estimates are about 58.14 and 41.72 au. The corresponding barycentric values are 57.79 and 41.52 au. These are conditional on the identifications.

## Rebuild from public data

Use a disposable copy. Archive scripts write local products, can replace measurements and require substantial downloads. The offline replay starts at the measured tables and three seed choices. The scripts use fixed archive schedules and do not reconstruct decisions about which fields to search.

    python3 verify_geometry.py
    python3 schedule.py
    python3 neighbors.py
    python3 checkitf.py /path/to/itf.txt.gz

verify_geometry.py retrieves [JPL DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp), SHA-256 c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. schedule.py checks forecasts. The [MPC distant-object catalog](https://minorplanetcenter.net/iau/MPCORB/Distant.txt) used here has SHA-256 20702837d3446829a79cfd934d2e0d540457313fe0d3e2f1d96304d4a35a2d69. Among 9,805 elliptic orbits with a ≥ 12 au, the nearest other predictions are 2025 YD25 at 33.46 arcsec for DECam and 2026 EK138 at 283.87 arcsec for PS1. The nominal EK137 prediction agrees with Rubin within 0.08 arcsec. Approximate propagation cannot exclude unknown objects or displaced short-arc solutions. The [MPC isolated tracklet file](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) check used 8,922,460 records. See itf-check.txt for its digest. Archives change. The automated checker reported sky proximity to EPIC 211407700 at 102.73 arcminutes. At the 18 February 2018 stamp, NED reported a star and galaxy at 14.3 and 14.9 arcsec. The nearest geocentric IMCCE SkyBoT return was 2005 SP201 at 54.6 arcsec. The 3 arcmin topocentric queries used the observatory code and UTC mid-exposure JD with the IMCCE SkyBoT cone search. SkyBoT placed the catalog orbit of EK137 itself 38.21 arcsec from the 2023 candidate, consistent with the 38.33 arcsec offset from our nominal catalog propagation. Both of those short-arc predictions use the original observations. Our candidate follows the revised fit. The nearest SkyBoT return on 9 December 2018 was 2007 XS25 at 131 arcsec and on 7 February 2010 it was 2016 GX358 at 127 arcsec. Several other requests returned timeouts or empty responses. We treat these as missing information. SIMBAD and several live Gaia checks also failed. The VizieR Gaia DR3 reference-star data used for astrometry came from separate queries.

### DECam at Cerro Tololo

    python3 archive.py
    python3 check_pixels.py
    python3 night.py
    python3 wide.py
    python3 blink.py
    python3 pscheck.py

[NOIRLab](https://astroarchive.noirlab.edu/) detector products, Gaia queries and hashes are in complete.csv. The last command checks PS1 stacks. The animation aligns two independently stretched and smoothed fields on the sky. The gold ring follows the forecast.

### Pan-STARRS1 DR2

    mkdir -p warps
    python3 retry.py
    python3 reduction.py
    python3 legacy.py
    python3 skytest.py
    python3 edges.py
    python3 pairs.py
    python3 figures.py --blink

The [STScI](https://ps1images.stsci.edu/) schedule jobs.csv uses six DECam dates after 2015 and Rubin. Of 87 warps, 45 were masked and four failed near edges. In the rest we smooth at two pixels and compare with a 2.25 arcsec grid omitting its central nine placements. Normalize by local median and 1.4826 times the median absolute deviation, clip at ±4, average within UTC dates, then weight dates equally. Control tracks require 90% of the target date count. A bright stationary source affected 15 April 2011. The secondary [Legacy Surveys DR10](https://www.legacysurvey.org/dr10/) veto excludes placements exceeding three local scatter units in any available g, r or z image. The masked sample has 35 frames on 19 dates. See masked.csv, epochs.csv, swaps.csv and edge_tests.csv. A 3 arcsec edge margin removes the first date. A 10 arcsec margin removes both February 2010 dates. The comparison ranks provide no global significance.

### Palomar

    python3 getptf.py download
    python3 ptfmeasure.py extract
    python3 ptfsky.py fetch
    python3 ztf_get.py
    python3 ztf_measure.py
    python3 ztf.py --fresh
    python3 ztf_maps.py

[IRSA](https://irsa.ipac.caltech.edu/) supplies both archives. PTF uses the same forecast as PS1. Seven of 432 shifted paths equal or exceed the target on 23 nights. Removing 20 March 2009, where persistent light is strong, gives 28 of 432. The 2009 peak is 1.75 arcsec off centre. This fails the planned test.

ZTF uses five DECam detections and Rubin. Of 259 nightly r difference stamps in nights.csv, 245 have sufficient valid samples. The control spacing is 4 arcsec, excluding points within 7 arcsec. The four ztf0 to ztf3 tables contain the target t0 and 432 shifted samples. The optional --fresh flag loads newly measured values.csv.gz. Shared reference noise can correlate dates. All eight annual map peaks fall within 0.56 arcsec of the prediction.

## Exploratory dynamics

    python3 hypotheses.py
    python3 angles.py 0.5 10000000

We chose the 8:3 test after seeing the fit. In the four-giant-planet model the angle 8λ − 3λNeptune − 5ϖ stays within one turn across ±500,000 years for 43 cases, including 32 perturbations. See test.csv. The separate longer runs appear in ranges_long_0.5.csv. The model and trial set give a finite-time diagnostic. They cannot establish permanent resonance or the body's diameter.
