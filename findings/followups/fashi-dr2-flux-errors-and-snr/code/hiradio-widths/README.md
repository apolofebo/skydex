# Comparing 21 cm widths in FASHI and ALFALFA

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Reproduction

Use Python 3.12 in this directory. The first two scripts after installation run offline. The final command optionally downloads the survey inputs, verifies their SHA-256 digests and rebuilds the measurements in memory for comparison.

```sh
python3 -m pip install -r requirements.txt
python3 audit.py
python3 figures.py
python3 rebuild.py --cache /tmp/width-data
```

The input cache needs about 65 MB. Run with --lines for just the 160 spectra and the supplied selected DR2 sample. Add --offline for a populated cache. Both audit.py and rebuild.py compare results to supplied tables by default. Add --write to either in a scratch copy to replace its output tables. A revised upstream file stops the run. The URLs in sources.csv point to public files, and spectral hashes refer to uncompressed FITS bytes.

## Sample and estimand

The initial flux comparison found considerable scatter. Its exploratory breakdown of linewidth ratios by recession velocity motivated [this design](design.md), recorded before reading the new spectra. It is not a preregistration or a blind test. The fitted exponents are empirical diagnostics. The conversion factor uses the definitions of velocity and has no adjustable parameter.

* Join the [FASHI DR2](https://zcp521.github.io/fashi) Table 3 pairs to each full source table by identifier. Of 28,352 pairs retain ALFALFA code 1, separation <60 arcsec, absolute difference in optical velocity <50 km/s, both tabulated S/N >15, ALFALFA W50 >200 km/s and sigW/W50 <0.10. Each row of dr2.csv is a unique pair. The fields with underscores in W_50, W_20 are FASHI. SNR and snr denote ALFALFA and FAST. Vhelio is the Arecibo optical velocity cz used for z throughout. All velocities and widths are in km/s.
* This selection targets well-resolved broad lines. It conditions on Arecibo width and on two S/N measures involving width. No width agreement cut is applied. The [earlier positional audit](https://skydex.org/fashi-alfalfa-position-dependence) prompted the test excluding all 1,003 identical positions. Residuals can reflect beam confusion or incorrect matches.
* For dr1.csv take reciprocal nearest neighbors on the sky between DR1 and the Arecibo entries in Table 3, then apply the same cuts. DR1 has a different S/N convention and overlaps DR2 observations. This is a check of direction only.
* In slopes.csv fit log(FAST width / Arecibo width) against log(1 + z) with a free intercept and unweighted least absolute deviations. For each trial slope the optimal intercept is a median. Resample 59 occupied 15° × 15° cells in right ascension and declination with replacement, keeping all rows within each sampled cell. The central 95% of 1,000 refits describes spatial sensitivity. It omits common systematics. Other rows split by exact coordinates, declination above 20°, Arecibo W50 above 300 km/s, or Arecibo S/N above 25. Additional checks tighten separation and velocity differences to 30 arcsec and 20 km/s or remove FAST W20/W50 >5.
* In matched.csv pair the velocity tails (below 6,000 and at least 10,000 km/s) without reuse. Require larger/smaller ≤1.15 for Arecibo W50 and ≤1.25 for each S/N. Maximize the number of pairs, then minimize summed squared log differences normalized by log limits. Ratio is the distant FAST/Arecibo ratio divided by the nearby one. Mapped uses transformed FAST widths. These controls cannot remove all selection effects.
* bins.csv starts with six bins open on the left and closed on the right. The last two rows give the whole sample and the ≥10,000 km/s subset. contrast.csv tests FAST W50 multiplied by (1 + z) to powers 0, 1 and 2. Apply the same factor to its tabulated error before adding in quadrature to sigW. Treat z as fixed. Counts beyond multiples of that combined error describe compatibility with the printed errors. The surveys use different estimators, spectral resolutions and instrumental corrections. No Gaussian tail probabilities are implied.

## Measuring the archived spectra

[Haynes et al. 2018](https://arxiv.org/abs/1805.11499), columns 5–7, use the optical velocity convention for cz. W50 is corrected for instrumental broadening. [Zhang et al.](https://arxiv.org/pdf/2606.31539v3#page=5), §5.1 columns 6–7, describe busy-function widths. The DR2 ReadMe labels the velocity convention of the direct summation bounds but gives widths in km/s without a corresponding label. [Meyer et al. 2017](https://arxiv.org/abs/1705.04210), §6, discuss observed frequency intervals and source-frame widths.

For two observed frequencies B > R, let F = 1420.40575177 MHz and c = 299792.458 km/s. In the radio convention width is c(B−R)/F. In the optical convention it is cF(1/R−1/B). Their ratio, optical over radio, is exactly F²/(BR), approximately (1+z)² for a narrow fractional span about the line center. A rest-frame velocity width uses a different conversion. No flux or mass transformation is inferred here.

1. Use NumPy seed 20261225 to draw 80 sources without replacement from each velocity tail in Table 3 order. All 160 spectra were recovered from NASA/IPAC NED. Verify OBJECT and the optical channel mapping from FREQUENCY to VHELIO within 0.003 km/s. The NED data come from the same observations as the Arecibo catalog.
2. Center on Arecibo Vhelio. Require ±500 km/s coverage with channel weights ≥0.8. Smooth by [1, 2, 1]/4, subtract the median of good channels outside that interval and estimate scatter there by 1.4826 times the median absolute deviation. On each side within 480 km/s require peak ≥6 times that scatter. Find the outermost pair of consecutive samples at or above half that side's peak, then linearly interpolate the outer crossing in MHz. Neither catalog width enters the measurement after sampling. No instrumental broadening correction is attempted.
3. edges.csv retains every sampled ID and status. Fifteen fail coverage, twelve fail peak strength and one lacks a measurable edge. For valid lines compare absolute differences in km/s to the two widths derived from identical endpoints. spectra.csv includes checks repeating the smoothing twice or measuring at 45% and 55% instead. The latter two deliberately change the definition, testing sensitivity to profile shape. The majority preferences survive but their sizes depend on the crossing level.
4. The displayed AGC 5632 profile is the highest Arecibo S/N among accepted distant spectra. example.csv contains the smoothed, background-subtracted trace within ±330 km/s. Actual FAST profiles would be needed to test identical estimators and verify the convention directly.

## Literature and credit

On 2026-12-25 the parent had no follow-ups. We checked Skydex including the position audit and its three follow-ups, FASHI DR1 and DR2, ALFALFA, the project site, arXiv for FASHI and ALFALFA, [Ma et al.](https://arxiv.org/abs/2411.09903), [arXiv 2606.25367](https://arxiv.org/abs/2606.25367), Crossref, Zenodo and available OpenAlex results for FASHI with “radio convention” and “optical convention”. The conversion itself is standard. We did not locate this catalog-scale test. Some OpenAlex searches returned 429, GitHub issue search returned 422, a narrower arXiv query timed out and the Springer PDF returned 503. We used accepted arXiv v3. Priority is open.

Arecibo observations and catalog measurements by the ALFALFA collaboration, served by Cornell and NASA/IPAC NED. FAST observations and catalog measurements by the FASHI team. This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).
