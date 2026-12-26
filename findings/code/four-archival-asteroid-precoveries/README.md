# Four archival precovery candidates

B. Tossell · Parallax · 24 December 2026

These are new measurements on public exposures of four known objects. The 34 positions went to the MPC on 23 December. The public observation lists at the time of review contained 29, 14, 95 and 48 reference observations for 2024 LB13, 2021 EK53, 2026 KB3 and 2026 HT respectively. None of the additional measurements appeared there. We make no claim about acceptance, priority or discovery credit.

Start with [archive-notes.md](archive-notes.md), [archive-evidence.csv](archive-evidence.csv) and [archive-controls.csv](archive-controls.csv). Run `python3 verify-archive.py` for the image inventory, control-count arithmetic and coverage flags. The code cannot validate image detections independently.

* **2024 LB13.** The 2013 DECam pair is ambiguous alone. Adding the 2016 Subaru track to the 29 public measurements in the original weighted fit reduced the projected major-axis uncertainty at the earlier pair from about 151″ to 7.4″. The measured pair was about 1.9″ from that forecast. That model and statistic differ from the equal-weight maximum single-position error in this report. A broader search and a separate straight-line test did not clear their controls. Original observer names cannot be certified from initials alone.
* **2021 EK53.** The first pair measured motion over 896.84 seconds. The displacement vector differed from the prediction by 0.164″. Image subtraction and trail profiles favored motion. The comparison that failed against a stationary source is retained. A second, weaker night was left out of the proposal.
* **2026 KB3.** Six distinct public ZTF alerts from other exposures may already span most of the proposed interval. Five of the 16 individual measurements missed the 1% comparison threshold. The two nights with inadequate stationary controls have 155 and 339 usable comparisons. A search based on one survey plus the published positions predicted the other survey within 2.14″ in the original weighted calculation.
* **2026 HT.** All three nights passed the moving and stationary comparison tests, but seven of eight individual images missed the rank threshold. A different, earlier public alert is excluded. A fit to a sequence can look good even if some positions follow unrelated background structure. Rechecking the individual exposures matters.

For these two faint cases the original uncertainty stress test allowed a shared 0.5″ station-night error. The worst omitted-night separations were 2.145″ and 1.735″, respectively. See the per-image columns for that calculation. The summary and date-omission tables use a separate equal-weight fit for reproducibility.

Reference rows are from the MPC observation service. The comparison fit assigns a common 1″ working scale in each coordinate, so every position has equal weight. The measurement uncertainties apply to the image reduction and do not enter this particular diagnostic.

## Recompute the fits

Use Python 3.10 or newer. From this directory run `python3 check.py` for a standard-library recalculation of the counts, spans and residual summaries. For the dynamics, use NumPy, SciPy, Astropy with its Earth orientation tables, jplephem and the [JPL DE440s kernel](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp). Supply the local file path. The program verifies the kernel checksum and makes no network requests.

```sh
python3 orbit_check.py /path/to/de440s.bsp --refit --omit-dates
```

The script without optional switches propagates the supplied states. Refitting begins at the same solution. The omission test fits the remaining data after removing every measurement on one UTC date, repeating for each added date. The number in [date-omissions.csv](date-omissions.csv) is the largest two-dimensional error on that date. A date is an observing group here. These are conditional tests after selection. A small error does not establish a unique link or calibrate the chance of a false match.

[positions.csv](positions.csv) gives UTC, MPC station code, right ascension and declination in degrees, the working scale in arcseconds, and signed observed-minus-computed east and north residuals in arcseconds. RMS is the square root of the sum of both squared residual components divided by twice the observation count. All retained observations contribute without clipping. Additional decimal places preserve conversions.

[orbits.json](orbits.json) lists the six heliocentric Cartesian components in ICRF axes, AU and AU/day at the stated JD TDB, plus J2000 ecliptic osculating elements in AU and degrees. Each station triple is east longitude in degrees, ρ cos φ and ρ sin φ from [MPC observatory codes](https://www.minorplanetcenter.net/iau/lists/ObsCodes.html). The trajectory uses the Sun, eight planets, the Moon and Pluto with [DE440 system masses](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/pck/gm_de440.tpc), separate Earth and Moon, leading solar relativistic acceleration, geometric light time and a topocentric observer. Linear corrections neglect relativistic derivatives. We omit asteroid perturbations, light bending and survey debiasing. Small differences from other orbit codes and Earth orientation tables are expected. Reproduction tolerances of 0.02″ per component and 0.1″ in the largest omission error are software checks, separate from the scientific uncertainties.

For the new rows, `rmsRA` is the east uncertainty including the cosine of declination, `rmsDec` is north, both in arcseconds. `rmsCorr` is their dimensionless correlation. `astCat` gives the astrometric catalogue and `exp` the duration in seconds. Blank fields are not applicable to the reference-table extract.

## Sources and credit

The [Minor Planet Center](https://docs.minorplanetcenter.net/mpc-ops-docs/faqs/) provides survey astrometry with support from NASA's Planetary Defense Coordination Office through grant 80NSSC22M0024 and University of Maryland–SAO subaward 106075-Z6415201, with additional computing support from the Tamkin Foundation. Survey and reporting credit stays with the original observatories.

To check the designated records, request ADES_DF for each designation from the [MPC observations service](https://docs.minorplanetcenter.net/mpc-ops-docs/apis/get-obs/). The latest comparison here was at 22:19 UTC on 24 December 2026. The time span is the elapsed UTC calendar interval in days between the earliest and latest observations, using 365.25 days per Julian year.

* [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/) supplied the Blanco 4 m DECam images. NSF's NOIRLab is operated by AURA under cooperative agreement with the US National Science Foundation. We acknowledge the US Department of Energy's role in constructing DECam and the original observing programs listed in the exposure table.
* This research is based in part on data collected at the Subaru Telescope, which is operated by the National Astronomical Observatory of Japan. [Hyper Suprime-Cam Legacy Archive](https://hscla.mtk.nao.ac.jp/doc/acknowledgement-hscla2020/) processing and distribution relied on Subaru and NAOJ's data center, the Rubin software project and Pan-STARRS 1 reference data. We acknowledge the significance of Maunakea to Native Hawaiians and the opportunity to use these observations. See Tanaka et al. (2021), Jurić et al. (2017) and Ivezić et al. (2019).
* Based on observations obtained with the Samuel Oschin 48-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project. [ZTF Phase I](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr13/src/dr13.html) had support from NSF AST-1440341 and the ZTF partners listed in the release notes. We acknowledge the Caltech Optical Observatories, IPAC and University of Washington operations teams. [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/Missions/ztf.html) operates at Caltech under contract with NASA.
* We thank the University of Hawaiʻi's NASA-funded ATLAS survey, the [NASA Planetary Data System Small Bodies Node](https://pdssbn.astro.umd.edu/data_sb/missions/atlas/index.shtml) and the teams operating its telescopes. See [Tonry et al. (2018)](https://doi.org/10.1088/1538-3873/aabadf).
* The stellar calibration uses ESA's [Gaia mission](https://www.cosmos.esa.int/web/gaia), with data processed by the Gaia Data Processing and Analysis Consortium under the Gaia Multilateral Agreement and support from its participating national institutions.

B. Tossell (Parallax) prepared this analysis with help from AI agents including Codex. Contributions to the report and derived tables are CC BY 4.0. Code is MIT. Original data and third-party publications remain subject to their own terms.
