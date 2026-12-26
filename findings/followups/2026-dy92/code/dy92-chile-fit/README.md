# 2026 DY92 from the Chilean images alone

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Reproduce

Use a scratch copy of this directory on Linux with Python 3.12, NumPy, pandas, SciPy and a C++17 compiler named c++. No network is needed for the numerical replay.

```sh
python -B replay.py
```

This checks the star registration and trial orbit predictions, recovers the two stack positions from response maps, runs the offset, rate and injection tests, checks omissions and field comparisons, fits the orbit variants and repeats 256 perturbations. It uses the archived pixel reductions, including the off-target patch and rotation tables. To regenerate both panels from the numerical arrays, install Pillow with WebP and DejaVu Sans, then run `python -B poster.py`.

For a complete image reduction, add requests, Astropy, PyERFA, jplephem and Pillow. Obtain [DE440s](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) in this directory as de440s.bsp. The expected SHA-256 is c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2.

```sh
python -B rebuild.py
```

This overwrites the analysis tables in the scratch copy. It retrieves 34 detector images from NOIRLab, verifies the exposure midpoints, extensions and SHA-256 of the uncompressed little-endian float32 pixels, and processes the astrometry, sky subtraction, motion and orbit tests. The scripts use frozen Gaia subsets. Earth orientation tables supplied by different Astropy versions can change the result slightly. The code produces intermediate arrays in cache. Each optical test uses one reduction per original exposure.

## Provenance and selection

* [Original candidate association](https://skydex.org/2026-dy92) and [first DECam study](https://github.com/macrogrants/skydex/tree/main/findings/followups/2026-dy92/code/dy92-decam-2014). The earlier code and catalog inputs under [2026-dy92](https://github.com/macrogrants/skydex/tree/main/findings/code/2026-dy92) supply the orbital integrator, epoch and observer data. input.csv copies the 25 Subaru positions and the three direct DECam fits from the first DECam study. The 17 published 2026 measurements appear in current_mpc.json. The other eight Subaru positions are the proposed earlier groups, H359706 in 2016 and H360027 in 2019. These 25 positions guided the search. The tests exclude Subaru positions from the Chilean orbit fit, with that selection dependence retained.
* The [MPC](https://data.minorplanetcenter.net/api/get-obs) and [JPL](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20DY92&cov=mat&full-prec=true) replies from 26 December 2026 still have 17 positions and a 60-day span. Catalog indications of an earlier opposition remain unresolved. An exact-name search that day found no results in arXiv and Zenodo. OpenAlex rate-limited the repeat request. Searches of CFHT and ESO metadata also timed out. These gaps preclude a completeness or priority claim.
* DECam on the Víctor M. Blanco 4 m telescope at Cerro Tololo, Chile, via the [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/). The images in images.csv come from programs 2014A-0608 (g), 2013B-0536 (VR) and 2020B-0288 (N540 and N708). images_vr.csv lists 2017A-0367 and 2024A-463033 (VR). We acknowledge the observers and original surveys, NOIRLab and AURA, the Subaru Telescope and NAOJ, the original MPC reporters, ESA Gaia and DPAC, [CDS VizieR I/355/gaiadr3](https://doi.org/10.26093/cds/vizier.1355) and JPL Solar System Dynamics.
* The earlier DECam search checked 120 c4d pointings and required a 45-pixel margin. The 2014 g sequence, 2017 and 2024 VR groups, and ancillary April 2014 and March 2022 fields have been examined before. This study uses a fresh reduction, with one additional 600-second N708 exposure on 8 March 2022. Its predicted position is 33.56 pixels from the edge. A 49 by 49 grid fits in the available area. The earlier screen had already shown several individually weak positive N708 scores. These choices and the robustness tests are exploratory.
* images.csv uses zero-based row numbers. Rows 0–16 are 1–5 March 2014. Row 4, on March 2, has no matching reference that covers the 129 by 129 target window. It appears only in the direct stack. Rows 17–21 are the April 2014 check, 22–24 are 2 March 2022, and 25–28 are 8 March 2022. The April motion is only 0.15 arcsecond in five exposures. N540 has a strong contaminant. I retain both as diagnostics and use neither in any orbit. In the separate VR file, all five observations enter the redo5 stress test. The baseline uses the three isolated direct measurements from 23–24 March 2017 and 19 March 2024. The 2017 and 2024 reductions can share measurement errors.

## Pixel analysis

camera.py propagates Gaia proper motions to each exposure. It uses isolated stars with G above 15.5 in the 14–20 reference lists, RUWE below 1.4, more than 40 pixels from the target and away from detector boundaries. Gaussian-weighted first moments and outlier rejection set a distance-weighted translation. A median of normalized stellar images supplies the point spread function (PSF). Aperture ratios of common stars set the relative throughput within each band. stars.csv and camera.csv include the selected weights and the angular residual when each star is left out of its own registration. The comparison star in the animation is the nearest Gaia star admitted in all four N708 frames, source 3892233847651704064. Removing it from its own translation gives residuals below 0.016 arcsecond. It remains one of the stars used for the target translation.

The registered fields have east left, north up and 0.263 arcsecond per pixel. The image tests use fitted local Jacobians from each exposure's WCS. Each field is centered on the older Subaru solution or, for N708, the mean of its four positions. The later forecast in predictions.csv uses only the three direct 2017 and 2024 positions and the 17 Subaru reports in 2026. The two predictions are related. Angular offsets are east and north in arcseconds.

motion.py treats the fixed sky as a separate unknown at every spatial frequency. For each Fourier mode, F is the vector of image amplitudes, P the stellar PSFs adjusted for relative throughput and M the PSFs of a moving point. Divide each vector by the corresponding images' robust pixel noise. A phase shift in M follows the expected displacement. A sinc factor represents trailing during the exposure. With a dagger denoting complex conjugate transpose, the static-field projection is

```
B = M − P (P† M) / (P† P)
response = inverse Fourier transform of w (B† F)
transfer = inverse Fourier transform of w (B† B)
```

Here w suppresses smooth gradients with an eight-pixel Gaussian high-pass filter. The code tapers the field edges. Direct maps take B equal to M. March 2014 and the later VR images use one moving exposure at a time at each position because the target moves several PSF widths. For N708 and the other shorter sequences, the template models every exposure jointly. Interpolation, uneven sky, bright stars and imperfect PSFs produce correlated non-Gaussian residuals.

Scores subtract the response median and divide by 1.4826 times the median absolute deviation between radii 2.3 and 12 arcseconds, or 2.3 and 4.7 for N708. They measure local contrast. Interpreting them as Gaussian detection significance would overstate the evidence. measures.csv uses transfer height divided by response scatter as the relative weight of each frame. The March 2014 peak search averages scores clipped to ±4 with these weights, locates the strongest grid point within 12 arcseconds and refines the unclipped weighted peak nearby. The N708 position maximizes its joint projected score within 1.25 arcseconds per axis of the old forecast. The response widths in peaks.csv are free dilations of the expected transfer profile, about 0.98 for March 2014 and 1.09 for N708.

## Checks on the same data

* controls.csv compares the forecast from 2017, 2024 and 2026 with 32,768 displacements uniform in area between 3 and 11.5 arcseconds. A second set adds rates between 0.04 and 0.19 arcsecond per hour about MJD 56719.2. All 16 projected scores are positive at the forecast. No control matches the median or clipped average. On the plain weighted average, 113 displaced paths equal or beat it. Nearby trials overlap. They are rankings, with no trials correction.
* broad.py repeats the same N708 motion test at 103 displaced positions and the original field. The grid runs from −90 to 90 arcseconds east and −105 to 0 north in 15-arcsecond steps to stay on all four detectors. Each patch has 665 grid points within radius 3.8 arcseconds. Six control patches have higher maxima than the target's forced score. For each point I then used the minimum score over the four three-exposure reductions. The largest such minimum was 4.75 on the target patch and 2.98 elsewhere. Omission trials share exposures. motion22.csv changes the speed and rotates the track about the reference point. The highest projected normalized response on the speed grid is at 1.25 times the predicted rate. Reversing the motion gives −0.87 at the test position. trail.csv separately fits a linear displacement to four direct maps, keeping their nominal trail-smearing kernels. The free 2.10 arcseconds and predicted 1.74 arcseconds are distinguishable from a stationary template by their mean response in this fit. The rate itself is imprecise.
* injection.py adds copies of the measured linear transfer profile to real off-target response maps with continuous subpixel offsets. It searches a two-arcsecond square around each insertion. At the measured amplitude the 68th percentile radial recovery errors are 0.15 and 0.10 arcsecond. Five of 512 March 2014 trials hit the box boundary. These overlapping tests keep the PSFs, registered coordinates, calibration and scatter fixed. They omit the nonlinear candidate selection and errors from the assumed path. They are local centroid tests.
* remove14.py removes each 2014 observing night from both the stack and the reference images, leaving the original stellar calibration fixed. remove.py omits each N708 exposure from the joint fit. The earlier split tests in peaks.csv omit frames only from the final average. Repeated and direct reductions reuse exposures.

## Orbit tests

The fit uses a six-coordinate barycentric state in au and au per day at MJD 61200 TDB, fixed ten-day integration steps, DE440s planet positions, the observer location and iterative light travel time. The reference in observations.csv for each stacked exposure is its forecast. For each orbit trial the code evaluates each constituent at its actual time, averages the predicted tangent offsets and subtracts the observed stack offset. The two offsets are one two-coordinate constraint each. The weights are proportional to squared sensitivity in 2014 and uniform for N708. For the nominal Chilean orbit the maximum internal change in the residual across the 2014 exposures is below 0.002 arcsecond. The effective times in comparisons.csv label the groups only.

fits.csv gives radial RMS by group in arcseconds. Rows with the same years and different weights probe sensitivity. Assumed per-coordinate errors are 0.10 arcsecond for 2026, 0.20 for other individual measurements and 0.10–0.35 for the combined positions. Some rows add a common nightly error. Orbital elements are barycentric ecliptic at the same epoch in au and degrees. The local formal semimajor-axis error excludes association and model uncertainty. The combined all-season trial has a = 44.004 au and RMS 0.145 arcsecond. No individual point from the faint stacks is proposed as an MPC position.

The main test fits just five Chilean constraints. The official 2026 positions and both candidate Subaru groups enter only as comparisons. The JPL seed in the main solver is only a starting guess. starts.csv repeats the fit from 24 two-direction estimates using only Chilean fields and trial ranges of 25–60 au for 2014. All converge to the same forecast. Perturbing each of the five positions independently by Gaussian errors of 0.20 arcsecond per axis in 256 trials shifts the 2026 forecast by 0.565 arcsecond RMS. The smaller realized residual describes this particular set of observations.

## Included maps and figures

compact.py records small numerical tables. g0 through g3 contain the March 2014 projected fields. direct contains the central direct fields. kernels and direct_psf hold transfer profiles. joint17, joint22 and joint25 contain the other sequences. raw0 through raw2 contain registered sky samples and frames22 the individual responses. compact.read reverses the integer scales. Maps use row-major order.

The animation shows registered, median-subtracted N708 images smoothed with Gaussian widths of 1.4 pixels for the target and one pixel for the star. The target uses the same local-scatter stretch in every frame. The brighter star has a separate peak normalization. The strip uses the signed projected responses in fixed sky coordinates. The figure uses a common color scale for clipped March 2014 and joint N708 responses. The lower dots show angular distances, vertically staggered only to separate points.
