# Testing two expansion histories with supernovae from SDSS and Pan-STARRS1

## Reproduce the calculation

Use CPython 3.12 in this directory. Keep assertions enabled. The offline replay requires NumPy, SciPy and pandas. It refits the Hubble diagrams from the compact likelihood matrices. It also recomputes the predictive tails and the response to an added brightness offset. No archive is contacted.

```sh
python3 -m pip install -r requirements.txt
python3 -B replay.py
python3 -B figures.py charts
```

For a full reconstruction from public data and the original posterior chains, run the following. The image downloads are optional. The final command regenerates the plots from the supplied tables and both finder charts from the archive.

```sh
python3 -B build.py cache rebuilt
python3 -B replay.py rebuilt rebuilt
python3 -B figures.py charts cache
```

The manifest sources.csv lists the nine numerical inputs and two JPEGs with URLs and SHA-256 digests. Downloaded files are checked before use. A fresh numerical rebuild takes about 41 MiB of cache. Compare fitted quantities between runs, as QR signs and last digits may vary between libraries. The source Hubble diagrams, precision matrices and original chains are fetched on demand.

## Samples and selection

This is an exploratory comparison, developed after reading [Nájera, Banik & Desmond, arXiv:2610.23657v2](https://arxiv.org/abs/2610.23657v2) and looking at several survey combinations and redshift ranges. The cut and the direction of the comparison were not preregistered.

* For the two external curves use the authors’ configuration A with a fourth-order polynomial. At [DES-Dovekie 442c248](https://github.com/des-science/DES-SN5YR/tree/442c24841b55c3d629ed7177c09763dc237ba8e1) keep MUERR < 1. The DES sample has 1,541 rows with IDSURVEY 10. The full sample adds 197 nearby observations and uses one common intercept, as in their baseline. Each fit includes the 13 [DESI DR2 BAO measurements](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2) with their full covariance.
* The test sample is from [Unite 432f1df](https://github.com/RyanCamo/Unite/tree/432f1dfd0338c714440b4dd3ee2d799de1e35988), described by [Camilleri et al.](https://arxiv.org/abs/2609.05053v2). Start with SDSS and PS1 Medium Deep (IDSURVEY 1 and 15, 507 entries). Keep zHD > 0.08704, the highest legacy redshift in DES-Dovekie, and fitted peak MJD < 56400, before the first season of the DES five-year supernova survey. The 431 retained rows have distinct IDs, no matching DES-Dovekie IDs and redshifts from 0.08870 to 0.61983. The earlier date cut also removes four PS1 observations matching Unite DES positions within 5 arcsec and peak dates within five days. IDs alone miss these duplicates.
* No DES or legacy brightness measurement enters the 431-row comparison. The light-curve model, calibration and selection corrections are those of the collaborations. Processing and calibration may be shared between releases. There is no joint cross-release covariance in this calculation.
* Additional Unite samples include DES (1,549 rows), the combination of DES and the test set, and variants on the test cuts. Every Unite survey gets an arbitrary additive magnitude zero point, except for the explicit one-offset control. Never multiply a DES-Dovekie fit by a Unite DES fit or count DESI twice.

## From distances to a relative-shape test

Let t = z/(1+z). Expand E = H/H₀ as a degree-k polynomial in t with E(0) = 1. A Chebyshev basis improves conditioning. Optimize by nonlinear least squares, checking that 0.01 < E < 2 + 7t over the sampled range. The broad envelope does not bind at any displayed fit. For flat geometry, integrate 1/E to zHD using 36-point Gauss–Legendre quadrature. Multiply by 1 + zHEL for supernova luminosity distance. Use transverse, radial and spherical-average distances for the respective DESI entries with the original observable order, including the reversed last pair.

The fitted scale is H₀ r_d. Express it as H₀ assuming r_d = 147.05 ± 0.30 Mpc. Errors in fits.csv use the inverse local Gauss–Newton matrix with the fractional ruler error added in quadrature. Values are in km s⁻¹ Mpc⁻¹. DES-only and full least-squares estimates are 76.70 ± 2.97 and 68.00 ± 0.71. The authors’ chain means and standard deviations are 76.25 ± 2.87 and 67.98 ± 0.69. The estimates differ as expected for a nonlinear profile versus a marginal posterior.

For every supernova sample, invert the full released precision before slicing out the required covariance. Subtract 5 log₁₀[(1+zHEL) zHD] from the distances. For any model the remaining shape is 5 log₁₀[∫₀ᶻ dz′/E(z′) / z] up to an additive constant. Use 26 Chebyshev interpolation nodes in t over [0,0.62]. Whiten survey intercepts, the data column and the interpolation operator by Cholesky decomposition. QR triangularization followed by deleting the intercept rows and columns gives the 27 × 27 matrix B stored in basis.csv. The profiled residual vector is B multiplying [1, −shape at the nodes]. The full rebuild checks both primary χ² values against direct calculations on the 431 individual redshifts to 10⁻⁶. The compression retains the original covariance.

Take r₀ and r₁ as the two test residual vectors for the full and DES-only quartic optima. Hold those curves fixed with no new BAO term. Write q = r₀ − r₁. Then

```
α = qᵀr₀ / (qᵀq)
σ(α) = 1 / √(qᵀq)
χ²_DES − χ²_full = (1 − 2α) qᵀq
```

Here α = 0 denotes the full shape and α = 1 the DES-only shape. The observed value is −0.078 ± 0.267 conditional on those shapes. This contrast linearly interpolates magnitude curves. It has no interpretation as a cosmological parameter. The χ² difference compares two fixed templates of equal dimension. It does not follow a one-degree-of-freedom likelihood-ratio law.

## Posterior prediction and calibration sensitivity

Project each of the 8,000 draws from each [published configuration A chain](https://github.com/antonionajeraq/inverse_distance_ladder_DES_DESI_Hubble/tree/6abfbdfdb4ec42b2d6c83708bb51f972cd6fad06/chains/ladder) onto the same q direction. draws.csv stores these projected means and divergence flags. Add Gaussian scatter with the test standard error analytically. The lower-tail probability is the mean of Φ[(α_observed − α_draw)/σ]. This assumes independent errors between the test measurements and fitted predictions. It is conditional on the two selected templates, survey processing and quartic model. It is neither a discovery significance nor a posterior probability for either model.

The DES-only lower tail is 0.00876 with all draws and 0.00879 after removing 35 flagged draws. Estimates in the four chains range from 0.0067 to 0.0120. The full prediction gives 0.393. The same DESI data underpin both predictions, so those two probabilities cannot be combined as independent tests.

sample.csv contains the selected IDs, dates, positions, reddening, residuals relative to the full curve with an arbitrary constant removed, and contrast weights in inverse magnitudes. The weights sum to zero separately in SDSS and PS1. Their product with the residuals reproduces α. For a leave-one-out check, let P be the precision after projecting out both intercepts. Removing row i reduces a curve’s χ² by [(P r)ᵢ]²/Pᵢᵢ for its unwhitened residual r. delta_loss gives the difference of the two reductions. Three explicit refits check the identity. The resulting 431 differences range from 14.33 to 17.96.

The response to a common offset δ in the 75 test distances below zHD = 0.15 is Δα = −12.8704 δ, with δ in mag. An offset of −0.04493 mag would make the two fixed curves fit equally well. A zero-mean extra Gaussian step with standard deviation 0.03525 mag raises the DES-only lower tail to 5%. These are sensitivity scales chosen after inspecting the redshift dependence. There is no evidence here measuring such a calibration error.

## Other checks and limits

comparison.csv includes redshift cuts, an earlier date limit (MJD 56000), a foreground reddening cut E(B−V) < 0.05, a single intercept and individual linear redshift drifts. Independent slopes reduce Δχ² to 8.46. The low-reddening subset gives 3.85 and z > 0.15 gives 1.04. These controls change precision and survey composition. They do not identify a dust or calibration bias. The two survey-only χ² differences need not sum to the combined value because Unite includes cross-survey correlations.

Changing polynomial order alters the extrapolation. For the 431-row sample with BAO, orders 3, 4 and 5 give 63.11 ± 1.57, 69.69 ± 2.17 and 62.32 ± 3.90. The cubic also raises χ² by 21.91 relative to the quartic. No order averaging or model-independent measurement is claimed.

For bins.csv divide each survey into six nearly equal-count redshift bins. Show inverse-diagonal weighted means after subtracting the corresponding survey mean. Propagate full covariance through that linear transformation. Error bars are marginal and correlated. The tests use individual distances. Finder charts show the later sky at Unite positions for PS1 370098 and 000011. They use NASA/ESA/CSA JWST NIRCam [COSMOS-Web DR1](https://cosmos2025.iap.fr/) color mosaics via CDS HiPS2FITS with 0.95-pixel Gaussian smoothing. Fields are 21.6 arcsec across with north up and east left. The images are contextual and do not identify a host independently.

## Prior work

Nájera et al. reported the two inverse-ladder results and studied the legacy offset, redshift floor, polynomial order and sampling effects. [Efstathiou](https://arxiv.org/abs/2611.37391) tested Unite and DES-Dovekie against CMB and BAO geometry. See also [arXiv:2606.18374](https://arxiv.org/abs/2606.18374), [arXiv:2509.13220](https://arxiv.org/abs/2509.13220) and [Zenodo 25534584](https://zenodo.org/records/25534584) for low-redshift systematics. The distinct test here is to carry the two fitted shapes to earlier SDSS and PS1 observations above the entire legacy range and remove each survey’s zero point. Skydex, arXiv, Zenodo and Crossref were checked on 25 December 2026. Some searches were rate limited, including OpenAlex. Priority is open.
