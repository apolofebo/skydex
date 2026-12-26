# Testing the 2014 April 20 precovery of 2026 HT28

The candidate moved 0.317″ north between the mean i and z exposures, 28.9 minutes apart. A fit to later data predicted 0.308″ north. Eastward shifts were −0.009″ measured and +0.031″ predicted. The source also disappears when comparing 2014 with later images at the same sky coordinates. The nine accepted measurements represent **one** earlier night.

## Reproduction

Run from this directory. The first two checks use only the bundled tables and parent orbit code.

```sh
python replay.py
python forecast.py
```

The following optional rerun downloads sixteen public DECam instCal CCDs from the [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) and regenerates the measurements. Use the dependencies from the main analysis plus requests. Run in a working copy since rerunning overwrites the derived tables. The script will reuse existing files in chips and ht28_cache.

```sh
python ht28.py
python contrast.py
python motion.py
python inject.py
python replay.py
```

The input table identifies each exposure, its parent archive MD5 and the requested FITS HDU. NOIRLab programs 2014A-0306 and 2019A-0305 provided the observations. The file ht28_gaia.txt contains the original VizieR query and Gaia DR3 sources from I/355/gaiadr3. The reductions use ../pixels.py and ../psf.py, with Gaia proper motions propagated to the epoch of each image. In the positions table digest identifies the decompressed science array as little-endian float32 using SHA-256.

## Orbit prediction and selection

The initial sky search used a weakly regularized orbit from the published 2026 positions and seven DECam anchors from 2022–24, all weighted at 0.13″ per coordinate. The earlier images contribute no fitted positions to that forecast. The forecast script reproduces the search centers for the nine accepted measurements using the parent dynamical model. The first formal sky uncertainty is 1.76″, combining both axes in quadrature. The main analysis separately tests night weighting and date omissions.

In ht28_input.csv, pta and ptd locate the original image cutout. The later-only predictions ra_new and de_new are in degrees. The last four rows are fixed-sky templates centered on the second i exposure. Those rows do not trace the object's later orbit. In ht28_positions.csv, ra and dec are fitted centers in degrees. The res_e and res_n columns give observed minus forecast in arcseconds. Forced scores refer to the exact forecast position, while sn and gs allow the source to recenter.

The exploratory cuts required empirical PSF and Gaussian signal scores of at least five, width ratio 0.7–1.3 and a fitted position within 1″ of the prediction. Three i, three r and three z frames passed. All three g frames failed. The accepted positions have a mean offset of +0.526″ east and +0.078″ north and radial RMS 0.539″ from the search orbit.

## Checking crowded sky

We paired each of three i frames with each of four later i frames from 2019, 2021 and 2022. After registration to a common tangent grid, we convolved each side with the other side's stellar PSF and fitted relative throughput on field stars. The twelve pairs share data. We scaled each pair by its difference scatter and took pixelwise medians. Each resulting map is centered and divided by 1.4826 times its median absolute deviation in a 5–40″ annulus. The cutouts table gives the central 87 × 87 pixels with east and north coordinates in arcseconds at 0.263″ per pixel. The difference is combined separately before normalization.

The difference score is 5.10 at the exact prediction and peaks at 7.25 within 1″. At that peak the early score is 8.15 and the late score is −0.06. Applying the same peak search on a 2.104″ grid, 29 of 1,108 shifted positions matched or exceeded the difference peak. None also had early score above five and absolute late score below three at that peak. Bright star residuals matter here. Controls share pixels and the thresholds followed inspection, so these are descriptive comparisons.

## Checking motion

Among 38 stars selected from the later reference, 37 met the empirical PSF score and width cuts in all six i and z frames. None moved more than 0.023″ north. They are brighter than the candidate and primarily test registration.

We also injected a stationary point source at 160 shifted locations with absolute late score below three. Each trial uses the measured i and z fluxes and empirical PSFs on the actual backgrounds, with the stationary point placed at the shifted mean sky position. Across all trials, eight fitted displacements reached the observed northward shift. Of the 88 trials passing all six image cuts, none reached it. Their largest northward shift was 0.130″. Conditioning on successful fits matters. These tests omit extra photon noise from the artificial source and do not simulate every blend, color-dependent refraction effect or variable star. They support a candidate identification without assigning a false-alarm probability.
