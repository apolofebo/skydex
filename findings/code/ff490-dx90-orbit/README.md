# Reproduction notes

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

Run the following from this directory in Python 3.12. The first check needs NumPy and pandas and works offline. The refit uses the JPL DE440s planetary kernel, fetched on first use. Set SPK to its absolute path to reuse a local copy. The last command downloads public science images to a local working directory and remeasures the centroids. It may take several minutes. Archive timeouts can be retried. The files are checked against the original bytes.

```sh
python -m pip install -r requirements.txt
python replay.py
python replay.py --refit
python measure.py
```

The independent numerical replay uses DOP853 for the Sun and eight planetary systems, topocentric positions and light travel time. The tabulated fit used a ten-day RK4 integration with interpolation. Orbital states are barycentric equatorial AU and AU/day at MJD 61200 TDB. Dates in the measurement files are UTC at mid-exposure. `initial.json` holds a starting state and its formal covariance. prediction.json is the saved pre-image orbit. Reference coordinates and proper motions are from [Gaia DR3 via VizieR](https://vizier.cds.unistra.fr/), with query details in the TSV headers. The Gaussian signal proxy is fitted amplitude times the square root of the profile area factor divided by local pixel scatter. It is a selection diagnostic.

The [MPC](https://data.minorplanetcenter.net/api/get-obs) observations are the published OBS80 records, rechecked on 24 December 2026. The detector IDs, products, observation times, checksums and URLs in decam.csv identify [NOIRLab](https://astroarchive.noirlab.edu/) image subsets. The instrument pixel data remain in the public archives. Only the attached measured quantities and control summaries enter the quick check. This package tests the proposed association and reproduces the fits. It does not rerun the complete initial catalog search. No authority submission or priority certification is implied.

Run `python dynamics.py` after the refit to repeat the 10 Myr simulation, saving trial.csv and trial.npz locally. It uses [REBOUND](https://rebound.readthedocs.io/) 4.5.0. The two-letter tests in four-tests.csv omit all other telescope groups. The uncertainty estimates are conditional on association and the adopted errors. The viewer uses barycentric elements at the fitted epoch. See [Gladman et al.](https://doi.org/10.1088/0004-6256/144/1/23) for resonant classification. cfmanifest.csv records the exact [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/cfht/) image cutouts. The published catalog and our direct measurements on those DECam images are alternatives for the same data. They are never counted twice.

## A resonant orbit connecting two designations


The two single-opposition entries in the MPCORB extract cover 66 and 138 days. Subaru supplied 20 positions of 2015 FF490 and Rubin supplied 16 of 2026 DX90. A single bound orbit fits these 36 positions with 0.090″ RMS per coordinate and predicts five DECam detections on five unused nights from 2013 to 2019, all within 0.335″. A direct reduction of all five images against Gaia DR3 puts each centroid within 0.303″. The April 2013 source has a bright neighbor. The independent evidence spans several fields and seasons.

Ten CFHT images on 24 March 2015 test that same prediction. All ten fitted positions lie within 0.232″. Measured motion was 2.51″ in 40.4 minutes against 2.45″ predicted. A supplementary 2016 narrow-band frame had too few usable reference stars. With 933 valid translated tracks, one gave a median filtered response at least as strong. A separate test searched for the brightest filtered pixel in one fixed 2.05″ radius patch across four r frames. The RMS coordinate difference from the predicted path was 0.080″ versus 0.690″ from the best constant position. No valid comparison patch among 904 reproduced that position agreement. Fifty matched the minimum brightness alone. This motion test was added after inspecting the measurements.



The final 51 positions on 22 nights span 13.26 years. The orbital fit has RMS 0.091″ per coordinate, barycentric semimajor axis 36.4276 au, perihelion 34.7107 au and inclination 9.19°. `four-tests.csv` encodes S for Subaru, R for Rubin, D for the DECam catalog and C for CFHT. The adopted coordinate errors are 0.12″ for the original data, 0.25″ for the extra DECam catalog data and 0.12″ times √10 for each CFHT position so one night gets the total weight of one 0.12″ datum. The formal uncertainty in semimajor axis falls from about 0.053 au for Rubin alone to about 0.0010 au in the joint fit. These are conditional errors, without a full systematic-error model.

| Fit input | Maximum radial miss on omitted positions |
|---|---|
| Subaru and Rubin | 0.335″ on DECam and 0.232″ on CFHT |
| DECam and CFHT | 0.366″ on Subaru and 0.568″ on Rubin |
| Direct DECam centroids substituted for catalog positions, with CFHT | 0.411″ on Subaru and 0.464″ on Rubin |
| Subaru and DECam | 0.832″ on Rubin |

The archival-only tests start from an already identified orbit. The images were selected using that orbit. These are internal consistency checks on a preselected target. Replacing all five NSC positions with independent reductions of the same images changes the semimajor axis by less than 0.00001 au. See four.csv, four-tests.csv, pixels.csv, direct-replacement.csv, megacam.csv and cfpeaks.csv.

### Why a 4:3 resonance is plausible

In this resonance, the object completes approximately three solar orbits while Neptune completes four. The diagnostic is whether the angle 4λ − 3λ Neptune − ϖ oscillates about a center. A period ratio alone can be misleading. The best four-telescope solution oscillates between 131.37° and 229.82° over ten million simulated years. The archival-only fit and all ten four-telescope variants also oscillate, with full spans below 103°. Two nearby controls shifted in semimajor axis by approximately ±0.9 au circulate. The three-telescope fit, its eight variants and the two-arc seed give the same classification in a separate 10 Myr run. Both sets of trials use the same dynamical approximation.

The simulation uses REBOUND WHFast with a half-year step, a massless small body, four giant-planet systems, and the Sun combined with inner planet masses at their barycenter. Starting conditions use JPL DE440s at MJD 61200 TDB. The diagnostic uses heliocentric osculating elements sampled every 250 years. Barycentric angles also oscillate. Five four-telescope trials use the formal covariance and five triple the standard errors. On the three-telescope fit, 200,000-year forward and backward tests also show libration. Halving the forward step changes the nominal span from 93.71° to 93.69°. These are finite numerical experiments. They do not certify gigayear stability or a unique history. See augmented.csv, long.csv, future.csv, past.csv and fine.csv.

## How candidates were selected and rejected

A projected-position search started with 9,155 distant orbital entries and 5,956 short-history targets. It retained 19,965 directed comparisons closer than 1,800″. The initial and wider filters in doubles.py and prefilter.py give 215 distinct pairs. The wider filter requires proximity within 600″, inclinations within 3°, relative distances within 12%, approximate magnitudes differing by less than 1.6, and an integer YYYYMMDD difference above 2,000. This date-code filter is not a 2,000-day cut. Of the 215 pairs, 148 had overlapping nights, 17 too few nights, eight unsupported observation formats or sites, 35 poor fits and seven passed. Passing requires a bound fit with all observations, RMS ≤0.15″ per coordinate and no component above 0.35″. The numerical propagation uses topocentric observer positions, light time, the Sun and eight planets. The fast and DOP853 versions agree within 3 × 10⁻⁹″ on these seven fits. They share the physical model.

A low residual can be misleading. For FF490, 27 of 36 deliberate shifts of the second arc still passed the fitting thresholds. All 36 passed for 2003 GM53 and 2026 GT27. We therefore queried unused visits from the NOIRLab Source Catalog DR2. Predictions were saved before interrogating the measurement catalog. An exposure-center screen within 1.11° gave 342 potential visits for seven pairs, with no overlap in the original observation nights. A footprint is not proof of detector coverage. The 0.6″ matching radius is exploratory. Results at 0.35″ and 1.0″ are for this object in offsets.csv. Each of 4,095 translated tracks applies the same 1.5–5.5″ sky shift to all visits. No shift achieved more than one night at 0.6″ for either leading pair. Control counts are conditional diagnostics. They are not global false-alarm probabilities.

Only the FF490 and DX90 pair is proposed here. Files with comparisons or pixel results are restricted to the FF490 trial.
