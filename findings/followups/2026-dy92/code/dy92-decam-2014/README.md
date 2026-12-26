# Independent DECam tests of the proposed 2026 DY92 association

The catalog object and old Subaru reports were public. This is a test of the [original proposed association](https://skydex.org/2026-dy92) and a search for older evidence. The 2014 result is a combined signal. Its individual frames do not supply reliable astrometry here.

## Quick replay

In this directory use Python 3 with NumPy, pandas and a C++17 compiler named c++.

```sh
export OPENBLAS_NUM_THREADS=1
python -B replay.py
```

This recomputes the image-score comparisons, tests the source selection and difference images, refits the candidate orbits and verifies the residual tables. It relies on the bundled measurements, without fitting pixels anew. With Pillow including WebP support and the DejaVu Sans fonts, python poster.py draws the two panels from the numerical arrays. The upper cutouts in the animation show sky-subtracted DECam pixels after registration, smoothing with a 1.35-pixel Gaussian and a common display stretch. Each spans 16.0 arcsec. Below are closer views of the signed differences. The two frames alternate the subtraction order. Their signed tests use the same two exposures. North is up and east is left. In the second panel the displayed values are clipped response averages over offsets, on the same color scale in all three panels.

## Data and credit

* The [MPC](https://data.minorplanetcenter.net/api/get-obs) still returned the same 17 positions in OBS80 for 2026 DY92 on 26 December 2026. [JPL SBDB](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20DY92&cov=mat&full-prec=true) lists the same 60-day span ending 20 April. Both catalogs flag a prior opposition, with unknown relation to the groups studied here. See the parent for the [Subaru ITF source lines, MPC reply and catalog inputs](https://github.com/macrogrants/skydex/tree/main/findings/code/2026-dy92). The local observations.csv copies only the 25 Subaru positions used for predictions. The NAOJ Subaru observers and MPC contributors retain measurement credit. A repeat exact-name search for 2026 DY92 in OpenAlex, arXiv and Zenodo on 26 December returned no hits in those queries. This cannot establish priority.
* Independent images come from the Dark Energy Camera on the Blanco 4 m at Cerro Tololo, MPC code W84, via the [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/api/docs/). The three programs are 2014A-0608 (g, 160 to 174 seconds), 2017A-0367 (VR, 480 to 550 seconds) and 2024A-463033 (VR, 400 to 440 seconds). The cameras, surveys and original observatory teams retain credit. This analysis uses public InstCal images. It uses no Rubin images.
* I used Gaia DR3 (ESA and Gaia DPAC) via CDS VizieR I/355/gaiadr3, the [MPC observatory table](https://minorplanetcenter.net/iau/lists/ObsCodes.html), and DE440s (Park et al. 2021). The pixel measurements and selection criteria adapt the earlier [2003 SS422 recovery](https://github.com/macrogrants/skydex/tree/main/findings/code/neptune-16-1/recovery). The orbital integration adapts the parent code. Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Selection and measurement

I made the 25-position orbit predictions before examining the pixels. plan.md is my local record, without registration or external timestamp. The DECam query in survey.py returned 12,965 image products in a broad sky window. Of 184 pointing matches within 4,100 arcsec, I kept c4d files and one version per c4d exposure, giving 120. Instrumental versions and the other 17 tu products are not independent detections. selected.csv lists predictions at the archive exposure midpoints. coverage.csv gives the search disposition, detector margin and any exploratory scores for all selected pointings. Negative margin indicates a position off the useful chip. Of 120 pointings, 58 were off the detector or within 45 pixels of an edge and 62 gave exploratory measurements. All four exposures passing the individual cuts were among the five deep VR images. The 45-pixel margin protects the target stamp. Controls can still cross an edge. The CFHT archive lookup timed out, which gives no information about coverage.

The quantitative image tests here use all usable images from three programs. I prioritized March 2014 and March 2017 before looking at the data and added the deep March 2024 pair after inspection. Of 26 pointings in these programs, four in March 2014 fall off the usable area. The remaining 22 have image URLs and little-endian float32 detector SHA-256 digests in images.csv. The other programs in the screen are ancillary. None supplies a measurement used in this orbit or time span. Repeated archive versions share source exposures. This search cannot establish completeness.

For each core image I aligned the field by a median translation of Gaia stars after proper motion propagation. An empirical, median stellar template at the forecast gives a forced flux after removal of a local plane. z in measured.csv is this response minus the median of 2,047 common offsets from 4 to 20 arcsec, divided by their scaled median absolute deviation. The displacement generator is uniform in area with seed 9342. A separate Gaussian fit starts at the forecast. The nominal cuts are z above 5, Gaussian signal proxy above 5, width 0.70 to 1.30 of the pipeline width and displacement below 0.8 arcsec. These fits use the predictions as starting points. A fit with the old Subaru data withheld therefore tests predictions on different exposures, while retaining selection dependence.

* Three VR fits pass those cuts and the check for fixed sources. The 05:22 UTC frame on 23 March 2017 passes the numerical cuts but overlaps a stationary source. Its location stays bright in the other frames. The last frame also has a nearby linear streak in the first field. I excluded that blended fit. March 18 in 2024 fails the width and offset tests near a stationary source. I use it for difference imaging.
* In difference.py I align the same patches in each frame, scale by MAGZERO and convolve each image by the other stellar kernels. Each matched image is compared with the mean of the other matched images that year. stamps files have 61 by 61 registered samples in row-major order at 0.263 arcsec per pixel. The first number in each column name indexes the exposure in time order and the second the forecast location. data gives sky-subtracted pixels in local scatter units and diff gives signed changes in local scatter units. static gives the corresponding center scores and experimental difference centroids. diags contains these scores and 2,047 spatial controls. In 2017 the minimum of the three target scores exceeds every displaced minimum, but 19 displaced means equal or exceed the target mean. The two signed 2024 peaks come from one image difference, with no independent repetitions implied by reversing the sign. Their values of 6.07 and 6.58 use local scaled median absolute deviations. Neither score is a calibrated significance.

## Prediction checks

extend/check.py uses the same six-parameter orbit model as the parent. The shifts in extend/residuals.csv are predicted minus measured tangent coordinates in arcsec. Trial per-coordinate errors are 0.10 arcsec for the 2026 observations, 0.20 for earlier Subaru and 0.10, 0.20 or 0.35 for DECam. The three direct DECam fits plus 2026 give 0.430 to 0.463 arcsec RMS on 2016 and 0.181 to 0.203 on 2019. The alternate fit with five difference centroids gives 0.326 and 0.347 at 0.20 arcsec. These two reductions reuse the same pixels. The 2024 direct measurement with 2026 alone performs poorly, missing the old groups by 13.4 and 5.7 arcsec. Entries marked test in extend/observations.csv are forecasts only. The 2014 column in fits.csv measures displacement from the Subaru-only forecast. No 2014 point enters any fit.

The original 2014 tests used scores centered on the Subaru-only forecast. controls_2014.csv has a first row for that track, then displaced tracks with common offsets. For complete-path comparisons I omitted tracks lacking any valid score. In maps_2014.csv the 41 by 41 cells sample east and north from +2.5 to −2.5 arcsec at 0.125 arcsec intervals. The clipped average limits each score to ±3. The mean, median, positive counts and split tests in robust.csv include exploratory choices after looking at the data. The clipped maximum is 0.50 arcsec east and 0.375 south of the original prediction. The alternate orbit using only 2017, 2024 and 2026 positions predicts a shift of about 0.41 east and 0.25 south.

I tested that alternative track in offsets.csv and rates.csv. Both start with the same 17-epoch track. Controls use seed 240324. I varied either a constant offset of 4 to 20 arcsec, or a constant extra angular velocity of 0.07 to 0.35 arcsec per hour about MJD 56719.2. The 1,913 complete offset and 2,047 velocity controls all lose on median and clipped average. On untrimmed means, 35 and 8 match or exceed the target. Nearby controls overlap, the two forecasts are related and the tests reuse pixels. These are ranks, not probabilities. Correlated artifacts, stellar backgrounds and uncertainty in the proposed identifications remain. No official arc change is asserted.

## Archive rebuild

Use a scratch copy of this directory with SciPy, requests, Astropy, PyERFA, jplephem and Pillow installed. Obtain [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp), SHA-256 c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2. Place a copy or link in both this directory and extend. Survey metadata may change. The fresh search writes new_selection.csv. Pixel replay uses the frozen file identifiers and Gaia subsets.

```sh
export OPENBLAS_NUM_THREADS=1
python -B survey.py
python -B reduce.py cache
(cd extend && python -B combined.py && python -B check.py)
python -B speed.py cache
python -B robustness.py
python -B replay.py
python -B poster.py
```

For a repeat of the chip and Gaia searches, collect.py exposes hdr(row) and ref(row) for rows from selected.csv, via pandas itertuples(). Create cache and refs first. The Gaia query uses one forecast that night and a seven-arcminute cone. WCS, Gaia and seeing systematics, incomplete detector masks, and differing software versions can shift the results.
