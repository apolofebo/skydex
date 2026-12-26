# Earlier images for four bright objects beyond Neptune

Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).

These objects already have designations and Rubin astrometry. We propose 33 earlier positions on 25 UTC dates for independent review. No proprietary Rubin imagery entered the analysis.

## Reproduction

Use Python 3.12, NumPy, pandas, SciPy, requests, Astropy, Pillow and a C++17 compiler on Linux. The online geometry check also needs jplephem and PyERFA. Work in a scratch copy of this directory with one BLAS thread. The default checks run offline.

    python3 -B check.py

This recompiles the dynamics, refits the observations, removes each DECam date, compares translations and repeats the DECam-only predictions from five distances. It also checks the 2014 movement, injections, original 2014 forecast and fixed-sky tables. See ht28/README.md and off/README.md for detailed reductions. Use python3 timeline.py and python3 ht28/render.py with DejaVu Sans to reproduce both panels. Move records.webp and ht28/sequence.webp to the assets directory.

## From the catalogs to the chips

The [MPCORB](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz) data have osculation epoch K2669 for these four targets. Save the archive as mpc.gz and run selection.py. We retained 8,956 rows with semimajor axis at least 29 au and perihelion at least 21 au. Of those, 43 have absolute magnitude H between 1 and 5.7, exclusive, and at most two recorded oppositions. These are in mpc.csv. H is the catalog value. Albedo and shape are unknown.

This was an exploratory search. We prioritized recent designations, deep DECam coverage, small pointing uncertainty and little Skydex coverage. We queried fields for a subset of the targets, looked for groups of peaks consistent with the propagated uncertainties and iterated the selections. For the [NOIRLab archive](https://astroarchive.noirlab.edu/api/doc/) we used DECam object images of type instcal, 35–2,000 s, a preliminary field-center radius of 4,800″ and a refined radius of 3,930″ within the initial pool. Field selection, gaps, partial downloads and selection after inspecting the data preclude a population inference. Reconstruction starts with the chosen preliminary peaks in seeds.csv. It does not automate the triage that chose them. These peaks need not pass the later cuts.

The [MPC observation service](https://data.minorplanetcenter.net/api/get-obs) returned 124 OBS80 reports at Rubin, site X05. Their coordinates in arc.csv are degrees and times are UTC MJD. X05 rows retain the reported magnitude and band. We used the entire spans. JPL SBDB also lists these objects. Its 32 and 57 day records for MB349 and NY190 were shorter than the 383 and 74 days in the MPC records.

Run geometry.py with [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) here to check observer positions, planet samples and the reconstruction of 154 pointings from the preliminary peaks and published astrometry. Add --mpc to compare against current records. For this search only we used 0.13″ errors per coordinate with a weak penalty around the MPC seed (5 au in position and 0.00045 au/day in velocity per component). The initial April 2014 pointing for HT28 is superseded by the later-only forecast in ht28/.

Run archive.py to retrieve the 67 ordinary fits. This needs several hundred MB. It checks the SHA-256 digests of decompressed little-endian float32 arrays and uses the VizieR URLs in manifest.csv. The file column gives exposure key and HDU. The retrieved column lists detector files in the cache. A blank file does not imply a nondetection. We used dateobs_center. The md5sum column addresses NOIRLab parent products. Full reductions for twelve more exposures on 20 April 2014 and for the fixed sky are in the two subdirectories. Run ht28.py from ht28/ before running controls.py from here to rebuild the translated amplitudes and stamp table. Archive content, star ordering and Earth orientation tables may change.

## Measurements

We propagated Gaia DR3 proper motions to each epoch. From nearby stars with low RUWE we fitted Gaussian centers, rejected blends and outliers and used the median residual to adjust the local WCS. Each retained position used 20–60 stars. Each empirical point spread function is a median of centered, normalized stellar cutouts. We fitted its position, amplitude and a constant background inside seven pixels with a robust loss. The central 21 × 21 patch sets the noise scale. In photometry.csv, ra and dec are nominal coordinates, east and north are offsets in arcseconds and meas_ra and meas_dec are the fitted coordinates. The CD matrix is in arcseconds per pixel. The 2014 rows have a separate starting offset trial_e, trial_n.

For ordinary frames point_cut requires a fitted amplitude divided by estimated white-noise error of at least 4.5, relative Gaussian width 0.64–1.35, median absolute normalized residual below 1.2 and offset below 0.6″. Structured backgrounds change these scores. The 2014 test used stricter signal and width cuts and a 1″ search radius. After the off-date comparison we removed one of 25 ordinary fits, the 23 April 2021 measurement of MB349. The use column determines inclusion. A core aperture strengthens the 2019 MB349 measurement, which lies between bright stars. See off/ for limitations including DC93 in May 2021 and HT28 in September 2022.

For each accepted date we refitted the other dates and measured flux at the omitted prediction. We translated each track by offsets from −18 to +18″ in 1.8″ steps, excluding offsets within 3.5″ of zero. The filter removes a local plane. Per frame we subtract the control median and divide by 1.4826 times the median absolute deviation. We then take medians over frames on each date and across dates. Translations need a finite score on every date. None reached the on-path median among 243 translations for HT28, 225 for DC93 and 432 each for MB349 and NY190. The ranks are descriptive. Pixels overlap and the dates were selected after inspection. The stamp rows contain 41 × 41 samples at 0.263″ spacing, north up, east left, centered on predictions from the remaining dates. The timeline uses 0.82-pixel Gaussian smoothing and an inverse hyperbolic sine stretch.

## Orbit model

The state vectors in catalog.csv refer to MJD 61200 TDB, equatorial J2000 barycentric au and au/day. Elements use the mean J2000 ecliptic, total gravitational parameter, degrees and degrees per day. The three consecutive knots files contain DE440s equatorial positions of the Sun and eight planetary system barycenters every five days from MJD 56600. We use Newtonian test-particle integration with a 10-day step, iterated light time, topocentric observer vectors and least squares in tangent coordinates. Polar motion, refraction corrections, differential color effects and correlations within Rubin astrometry are unmodeled.

The joint fits have no state prior. Assume 0.13″ per coordinate per X05 report and per W84 date. On W84 dates with N reports multiply each error by √N, limiting the leverage of the nine exposures on 20 April. The weights table rescales all DECam errors by a factor of 0.5, 1 or 2. All RMS values are unweighted radial arcseconds. In summary.csv full refers to the joint fit, new to the earlier positions in that fit and oldest_block to withholding the first DECam year (2015 and 2016 together for DC93). In omissions.csv the signs are predicted minus measured. For starts.csv we used only the two end directions of the DECam data, assuming identical topocentric distances from 38 to 65 au at those epochs to initialize straight-line motion. All five starts per target converge to the same forecast within 0.001″ RMS. The earlier dates were selected with Rubin knowledge. NY190 has only four positions and a weak forward prediction.

We screened the [MPC Isolated Tracklet File](https://minorplanetcenter.net/iau/ITF/itf.txt.gz) for separate reports. To run itf.py save it as itf.gz and replace obscodes.txt with the full [MPC fixed-column station list](https://minorplanetcenter.net/iau/lists/ObsCodes.html) as plain text. Of 8,922,460 lines we retained nine in broad daily sky windows. No tested report was within 10″. This checks nominal tracks and readable records over the modeled interval only. Distances in itf.txt are for this union of shortlists.

## Sources and rights

We acknowledge the observers and data providers of the Víctor M. Blanco 4 m telescope, Dark Energy Camera, Cerro Tololo Inter-American Observatory, NSF NOIRLab, the Dark Energy Survey Collaboration, the U.S. Department of Energy, Vera C. Rubin Observatory, the MPC, ESA Gaia and DPAC, CDS VizieR [I/355](https://doi.org/10.26093/cds/vizier.1355), JPL Solar System Dynamics and DE440 (Park et al. 2021). Public archive products retain their providers’ attribution and use terms. The tables name NOIRLab programs and exposures. We use public astrometry and transformed image subsets for scientific inspection.

Input SHA-256 digests

    6010d04690f35fce69027c377f265f7c2fef4946584e888edb3420a827c266fb  mpc.gz
    d4d23d4366f9618ab5bb01ec95b72b5390be507b6e259458a5fb7cfb2d40f6ad  itf.gz
    c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2  de440s.bsp
