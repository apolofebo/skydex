# Earlier light on the GCT0065 path

Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## What changed

This test uses a separate telescope to look before the first listed DECam measurement. I do not propose new single-frame astrometry. Three names entered the search.

* Gioele Cerati reported [GCT0065](https://skydex.org/gct-archive-407-tnos). I used the 35 W84 lines beginning GCT0065 in the [v6 supplementary positions](https://arxiv.org/src/2611.14330v6). The observations table names the two source files, with 31 and four positions. The [first paper](https://arxiv.org/abs/2611.14330v1) and note 9 of its machine-readable table already include isolated tracklets for this object. The Skydex catalog's 42 positions versus 35 W84 here are consistent with seven more. Their exact identities are uncertain.
* Federico M. Giorgi's [Table S1](https://doi.org/10.5281/zenodo.25157200) lists NSC0521 and identifies GCT0065. Its earlier exposures overlap Cerati's. I did not count those measurements twice.
* The case-sensitive tag RL00jqx occurs ten times at site X05 in the [MPC Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/itf.txt.gz). It also appears on the MPC What Are My Observations service. The three dates with multiple reports account for seven and were already in the [earlier screen](https://github.com/macrogrants/skydex/blob/main/findings/code/four-older-tno-tracks/eligible.csv). The three singletons fall on different dates. A fit using only W84 predicts them to 0.201″ radial RMS. No claim of first identification. The visually similar tag RL00jqX ends in a capital X. It lies near 185° right ascension in February 2026, consistent with [VRG52A](https://skydex.org/vrg52a) and unrelated to this orbit.

The parent finding and its four follow-ups listed no corresponding PS1 test of GCT0065. Searches by identifier in Skydex, GitHub, OpenAlex, arXiv and Zenodo cannot exclude work under other identifiers. The selection was exploratory. This is one object from a search including 60,161 public X05 reports, selected for its plausible link to a long DECam record. No unpublished Rubin imagery was used.

## Reproduction

Use Python 3.12, NumPy, pandas, SciPy and a C++17 compiler. From this directory run `python3 -B replay.py`. This refits the trajectories, checks all 103 predictions at the measured exposure midpoints, compares the central pixels with the stored image arrays and recomputes the spatial and randomized controls, time splits and year omissions. Use `python3 -B plates.py` with Pillow, DejaVu Sans and Matplotlib for both panels.

To repeat the pixel reductions use a scratch copy of this directory and add requests and Astropy. Run `python3 -B rebuild.py` for all PS1 warps plus DR10 reference images. Downloads total several GB and may take time or require retries. The code checks the original SHA-256 digests and derived arrays. Run `python3 -B archive.py` then `python3 -B pair.py` for the illustrative DECam pair. The latter uses Gaia-calibrated tangent matrices and a common sky center. Both images were already among Cerati's W84 measurements. No new motion constraint is inferred from that blink. The panels use a blue-to-gold intensity scale. The DECam blink uses linear resampling, 0.68 pixel Gaussian smoothing and a local contrast stretch.

## Orbit model and image selection

The 35 DECam observations span 23 April 2014 through 16 June 2023. Rubin covers 21 June to 20 July 2025. Positions are degrees. Times are UTC MJD with TDB and topocentric observer vectors supplied. The initial vector seeds an unconstrained six-parameter least-squares fit, with each coordinate weighted at 0.14″. The state is equatorial J2000 barycentric, MJD 61200 TDB, au and au/day. Four consecutive knot files contain the Sun and eight planetary system barycenters every five days from MJD 55000. The Newtonian integrator uses a ten-day step and iterated light time. For observer vectors, geom.sky uses [JPL DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp), Astropy, jplephem and PyERFA. No fit includes PS1.

I sampled the track at six-day intervals for a [PS1 filename search](https://ps1images.stsci.edu/cgi-bin/ps1filenames.py) of warps. I kept the nearest returned field per MJD within 500″ of the sampled position at times before MJD 56770. A warp is a single resampled exposure. This is incomplete coverage. In pan.csv query_ra and query_dec are grid positions. pta and ptd use the listed archive time for the first crop. The actual scores use mid, computed from the FITS header, and ra_both and dec_both, or ra_w and dec_w without Rubin. Three centers near edges and 54 masked measurements were unusable. All remaining 46 enter the main statistic.

## Testing the path

The score is the central value after Gaussian filtering with a two-pixel standard deviation (0.5″), minus the median of local translations, divided by 1.4826 times their median absolute deviation. There is no centering adjustment. The PS1 grid uses 2.25″ east and north increments from −10 to +10 steps, excluding the central 3 by 3. The 432 translations run east-index first, north-index second. Bilinear interpolation and masks leave some samples missing. I require at least 100 finite comparison positions per image. The secondary aperture uses a three-pixel radius with background measured from five to eight pixels.

Take the median within each UTC date then the median across dates. Each spatial control requires at least 80% as many covered dates as the tested path. For a separate check draw one of the finite comparison values per night with replacement across 20,000 trials. This preserves repeated exposures within a date. Translations share pixels, backgrounds and normalizations. The ranks are local diagnostics. They do not include selection over other targets or analysis choices. The griz images were inspected first. The y band alone ranks behind 86 of 423 translations.

For the masking test, static.py measures [Legacy Surveys DR10](https://www.legacysurvey.org/) at each translated position with a two-pixel Gaussian. It removes each measurement with a maximum griz score of at least three. On the main path this removes 12 May 2010, 22 January 2011 and 5 June 2012. Using two gives the same surviving central dates. The two time intervals were chosen for a consistency check after inspecting the images. DR10 is a background screen, not a subtraction. Differing colors, masks, correlated sky structure and stars below the cut can still contribute.

The sky tables are 41 × 41 filtered samples per usable warp, north up, east left, 0.25″ per pixel. The panels show medians over exposures then dates at each displayed pixel. All measurements refer to the fixed central pixel. The local maximum in a central box is descriptive. Neither early nor late images supplied astrometric positions.

## Sources and acknowledgments

Credit to Gioele Cerati and the original observers for the published astrometry, Federico M. Giorgi for the cross-identification, Vera C. Rubin Observatory and the MPC for the public X05 reports, the Pan-STARRS1 Surveys and PS1 Science Consortium, STScI and MAST, the DESI Legacy Imaging Surveys, the Víctor M. Blanco telescope, DECam, Cerro Tololo and NSF NOIRLab, ESA Gaia, DPAC and CDS VizieR I/355, and JPL Solar System Dynamics. Public data retain archive credits and use terms. See [PS1 acknowledgments](https://outerspace.stsci.edu/display/PANSTARRS/PS1+Acknowledgements) and [Legacy Surveys credits](https://www.legacysurvey.org/acknowledgment/).

ITF gzip SHA-256 d4d23d4366f9618ab5bb01ec95b72b5390be507b6e259458a5fb7cfb2d40f6ad
