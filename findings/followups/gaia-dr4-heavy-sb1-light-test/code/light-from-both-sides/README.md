# Reproducing the follow-up

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

Use Python 3.11+ with NumPy, pandas, SciPy, Astropy, requests, Matplotlib and Pillow. From this directory run `python -B run.py`. This offline test repeats the geometry, spectral selection, phase checks, three forecasts, Sector 111 timing and both figures. It uses archived sector timings for the earlier sectors and the two additional targets. The optional re-extraction below starts from FITS. The original files and figures are overwritten when regenerated. Keep Gaia IDs as integers or strings.

## What each measurement means

**Geometry.** prior.csv contains the 204 high mass functions from [the parent](https://skydex.org/gaia-dr4-heavy-sb1-light-test). physics.py calculates R = (a₀ / parallax) sin i × 2π AU / [P K √(1−e²)] with P in seconds. To get the upper end of each interval, move every input up to three quoted errors in the maximizing direction, including i = 90° if reachable. This is a conservative rectangular test without an assigned probability. All four unflagged triple candidates still pass after subtracting the tentative Gaia parallax bias. All four have nominal R below one.

**Eclipse times.** census.py matches Gaia DR4 identifiers against [Doos v2](https://doi.org/10.5281/zenodo.25327250) and [Boubée v2](https://doi.org/10.5281/zenodo.25597508). That second catalog has 476 rows including 50 grade C objects. Our six overlaps are all grade B. Of the two in its validated tier, only TIC 401855239 escapes the geometric flag. Boubée already reports the negative signs for spectroscopic outer orbits in the selected catalog.

| Parent group | Gaia eclipse label | Doos candidates | All Boubée fits | Grade B |
|---|---:|---:|---:|---:|
| 87 flagged | 26 | 24 | 21 | 2 |
| 117 unflagged | 12 | 10 | 9 | 4 |

For all 244 published segment timings in the overlap, use the times in BTJD, delays in days, and published errors as inverse-variance weights. Remove a linear clock from both timing and model vectors. Fit a scale to the Gaia spectroscopic line-of-sight displacement divided by c, evaluated at each segment time. Phase zero uses J2017.5 plus the Gaia periastron offset. A negative coefficient is expected for eclipses on the opposite side of the barycentre from the observed velocity star. The simple refit differs from the published amplitudes, retaining all 30 signs. With equal weights 27 signs are negative. Under 4,096 equally spaced outer phase offsets for each star, count negative scales and rank the observed correlation from most negative. Twelve land in the best tenth, including five unflagged. Wrong phases test timing alignment only. Sparse timing, dynamical effects, selection and aliases preclude identifying individual triples from this diagnostic.

**Forecasts.** After the original target selection (Gaia eclipse label among three systems sensitive to better velocity precision), the extension covers every remaining unflagged grade B overlap with later [TESSCut coverage](https://mast.stsci.edu/tesscut/). See PLAN.md and extension.md. The plans and original prediction hashes document local choices without public preregistration.

Use quality-zero finite MIT QLP fluxes within 30% of each sector median. Fit ten cosine harmonics with one common phase at the Gaia DR3 eclipse frequency (VizieR I/358/veb). Measure seconds from BTJD 2000 modulo the eclipse cycle. Fit equally weighted sector offsets with a straight line, a quadratic, or a straight line plus scaled Gaia displacement. No adjustment of outer phase. Forecast at mean sector time. For TIC 401855239 the eight-sector fit gives scale −0.669 and RMS 14.7 s, close to Boubée’s −0.668 ± 0.017 on the overlapping data. Sector 111 starts 596 days after the last published timing interval. Five consecutive subsets of that sector give residuals from −21 to +84 s. Only one of 1,000 phase offsets matches both the training RMS and prediction error, including zero. These are sensitivity checks.

**Pixel controls.** Sum a 3 × 3 aperture on the nearest target pixel after subtracting median sky beyond two pixels. Divide by a one-day running median. Replace the frame timing correction by Earth’s barycentric projection to the source, omitting the spacecraft’s geocentric position. Unadjusted Sector 111 times give a 33 s residual. Difference medians away from and near eclipses give positive-flux centroids within 0.10 TESS pixel for all four cutouts. Blends remain possible at 21 arcsec per pixel. The closest listed Gaia neighbour of TIC 401855239 is 2.15 arcsec away and about 1% as bright in G.

For TIC 464394545 the QLP depths change severalfold between sectors, suggesting dilution or processing differences. Its S99 pixel timing gives a +28 s residual. For TIC 67408138 the quadratic forecast outperforms the orbit with 10 or 12 harmonics. Six or eight reverse that ordering. QLP aperture variants show a steep S99–101 drift, but the direct 3 × 3 reduction gives a 230 s decline versus 516 s with QLP. The two reductions share exposures. Clock corrections, sampling and detrending differ. We cannot infer physical acceleration. The split-eclipse fit also fails in the small S100 aperture. drift.csv is exploratory.

**Spectra.** After propagating Gaia positions to 2000, nearest matches within one arcsecond to [Kounkel et al.](https://doi.org/10.3847/1538-3881/ac1798) yield 241 DR16 matches from 8,105 sources and zero after shifting Gaia 30 arcsec east. Of 238 labeled SB2, require two visits at least one day apart with peaks ≥20 km/s apart, velocity errors in (0,10] km/s, opposite motions and reversed order. Each change must exceed or equal five times the sum of its errors. Select the pair maximizing the weaker score before applying Gaia phase. All 26 systemic velocities agree within 5 km/s from q = −Δv₁/Δv₂ and γ = (v₁ + qv₂)/(1 + q). Approximate MJD by tabulated reduced HJD minus 0.5. Shift both visits together through 4,096 phases. Alternate quadrature errors leave 17 unflagged among 29 consistent pairs. DR17 with both flags four gives 3 of 12 and reuses spectra. Component swaps and triples remain possible.

## Optional extraction in a fresh copy

Run `python census.py --extract` for the Zenodo tables. For TESS use the following sequence. sources.csv and pixels.csv list URLs and hashes. Regenerated cutouts can have different FITS headers.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -B compact.py
python -B replay.py
python -B more.py --extract
python -B drift.py --extract
python -B pixel.py
```

For APOGEE run orbits.adql at the [ESA Gaia Archive](https://gea.esac.esa.int/tap-server/tap) with MAXREC over 171,714, saving orbits.csv. Run vizfetch.py, then `python apomatch.py apo1 apoa` and prepare.py. To rebuild prior.csv select sample high in the parent orbits.csv. The VizieR TSV headers give exact cone queries. We credit Gaia/DPAC, SDSS/APOGEE, CDS, NASA TESS, MIT QLP and MAST. This is a follow-up to known systems. We checked the parent and Skydex index on 2026-12-25 UTC and make no priority claim.

## Rebuilding the two panels

Run `python -B presentation.py output` here with Python 3.12, NumPy, pandas, Matplotlib, Pillow, SciPy, Astropy and requests. The graph uses local tables. The field image URLs, coordinates in degrees, original scale in arcsec per pixel, filenames and SHA-256 hashes are in field.csv. To use downloaded JPEGs, add `--cache directory` with the listed names. Otherwise the script retrieves the images. It stops if a survey response changes. The 640-pixel public color views are resampled to 512 pixels, with north up and east left.

Optical imaging from the DECam Plane Survey (DECaPS DR2, Saydjari et al. 2023) and near-infrared imaging from the Two Micron All Sky Survey. 2MASS is a joint project of the University of Massachusetts and IPAC at Caltech, funded by NASA and the NSF. Both color views use CDS HiPS and hips2fits (Strasbourg). The center is the TESSCut request position for TIC 401855239, not a resolved view of the components. The animated curve uses the 6,851 time samples in s111.csv as a single sector, phase folded with the Gaia frequency and the timing in holdout.csv. Dots show measured relative flux within the display bounds, the line shows 180 phase-bin medians and the gold cursor scans phase. The two dips form a cycle. The displayed timing residual is one sector measurement. The combined view repeats the optical field because the follow-up lightbox shows one asset at a time.
