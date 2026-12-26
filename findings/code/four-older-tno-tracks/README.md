# Testing earlier dates for four of Giorgi’s Subaru candidates

## Quick replay

From this directory in a scratch copy, use Python 3, NumPy, pandas and a C++17 compiler on Linux. No network is needed.

```sh
python -B replay.py
```

The replay checks the selected tracks against the 409 eligible pairs, reruns the shifted controls, fits all orbits, withholds each date, changes the weights and covariance, projects the 2027 ellipses and repeats 256 paired refits. It checks numeric outputs against the saved tables. It uses the frozen observer and gravity tables. Repeating the search of all archive rows and the known-object search requires the large inputs below. To rebuild the diagrams use `python plates.py` with Pillow, WebP and DejaVu Sans installed.

## Data credit

Federico M. Giorgi, [Catalogue of trans-Neptunian objects linked in public archival imaging (supplementary tables)](https://doi.org/10.5281/zenodo.25157200), December 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The four candidates and the underlying Subaru Hyper Suprime-Cam detections belong to that work. source_s1.csv and source_s3.csv select the four rows from Tables S1 and S3. linking.csv selects their rows in Table S5. Some number formats changed. initial.csv propagates the S1 states. See selected.txt for the original MPC lines with the candidate name prefixed. We acknowledge the observers and reporters at MPC sites 568, T09 and 807, the Minor Planet Center, JPL Solar System Dynamics and DE440s. No new pixel measurements.

## Search from the full archives

Use a scratch copy. Add SciPy, Astropy, PyERFA, jplephem and gzip. The public catalogs change and a new download could already include these tracks. Check inputs.txt for snapshot hashes. Use the exact file names from this list.

* [num.gz](https://ssd.jpl.nasa.gov/dat/ELEMENTS.NUMBR.gz)
* [unnum.gz](https://ssd.jpl.nasa.gov/dat/ELEMENTS.UNNUM.gz)
* [mpc.gz](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz)
* [itf.gz](https://minorplanetcenter.net/iau/ITF/itf.txt.gz)
* [de440s.bsp](https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de440s.bsp)
* [Table_S1_catalogue.csv](https://zenodo.org/records/25157200/files/Table_S1_catalogue.csv?download=1) MD5 ccb1dee0d8bfe1fdbba19f9a577dc634
* [Table_S3_candidates_L1.csv](https://zenodo.org/records/25157200/files/Table_S3_candidates_L1.csv?download=1) MD5 64374300bf57dbcb910482a3f6ca51b0, comparison only
* [Table_S5_linked_detections.csv](https://zenodo.org/records/25157200/files/Table_S5_linked_detections.csv?download=1) MD5 3960ec8adb37b445f1778934f114f40d

```sh
export OPENBLAS_NUM_THREADS=1
sha256sum -c inputs.txt
c++ -std=c++17 -O3 prep.cpp -o prep
gzip -dc itf.gz | ./prep > compact.csv
python geom.py
python build.py
python project.py
c++ -std=c++17 -O3 find.cpp -o find
./find > pairs.csv
python select_data.py
python prepare.py
python schedule.py
python controls.py
python results.py
python robustness.py
python forecast.py
python simulate.py
python known.py
python nearby.py
python plates.py
python -B replay.py
```

## Audit trail

The screen grouped adjacent MPC Isolated Tracklet File records by label, site and UTC date. From 8,922,460 input lines the initial parser produced 2,451,822 groups of at least two rows, speed below 75 arcseconds per hour and RMS below 5 arcseconds. The second cut kept 160,654 with mean MJD above 40000, duration over 0.035 hour, speed below 12 arcseconds per hour and straight-line RMS below 0.85 arcsecond. The search used the reported coordinates and the nominal station in allcodes.txt. Site 705 was excluded. The screen used only these raw positions, with no reflected coordinates or magnitude threshold.

We propagated 2,194 S1 state vectors to MJD 61200 and searched in eight-day steps. A coarse 0.003 radian gate before light-time correction gave 12,152 pairs. eligible.csv retains those with valid site displacements, outside the S1 span by over 180 days, and with velocity disagreement times duration below 1.5 arcseconds. The span uses midnight UTC at the stated endpoints. Of 409 eligible pairs, 100 had L1 status. East and north in this table are predicted minus measured in arcseconds. The line numbers start at one. The 6 arcsecond and two-date cuts are exploratory. alternate.csv retains L1 pairs within 430 arcseconds without the rate threshold, sufficient for the 400 arcsecond shifts. The shifts translate the residual vector for each object by a constant on all dates, uniform in area within each annulus. They reuse the same random directions for both scales and compare against a fixed pool. They do not measure global false discovery rates.

The fit uses TDB internally, JPL DE440s planetary system barycenters and the Sun, fixed ten-day fourth-order steps, Hermite interpolation and iterative light time. Coordinates in observations.csv and predictions.csv are degrees. catalog.csv contains joint barycentric equatorial states in au and au/day and ecliptic elements in au, degrees and degrees/day at MJD 57744 TDB. The projected animation freezes those elements. Each point is illustrative beyond the measured years.

In fit.csv, original is the S1 prediction RMS on the earlier tracks, refit uses S5 alone, hsc0 and hsc1 compare S5 residuals, itf and joint use the combined fit. Each radial RMS is in arcseconds. Sigma columns are local linear errors in au from the assumed weights, with no residual rescaling. The base model uses the S5 coordinate errors floored at 0.07 arcsecond and 0.20 for ITF. Equal gives every point 0.20. Floor adds 0.20 in quadrature and multiplies by the square root of the nightly count. stress.csv instead adds a common Gaussian error per night and axis to the base covariance. The omission labels test the S3 discrepancy and the known tag separately. Withheld nights are UTC days.

In predictions.csv 0 means S5 only and 1 includes the earlier dates. Each ellipse gives one standard deviation along each axis in arcseconds. Position angle is in degrees east of north. Use 10:00 UTC at T09. The schedule approximates UT1 by UTC and ignores polar motion. resampling.csv gives offsets from the respective nominal sky predictions for positions perturbed by their base errors plus a shared 0.10 arcsecond per date. The paired fits share the same noise draws on S5. No association or model error enters these estimates.

known.py generates catalogue.csv from the three orbit archives if absent. Use a fresh directory when changing snapshots. The comparison keeps bound records with semimajor axis at least 12 au and epoch between MJD 35000 and 61700. nearest.csv saves the five smallest nominal RMS distances per archive and candidate across all measurements. The propagation is approximate and uses no orbit uncertainties. A missing match cannot establish novelty.

## Independent checks and limitations

The platform flagged sky neighbors close to the 2004 anchor. The four moving-object entries with epochs differ from these candidates by at least 10.36 degrees when propagated to the dates of those entries. nearby.py uses their Skydex front matter, geocentric JPL observer positions and the combined fits. flags.csv lists the source slugs and epochs. separations.csv gives distances in degrees. The fifth flag, rubin-lsstcam-28-alerce-tns-transients, is a batch of transient alerts without a common epoch. Its reference coordinate alone cannot identify a moving body.

The nominal comparison included 9,832 JPL and 9,805 MPC records, with substantial overlap between those catalogs. The closest was 2015 NS61 for FMG1540 at 717.13 arcseconds RMS. The other three closest matches exceeded 4,050 arcseconds. All four candidates have ITF tags listed by Giorgi. aliases.txt preserves the matching labels, including two different dates and fields for H223616. Only 55C1087 also occurs among our nine proposed tracks. ITF labels can recur, so the tests use astrometry and dates.

A numerical check in a separate scratch copy replaced python prepare.py by `python -c 'import prepare; prepare.setup(5.0)'` before rebuilding the geometry, fits and predictions. The FMG1540 shared-error forecast on 20 September 2027 changed from 914.39 to 914.42 arcseconds using S5 alone and remained at 24.79 arcseconds in the joint fit. Skip the comparison to the baseline replay tables for this separate variant.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Prior Skydex link and third season

[COIAS H495293 + H430117 + H495294 + H489648](https://github.com/macrogrants/skydex/blob/main/findings/hsc-coias-itf-0010.md) by Sergiy Usatyuk (@Rasbora1337) already associates the three July 2015 tracklets with the September 2016 tracklet in S1. The 2015 associations for FMG1540 therefore serve as a positive control. Our main screen uses the 12 COIAS positions of July 2015 and the 12 S5 positions. The comparison of 914 to 25 arcseconds in predictions.csv and the paired refits uses S5 alone as baseline. These figures do not measure improvement over Usatyuk’s fit.

I searched the local Skydex markdown for all nine tracklet labels and four S1 tags. Only the above entry matched. Comparing 1,014 dated Skydex reference positions to our four trajectories found the same entry 0.19 arcsecond from FMG1540 at its July 2015 reference time. The closest reference for each other candidate was at least 0.38 degree away. See anchors.csv for the six nearest by object. To regenerate, add PyYAML and run `python anchors.py /path/to/skydex/findings` using the same geometry and the 26 December 2026 repository snapshot. The comparison approximates observer locations by the geocenter, excludes missing or out-of-grid epochs, and only considers each entry’s header. It can miss secondary members of batches and other aliases.

prior.json extracts the barycentric state, reference epoch and covariance from [Usatyuk’s 25-position fit](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/code/hsc-coias-itf-0010/link_0010.json), with a checksum of that source. Run `python prior.py link_0010.json` with DE440s to regenerate the subset, prior_planets.csv and season.csv. The ordinary offline replay recomputes the projection from the bundled subset. prior.py propagates this state directly. Residuals are predicted minus observed, east and north in arcseconds. The two axes in season.csv describe orbital uncertainty alone. The Mahalanobis distance combines the propagated covariance with the S5 errors using the base floor. It is a two-dimensional normalized distance and does not give an independent significance for each row. Only the 2017 dates lie beyond both of the previously linked seasons. No extra weight was given to duplicate measurements.

We acknowledge the HSC-SSP collaboration, NAOJ, COIAS, the Pan-STARRS1 and Gaia reference catalogs, and the cultural significance of Maunakea to the Hawaiian community. The original [HSC-SSP, Subaru, Pan-STARRS1 and COIAS acknowledgments](https://github.com/macrogrants/skydex/blob/main/findings/code/hsc-coias-itf-0010/acknowledgements.md) accompany Usatyuk’s measurements.
