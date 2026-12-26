# MoonSearch I · measurements of 25 December 2026

This directory contains the complete revised arcs. Use one revision at a time. The [previous release](https://github.com/macrogrants/skydex/tree/2781db51328fe6ecda10b863209781268450379e/findings/code/jupiter-saturn-itf-2003-2026) preserves the original measurements, CFHT and DECam frame lists, controls and historical tests on 100 positions. Its row numbers and numerical results refer to those shorter arcs. The original MPC receipts concern the ITF links. The archive measurements here are research data. The names are local and imply no designation or priority.

Across MoonSearch I and II, Subaru supplied 17 positions from 15 exposures on six UTC dates. Counting nights separately by candidate gives seven. On 24 February 2017 both MLJ03 and JW-174BF7 appear on different detectors in exposures HSCE00103524 and HSCE00103552. Each object contributes its own direction in each exposure.

## Reading the files

- [Catalogue](catalog.csv) gives one row per candidate with links to the images and to the live PyRoOrb fit. Nights are UTC dates. A gap exceeding 140 days separates seasons in these arcs. Years contain 365.25 days.
- The ADES 2022 PSV files give measured directions and available measurement errors. Local track labels group each candidate for research. [Observations](observations.csv) preserves original ITF identifiers, station codes and photometry, plus the coordinates used after any catalogue correction. Use the fit coordinates directly to avoid correcting twice. Blank errors are unknown. A stack counts once. Group magnitudes are approximate.
- [Orbit states](orbits.json) give joint and ITF-only starting points. The formal covariances apply to the Cartesian states on the adopted branch. They omit alternative linkages, selection effects and possible shared calibration errors.
- [Subaru frames](subaru.csv) links each addition to its image and programme. Registration used local Gaia DR3 stars propagated to the exposure time. A point-spread function with a trail term gives a freely fitted centroid at the UTC midpoint. Blank-sky perturbations and registration scatter contribute to the errors. Photometry uses local Pan-STARRS1 DR2 stars. The proxy magnitudes depend on colour and filter.

## Checking the predictions

Compute the radial RMS as the square root of the mean of east squared plus north squared. East includes the cosine of declination. Offsets in arcseconds are observed minus calculated. The plotted offsets use the joint solution. For a forecast, fit only ITF positions and predict the other rows at the listed times and stations with light time. The Subaru search used earlier fits, so the search offsets can differ from the ITF-only predictions.

For [each season](seasons.csv), remove the listed one-based rows for that candidate, refit six Cartesian parameters starting on the selected branch, and predict the omitted directions. For Subaru, a separate test removes only the new night. Image selection used orbital predictions. These checks measure consistency after selection and cannot establish orbital uniqueness or a probability of discovery.

Jupiter Fitter models solar and planetary gravity, Jupiter’s displacement from the system barycentre, J₂ and J₄, the four Galilean moons, Himalia and Amalthea. The point-mass control uses the same observations and weights. The web comparison uses PyRoOrb 0.9.4 with ASSIST and DE440, with its own per-axis weights. For the Jupiter fits the effective sigma columns include the night cap. Use them once with fit_corr. The web_sigma columns contain the final diagonal weights expressed as standard deviations, also used here for Saturn. All quoted RMS values give each position equal weight. The Subaru input variances already allow for shared nightly errors by adding the number of positions that night times a variance of (0.145″)² for Suprime-Cam or (0.110″)² for HSC. This reduces the influence of many points sharing one calibration. The measurement errors in ADES omit this extra weighting term.

## Interpretation and credit

For the two Jupiter candidates this revision changes both membership and gravity model relative to the first SkyDex release. Holding the model fixed, adding Subaru changed the RMS from 0.180″ to 0.177″ for J-B6419F and from 0.263″ to 0.248″ for MLJ03. On the old rows alone the new fits give 0.182″ and 0.270″ respectively. More measurements can lower the combined RMS even while increasing it on the original data.

[Maia K. (@thunkii)](https://github.com/thunkii/jovian-moon-hunt/blob/aeb1ad7b81ed9ee54e8295389976073c6c230f3c/README.md) and the [Jovian Moon Hunt team](https://github.com/thunkii/jovian-moon-hunt/blob/aeb1ad7b81ed9ee54e8295389976073c6c230f3c/SOURCES.md) already reported the 2005 and 2006 exposures of as07c2b (MLJ03). The fit uses one MoonSearch remeasurement per image. SUPA00382485 is weak at a local signal-to-noise ratio of 2.99. The remaining 38 positions give 0.250″ RMS and predict that frame within 0.175″. The 2017 pair is separate.

The closest nominal satellite directions in the JPL and MPC comparison are over 244″ from the included J-B6419F positions and over 289″ from MLJ03. This is a check on the sampled ephemerides only. The February 2016 measurements assigned to Taygete remain outside the J-B6419F arc.

The CFHT gallery retains the original ITF-only PyRoOrb predictions. The updated forecast column uses Jupiter Fitter. The Saturn solutions and season tests retain the original PyRoOrb 0.9.4 results. Each has one archival night. The two S-1567BD measurements come from alternating frames of a single CFHT sequence. The second half alone shows a weak signal.

The [observing notes](https://sso.fullnode.pro/n-sats/methods/#dec25) describe the extension. Credit the original MPC observers and the CFHT and Blanco DECam teams listed in the earlier frame manifest. Based in part on data collected at Subaru Telescope and obtained from the SMOKA, which is operated by the Astronomy Data Center, National Astronomical Observatory of Japan. [Baba et al. 2002, ASP Conf. Ser. 281, 298](https://smoka.nao.ac.jp/about/publish.jsp) · Suprime-Cam (DOI 10.1093/pasj/54.6.833) · Hyper Suprime-Cam (DOI 10.1093/pasj/psx063).
