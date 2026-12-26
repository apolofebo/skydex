# Proposed additional astrometry of 2026 DS78

Wentao Li, Samir Mohammad and Mithil Salunkhe, with AI assistance from GPT-6.3 Astra (OpenAI).

## Start here

Use Python 3.12, NumPy, pandas, SciPy and a C++17 compiler on Linux. Work in a scratch copy. Run `python3 -B check.py` for the measurement-to-orbit replay. This fits the search path from preliminary positions, checks all 45 pointings and 18 accepted centroids, ranks translated tracks and repeats the orbit fits. Use --write to regenerate the result tables. Pillow, Matplotlib and DejaVu fonts are needed for blink.py and figure.py.

For fresh image reductions install Astropy and requests. Run `python3 archive.py c4d_180506_021143-42` or leave out the argument for every measured frame. This retrieves the public [NOIRLab](https://astroarchive.noirlab.edu/) InstCal detector by file checksum and HDU, and the Gaia DR3 field via CDS. Detector hashes use uncompressed little-endian float pixels. Gaia results may depend on server ordering and releases. An individual file or server may be unavailable.

## Search path

The [MPCORB](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz) screen started with 8,956 rows at a ≥29 au and q ≥21 au. At epoch K2669 we examined objects with at most two oppositions, filtering out exact designations already in the Skydex index. We found 136 with heliocentric distance >65 au, inclination >48°, a >200 au or q ≥47 au. We shortlisted 57 using H + 10 log10(distance) <24.3 and a preference for recent, retrograde or detached objects. We inspected a subset. These choices preclude a population inference.

The [MPC observation service](https://data.minorplanetcenter.net/api/get-obs) with desigs ["2026 DS78"] and output_format ["OBS80"] returned 742 X05 reports. [JPL](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2026%20DS78) used 742 over 84 days. The [DECam search](https://astroarchive.noirlab.edu/api/doc/) used object images of 35–2000 s. Reproduction starts at the eight chosen preliminary peaks in original.csv. Five were near a common offset in May–June 2025. Three came from searching for coherent peaks in the wider earlier prediction region. This step involved inspection. The preliminary coordinates differ from the final profile fits.

The initial model weights each position at 0.13″ per coordinate. Local test plans are internal notes. The before flag marks detectors already available when the earlier test was defined. Those 19 images do not contribute to the additional-image test. Of 12 frames in the forward plan, four were measured, four fell in gaps, three were inaccessible and one timed out. Gaps, incomplete retrieval and calibration failures also limit earlier coverage. Two October 2024 detectors yielded no usable calibrators. Comparison.csv evaluates the four forward images at a path using only the original MPC reports. The offset never reaches 0.04″, so this cannot distinguish orbit solutions.

## Pixel measurements

We propagated Gaia proper motions, rejected blends and used 28–60 stars per accepted position to calibrate the local WCS. We fitted an empirical stellar profile inside seven pixels with a robust loss and a constant background. In photometry.csv ra and dec are search positions in degrees, east and north are fitted offsets in arcseconds and meas_ra and meas_dec are centroids. The exposure midpoint is UTC MJD. Each detector has its archive path, program and Gaia query. The cuts require fitted amplitude over local noise error >4.5, fixed-position score >3, Gaussian width ratio 0.65–1.35, median absolute normalized residual <1.15 and offset <0.45″. We selected cuts after inspection.

At each location we filter out a local plane and measure the point-source amplitude. Subtract the median of a 21 × 21 grid at 1.8″ spacing excluding radii ≤3.5″ and divide by 1.4826 times the median absolute deviation. In translated.csv on is the central score, followed by 432 control scores in east-major order. Take medians on each date then across dates. Translations must cover every date. The controls overlap and the ranks are descriptive. The 2018 May 7 r and i frames both score near zero. They have much lower header zeropoints and poorer seeing than the preceding night's best g exposure. The other May 6 images score 1.09 and 1.53.

## Fixed backgrounds

The [Legacy Surveys DR10](https://www.legacysurvey.org/) images in background.csv measure central 4 × 4 pixel sums against translated apertures at 8 pixel intervals. Matching-band scores for 2018–20 reach 3.00, 2.26 and 3.07. DR10 can include original frames. The 8 April 2026 position has a 3.64 g-band peak. Removing that last point changes a by 0.002 au. Independent [Pan-STARRS1](https://ps1images.stsci.edu/) stacks show no score above 1.80 at these four locations. A shallow reference cannot exclude blends. Two z stacks failed to download. The 2019 image has a nearby bright star.

To repeat the PS1 check run stacktools.py. This downloads large skycells from panstarrs.csv, smooths each by two pixels and compares the fitted location with 352 shifted samples. The blink uses the median of normalized available bands and the 6 May 2018 DECam g exposure. Both phases use the same sky coordinates. The second panel includes the 2018, 2019, 2020 and April 2025 fields. Both phases show linearly resampled 51-pixel fields at 0.263″ per pixel, centered on the trial path. Each DECam stamp uses Gaussian smoothing of 1.12 pixels. PS1 is smoothed before and after combining bands. The stretch uses local scatter and inverse hyperbolic sine. Dates refer to DECam. The figure projects the osculating ellipse into the ecliptic plane. The circles indicate scale.

## Orbit fits

In arc.csv the observer coordinates and time are frozen. geom.sky regenerates them from UTC MJD, observatory codes and [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp) with Astropy, PyERFA and jplephem. The three knots files contain DE440s equatorial positions of the Sun and eight planetary system barycenters every five days from MJD 56600. We use Newtonian test-particle integration with a ten-day step, iterated light time and least squares in tangent coordinates. There is no state prior. catalog.csv uses equatorial J2000 barycentric au and au/day at MJD 61200 TDB, ecliptic elements in degrees and mean motion in degrees per day.

The main orbit weights each site and UTC day equally by multiplying individual errors of 0.13″ by the square root of the count. The uncertainty formal_sa follows the local fit Jacobian under that assumption. We provide alternatives with equal report weights, relative survey weight changes and omission of several years together. Polar motion, atmospheric color effects and astrometric correlations are unmodeled. Omission offsets are predicted minus observed. All RMS values are unweighted radial errors in arcseconds. No fit makes the search independent of the seed data.

## Sources and rights

We acknowledge the observers and data providers of the Víctor M. Blanco 4 m telescope, Dark Energy Camera, Cerro Tololo Inter-American Observatory, NSF NOIRLab, the Dark Energy Survey Collaboration, the U.S. Department of Energy, Vera C. Rubin Observatory, the MPC, ESA Gaia and DPAC, CDS VizieR [I/355](https://doi.org/10.26093/cds/vizier.1355), JPL Solar System Dynamics and DE440 (Park et al. 2021). Public archive products retain their providers’ attribution and use terms. The tables name NOIRLab programs and exposures. We use public astrometry and transformed image subsets for scientific inspection.

Input SHA-256 digests

    6010d04690f35fce69027c377f265f7c2fef4946584e888edb3420a827c266fb  mpc.gz
    c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2  de440s.bsp
We also thank the Pan-STARRS1 Science Consortium, STScI and the DESI Legacy Imaging Surveys for reference data.
