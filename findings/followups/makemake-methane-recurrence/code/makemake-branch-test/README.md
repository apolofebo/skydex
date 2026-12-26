# Testing Makemake’s methane band on later dates

## Repeat the calculation

Run the following from this directory in a clean Python 3.12 environment. The bundled tables suffice for both the numerical tests and the two panels.

```sh
python3 -m pip install numpy==2.3.5 scipy==1.17.0 pandas==2.2.3
python3 -B replay.py
python3 -m pip install matplotlib==3.10.8 pillow==13.0.0
MPLBACKEND=Agg python3 -B figures.py
```

For a full reconstruction in a working copy with network access, also run

```sh
python3 -m pip install astropy==7.2.4 requests==2.34.2 pymupdf==1.26.6
python3 -B measure.py
python3 -B trace.py
python3 -B rates.py
python3 -B replay.py
```

`measure.py` downloads the 3.18–3.44 µm SCI slices of the NRS1 Stage 2 IFU cubes named in observations.csv from [MAST](https://mast.stsci.edu/). It caches them in work/ or the directory named by CUBE_CACHE. The cube column contains SHA-256 of each selected big-endian float32 array in FITS order. Later pipeline versions may differ. Files here use 3.0.0. Retain the archived measurements if a hash changes.

`trace.py [article.pdf]` retrieves or reads the publisher’s PDF and samples its plotted vector paths. It checks axis tick locations. Page layout changes may require revisiting those checks. `rates.py [directory]` reads four pre-existing NRS1 detector-row extracts from the published [sky test](https://github.com/macrogrants/skydex/tree/main/findings/followups/makemake-methane-recurrence/code/makemake-sky-test), or a local directory containing bright.csv, inclusive.csv, second.csv and third.csv. It checks their hashes. The spectral indices use the selected wavelengths in groups.csv from the earlier HITRAN analysis. Full calculations were checked against the bundled tables using the same source files.

## What is independent?

The spectra come from NASA, ESA and CSA’s James Webb Space Telescope, NIRSpec IFU, F290LP, via STScI and MAST. The manifest lists pointings, start times in UTC, grating, background processing, associations and spectral frame. Each row is a single science exposure. Dithers within a visit share calibration and can share sky.

| Key | Program, PI | Target and date | Grating | Exposures |
|---|---|---|---|---:|
| M0 | [1254](https://www.stsci.edu/jwst-program-info/program/?program=1254), Alex Parker | Makemake, 30 Jan 2023 | G395M | 2 |
| M1–4 | [9453](https://www.stsci.edu/jwst-program-info/program/?program=9453), Silvia Protopapa | Makemake, 3 Feb, 3–4 Feb, 6 Feb and 10 Jun 2026 | G395H | 3, 4, 4, 4 |
| Chiron | [4621](https://www.stsci.edu/jwst-program-info/program/?program=4621), Ian Wong | Chiron, 9 Jan 2024 | G395H | 4 |
| Eris | [1191](https://www.stsci.edu/jwst-program-info/program/?program=1191), John Stansberry | Eris, 30 Aug 2022 | G395M | 2 |
| Sun | [1538](https://www.stsci.edu/jwst-program-info/program/?program=1538), Karl Gordon | Solar analogue P330E, 7 Aug 2022 | G395H | 4 |

The 2026 observations postdate the 2025 models and supply an external test of their shapes. They were used in our earlier spatial and sky analyses. M1 is flagged UNSUCCESSFUL. Omitting it gives R/Q = 1.126 and P/R = 0.765. The M0 pointings use each other as sky, so their difference spectrum is divided by two. M0 was the input to the original paper. It tests agreement between extraction methods. Its R/Q and P/R values are 1.54 and 1.54 here, compared with 1.52 and 1.34 measured from the published data trace. This difference gives a practical warning about the precision of the method.

[Wong et al. (2026)](https://arxiv.org/abs/2605.23038) report methane outgassing from Chiron. We extracted the high-resolution data independently. The lower-resolution Chiron comparison in the original Makemake paper already established similarities. Chiron is a useful empirical comparison, with a different illumination, temperature, aperture size in km and gas environment. The Eris test uses another methane-ice surface ([Grundy et al.](https://arxiv.org/abs/2309.05085)). Its R, Q, P contrasts of 0.002, 0.093, 0.463 µJy show that the long side alone can be misleading. We avoid dividing by a weak Q or interpreting these control values as gas detections.

## Spectral measurement

1. Centre each exposure on the median light between 3.18 and 3.44 µm, ignoring the outer six pixels for peak finding. Subtract the median of a 0.6–1.0 arcsec sky annulus in each plane. Convert MJy/sr to µJy per 0.1 arcsec pixel. Replace missing samples with the pixel median and clip departures to the largest of eight robust deviations, the absolute median or 0.07 µJy. The unclipped test keeps the missing-value replacement.
2. Fit the amplitude of the median source image within 0.55 arcsec, normalized by its background-corrected 0.4 arcsec aperture sum. This emphasizes compact light. Average within each visit, then weight the four visits equally for M26. This is a ratio of the averaged contrasts. There is no throughput correction for extended emission. The alternative extraction subtracts both the mean over pointings at each grid pixel and the spatial mean per pointing, then fits the corresponding moving source profile. Aperture tests use fractional pixels.
3. Smooth G395H spectra with a Gaussian of 1.0 nm standard deviation and interpolate onto M0’s G395M grid of about 1.79 nm per channel. This approximates the original resolution. The true line-spread function varies. All products are barycentric and no target-specific Doppler shift is imposed. Compare with the plotted model curves at their published spectral resolution by interpolating them directly to this grid.
4. Estimate local excess at 3.27041, 3.28067, 3.29110, 3.30169, 3.31283, 3.32335, 3.33442 and 3.34572 µm. At each centre subtract a straight line fitted to both sidebands 3.3–6.0 nm away, then take the Gaussian-weighted mean within 2.8 nm using σ = 1.25 nm. These are signed local flux densities. R sums the first four values, Q uses the fifth and P sums the final three. We exclude 3.26025 µm at the edge of the plotted coma range and 3.35696 µm beyond the original discussion of the P branch up to 3.35 µm. These proxies depend on the chosen windows and do not integrate the full branches.

## What could change the interpretation?

We used the two mismatch directions described by Protopapa et al. as the test. This is exploratory. The choices of line windows, filters and ratio summaries were evaluated on these data. Several checks are correlated.

- The replay varies the widths, target or model wavelength offsets up to ±1 nm, and smoothing σ from 0.8 to 1.4 nm. It omits each visit and splits the dates. Dividing the high-resolution spectra by P330E relative to its 20-channel Gaussian smooth gives 1.455 and 0.608. That is a solar-line sensitivity check. A perfect reflected-light correction would need to account for the actual solar spectrum and velocities.
- The two signed margins in µJy are R − 0.6480 Q and P − 0.2318 R, using unrounded model values. We compare them with the same profiles shifted by 0.9 and 1.2 arcsec at 24 position angles each, rounded to pixels. Keep at least 95% of the squared profile weight. In M26 the margins are 0.749 and 0.839 µJy. The maxima at 48 matching offsets are 0.369 and 0.365 µJy. Some offsets beat a single margin on individual visits. The offset profiles overlap and omit errors specific to bright sources.
- Shift the full wavelength pattern through the spectrum by −43 to −4 and +4 to +42 steps of 1.79 nm. Out of 79 positions, 15 exceed or equal the short margin, 12 the long and one both. The spectrum contains ice structure and the shifted filters can hit real lines. These counts and spatial ranks do not give false alarm probabilities.
- To test smooth continuum curvature, add each model shape to a Gaussian-smoothed copy of the mean spectrum, scaling the model so the combined Q equals the measured Q. For smoothing σ from 2.5 to 15 nm, the largest atmospheric R/Q reaches 0.885 and the maximum outflow P/R reaches 0.361. The narrowest smoothing retains some of the very features under test. This exercise cannot account for narrow surface bands.
- Dropping any one short and any one long group together from data and models preserves both comparisons in the 2026 mean for all 12 combinations. With Q as the denominator instead of R, P/Q is 0.922 for Makemake in 2026, 0.444 for Chiron and 0.512 for the coma. At 0.4 arcsec the Makemake mean P/Q falls to 0.299 and one visit even has negative P.
- Wider apertures lower P/R from 0.757 to 0.281 at 0.4 arcsec. This approaches the 0.232 coma prediction and limits conclusions about the full source. The previous detector-row data, Gaussian sampled with σ = 1 nm and scaled by the continuum, give R/Q and P/R of 1.710 and 0.634 for the bright row and 1.175 and 0.812 for the inclusive extraction. The individual second row gives R/Q = 0.444, which fails the short-side comparison. These sensitivity tests reuse the 2026 photons.
- Combining the normalized coma, 40 K and 70 K curves with weights 0.397, 0.420 and 0.183 reproduces the two pooled ratios by construction. Individual group residuals reach 0.187 Q. This illustrative choice after inspecting the data shows that two ratios alone cannot identify a unique physical model. The coefficients have no measured abundance interpretation.
- A second test considers every nonnegative combination of all five shapes. Scale each curve to Q = 1, make the weights sum to one and match R/Q and P/Q exactly. This also matches P/R. Linear programming gives the smallest and largest possible weight of the coma curve, then the smallest achievable maximum absolute residual across the eight groups. For the 2026 mean the coma weight is confined to 0.396–0.411 under these strict assumptions, yet at least one group misses by 0.168 Q or more. The pointing-difference extraction gives 0.521–0.523 and at 0.3 and 0.4 arcsec no exact solution exists. The 2023 point and the flagged first 2026 visit also lack exact solutions. The ranges show the effect of model restrictions and extraction. They are algebraic bounds at the observed central values and exclude measurement errors. The instability prevents using them as estimates of an escaping gas fraction.
- A separate linear program fits the eight contrasts directly with no constraints on branch ratios or overall brightness. Only the five amplitudes must be nonnegative. It minimizes the largest absolute error, reported in units of observed Q as free_fit. For the four-visit mean that minimum is 0.135 Q, varying from 0.105 to 0.223 Q in the sensitivity table. As an empirical perturbation check we add the measured contrast vector at each of the 48 pooled sky offsets to the original eight groups, then fit again. The scatter of individual groups across the offsets is about 0.05–0.08 Q. The free-fit residual after adding the offset profiles ranges from 0.095 to 0.244 Q with a median of 0.150 Q. This omits on-source photon noise, spectral calibration, uncertainty in the models and systematic errors from the surface spectrum. These calculations give descriptive residuals only.

The figures use the median images in stamps.csv with subpixel interpolation, a mean over pointings and a separate inverse hyperbolic sine stretch for each view. North is up. Each field spans 1.1 arcsec. Differences in these broadband images can reflect the observing mode and background. The bars use the eight contrasts, divided by Q for display.

## Attribution and scope

templates.csv contains numerical samples derived from S. Protopapa et al., “JWST Detection of Hydrocarbon Ices and Methane Gas on Makemake,” *ApJL* 991 L34 (2025), [doi:10.3847/2041-8213/adfe63](https://doi.org/10.3847/2041-8213/adfe63), Figure 5b–c. © 2025 the authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We digitized, cropped and resampled the plotted data and models and computed new spectral indices. The four curves use 30, 40, 70 and 100 K and pressures near 20, 10, 2.5 and 1 pbar. Only the specific plotted outflow and atmospheric shapes are tested. Numerical plotting precision, unresolved blends, continuum curvature, the spectral response and excitation physics limit direct interpretation. No new transfer calculation or physical exclusion confidence is implied.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).
