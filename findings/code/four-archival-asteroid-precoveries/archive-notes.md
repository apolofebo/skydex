# How to check the 34 archival positions

Four filings report measurements of known asteroids on 13 nights. The observations come from 34 distinct exposures. These tables document how the images were identified and how the positions were checked. They establish neither a new discovery nor an assignment by the Minor Planet Center.

## Check the tables offline

Save the two CSVs and `verify-archive.py` together. Run `python3 verify-archive.py` with Python 3.9 or newer. It checks file hashes, unique products, night membership, control ranks and flags. It makes no network requests.

If `positions.csv` is present, the script selects its `Parallax` rows and joins them on object, UTC midpoint, station and duration. It then checks a digest of all 34 reported positions, uncertainties, correlations, catalogues and matching fields. Literal text precision matters. You can also pass one or more position CSV paths on the command line. A successful check establishes consistency with the filed values. It cannot independently validate the underlying image measurements.

## Find an exposure

In [archive-evidence.csv](archive-evidence.csv), use `designation`, `station` and `mid_utc` to match a reported observation. The station is the MPC observatory code. Times are UTC midpoints rounded to milliseconds. Durations are in seconds. The archive links identify the parent products. Some are large, and services may require their own retrieval options. If a link changes, search the named archive for `product` or `exposure_id`.

| Source and credit | Rows | Archive lookup and timing |
|---|---:|---|
| Dark Energy Camera on the Víctor M. Blanco 4 m Telescope at Cerro Tololo, via the NOIRLab Astro Data Archive | 4 | Use EXPNUM, the processed science filename and the detector extension. Midpoint uses MJD-OBS plus half EXPTIME. |
| Subaru Telescope, National Astronomical Observatory of Japan, via the Hyper Suprime-Cam Legacy Archive | 6 | EXP-ID identifies the exposure. The CORR filename contains the visit and detector. DATE-AVG is in TAI. The conversion subtracts 36 seconds for these 2016 observations. |
| Zwicky Transient Facility at Palomar Observatory, via NASA/IPAC Infrared Science Archive | 7 | Use EXPID and the science image filename, including field, CCD and quadrant. Both midpoint and duration use the actual opening and closing shutter times. |
| Asteroid Terrestrial-impact Last Alert System, via the NASA Planetary Data System Small Bodies Node | 17 | OBSNAME identifies the exposure. The full product identifier comes from SIS-OID. Use MJD-OBS plus half EXPTIME. A shutter-marker comparison checked internal timing consistency only. |

The instruments and surveys above acquired the images. The archive links omit all cutout queries. No images or star catalogues are redistributed. Original providers retain their rights and terms. `header_program` gives PROPID for DECam, PROP-ID for Subaru and PROGRMID for ZTF. These are literal observing metadata. They do not establish personal observer identities or MPC program codes. The ZTF field is FIELDID. Filter names retain each survey's conventions. ATLAS uses c for cyan and o for orange. Blank fields mean inapplicable or unavailable.

## Read the image checks

- `reference_stars` is the reported count used for the astrometric plate. `star_check_arcsec` gives the reduction's star residual check. DECam and Subaru used separate check stars. ZTF and ATLAS used four-fold cross-validation over coordinate components. These summaries use different conventions and do not measure the asteroid's full position uncertainty.
- `profile_snr` is the fitted source signal-to-noise ratio. **Fourteen profiles fall below 5.** `refit_delta_arcsec` is the separation from another reduction of the same pixels. This checks method sensitivity. The 2021 DECam values include differences between the two plate solutions.
- `omitted_error_arcsec` measures the radial miss when the indicated night was left out of the orbit fit. For the 24 ZTF and ATLAS measurements, `omitted_normalized` gives the two-coordinate distance scaled by the prediction and measurement covariance. It includes terms of 0.50 and 0.16 arcseconds per axis and a factor of 1.15 on fitted errors. The two-position 2021 DECam case used a different pair test. Its omission fields are blank.
- For ZTF and ATLAS, `forced_score` measures the trail-filter response at the predicted position, standardized against local background. The reference paths translate the prediction by 25–110 arcseconds. The single-frame comparison retains valid translated positions. `frame_review` flags ranks worse than 1%. **Twelve frames are flagged.** Eight of those also have fitted signal-to-noise below 5.
- `stationary_difference` subtracts the median point-source response at the same sky position in other images from the moving-source response. `stationary_partners` counts usable comparisons. Two frames have none. This diagnostic does not supply calibrated difference photometry.

## Read the night checks

[archive-controls.csv](archive-controls.csv) has one row per object, observatory and observing night. Match the inclusive UTC interval to the exposure table. Each rank is `100 × (equal_or_better + 1) / (controls + 1)` percent. The counts describe these particular comparisons. Search selection, repeated pixels and shared orbit information prevent interpreting a rank as a probability of physical identity.

**2013 DECam and 2016 Subaru.** Each night plus the published data predicts the other. The earlier pair influenced the Subaru search, so the reverse checks share that history. The first DECam calibration lacked the required number of shared stars, and another blind score failed. A separate calibration and the later night support the pair. There is no comparable translated-track count for this pair. For Subaru, exposures 1, 3 and 5 in time order fixed one positional offset. Exposures 2, 4 and 6 tested the unchanged rate. None of 2,048 translated controls matched the latter score. The broader initial search had 137 of 2,048 at least as strong. A separate straight-line test also failed. The narrow test does not erase either failure.

**2021 DECam.** In the retained pair search, none of 889 eligible tracks matched the score. A separate pair-only check gave 0 of 187. A wider analysis failed a stationary-source comparison. A subsequent comparison on matched pixels favored motion but was informed by that failure. Only the filed pair appears here.

**ZTF and ATLAS.** The night score uses the weaker of the two strongest signals along a common predicted path. All 10 nights had positive individual responses and a group rank at or below 1% with at least 512 usable controls. For the stationary check, the second-strongest difference must also be positive. Eight nights have support. Two have only 155 and 339 controls and retain the `coverage` label. A night result never removes an individual frame flag.
