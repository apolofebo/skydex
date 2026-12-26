# Three DECam measurements of 2021 DR15

Run `python3 -B replay.py` in this directory. Requirements are Python 3.10+, NumPy, pandas, SciPy and a C++17 compiler named c++. The small numerical propagator builds in a temporary directory. The offline check begins with the measurements, observer geometry, stellar registration results and resampled pixels. It verifies the orbit fit, selection, control ranks, fixed-sky positions and background subtraction. No proprietary data are used.

## Selection and prior work

This is the targeted part of an outer Solar System search. An exploratory single-night NSC search did not discover this object. We checked public coverage of 2018 AG37, 2018 VG18, 2020 BE102, 2020 FA31, 2015 TH367, 2021 DR15, 2017 OF201, 2020 FQ40 and 2014 UZ224. The selection is neither complete nor blind. The image test plan was recorded before measuring the DR15 pixels. The two post-2021 DECam pointings in March 2024 and one in April are all the processed g, r, i, z or VR exposures of at least 65 seconds returned by the CADC Solar System Object Image Search for DR15 after the end of the MPC arc. We use UTC midpoints from the FITS primary headers. Additional unsearched exposures, other instruments or private observations may exist.

The discovery-marked 2021-02-17 position at site 568 and subsequent identifications in older images belong to the original MPC contributors. See [the MPC entry](https://minorplanetcenter.net/db_search/show_object?object_id=2021+DR15). The MPC get-obs service at data.minorplanetcenter.net/api/get-obs returned the 21 OBS80 rows in obs80.txt when requested with desigs = ["2021 DR15"] and output_format = ["OBS80"]. sbdb.json records the [JPL orbit](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2021%20DR15&phys-par=true&full-prec=true&alt-des=true) on 2026-12-25. Both catalogs end on 2021-12-06 and are related records. No independent 2024 entry surfaced in the Skydex list, PR title and body search, or arXiv, OpenAlex title and abstract, and Zenodo queries under 2021 DR15, K21D15R and 2021DR15. Crossref title searches add no clear match. SIMBAD returned an error. This cannot exclude unpublished astrometry or a name in supplementary material.

## Astrometry

The MPCORB 2026-06-09 state was only an initial guess. states.json and observations.csv preserve the starting state, old-only fit, observer positions in barycentric ICRS au and light-reception times in TDB days from JD 2461200.5. The topocenter uses MPC site coordinates, ERFA rotation with UT1 approximated by UTC and JPL DE440s. planets0.csv and planets1.csv together give 5-day geometry samples in the order Sun, Mercury through Neptune barycenters, xyz in au. The integrator uses 10-day steps, light time and all nine masses. The plotted elements are barycentric at this epoch. The 0.16″ per coordinate weighting and variations are sensitivity tests. The reported local uncertainties come from linear propagation and ignore systematic and same-night correlations.

For each prediction the detector WCS receives a median translation from proper-motion-corrected Gaia DR3 stars. Field lists are VizieR I/355/gaiadr3 around the predictions, 6 arcmin radius, G from 14 to 20. We fit a circular Gaussian plus constant background. The nominal S/N assumes white noise, so it is only a diagnostic. A separate fixed-position difference of Gaussian smoothings is divided by the local robust scatter. All 1,023 shifted positions use the same offsets in sky coordinates across frames, between 5″ and 18″. The image-level cuts in plan.md are applied also to those positions. The shifts overlap. Their ranks are descriptive, not a global probability. Control flags and values are in control_scores.csv. For the positive controls the MPC timings refer to the same frames to within 35 seconds. These points were already in the fit.

A visible neighbor on March 18 and another near April 1 motivated subtract.py after inspection. March 18 and 19 serve as each other's templates. A different detector from March 19 covers the April sky. Smooth the sharper stamp to a common Gaussian width and estimate the static flux scale from brighter template pixels in an annulus of 9–32 pixels. A VR template is an imperfect match to r. Only the original positions enter the fit. The alternate check cannot establish the absolute centroid precision. Legacy Surveys DR10 in g, r and z supplies a second static check. The visualizations show the actual calibrated pixels with smoothing and separate asinh stretches, north up and east left.

## Rebuild from the archives

Install Astropy, requests, Pillow and Matplotlib as well. From this directory run the following commands in a working copy. The cache path can be any writable directory. The archive steps replace the derived CSVs. NOIRLab may return new reductions, so verify any changed hash before using them.

```
python3 -B frames.py cache
python3 -B templates.py cache
python3 -B background.py cache
python3 -B replay.py
python3 -B visual.py ../../assets/2021-dr15
```

images.csv and templates.csv give the retrieval URL, original NOIRLab MD5 in the URL, CCD name or index and SHA-256 of decoded pixels as little-endian float32. The two March images are Blanco program 2024A-463033, PI Scott Sheppard. April is DELVE program 2019A-0305, PI Alex Drlica-Wagner. We thank the original observers, NOIRLab Astro Data Archive, DECam and its funding partners, Gaia and DPAC, CDS, CADC, Legacy Surveys, Pan-STARRS, MPC, IMCCE and JPL. checks/queries.csv lists exact sky queries. services.csv gives SkyBoT and Pan-STARRS nearest separations in arcseconds, the count within 10″ in Gaia DR3, and JPL Horizons predictions. A blank means no returned object in the cone, not a proven empty field. The surveys share some exposures or upstream records.
