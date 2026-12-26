# Two earlier nights for L03407

B. Tossell · Parallax · 24 December 2026

The graph uses all 23 residual pairs. The October group was identified by Varun Mathur. The comparison is with his [13 December report](https://doi.org/10.5281/zenodo.25166572) and [14 December revision](https://doi.org/10.5281/zenodo.25213981). Table 1 listed L03407 among those still unsent at that time. The public record reviewed here cannot establish what others submitted later.

The 16 records marked `Mathur` in [positions.csv](positions.csv) are MPC survey reports shared with that study. The seven marked `ITF` are three Pan-STARRS 1 positions on 2 January 2017 and four Kitt Peak–Bok positions on 29 October 2021. The comparison used the original 80-column records, including time and station. No astrometry was taken from Mathur's orbit. Credit the Pan-STARRS 1, Bok and Wide Field Survey Telescope teams for the measurements at stations F51, V00 and O18.

The nine-day arc constrains the longer orbit poorly on its own. The earlier two dates support one another on the selected branch. Previous image checks used related search and comparison data, and one background subtraction lacked adequate support. They contribute no additional positions to this fit. A decisive test would freeze a prediction for a disjoint observing season before examining the images.

The private filing labels are unnecessary. Use L03407 as Mathur's study label, not as an MPC designation. The 23 public records cover nine UTC dates. We used 0.35″ as a common working scale in each coordinate.

## Recompute the fits

Use Python 3.10 or newer. From this directory run `python3 check.py` for a standard-library recalculation of the counts, spans and residual summaries. For the dynamics, use NumPy, SciPy, Astropy with its Earth orientation tables, jplephem and the [JPL DE440s kernel](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). Supply the local file path. The program verifies the kernel checksum and makes no network requests.

```sh
python3 orbit_check.py /path/to/de440s.bsp --refit --omit-dates
```

The script without optional switches propagates the supplied states. Refitting begins at the same solution. The omission test fits the remaining data after removing every measurement on one UTC date, repeating for each added date. The number in [date-omissions.csv](date-omissions.csv) is the largest two-dimensional error on that date. A date is an observing group here. These are conditional tests after selection. A small error does not establish a unique link or calibrate the chance of a false match.

[positions.csv](positions.csv) gives UTC, MPC station code, right ascension and declination in degrees, the working scale in arcseconds, and signed observed-minus-computed east and north residuals in arcseconds. RMS is the square root of the sum of both squared residual components divided by twice the observation count. All retained observations contribute without clipping. Additional decimal places preserve conversions.

[orbits.json](orbits.json) lists the six heliocentric Cartesian components in ICRF axes, AU and AU/day at the stated JD TDB, plus J2000 ecliptic osculating elements in AU and degrees. Each station triple is east longitude in degrees, ρ cos φ and ρ sin φ from [MPC observatory codes](https://www.minorplanetcenter.net/iau/lists/ObsCodes.html). The trajectory uses the Sun, eight planets, the Moon and Pluto with [DE440 system masses](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/gm_de440.tpc), separate Earth and Moon, leading solar relativistic acceleration, geometric light time and a topocentric observer. Linear corrections neglect relativistic derivatives. We omit asteroid perturbations, light bending and survey debiasing. Small differences from other orbit codes and Earth orientation tables are expected. Reproduction tolerances of 0.02″ per component and 0.1″ in the largest omission error are software checks, separate from the scientific uncertainties.

## Sources and credit

The [Minor Planet Center](https://docs.minorplanetcenter.net/mpc-ops-docs/faqs/) provides survey astrometry with support from NASA's Planetary Defense Coordination Office through grant 80NSSC22M0024 and University of Maryland–SAO subaward 106075-Z6415201, with additional computing support from the Tamkin Foundation. Survey and reporting credit stays with the original observatories.

Source observations are from the [MPC Isolated Tracklet File](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz) and the original survey reports. The ITF changes as observations are assigned. The 24 December snapshot still contained the pending rows. The supplied numeric extracts preserve the fitted sample without requiring the live file to remain unchanged.

B. Tossell (Parallax) prepared this analysis with help from AI agents including Codex. Contributions to the report and derived tables are CC BY 4.0. Code is MIT. Original data and third-party publications remain subject to their own terms.
