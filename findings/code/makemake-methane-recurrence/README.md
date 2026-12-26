# Does Makemake still show methane emission?

A test with four later Webb observations. This is an independent archival reduction of the same programme that the original discovery team designed to address this question. It is not independent of their telescope, calibration pipeline or target selection.

## Data and credits

- [Protopapa et al. 2025, ApJL](https://doi.org/10.3847/2041-8213/adfe63) identified methane gas in January 2023 data. Their [data release](https://doi.org/10.17909/ac7z-9060) and Figure 5 provide context for the central peak. Here all spectra were extracted from MAST cubes.
- NASA, ESA, CSA and STScI. [GTO 1254](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/1254/) led by Alex Parker and [DD 9453](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9453/) led by Silvia Protopapa. DD 9453 describes a test for transient fluorescence and the challenge of separating a coma from an atmosphere.
- The [SPHEREx survey of Solar System spectra](https://skydex.org/spherex-spectra-761-solar-system-bodies) includes the known methane ice absorption on Makemake. Broad surface absorption and narrow excess light from methane gas are different observables. I test only the narrow features in these Webb spectra.
- [HITRANonline](https://hitran.org/) main methane isotopologue, global ID 32. Only ten derived group centres are included. The URL and computation are in get.py.
- Moon offsets are frozen predictions in milliarcseconds from [the HST orbit analysis](https://skydex.org/makemake-mk2-orbit) and its [forecast table](https://github.com/macrogrants/skydex/blob/main/findings/code/makemake-mk2-orbit/jwforecast.csv), rounded to 0.001 mas for computation. The digits are not astrometric precision. Those cubes were previously examined in broadband for MK2. This test uses the wavelength dimension for a different question.

## Rebuild

Use Python 3.11 or later with NumPy, pandas and SciPy. Run from this directory in a writable checkout. No network is needed for the first three checks.

```sh
python -B replay.py
python -B robust.py
python -B specificity.py
python -B art.py
```

The fourth command uses Matplotlib and Pillow with animated WebP support. It redraws both figures. To start from [MAST](https://mast.stsci.edu/), also install Astropy and requests. Allow 400 MB for work files. Run the next two commands and repeat the four commands above.

```sh
python -B get.py
python -B measure.py
```

The downloader reads the SCI arrays by HTTP ranges. Compare SHA-256 hashes of little-endian float32 SCI bytes against visits.csv. These are **array** hashes, not FITS hashes. A future pipeline change can alter the products under unchanged filenames. Do not silently substitute a new reduction. get.py also checks that HITRAN returns the same group centres. If that database is unavailable, measure.py can still run with the archived group table once all cubes are downloaded.

## Apertures and channels

1. The keys jw2 through jw6 preserve the earlier zero-based cube numbering. jw2 is the 2023 G395M reference. jw3 to jw6 are the four 2026 G395H visits, with separate background fields bk5, bk6, bk4 and bk16 respectively. Dates are UTC midpoints. The S3D products use the barycentric wavelength grid in micrometres, 0.1 arcsec pixels, north up and east left. There is no velocity fit.
2. Start at the smoothed broadband maximum and iterate a positive-flux-weighted centroid with a 1.2-pixel Gaussian. Subtract a median in the 0.6–1.0 arcsec annulus on each wavelength plane and multiply by pixel solid angle and 10¹² to convert MJy/sr to µJy/pixel. Sum whole pixels with centres within 0.22 arcsec. Also use 0.15 and 0.30 arcsec. The nominal target apertures are complete in the retained window. Two channels per blank field have a missing central pixel, outside the masks. The separate fields use the array centre and have different exposure depths.
3. Identify groups over 3.254–3.390 µm by smoothing the strongest low-energy methane transitions with a 0.56 nm Gaussian. To favour low levels, weight HITRAN intensities by a Boltzmann population ratio from 296 to 40 K using lower-state energies. The selected positions, not intensities, enter the measurement. This heuristic neither models fluorescence nor estimates the gas temperature.
4. At each wavelength use a normalized Gaussian weight of width 0.7 nm truncated at ±2 nm. Subtract a least-squares line through both 2–4 nm flanks, evaluated with the same weights. The reported values are excess flux **densities**. They lack aperture corrections and cannot be used directly as integrated line fluxes. The main score uses the Q group at 3.31283 µm. The second score averages the other nine groups equally, without any shared channels with Q. The rough 2023 comparison averages ±3 nm about 3.313 µm and subtracts a linear fit to the 4–7 nm flanks. That wider window stays positive in all five spectra. Different resolutions preclude a peak-height comparison.

## Checks and limitations

The expected line and spatial comparison came from the paper and HST orbit. Extraction widths, grouping and checks were developed during inspection. They are exploratory. No formal false-alarm probability is assigned.

- At offsets of −108 to +108 channels of 0.665 nm, compare with all shifts of at least 6 nm in magnitude. The primary comparison has 198 shifts. In the nine-group comparison, drop a shifted group if it comes within 6 nm of Q, leaving eight or nine. Other real features can enter the controls. The reported control scatter is the standard deviation of these shifted scores, with sample standard deviation for the four-visit mean and population standard deviation for individual visits. Neighboring shifts and visits can share structure. These are scales for comparison, not independent draws or calibrated error bars.
- As a second comparison with the original measurement, robust.py smooths the 2026 spectra from nominal resolving power 2700 to 1000 with a Gaussian and samples the 2023 grid. A 1.5 nm Gaussian core truncated at 3.5 nm and linear 3.5–7.5 nm flanks give 0.87 µJy at Q and 0.35 µJy for the other groups in 2023. The comparable 2026 scores span 0.67–1.21 and 0.16–0.31 µJy. Both stay positive targeting resolving power 850 or 1150. The line-spread function is approximate and these broader windows overlap. This comparison tests qualitative recurrence only.
- Omitting any one visit leaves the mean Q score above all 198 shifted means. For the other groups, two shifts exceed the February-only mean when June is removed. No shifts exceed the mean when dropping any one February visit.
- The peak in each group set lies within one sampled channel of nominal when scanned over ±3 channels. Both the shorter- and longer-wavelength groups average positive separately on each date. Scaling offsets of the nine groups about fixed Q from 0.50 to 1.50 in 0.01 steps gives the largest four-visit average at 1.00. Nearby scales are strongly correlated. This checks the spacing against a distorted pattern, not every possible molecular contaminant.
- A smooth 5772 K reflected continuum at the measured level has less than 0.00001 µJy curvature bias in these filters. Explaining Q through reflected light alone takes a 38–49% positive contrast over the local interpolation. A blackbody omits solar absorption lines and the surface ice spectrum. This test does not replace a measured solar analogue or a full molecular model.
- Twelve displaced apertures per visit sample radius 0.8 arcsec. All 48 give smaller Q scores than the corresponding central aperture. One displaced nine-group score exceeds its central value on February 6. The separate background fields show Q scores from −1.78 to +0.29 µJy. The large negative value in June cautions against treating blank-field scatter as negligible. The target measurement does not subtract this separate field. Omitting local sky subtraction also leaves both target scores positive.
- Remove the two strongest pixels or any one channel and repeat. Both scores stay positive in every visit. The 0.14 arcsec aperture at the primary exceeds the equally sized predicted moon aperture in all four nine-group comparisons. The apertures overlap on February 6. In June, the Q-only map shows additional patches north of the primary. Its score at MK2 is 1.26 µJy against 1.21 µJy at the primary. The corresponding nine-group values are 0.07 and 0.40 µJy. Treat the off-centre structure as unresolved in origin. Neither moon emission nor an extended coma is established.
- The combined cubes share pipeline calibration and resampling. These checks do not reproduce the investigators’ dither-by-dither reduction or rule out residual detector effects. The next test is independent extraction of individual dithers with a solar analogue, then a fluorescence model fitted to the line ratios. No inference about continuous activity, rotation, an atmosphere, plumes or gas production is made.

## Prior work search

On 25 December 2026 I checked Skydex and searched Makemake titles and abstracts through arXiv, OpenAlex, Crossref and DataCite, plus Zenodo, STScI and MAST. I located the original methane result and the dedicated 2026 programme. The [TESS survey](https://skydex.org/tess-gaia-dr4-highlat-galactic-tno-survey) recovered Makemake as a benchmark. The nearby [TMO0003](https://skydex.org/tmo0003-tess-decam-tno-candidate) entry concerns a separate object. Neither measures the 2026 methane spectrum. I did not establish priority for this reduction. Conference material, ADS and work in preparation were not exhaustively checked. The scientific credit for identifying methane and designing this repeat test belongs to the original teams.
