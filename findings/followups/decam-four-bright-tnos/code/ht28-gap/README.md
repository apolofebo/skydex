# 2026 HT28 across the gap in the DECam record

The parent study used a single night in April 2014, seven nights from 2022 through 2024, and 18 published positions from 2026. This follow-up measures three additional DECam nights. It also reports a separate search in older Pan-STARRS images. No Pan-STARRS position enters the astrometric fit.

## Check the results offline

From this directory, use Python 3 with NumPy, pandas, SciPy and a C++17 compiler named c++. The first command refits the orbits, checks the published residuals and counts translated controls. The optional second command repeats 256 noise trials. The third regenerates the artwork from the included tables and requires Pillow with animated WebP support and DejaVu Sans fonts.

```sh
python replay.py
python replay.py --jitter
python render.py
```

Use one BLAS thread where possible. The C++ integrator compiles in a temporary directory. Small changes in the last decimals are possible across numerical libraries.

## Rebuild the pixel measurements

Use a working copy because the following commands overwrite derived tables. Add requests and Astropy to the environment. The public archive downloads are roughly 750 MB. Keep the locally generated raw and cache directories out of version control. For a new reduction, start without those two directories.

```sh
python measure.py
python response.py
python display.py
python orbittest.py
python replay.py
```

The 44 rows of `manifest.csv` identify science and fixed-sky comparison extractions. These correspond to nine detector files in eight DECam exposures, plus 25 public PS1 warps. A warp is an individual exposure resampled to a common sky grid. Some products serve more than one sky position. The code retrieves the requested public detector from the NOIRLab Astro Data Archive by parent MD5 and HDU number, or the PS1 file from the STScI image service by product path. SHA-256 refers to the decompressed little-endian float32 science array for DECam and the original FITS bytes for PS1.

Columns ra0 and de0 give the common origin of each group in degrees. For PS1 the predicted motion in arcseconds east and north is pe and pn. Each 2012 group has four science frames and a separate set of comparison frames. In the DECam groups each comparison measures the exact sky coordinates of the science forecast at another date. The June 2019 groups share exposures. The g exposures cover both locations, including one June 9 position on a neighboring detector. In the manifest point identifies a trial exposure, including rejected trials. Frames used in orbit fitting are identified by the cuts in `orbittest.py`.

The gaia files retain the raw VizieR queries in their headers. Each image is registered against Gaia DR3 with proper motions advanced to the image epoch. Calibration excludes stars close to the prediction and uses median offsets of stellar centers after rejecting poor or crowded fits. The median of centered, normalized star profiles estimates the point spread function. A robust fit measures the source amplitude, local background and position. In `photometry.csv`, east and north are fitted offsets from the group origin. The empirical PSF scores sn and forced use a free center and the prediction respectively. Their nominal white-noise errors are approximate because of sky structure and pixel correlations. Width is the fitted Gaussian width relative to the seeing estimate. Empty cells indicate failed measurements or missing pixels. Template centers fitted to blank sky have no physical interpretation.

The DECam selection used both scores ≥7, width between 0.70 and 1.35, and position within 0.30″ of the prediction. These exploratory thresholds followed inspection. The three accepted positions are f000, f003 and f008. The October 2019 fitted center was 0.51″ away. We retained that image and three off-date checks in the tables but excluded its position. We also checked that the high July 2010 PS1 score repeats at the same sky position in two earlier i-band warps. That comparison illustrates the risk of stationary blends.

## The field tests

The response code filters each exposure with its empirical stellar template after removing constant and linear background terms from the kernel. The local divisor is the template norm times 1.4826 times the median absolute pixel deviation from the stamp sky level in a 19 × 19 window. We mask pixels affected by image gaps. The filter output, on a common 0.25″ grid, is a dimensionless local score. It is separate from the astrometry fit and does not have a Gaussian significance interpretation.

For each path point the reference is the same-band median score at that sky position in comparison exposures. We subtract reference from source, then average the individual contrasts over the exposures on that date. The 2012 groups exclude the other candidate night from their templates. The same-band references use other years. The precise sets are in `manifest.csv`. The first PS1 trial assumes the FITS MJD-OBS plus half the exposure for timing. The file-name epoch was used only in initial pointing selection and setting the map origin. A one-minute timing change is about 0.03″ here.

The field tables are the central 12″ of each map. `motion.csv` gives the per-frame values along the nominal prediction, with motion frozen at the mean position, and with the predicted offsets reversed about that mean. `translations.csv` covers the zero offset and a common grid of 0.75″ translations from 3.5″ to 14″. Tests require finite scores for all contributing dates. The quiet comparison further requires the absolute reference score below two on each date. It was added after seeing bright star residuals. Replay reports both the mean contrast rank and the number meeting or exceeding each individual contrast simultaneously. Overlapping pixels, template reuse, post-selection and inspection of multiple dates preclude a simple probability interpretation.

The blink uses 55 × 55 measured samples per image at 0.25″ spacing from `blinks.csv`. The matching display stretch is applied after local sky normalization and Gaussian smoothing with width 1.15 display pixels. The 2019 panels each use the central two thirds of the width, span 9.17″ × 13.75″ and omit most of the sky between them. North is up and east is left. The gold ring identifies the predicted position for the current date. The second figure shows predicted minus observed errors with east to the right. Close dates overlap on the timeline.

## The orbit tests

`parent.csv` and `seed.csv` are the records for this object from `arc.csv` and `catalog.csv` in the [previous analysis](https://github.com/macrogrants/skydex/tree/main/findings/code/decam-four-bright-tnos). The nominal state belongs to MJD 61200 TDB, equatorial J2000 barycentric au and au/day. The original fit guided searches, including the three additional dates. The independent check concerns which positions enter the numerical fit. The image selection shared information with both endpoints.

The ten-date fits instead start from straight-line motion between the first and last accepted intermediate directions, assuming equal distances of 38, 45, 50, 55 or 65 au. No orbital prior is imposed. The integrator includes light time, topocentric geometry, the Sun and eight planetary system barycenters from DE440s. Its time step is ten days. The knots files hold positions every five days. We assume 0.13″ per coordinate per Rubin report and per DECam night, multiplying individual DECam errors by the square root of the number on that night. All stated RMS values are unweighted radial errors. The mean_formal column is a first-order propagated angular uncertainty with those assumed weights. It omits systematic survey and selection errors. The jitter experiment adds 0.13″ independent Gaussian noise per coordinate to the ten intermediate measurements and refits. Those perturbations are a sensitivity test.

`fits.csv` includes every leave-one-night-out trial. `predictions.csv` gives the endpoint errors for the start at 50 au and the residuals of all four intermediate candidates against the parent solution. The PS1 forecasts table checks the actual 2012 image centers against orbit variants. The nine 2014 measurements share one calibration night. The 18 Rubin records occupy only 75 days.

## Scope and independent checks

`search.py` can repeat the broad pointing queries with --decam or --ps1. To use this optional step, or regenerate the geometry using `geomgen.py`, first add jplephem and put the [JPL DE440s kernel](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in this directory. Observatory constants for W84, X05 and F51 are from the [MPC station list](https://minorplanetcenter.net/iau/lists/ObsCodes.html).

* `footprints.csv` lists the 11 DECam InstCal object exposures of 35–2000 s within 4,800″ of the predicted path from 2015 through 2021 in the parent search. Seven were within 4,100″. Four covered the forecast with adequate detector margin. The other three missed at the edge or fell in gaps. Empty margin means no measured detector in that trial.
* The PS1 grid uses ten-day samples over MJD 54900–57000 at solar elongation above 60°. We requested warp listings in batches of 25, kept the nearest search direction at each listed MJD, then filtered to separations below 580″, g, r or i and MJD below 56700. The 73 rows of `ps1_screen.csv` are candidate products, including overlaps, gaps and references to neighboring sky cells. The initial screen yielded 29 measurements. The final reduction excludes nonfinite star templates and recovers two additional low-scoring cutouts. This leaves 31 preliminary measurements, 27 masked centers, 13 outside or near a tile edge, and two with too few usable stars. The initial_fit flag preserves the original selection. To repeat the screen, run `python screen.py` from this directory. It fetches the 73 public products, approximately 2 GB in total, and Gaia DR3 references from VizieR. The results go to live_screen.csv. Scores can differ if the reference service changes. The two June 2012 series stood out after inspection because each has four measurements at the forecast positions. Their final forced measurements and those for the rejected 2010 source are rebuilt directly by the pixel scripts. This screen cannot measure completeness.
* `claims.py` reruns the designation searches. On 26 December 2026 the MPC and JPL SBDB returned 18 reports. Exact queries for 2026 HT28 and K26H28T yielded zero records in OpenAlex title and abstract, arXiv and Zenodo search. Work indexed by other identifiers or only by position can be missed. We make no priority claim.
* For a separate nominal orbit screen, run `contaminants.py` after obtaining DE440s and [num.gz](https://ssd.jpl.nasa.gov/dat/ELEMENTS.NUMBR.gz), [unnum.gz](https://ssd.jpl.nasa.gov/dat/ELEMENTS.UNNUM.gz) and [mpc.gz](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz). `hashes.txt` identifies the inputs. The screen uses elliptic records with semimajor axis at least 12 au and element epochs between MJD 35000 and 61700. After excluding 2026 HT28, the other 9,831 JPL and 9,804 MPC records substantially overlap. The nearest nominal alternative was over 2,515″ away. This screen ignores uncertain orbit clones, closer-in objects, missing catalog entries and unrelated transients.

The archive queries are live and can change. Credit goes to the observers and data providers of the Víctor M. Blanco telescope, DECam and NSF NOIRLab, the Pan-STARRS1 Surveys and PS1 Science Consortium, STScI and MAST, Vera C. Rubin Observatory, the MPC, ESA Gaia and DPAC, CDS VizieR [I/355](https://doi.org/10.26093/cds/vizier.1355), JPL and the DE440 team. These are scientific transformations of public archival data.

Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
