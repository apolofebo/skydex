# Farout as a test of weak archival signals

The object, discovery and earlier astrometry belong to their original observers. No positions from this study are proposed for the MPC. Use this directory for all commands.

```
python3 -B replay.py
python3 -B visual.py
```

The offline replay uses NumPy, pandas and a C++17 compiler. SciPy supplies the reference image test. The figure script also uses Pillow and Matplotlib. No candidate is fitted to the two new frames. The PSF scores at the exact predicted positions and displaced positions are the inputs to the offline rank comparison. Counts exclude the unshifted target.

## Context and selection

This is a targeted, exploratory measurement study. The attached plan records a wider search including known objects. The original per-image criteria rejected all six covered Farout images, including all four older frames already represented in the MPC record. The first scores in inputs.csv came from a Gaussian fit and a fixed-position difference of smoothed images. That failure motivated this test of how to summarize weak forced measurements. We selected the pair and compared metrics after examining the first responses. The effects of that selection, camera artifacts, nearby static sources and other objects tested are not included in the ranks.

The [MPC](https://minorplanetcenter.net/db_search/show_object?object_id=2018+VG18) and [SBDB](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2018%20VG18&full-prec=true&phys-par=true&alt-des=true) records checked 2026-12-25 contain 34 observations ending January 16, 2020. The MPC get-obs request used desigs = ["2018 VG18"] and output_format = ["OBS80"]. Site 568 is credited with the discovery on November 10, 2018. Scott Sheppard, David Tholen and Chad Trujillo announced the discovery. The earlier DECam records include the two March 2015 and two January 2017 frames examined here. The 2019 image precedes a listed observation by site 304 by almost a day. The 2024 exposure would extend the published dates only if confirmed. SBDB, Horizons and SkyBoT share source data. The JPL observer predictions for W84 at the two midpoints give heliocentric distances 123.45 and 123.76 au.

CADC SSOIS returned seven processed DECam exposures meeting the optical and 65-second duration cuts. On c4d_190202_022020 the prediction falls outside even the nearest CCD by about 70 pixels. All six remaining fields were measured. See inputs.csv for programs and detectors. The original file identifier is the MD5 in each URL. SHA-256 is taken over the decoded pixels as little-endian float32. SkyBoT returned 2018 VG18 at both test positions and no other listed body within 50 arcseconds. No object was returned in a 3.6″ PS1 DR2 stack cone or 10″ Gaia DR3 cone centered on either prediction. The independent PS1 sky cutouts are too shallow to exclude faint unresolved backgrounds. Legacy Surveys cutouts failed at these positions. Literature searches by designation in Skydex, GitHub PRs, arXiv, OpenAlex and Zenodo found no matching paired score test. SIMBAD was unavailable. Prior survey processing or unpublished measures remain possible. No priority claim.

## Orbit and scores

observations.csv gives topocentric DE440s/ERFA observer positions in ICRS au, time in TDB days from JD 2461200.5 and OBS80 coordinates. The last six rows hold fixed predictions and receive zero weight. orbit.py starts from MPCORB elements converted to a barycentric state in states.json. engine.cpp integrates with 10-day steps, 5-day planetary samples (Sun to Neptune) and light time. The first fit uses the same nominal error of 0.16 arcsec for every old measurement. The second fit excludes all four W84 measurements. The plane-of-sky responses were measured at both sets of predictions. Removing W84 is a sensitivity check performed after inspection.

At each location we fit the local empirical stellar profile after removing a linear sky background. Gaia DR3 reference positions were propagated with proper motions. The profile is the median normalized stamp of isolated usable stars. VizieR provided the Gaia rows under refs. A control uses the same east and north displacement on all images in its set. Generate 16,384 displacements of uniform area between 5″ and 58″ with seed 8808912. Use the per-image median and 1.4826 times median absolute deviation of finite control amplitudes for centering and scaling. Only complete paths enter the ranks. The 2019 field is close to an edge. The controls overlap and do not give independent significance trials. Each score CSV starts with the unshifted score. A -holdout suffix identifies predictions without W84. A -stamp file contains 61 by 61 sky-registered pixels on a 0.263″ grid. The display stretches are independent. In the 2019 and 2024 images the two individual scores alone rank below hundreds of offset positions in the common sample.

## Rebuild from public images

Install Astropy and requests too. These commands contact the NOIRLab Astro Data Archive and CDS HiPS and regenerate the stamp tables. Existing score CSVs are checked to numerical tolerance. Remove only the derived score CSVs in a separate working copy to generate them from scratch.

```
python3 -B frames.py cache
python3 -B ps1.py cache
python3 -B replay.py
```

The independent comparison uses the Pan-STARRS DR1 r HiPS mosaic from CDS. It is a check for persistent sources, not a second observation of Farout at the same time. We thank the DECam observing teams, Blanco/CTIO, NOIRLab, Gaia and DPAC, Pan-STARRS, CDS, CADC, the MPC, JPL and IMCCE.
