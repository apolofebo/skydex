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

The two rows in published.csv are transcribed from [Sharma’s Skydex data](https://github.com/macrogrants/skydex/tree/main/findings/code/six-bright-dwarf-and-extreme-tnos-decam-cfht/psvs) for 2025 LK15. Use 2025LK15-measure.csv for the measured ICRS positions, accepted and rejected, including positive controls. controls.csv gives nightly median filtered responses, target in the first row. These rows are correlated sky translations.

The starting orbit uses 13 Rubin measurements and the two 2022 DECam measurements from [Nikhil Vinay Sharma](https://skydex.org/six-bright-dwarf-and-extreme-tnos-decam-cfht). Both earlier published measurements were recovered as positive controls and excluded from the new count. Of 27 possible processed exposures, 26 headers were obtained and 16 usable detector images were measured. Twelve accepted positions are from July 21–24, 2018, May 17, 2019, April 1 and April 26, 2021. The remaining two images failed on July 22, 2018 and July 29, 2022. A 2014 raw image missed the detector boundary even after a 228-star check.

The prespecified cuts in lkplan.md include centroid distance under 0.9″, fitted width ratio 0.70–1.35, signal proxy at least 6, at least five reference stars and scatter below 0.2″. The nightly mean of clipped median response scores on all seven early nights was 5.47. The best of 1,023 offset tracks was 1.79. Retrospectively omitting any entire new night gives a maximum error of 0.221″. Fitting 2018 alongside the seed and testing the four 2019–21 positions gives a maximum miss of 0.099″.

The span rises from 4.022 to 7.962 years. With reference errors of 0.08″ per Rubin coordinate, 0.09″ per published 2022 coordinate and 0.20″ per new coordinate, the 27-point fit has RMS 0.048″, a = 43.7102 au and q = 38.7270 au. The formal uncertainty in q falls from 0.00369 to 0.00125 au. The semimajor-axis uncertainty falls from 0.00278 to 0.00192 au. See lkstats.csv for alternative weights and 2025LK15-measure.csv for unedited outcomes. Albedo and diameter remain unknown.

