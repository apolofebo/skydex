# Arawnisia before the lensing event

## Reproduction

From any directory run the listed check.py with Python 3, NumPy, pandas and SciPy. It refits the eleven target cutouts, including the alternative source fractions, checks the first sampled path per sharp image, and recomputes summaries from all tabulated injections and trajectories. It does not redownload survey images or regenerate the held-out stars. Run analyze.py to replace the entire trajectory scan. Run figures.py with Matplotlib and Pillow to replace the WebPs.

For a complete reduction, make a scratch copy of this directory and work inside it. The following commands write local intermediate files and replace tables. The optional predict.py step needs the sibling [arawnisia-moving-blend](https://github.com/macrogrants/skydex/pull/3790) folder and reproduces paths.csv, joint.csv and draws.csv. These inputs are already included. Only fetch.py needs network access.

```sh
export OPENBLAS_NUM_THREADS=1
python3 fetch.py
python3 predict.py
python3 stamps.py
python3 build.py
python3 analyze.py
python3 colors.py
python3 compact.py
python3 check.py
python3 figures.py
```

Tested with NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib 3.10.8, Pillow 13.0.0, Astropy 7.2.4 and Requests 2.34.2. Optimization, especially for the broad images, can vary with numerical libraries.

## Predictions

Gaia DR4 source 1863548552693642496 is the source in GaiaDR4-ULENS-0263. The Gaia team's [event catalogue](https://doi.org/10.1051/0004-6361/202663049) and [Kaczmarek et al.](https://arxiv.org/abs/2612.06217) give the candidate context. These are predictions of the moving-neighbour alternative in the preceding note, with magnification but no astrometric deflection. That fit uses 118 Gaia transits, scan-angle harmonics, a light curve fit to Gaia G, and an ideal flux-weighted centroid. The 0.89 source fraction is motivated by the published joint solution. I held it fixed for the main comparison.

* paths.csv records the fixed source fraction fs, coefficients x,y in mas, vx,vy in mas/yr and fitted peak t0 in Gaia days from JD 2455197.5. The east and north displacement of the second star from the source in arcsec is minus [(x,y) + (vx,vy) × (year − 2010 − t0/365.25)] / [1000 × (1 − fs)]. Relative velocity and colour are constant. Differential parallax, lens-induced displacements and annual timing corrections are ignored in extrapolation. The check uses the independently observed early pixels. The direction is inherited from the Gaia convention.
* draws.csv contains the first four columns of the previous trajectories.csv, 481 draws inside the conditional Gaussian four-parameter 95% ellipsoid. grid.csv evaluates every draw on each of seven images for fs=0.89. The sampled maxima are sensitivity diagnostics. These samples do not give a confidence interval on true flux.
* joint.csv refits the Gaia photometry and centroid model with the earlier public ZTF light curves also constraining the photometry. Branch 0 has positive impact parameter, branch 1 negative. te is the event timescale in days, speed is relative motion in mas/yr and gain the weighted χ² reduction when adding a deflection template. The fs=0.13 case probes the scale suggested by [Mathur, §5.4](https://doi.org/10.5281/zenodo.25104126). These are independent illustrative fits at a fixed G fraction. They do not reproduce Mathur's full model, likelihood or timescale.

## Imaging and controls

manifest.csv lists the direct archive requests. SHA-256 covers the downloaded compressed SDSS frames and Gaia CSV. A different CSV row order is accepted if the sorted lines hash identically. NASA SkyView UKIDSS cutouts use hashes of row-major little-endian float32 pixel values because FITS headers contain query times. The UKIRT WFCAM input names are from HISTORY. These maps have been resampled by SkyView. SDSS A and B refer to runs 4107 and 4114, respectively. The SDSS dates are the start of the DATE-OBS calendar day. UKIDSS J,H,K use 2011.63 from the 20110819 product names.

1. From 5,708 Gaia DR4 rows within 0.13 degrees, retain the target and both known neighbours inside 5 arcsec, plus local comparison stars with G of 15.5–18.4, RUWE < 1.4 and BP−RP of 0.5–3.7. Reject comparisons with any of the next four nearest sources inside 5 arcsec within four magnitudes or brighter. stars.csv is distance sorted, with star numbers in roles.csv numbering its rows from zero. Positions are propagated from the assumed epoch 2017.5, with absent proper motion set to zero. Exact DR4 reference epoch was not independently returned. The source centre is refitted. The neighbours have relative motions under 7 mas/yr. 
2. Use the FITS world coordinate system to centre a box of half-width about 5 arcsec on each rounded position. frames.csv gives year, side length n, the local image-to-tangent-plane matrix in arcsec/pixel and known neighbour pixel offsets relative to the nominal target. The matrix ignores small field distortions. Comparison peaks above the outer-ring median must be 0.24–4.2 times the target peak. Rank by squared differences in distance, G and BP−RP scaled by 150 arcsec, 1.7 mag and 1.4 mag. Alternate up to 80 comparators between template and holdout, disjoint within each frame. References can recur across filters and may themselves be unresolved binaries.
3. Align template stars with a Gaussian-weighted centroid, normalize each by the flux inside five pixels and take the median per pixel. pixels/*.csv stores row-major template and target values. For the target fit the primary centre within ±2.5 pixels, linear sky constant, both amplitudes at the predicted separation, and two more amplitudes at fixed offsets from the stamp centre for Gaia sources 1863548548392768512 and 1863548518321309696. Refit all nuisance amplitudes for each trial. Use cubic interpolation and ordinary unweighted least squares inside 4.9 arcsec. Pixel noises are correlated, so residuals are descriptive. check.py also shifts the two known-star locations by the fitted primary displacement as a sensitivity test.
4. results.csv gives angular offsets and scale, equivalent diameter of pixels above half the template peak, signed secondary amplitude divided by the sum of primary and secondary amplitudes, and neighbour amplitudes in those same units. A negative fraction is possible because the flux fit has no positivity constraint. radius255 uses a 2.55 arcsec fitting radius. opposite reverses the predicted displacement. RMS columns normalize residuals by the fitted total peak coefficient in each model. source_fraction.csv repeats the fit with alternative Gaia-only predictions.
5. injections.csv uses real held-out images. Sky subtract and normalize each by a one-star fit. Add shifted copies for the known neighbours with amplitudes 0.17 and 0.032 of the primary, representative of SDSS i. Use a smooth exp[−(radius/2.5 arcsec)^8] taper for added copies and vary the predicted extra fraction between zero, 3% and 11% of the pair. For comparison alone uses the unmodified star. The copies approximate local seeing but reuse pixel noise. They add no independent photon noise. A 2 arcsec width split separates sharply different seeing regimes. The four A frames have very poor conditioning. Raw extreme fractions are retained.
6. colors.csv instead adds real field stars to the target. Scale a sky-subtracted control by 0.11 × 10^[0.4 × (G_control − G_target)] and place its centroid at the predicted companion position. G uses catalogue means. Those can differ from pre-event flux. The injection adds light to the full observed target, which dilutes the recovered fraction. The column recovered75 repeats with 25% less added flux. The colour range is limited and the reference stars can be variable.
7. compact.csv and compact_controls.csv use the two sharpest optical images. Test a fixed pair with fraction fs in the observed filter at the corresponding joint-fit separation against a single source, keeping known neighbours in both. Report 1 minus the ratio of pixel RMS for the fixed pair to that for one source, positive when a pair fits better. For each holdout keep the brighter star in place, add a shifted copy for the fainter one and include the same two artificial neighbours. The images do not test arbitrary spectral energy distributions or a compact luminous lens. The r and i fractions are assumed here for a resolution check. ZTF filters have different responses and fitted blends.
8. The animation alternates real sky-subtracted SDSS i and UKIDSS J pixels with an added empirical local template of 11/89 times the fitted primary. North is up, east left. Display uses cubic resampling, a common asinh stretch within each pair, and the same fitted primary centre. The analysis fits native downloaded pixels.

The target, field controls, radii, seeing split and robustness checks were developed after exploratory inspection. The numerical comparisons are conditional on the stellar profile and motion model. The seven bands are correlated. No p-value, lens mass, black-hole identification, or claim of priority follows.

Thanks to SDSS and its participating institutions, UKIRT/WFCAM and [UKIDSS](https://doi.org/10.1111/j.1365-2966.2007.12040.x), NASA SkyView at Goddard, Gaia/DPAC and ESA, ZTF and NASA/IPAC IRSA, and CDS SIMBAD. The parent analysis is by Farouk Elghamry (@pharaouk).
