# Which way does the orbit of Makemake’s moon tilt?

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

This is an independent analysis of public observations of a known satellite. HST GO 18006 specifically sought the orbit, mass, density and pole orientation of the system. Credit for obtaining those data belongs to Benjamin Proudfoot and colleagues. This work offers a reproducible test of Earth-view disk crossings and a candidate orbit. It makes no claim of priority, of a second moon, of the orientation of Makemake's spin or of a photometrically observed eclipse.

## Offline reproduction

From this directory run the following commands in a copy. Only the first is needed for the primary result. The others regenerate sensitivity tables or render new figures.

    python -B replay.py
    python -B robustness.py
    python -B crossing.py
    python -B drift.py
    python -B art.py images

Checked with Python 3.12, NumPy 2.3.5, pandas 2.2.3 and SciPy 1.17.0. The two figures also use Pillow 13.0 and DejaVu Sans. The replay selects the candidate peaks, fits both branches, withholds dates, and calculates geometry and mass. It summarizes archived outputs of the more expensive sensitivity tests. The extra commands rerun those fits. A CSV of measured image cutouts lets the figure script run offline independently of the telescope archives.

## Images from the archives

All data were public on December 25, 2026. Hubble observations come from the NASA/ESA Hubble Space Telescope and Webb observations from the NASA/ESA/CSA James Webb Space Telescope. Both archives are operated by STScI through MAST. The public WFC3/UVIS calibrated images come from the STScI public data bucket. ESA's Hubble TAP service provided the exposure inventory. Positions and geometric light times use the JPL Horizons API. The primary manifests include dates in MJD UTC, instruments, exposure root names, programs and checksums.

- HST GO 15207 and 15500, PI Alex Parker, and [18006](https://www.stsci.edu/hst-program-info/download/hst/pdf/18006/), PI Benjamin Proudfoot. See also [Proudfoot, HST Observations of Makemake](https://doi.org/10.17909/j49g-w384). The 180 F350LP observations and 64 F606W/F814W observations are listed in exposures.csv and other.csv. Select target MAKEMAKE in the public subarrays of these three programs. Products end in _flc.fits. GO 18006 supplies all four later epochs. They were scheduled by the observing team with existing orbit knowledge.
- HST GO 13668, PI Marc Buie. Twelve 725 s F350LP observations on April 27 and 29, 2015, listed in discovery.csv. The four short exposures are unused. Only the first science extension's rows 840 to 1209, zero-based and inclusive, were fetched beyond the headers. row_md5 covers those rows before column trimming.
- JWST NIRSpec GO 1254, PI Alex Parker, and GO 9453, PI Silvia Protopapa. Public S3D product names and time windows are in jwforecast.csv. jw_hashes.csv hashes the science array after little-endian float32 conversion. Seven cubes represent correlated measurements in four 2026 visits and one 2023 visit.

For a full image rerun add Astropy (tested with 8.0.3), requests, network access and about 1 GB of working space. Run from a fresh copy of this folder. The programs write into work/ and regenerate tables in place. Keep a clean copy for comparisons. The HST fetch verifies all 244 subarray checksums. Calibration updates may change files. Compare the row checksums and Webb hashes separately. Rerunning within an existing work/ directory reuses local downloads.

    export OPENBLAS_NUM_THREADS=1
    python gather.py
    python stack.py
    python find.py
    python control.py
    python inject.py
    python audit.py
    python heldout.py
    python old.py
    python discovery.py
    python jwread.py
    python hashes.py
    python jwtest.py
    python stamps.py
    python robustness.py
    python crossing.py
    python drift.py
    python replay.py
    python art.py images

To refresh Horizons inputs in a copy, run horizon.py for vectors48.csv (HST) and vectors99.csv (Earth comparison). Run predictions.py in a copy with view.csv moved aside for the sampled Earth viewpoints. Likewise move v2015.csv aside before discovery.py. Run jwcheck.py to recompute Webb vectors and predictions. Horizons uses COMMAND 136472, LT-corrected ICRF vectors, UT input, AU units and centers 500@-48 for HST, 500@-170 for Webb and 500@399 for Earth. Late ephemeris updates can change the last digits.

## Search and image tests

search-plan.md is the original local plan written before stacking. It was never publicly preregistered. The field, angular range, dual split score and independent-date requirement were specified there. The exact centroid tolerance, weights, saturation and orbital stress tests are exploratory. The sample is limited to the stated programs. The blind search covered one field. The two secondary fields in the plan were deferred.

1. Subtract a median sky in each 175 × 175 pixel cutout. Iteratively center the primary with a 2.5 pixel Gaussian window. Shift with cubic interpolation and divide by flux inside 8 pixels. Reject visit-relative flux outliers beyond 6 percent, leaving 178/180. WCS columns xx, xy, yx, yy are the local east/north Jacobian in arcseconds per pixel at the initial bright peak. A distant cosmic ray can direct the initial peak away from the primary. Registration then repeats inside a target box. The first Jacobian remains in the main run. The alternative wing reduction uses median Jacobians to suppress this effect.
2. Subtract the pixelwise median of the accepted exposures from other visits from the clipped mean of each visit. Repeat for interleaved halves. Difference-of-Gaussian responses use widths 0.76 and 2.25 pixels. Divide by the radial scaled median absolute deviation. The scores are descriptive and correlated. Accept full-stack local maxima above 3.5, between 0.21 and 3 arcseconds, with each half above 5 in a 3 × 3 patch. Robust Gaussian fits on tilted planes must agree to within 0.7 pixel between halves. peaks.csv lists leaders and all peaks passing the score cut. Select score >= 5 and split < 0.7. Offsets east/north are milliarcseconds. All 11 selected peaks follow MK2. Sign-inverted stacks yield zero passing peaks over 15 visits.
3. Disjoint reference libraries for 2018–19 and 2025–26 independently recover the same 11 visits. Two additional peaks fail centroid agreement in this variant, both in ifmc04. At the early epochs the older two-filter test uses 63 of 64 frames after a 17 percent filter-relative flux cut. Sample the predicted location at the average filter time and 67 rotations around the primary. The eight visits with predicted separation above 0.30 arcseconds rank first, seven above five local scatter units. The other three fail. That separation summary was chosen after inspection. Rotations share pixels. These images share visits with F350LP and add no independent orbital dates.
4. The saturated-primary diagnostic counts DQ bit 256 inside the central 11 × 11 pixels. It occurs in 47 of 48 GO 18006 images. Recentering with inner pixels downweighted and using median plate matrices shifts measured offsets by at most 3.30 mas. This does not remove every possible systematic. Interleaved positions are in halves.csv. An earlier 2015 test uses reciprocal subtraction of the two visit stacks. The April 27 point is 10.6 mas from its forecast with both half scores above 10. The April 29 residual lies 53.6 mas from its forecast in a bright subtraction artifact and is rejected. Neither 2015 date enters the fit. The published discovery was known before this test.
5. Webb is a separate consistency check. Use a median over wavelength and sample the predicted sky location among 24 azimuths at fixed radius, assuming the rectified 0.1 arcsecond north-up grid. Full-band ranks are 1, 1, 1, 3, 6, 2 and 3. The first three cover one night and their excesses are only 2.0 to 2.5 local scatter units. Glare, spectral covariance and diffraction prevent a reliable independent detection. No JWST position enters the fit. webb.csv includes both spectral halves as well.

### Sensitivity and blind spots

inject.py inserts Poisson draws of a 0.86 pixel Gaussian into the unregistered calibrated frame crops. It uses the original primary locations and fluxes to place companions before sky removal, registration, photometric rejection, template construction, clipping and both centroid tests. Four azimuths per radius have a randomized phase in each visit. All reference frames also contain injections. Recovery requires a qualifying centroid within 1.25 pixels of the planted position. The aperture flux ratio is expressed in parts per million (ppm).

| Injected ppm | 0.5″ | 1.0″ | 1.8″ | 2.6″ |
| --- | --- | --- | --- | --- |
| 200 | 2/60 | 35/60 | 45/60 | 49/60 |
| 600 | 58/60 | 60/60 | 60/60 | 60/60 |

planted.csv contains these tests. The earlier injections.csv is only a peak-stage diagnostic after subtraction. Its 1,080 trials bypass important steps and are excluded from the table. Neither experiment simulates detector charge transfer, a physical orbit across dates, real PSF variation or a diameter distribution. Rotating the angles between visits can understate self-subtraction for an actual orbit. No other peak passed the main search. Small projected separations, faint objects and the region beyond 3 arcseconds remain poorly constrained.

## Relative orbit and model checks

The fitted observable is the photocenter offset of the satellite relative to Makemake. Coordinates in the finding describe the center of Makemake from HST at the first later visit. For each visit the observation epoch is the mean of all 12 exposure midtimes, including any rejected flux outlier for timing only. The time variable subtracts geometric light time, with a constant clock offset absorbed in fitted phase. The vector for icoh03 in vectors48.csv is a literature timestamp placeholder. It carries no measurement or weight. The actual 2015 test uses the means in v2015.csv.

Use a fixed east, north, away basis at idmg03. Circular orbit columns are (cos θ, sin θ, 0) and (−sin θ cos i, cos θ cos i, sin i). The fitted vector is period in days, relative radius in km, θ in radians, cos i, and longitude at emission MJD 58184.5 in radians. Optional eccentricity components are e cos ω and e sin ω. Project each 3D position into the current observer's local sky basis. The inertial orbital pole is at RA 275.44°, Dec −10.90° for the favored circular fit. Two-body mass follows 4π²a³/(GP²). No assumption about the primary's spin enters.

The working errors are 9 mas per coordinate at the seven older visits and 5 mas at the four later ones, selected after inspecting split differences. Formal errors use the inverse normal matrix without reducing them by the observed residual variance. The nominal circular fit gives χ² 3.35 for 17 degrees of freedom, suggesting generous uncertainties or correlations. The reflected local solution gives 297.50. The early-only predictions with disjoint references are retrospective comparisons around the published period. Prediction errors share a fitted period. They cannot be read as independent significance tests. Omitting each position from the combined fit gives a worst miss of 10.07 mas, with the image templates kept fixed.

Sixty local starts cover both tilts and offsets of −14 to +15 cycles over 2,925 days around the favored period. Allowing eccentricity gives e ≈ 0.0054 and χ² 2.76, compared to 293.29 for the reflected fit. These searches are local and do not prove global uniqueness.

For unit orbit normal n and line of sight s, the smallest possible circular projected separation over all phases is a |n·s|. For a Kepler ellipse a(1−e) |n·s| is a lower bound. The 2023–27 minima on a ten-day Earth grid are 3,009 and 2,980 km respectively. A 900 km overlap scale allows a 715 km primary radius and an illustrative 185 km satellite radius. It is a deliberately generous test scale. The chart shows the circular envelope through time, including epochs when favorable viewing geometry alone would not guarantee a crossing.

crossing.py tests whether the lower bound can approach 900 km. It adds a penalty for excess above 900 km with 2 km scale, refits from seven nearby cycle counts per side, and lists the data contribution separately. The smallest elliptical χ² rises from 2.76 to 186.68. Even giving every coordinate a 20 mas error changes the best elliptical χ² from 0.45 to 26.67 under this constraint. The sampled envelope is a necessary geometric check at those dates. It does not time individual events.

drift.py relaxes the constant-plane assumption by allowing linear evolution of θ and cos i. With rates up to 0.05 per year for each, the mirror solution can reach χ² 5.60 with d(cos i)/dt ≈ 0.030 per year. Its 2023–27 minimum remains above 3,370 km. This is a sensitivity model without a torque calculation. The strong preference for one pole depends on the fixed-plane assumption. Correlated centroid errors, unmodeled precession, irregular sampling and uncertain radii limit interpretation. Solar shadow geometry is outside this calculation.

The animation uses the actual four later Hubble residuals in false color. Within 8 detector pixels the central primary is shown at a much lower gain, blending into the residual by 9.4 pixels. The brightness ratio is not preserved. Bright arcs close to the center are residual glare. The sequence has unequal date gaps and contains no interpolated orbital frames.

## Prior work checked on 2026-12-25

- [Parker et al. 2016](https://doi.org/10.3847/2041-8205/825/1/L9), discovery. Parker et al. 2018, DPS 50, 509.02, prior characterization as cited in Bamberger.
- [Bamberger 2026 revision](https://arxiv.org/abs/2509.05880v3), 2015–19 HST images, P = 18.023 ± 0.017 days, a = 22,250 ± 780 km, possible earlier or later event season. The later option motivates this test. The period difference alone is modest given the older uncertainty.
- [Proudfoot et al. 2026](https://doi.org/10.3847/2041-8213/ae4faf) on trans-Neptunian mutual events and [stellar occultation work](https://doi.org/10.3847/psj/ae84c6) address related applications. The public GO 18006 proposal and August 2026 data DOI make clear that the observing team initiated the new orbital campaign.
- Searched the Skydex listing, arXiv, OpenAlex, Zenodo, Crossref and DataCite by Makemake, satellite, MK2 or PI. Some further OpenAlex requests were rate limited. The ADS and autumn DPS abstract searches were incomplete. A publication or conference presentation could already report equivalent results. Independent reanalysis is the contribution here.

## Machine-readable fits

Run `python -B export.py` after replaying the fit to regenerate relative.csv and parameters.csv. The former has all 15 primary visit epochs. Rows with used=0 retain model predictions and blank measurements. East is ΔRA cos(dec) and north is ΔDec in mas. Absolute coordinates describe the light-time corrected JPL direction of the primary as seen from HST. These are relative satellite observations, unsuitable for direct submission as absolute MPC positions. Observed-minus-model columns have the opposite sign to the diagnostic residuals printed by replay.py.

The value column in parameters.csv uses the orbit.py basis, reference time and parameter order. The final five columns contain the full local covariance matrix in the units of the parameter labels. It assumes diagonal 9 or 5 mas errors on the measured coordinates and a single fixed circular branch. It omits any uncertainty associated with selecting that branch or changing the physical model.
