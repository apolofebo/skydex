# A transfer test for 2026 GC24

The question is whether a specific 55-position fit predicts positive light in a survey kept out of the orbit search. The scores in this directory test that prediction. They cannot measure the false identification rate of the earlier search.

## Replaying the result

In a copy of this directory, use Python 3.12 on Linux with a C++17 compiler.

```sh
python -m pip install -r requirements.txt
python replay.py
python figures.py output
```

After installation these steps are offline. The replay compiles the integrator into a temporary directory, refits the orbit from the Rubin seed, checks the VST predictions and compares all eight models and 14 comparisons with the supplied tables. The figures use maps.csv (site-specific responses at 0.2″ pitch over ±5″, east increasing fastest, then north). The main map averages six responses clipped at ±4 before interpolation. The six individual maps share a −2 to +4 display range. White denotes large positive response. Interpolation is for presentation only.

To repeat the pixel measurements, work in a fresh scratch copy. These commands write new tables in place. Allow several GB of downloads, including ten full OmegaCAM mosaics from which only the target detectors are retained. The fetcher skips existing files. Archive downtime or reprocessing can affect fresh measurements.

```sh
python fetch.py vst raw decam
python decam.py
python vst.py
python raw.py
python static.py
python replay.py
python figures.py output --pixels
```

The orbit replay always reads the frozen astrometry in `observations.csv`. After a pixel rebuild it checks all six VST centroids from `vst-results.csv` against those positions before fitting. Differences larger than 0.001″ stop the replay for inspection. This is a numerical tolerance for repeatability, not a measurement uncertainty. An archive change will not silently substitute new positions in the reverse fit.

## Inputs and choices

- The [MPC observation service](https://data.minorplanetcenter.net/api/get-obs) returned the attached 48 OBS80 lines for 2026 GC24 on 2026-12-25. The corresponding [JPL record](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20GC24) was E2026-OA4. Observations.csv uses UTC MJD midpoints and ICRS degrees. X05 is Rubin, W84 is DECam, and 309 denotes a Paranal location approximation for VST at X11. Rows with ADP and OMEGA prefixes store predictions only. Numeric date labels identify freely fitted VST centroids, excluded from the primary fit.
- The DECam search over 1,417,257 trial orbits was exploratory. The winning score was 23.17 against 22.95 in the best of 63 displaced searches. A preliminary trial and the first July 2019 check were weak. The replay starts with the resulting trial directions in decam.csv, after edge losses. It does not regenerate that search or count every possible orbit. Seven of 14 local fits passed retrospective cuts on signal proxy (>3), width relative to the header estimate (>0.70) and local registration scatter (<0.15″). The narrow January 2019 r fit failed. No 2014 positions enter this test.
- The state vectors use barycentric ICRS au and days at MJD 61200 TDB. Time is TDB days from that epoch. Planets.csv lists DE440s barycentric XYZ in au for the Sun and systems 1 through 8 every five days from −3780 through +10 days, using cubic interpolation of two-day samples. Observer vectors include Earth and the rotated MPC station location, approximating UT1 by UTC and ignoring polar motion. Engine.cpp uses 10-day steps, Hermite interpolation and iterative light time. Assumed per-axis weights correspond to 0.08″ for Rubin, 0.16″ for DECam and 0.30″ for VST. Orbits.csv reports fitted per-axis RMS, maximum radial errors over seven DECam or four 2019 VST points (including any fitted), and barycentric J2000 ecliptic elements in au, degrees and degrees/day. The omit models remove one year of DECam data at a time. The range is a sensitivity check.
- Selection.md preserves the local pre-measurement plan, including unrelated WFI work outside this report. The survey test uses a median Gaia DR3 translation, local empirical stellar template and plane fit at fixed positions. Subtract the control median and scale by 1.4826 times its median absolute deviation. The primary sample excludes shallow z and low-sensitivity u, with all eight usable products retained as a check. A second u pointing missed the detector. The i field has only 37 pixels to the nearest edge. Excluding it leaves five g and r dates, with mean 2.79 against a maximum of 1.79 for all 4,095 controls. In `vst-results.csv`, `scatter` is the RMS per coordinate in arcsec of the selected reference-star residuals after subtracting separate median x and y translations. This diagnostic has no role in the flux scaling or orbit weights. Static-check.csv gives Legacy Surveys DR10 comparisons including background near the u prediction. Coadds may contain moving-source flux.
- Split-plan.md records the extension after seeing two raw pairs. A local affine solution per detector uses Gaia proper motions and a stellar profile. Broad 2020 reference stars hit the width bound, so their starting FWHM changed from 4.1 to 7.5 pixels. At the March 2019 edge, only samples with >14 pixels to the crop boundary entered. No full flat-field or independent bad-pixel masks were applied. The pairs are too close in time to resolve motion. The two initially inspected pairs were 13 January and 3 May 2019. On the three additional dates alone (29 March and 29 May 2019, 17 March 2020), 9 of 3,988 offsets matched or exceeded the target.
- Shifts.csv and splits.csv start with the unshifted direction. The remaining 4,095 rows use common sky offsets across dates, uniform in annular area (survey 5–35″, raw 12–28″). Blank values invalidate the corresponding track in that test. The separated subset takes tracks in draw order at least 3″ from all previously retained tracks. The raw test clips each response at ±4 and averages five nightly minima. These ranks condition on selected fields, shared sky structure and a previously chosen orbit. No blind same-field recovery benchmark or complete interloper search was performed.

## Data credits

Rubin Observatory discovery via the MPC. DECam at the Blanco 4 m through NOIRLab, including 2019A-0272 and 2021A-0149 (Zenteno), DELVE 2019A-0305 (Drlica-Wagner), DECaLS 2014B-0404 (Schlegel). ESO VST ATLAS programme 177.A-3011, including raw exposures from (R) and (T). Gaia/DPAC DR3 via CDS VizieR, Legacy Surveys DR10, CADC and JPL. Public archives and derived measurements only.

At the January 2019 VST epoch, the Skydex checker found 2026 GC24 in SkyBoT 79.3″ from the candidate. The short-arc Rubin-only fit also extrapolates far away (70.30″ west, 34.98″ north). Agreement on the scale of the extrapolation illustrates why the archive search was necessary. Two NED entries are 8.1″ and 9.6″ away. The checker's SIMBAD and some Gaia queries were unavailable. The Gaia plate fits use separate VizieR queries.

The animated cutout opens with the clipped six-night average and cycles through all six maps on the same scale, −1.7 to +3.3 local scale units. Each frame is registered on the prediction, with north up and east left. The ticks mark the expected position. The dates have unequal time gaps. These are filtered light measurements, not an optical movie or six separate detections.

## Rebuilding the two panels

Run `python -B presentation.py output` here with Python 3.12, NumPy, pandas, Matplotlib, Pillow, SciPy, Astropy and requests. The plot also needs the C++17 compiler used in the orbit replay. All display data are included.

The left panel uses ESO VST ATLAS (programme 177.A-3011). The 64 by 64 samples for each date in `vst-pixels.csv` are from calibrated FITS images on a 0.2 arcsec grid, north up and east left. The script applies the stored Gaia translations at the unchanged predicted coordinates, bilinearly resamples, smooths with a 1.25-pixel Gaussian, subtracts the field median and divides by 1.4826 times the median absolute deviation. The display stack is the mean of these six images clipped at ±4, multiplied by √6. The same blue-to-cream stretch applies to all seven frames. The brackets mark a prediction. The quantitative ranked test uses template responses in the main analysis. Run `python fetch.py vst` in a scratch copy and add `--extract .` to the presentation command to regenerate the grids from the six checked FITS files.

The sky path is a five-day sampling of the frozen DECam plus Rubin fit with the Earth-Moon barycentre as approximate observer. The display uses a local linear sky projection, north up, east left. A white marker follows the model. DECam and Rubin symbols show positions used in the fit. VST rings show predicted positions on six test nights. Only the DECam-to-Rubin fit spans 7.28 years. The ten-year display includes extrapolation and the 2016 test. The cutout and path animations use independent clocks.
