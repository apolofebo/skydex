# Three additional dates for Chiminigagua’s known satellite

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Run offline

In a copy of this directory, use Python 3.12, NumPy, pandas, SciPy, Matplotlib and Pillow with WebP support. The analysis was tested with NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3, Matplotlib 3.10.8 and Pillow 13.0.0.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MPLBACKEND=Agg
    python3 -B replay.py
    python3 -B plates.py --out art

The replay refits the 54 native image cutouts, rebuilds the nine visit positions and scales from the bundled injection results, repeats the search and the held-out image test, propagates 2,000 perturbations per circular solution and checks the observing predictions. The full procedure below also regenerates the injected frames, alternate point spread function fits and omission searches. Some optimizer results can differ slightly with numerical libraries.

## Rebuild the measurements

Use a working copy. These commands replace the derived tables. Install requests and Astropy for the two network steps. The MAST download can total several GB.

    python3 rebuild.py
    python3 ephemeris.py
    python3 fit.py
    python3 inject.py
    python3 quality.py
    python3 alternate.py
    python3 control.py
    python3 evaluate.py
    python3 rescan.py
    python3 perturb.py
    python3 alignment.py
    python3 clock.py
    python3 planning.py
    python3 replay.py
    python3 plates.py --out art

The initial exposure list, cutout centres and local world-coordinate derivatives are in frames.csv. MAST provides calibrated FLC images for NASA/ESA HST WFC3/UVIS programs 15248 and 15460 (Scott Sheppard) and 18133 (Darin Ragozzine). The parent [Skydex package](https://github.com/macrogrants/skydex/tree/main/findings/code/chiminigagua-moon) provides the full archive query, exposure metadata, primary centring method, ephemeris code and original relative orbit model. We reuse its HST light-time corrected vectors in view48.csv and Sun-to-target vectors in sun.csv, along with the WCS supplied in each image. A view vector is held fixed over each visit. The observation times for orbital phases use actual accepted frame times, corrected for distance. The first measurement defines the reference orientation. The near-constant UTC to dynamical time offset cancels to good approximation.

Each detector.csv row is a flattened 17 × 17 square in electrons, centred on the nearest pixel to the primary, after subtracting the median of a 77 × 77 square around the target WCS. The frame columns x0 and y0 are the zero-based WCS positions rounded to pixels. cx and cy give the crop centre inside the larger square. xx, xy, yx and yy transform detector displacements to east and north in milliarcseconds (mas). rebuild.py checks full-file SHA-256 values before using downloaded data. Archive recalibration can change the hashes. For a cached replay, pass --local-images pointing at the parent crop.py products. To rebuild both sets of point spread functions locally, give rebuild.py and alternate.py --local-psfs pointing at a directory holding the two bF606W.fits and bF814W.fits files described below.

Of the 56 original observations, 50 used F350LP. The previous study used this filter alone. Four additional exposures used F606W and F814W on July 8 and July 11, 2018. Two more colour exposures on May 31, idsj01qpq and idsj01qrq, have the FITS flag TDF-DOWN AT EXPSTART and no convincing target in the expected small cutout. They were excluded. The first Hubble detection and the suggestion of possible mutual events belong to [Sheppard, Fernández and Moullet (2018)](https://doi.org/10.3847/1538-3881/aae92a) and [Sheppard and Ragozzine (2019)](https://meetingorganizer.copernicus.org/EPSC-DPS2019/EPSC-DPS2019-1537-1.pdf), respectively. A check of Skydex, Crossref and arXiv under Chiminigagua, 2013 FY27 and 532037 did not establish priority. OpenAlex rate-limited this check.

## Positions from individual images

I used [STScI’s WFC3 library](https://www.stsci.edu/hst/instrumentation/wfc3/data-analysis/psf) of [Jay Anderson’s focus-dependent empirical responses](https://www.stsci.edu/~jayander/HST1PASS/LIB/PSFs/STDPBFs/WFC3UV/). The specific files are STDPBF_WFC3UV_F606W.fits and STDPBF_WFC3UV_F814W.fits. library.csv lists their hashes. The psf tables are local interpolations of the two libraries on UVIS2. Each contains seven 81 × 81 images stacked vertically, sampled at 0.25 pixel, in millionths of the nominal response. I used focus indices 2 through 8 (zero-based) and bilinear interpolation in detector location. The three F350LP tables use a rough 55% F606W and 45% F814W mixture at positions (256, 256), (512, 512) and (2048, 1024). These are approximate responses. The broad filter and the target’s spectrum differ from both reference filters. The alternate fits change the F814W contribution to 25% and 65%.

I fitted the primary’s centre, scale and a constant background within seven pixels. The working pixel variance is the positive part of the observed signal plus sky and 16 electrons squared for read noise. I used a Cauchy loss with scale 3 in these units to reduce the influence of particle hits and bad pixels. The fit does not use a data-quality mask. An initial search caps residuals at 1.2% of the primary’s fitted flux per pixel and smooths with a Gaussian of width 0.7 pixel. I mapped each residual field onto a common 4 mas east-north grid. For each visit the two colour frames share one starting peak and the F350LP exposures share another, using medians in a 57 to 205 mas annulus. This step does not use a predicted orbit. Each detector fit then frees the secondary’s position within 1.3 pixels per coordinate of that peak and also fits its flux and refits the primary and focus. The two colour frames therefore provide a paired check with a common initialization. In the July 11 F606W frame the largest isolated residual is elsewhere.

The displayed images retain measured pixels with the fitted primary and sky removed. The centre is masked within 42 mas. The two July dates have independent filters side by side. The January 7 left image is the median of four subarray views, the right the fifth exposure. All use a common linear stretch, clipped from −0.0019 to 0.0108 of the fitted primary flux per pixel, with north up and east left. The field is 0.43 arcsec wide. The strip uses total sky separation, signed by east or west.

## Rejection, artificial moons and precision

The selection is exploratory. After inspecting the images I retained 39 fits with relative brightness 0.04 to 0.085, separation at least 60 mas and robust cost decrease at least 12. The brightness interval carries over from the parent study. All nine June 2018 exposures drove the brightness fit to the upper boundary, and all five December 10 frames failed selection. The July 11 F350LP image gave 0.114 with a conspicuous positive pixel residual near the expected moon. No rejected position or upper limit enters the reference orbit.

For each of the 39 fits I removed the fitted secondary, left the measured residuals in place, and added a synthetic companion with 6% brightness at the group’s median separation. I drew Poisson counts for the added light and moved the moon through 24 position angles at 15° intervals. Each group shares the same position angle per trial. The tests repeat the search and fit, keeping the measured focus fixed. The separate local columns initialize the fit at the injected coordinates. The group recovery counts use all injected trials, including fits that would fail the initial brightness cuts. These 936 injections use the same underlying images. They retain old shot noise and omit errors in the response of the injected source. They test recovery robustness and cannot give a false alarm rate.

I retained a visit and filter group if at least 16 of 24 recovered group medians landed within 20 mas of the injected position. The colour pairs passed 17 and 19 times. Only 7 passed in the single July 8 F350LP exposure, so I used the colour result alone there. This left 38 frames on nine dates. The position is the coordinate-wise median and the epoch the mean exposure midpoint. Each positional scale is the 68th percentile radial error divided by 1.51, the conversion for isotropic Gaussian errors, with a 3 mas allowance added in quadrature for systematics. These scales are working weights. The actual residuals have outliers and can correlate across frames.

## What changed in the orbit

The independent search projects the resolved vectors onto their principal axis, fits a sinusoid on a frequency grid from 1/40 to 1/1.8 cycles per day in steps of 0.000003, then refines the best 100 local minima in both orientations. Fits include changing projections and distances. A circular relative orbit has five parameters. The score sums the squared coordinate residuals divided by their working variances. The period at a local refinement stays within 0.43 times period squared divided by 2,910 days of the seed. The eccentric test adds two eccentricity-vector components for each of the best 24 circular seeds. It explores local alternatives only.

The top four circular branches are indexed 0 to 3. The first two take about 15.014 days, the next two about 14.933 days. The viewing geometry can almost exchange which body is in front. The leading score is 7.00, compared with 12.79 for the leading shorter-period fit. It gives 9,741 km and a combined mass of 3.25 × 10²⁰ kg by Kepler’s law. The leading eccentric fit gives 15.014 days, eccentricity 0.014 and 3.23 × 10²⁰ kg. This is insufficient evidence to claim eccentricity or a precise density.

- heldout.csv omits the three extra dates and refits each nearby solution. Comparing those predictions with measurements tests the earlier period choices. This is a retrospective comparison. The extra dates were previously inspected and two had contributed soft limits to the parent analysis.
- angles.csv uses a separate search fitted to the six original dates only. At a fixed predicted position it inserts a 6% secondary with the fitted primary held fixed and compares the change in robust cost with rotations of 40 to 320° in steps of 5°. The predicted direction wins against all 57 controls in each of 11 frames. The gain in idsj51seq is only 0.6. Neighboring angles overlap, and each frame is not an independent detection.
- variants.csv varies image response, loss scale, visit weights, omitted visits, filters and the inclusion of the low-recovery July 8 measurement. It refines the leading eight circular solutions. rescans.csv separately repeats the full search for each omission. With the original six epochs alone the shorter period leads. Either July filter alone, or any single-epoch omission among the nine, preserves the longer period preference.

## Timing and uncertainty

The reference time is 03:41:03 UTC on December 10, 2025, the mean of the four subarray midpoints used previously. The full set of five exposures spans about 03:25 to 04:06 UTC. The leading longer-period fit predicts its closest apparent alignment at about 23:38 UTC on December 9. During the five exposures, midpoint separations from HST are 652 to 748 km. Seen from the Sun the corresponding range is 770 to 866 km. The illustrative 465 km sum of radii assumes roughly equal reflectivity and diameters 740 and 190 km. Under that assumption, the nominal projected overlap ends near 02:22 UTC. The shorter-period fit can still give overlap in the images.

For each of 2,000 perturbations I drew one of the 24 recovered group error vectors per visit, including outliers, and added independent Gaussian noise of 3 mas per coordinate. I added those displacements to the observed positions and refitted each of the four leading circular orbits with ten Gauss–Newton iterations, checking selected trials against a scalar optimizer. The longer periods won 1,829 trials. On the leading branch the middle 68% of predicted alignment times lie 2.79 to 5.02 hours before the reference. In 15.6% of the trials the projected disks as viewed by HST overlap at some point in the entire observing window, including gaps. At the reference instant alone the fraction is 10.85%. The test is conditional on all the choices above. These numbers describe sensitivity to noise and do not estimate the probability of an event.

The Sun columns indicate geometric alignment with a source at the Sun’s centre and use reception times corresponding to the HST measurements. We have no resolved light curve of ingress or egress. Finite solar disk, shapes, albedo patterns and rotation are unmodeled. The observer and illumination directions are treated as fixed over a few hours. In clock.csv, possible_arc gives the fraction reaching 465 km within the conjunction, during_window tests contact anywhere within the exposure window and all time offsets refer to 03:41:03 UTC.

## How to test the two alternatives

ephemeris.py uses geocentric, light-time corrected ICRF vectors from [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) every six hours from January through September 2027. Each month with solar elongation above 85° and all four nominal separations above 105 mas contributes the time with the greatest minimum distance between the two families. On February 7 at 00:00 UTC each longer-period solution predicts about 171 mas northwest and the shorter ones 107 to 109 mas northwest. windows.csv gives offsets, minimum gap and radial deviations from each nominal forecast across the perturbations. forecast_checks.csv varies the model and the time by up to 12 hours. At 00:00 UTC the four best local eccentric fits give 171 versus 113–114 mas. Taking both orientations of the leading two periods across 21 fitting variants (the reference, alternate measurements and omissions, excluding the original-six-only test) gives 170–173 versus 103–113 mas. These are ranges of nominal fits and omit random errors. The six-hour grid is a planning aid. Check site or telescope visibility, sensitivity, scheduling and an updated topocentric ephemeris before observing.
