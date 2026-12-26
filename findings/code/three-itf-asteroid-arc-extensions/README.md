# Three proposed identifications of isolated tracklets

B. Tossell · Parallax · 24 December 2026

The 28 added measurements were made by the reporting surveys and were already in the MPC archive. Here `ITF` denotes their role in the original proposals. The six for 2021 JH9 now appear in [MPEC 2026-Y73](https://minorplanetcenter.net/mpec/K26/K26Y73.html). We count them once. The original reference sets contain 62, 36 and 17 observations respectively. The proposed identifications were submitted on 19 December. There is no claim of individual MPC credit.

* **2001 RX17.** The 2015 Subaru groups predict each other after fitting the older positions and one 2015 date. However, adding both increases the contribution of the older observations to χ² by 17.45. Without the three positions at Spacewatch II on 8 January 2002 that increase is 1.78. The original arc alone does not establish a station error. Retain all 66 observations. An earlier 0.568″ figure used a cut at 2.5″ that removed one measurement. We report 0.644″ with all rows. A check of 2022 images had only 26 usable frames out of 35. Removing the best night reduced its statistic from 1.989 to 1.527. We do not count a third apparition.
* **2021 JH9.** The two earlier nights come from Subaru. The six exact observation identifiers were matched privately against the current MPC assignment. A fresh public query should include those six within 42 rows at the stated snapshot. Start from the 36 later positions when reconstructing the shorter arc. Earlier brightness estimates differed by about 0.8 mag under the assumed band correction, so photometry is weak supporting evidence.
* **2025 OF743.** The added rows come from Pan-STARRS 1 and 2 and Subaru. The original 17 are from the Simonyi Survey Telescope at Vera C. Rubin Observatory. A search using compressed endpoints and different weights had lower residuals. Here all 35 rows enter as individual measurements. The 2017 and 2025 omissions test entire groups. The largest single-position errors were 1.62″ and 3.59″, respectively.

Approximate competing-orbit screening and 20 local displaced trials apiece produced no comparable multi-date link for RX17 or JH9. For OF743 the earlier negative controls applied to a wider search. The screening was selective. There is no survey-wide false association probability here.

Reference measurements marked `MPC` use the archived observation precision. More recent ADES representations may have finer angle or time precision. All were matched by observatory and epoch to the current record, with maximum absolute time difference below 0.05 s and angular differences below 0.09″. The `fit_scale_as` column gives the assumed station and era weights. In particular, the 2001–02 observations use 1″, the 2015–16 Subaru observations 0.4″ and the 2025 Rubin measurements 0.35″.

## Recompute the fits

Use Python 3.10 or newer. From this directory run `python3 check.py` for a standard-library recalculation of the counts, spans and residual summaries. For the dynamics, use NumPy, SciPy, Astropy with its Earth orientation tables, jplephem and the [JPL DE440s kernel](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). Supply the local file path. The program verifies the kernel checksum and makes no network requests.

```sh
python3 orbit_check.py /path/to/de440s.bsp --refit --omit-dates
python3 sensitivity.py /path/to/de440s.bsp
```

The script without optional switches propagates the supplied states. Refitting begins at the same solution. The omission test fits the remaining data after removing every measurement on one UTC date, repeating for each added date. The number in [date-omissions.csv](date-omissions.csv) is the largest two-dimensional error on that date. A date is an observing group here. These are conditional tests after selection. A small error does not establish a unique link or calibrate the chance of a false match.

[positions.csv](positions.csv) gives UTC, MPC station code, right ascension and declination in degrees, the working scale in arcseconds, and signed observed-minus-computed east and north residuals in arcseconds. RMS is the square root of the sum of both squared residual components divided by twice the observation count. All retained observations contribute without clipping. Additional decimal places preserve conversions.

[orbits.json](orbits.json) lists the six heliocentric Cartesian components in ICRF axes, AU and AU/day at the stated JD TDB, plus J2000 ecliptic osculating elements in AU and degrees. Each station triple is east longitude in degrees, ρ cos φ and ρ sin φ from [MPC observatory codes](https://www.minorplanetcenter.net/iau/lists/ObsCodes.html). The trajectory uses the Sun, eight planets, the Moon and Pluto with [DE440 system masses](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/gm_de440.tpc), separate Earth and Moon, leading solar relativistic acceleration, geometric light time and a topocentric observer. Linear corrections neglect relativistic derivatives. We omit asteroid perturbations, light bending and survey debiasing. Small differences from other orbit codes and Earth orientation tables are expected. Reproduction tolerances of 0.02″ per component and 0.1″ in the largest omission error are software checks, separate from the scientific uncertainties.

The sensitivity script compares the change in the reference rows' weighted sum of squared residuals, and the orbital semimajor-axis shift in units of the reference fit's formal error. It uses linearized covariance under independent per-coordinate weights. These errors do not account for shared station biases. Station removal is an influence test only.

## Sources and credit

The [Minor Planet Center](https://docs.minorplanetcenter.net/mpc-ops-docs/faqs/) provides survey astrometry with support from NASA's Planetary Defense Coordination Office through grant 80NSSC22M0024 and University of Maryland–SAO subaward 106075-Z6415201, with additional computing support from the Tamkin Foundation. Survey and reporting credit stays with the original observatories.

Source observations are from the [MPC Isolated Tracklet File](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) and the original survey reports. The ITF changes as observations are assigned. The 24 December snapshot still contained the pending rows. The supplied numeric extracts preserve the fitted sample without requiring the live file to remain unchanged.

To check the designated records, request ADES_DF for each designation from the [MPC observations service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/). The latest comparison here was at 22:19 UTC on 24 December 2026. The time span is the elapsed UTC calendar interval in days between the earliest and latest observations, using 365.25 days per Julian year.

The added measurements were originally reported by Subaru and Pan-STARRS. The 2025 reference arc for 2025 OF743 comes from NSF–DOE Vera C. Rubin Observatory through the MPC. These are extracts of MPC reports. No Rubin raw images, digital signatures or unpublished survey products are included.

B. Tossell (Parallax) prepared this analysis with help from AI agents including Codex. Contributions to the report and derived tables are CC BY 4.0. Code is MIT. Original data and third-party publications remain subject to their own terms.
