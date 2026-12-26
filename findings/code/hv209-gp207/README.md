# Testing a proposed identification of 2014 HV209 and 2019 GP207

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Reproduction

From the code directory run `python3 -B replay.py` with NumPy, pandas, SciPy and a C++17 compiler. It verifies the two MPC lists and JPL identifiers, refits the orbit, checks all 27 predictions, recomputes the date tests and the 13-exposure motion. Run `python3 -B visuals.py output` with Matplotlib and Pillow for both figures. The displayed numeric comparisons use the data in this directory. Rounding the offset table to five significant figures permits compact offline replay.

To remeasure from scratch, run in a copy with Astropy and requests. The directory cache is for 27 NOIRLab single-detector FITS products, roughly 140 MB total. Some downloads time out and can be retried. Use a new cache after changing images.csv, the reference catalogs or the analysis. The hash covers the decompressed image array in little-endian float32 order. Detector name and midpoint are checked separately.

```
python3 -B frames.py cache
python3 -B control.py cache
python3 -B early.py cache
python3 -B motion.py cache
python3 -B visuals.py output
python3 -B replay.py
```

## Discovery context

The earlier search behind [2015 FF490 and 2026 DX90](https://skydex.org/ff490-dx90-orbit) screened 9,155 distant catalog entries and considered 215 pairs. It excluded 148 with overlapping nights, 17 with too few nights, eight with unsupported data and 35 with poor fits. Seven met the bound-orbit fit cuts of 0.15″ RMS per coordinate and 0.35″ largest component. This pair was carried forward because ten additional NSC DR2 entries on four dates fell within 0.6″ of its joint prediction. Seven remain on three dates within 0.35″. Prior.csv records those selected hits with exposure midpoints. Query NOIRLab nsc_dr2.meas by exposure and objectid. These rows informed selection. They are excluded from the fixed orbit, all image checks, and all fits except the two explicitly marked NSC diagnostics. The earlier population screening is context. The replay starts with the selected pair.

On December 25, 2026 the MPC get-obs OBS80 responses still contained 21 and ten positions. The JPL SBDB queries with alt-des=true show separate SPK IDs and empty alternate lists. The raw responses are included as text. The live Skydex index, GitHub issue and PR searches and previous literal arXiv, Zenodo and OpenAlex checks did not reveal a published identification. The screen could miss alternative labels and ongoing reductions, particularly the source survey's own work. WISEA J143338.67-143326.9 is 9.4″ from the initial May 16 coordinate according to NED. A fixed source does not explain this motion. After initial timeouts the Skydex geocentric SkyBoT check at MJD 59350.09485 returned 2021 HJ20 as the nearest listed moving source, 147.9″ away. The smaller W84 queries were inconclusive. SkyBoT may omit these designations, so this check cannot exclude a prior identification. Some stellar database checks were also unavailable. This is evidence about two existing designations, with no assertion of priority or formal attribution by the MPC.

## Predictions and measurements

Use the MPC columns directly. The catalog fit is unweighted, barycentric, in au and days at MJD 61200 TDB. Engine.cpp integrates a massless particle under the Sun and eight planetary systems with 10-day steps, Hermite interpolation and iterated light time. States.json includes a seed derived from the longer designation and the frozen catalog fit. Planets.csv gives 27 DE440s coordinates per row in ICRS, Sun then systems 1–8, every five days from −4810 through +40 days relative to the epoch, interpolated from two-day samples. Observations.csv stores the TDB day offsets and topocentric observer XYZ using DE440s Earth and rotating MPC station positions with UT1 approximated by UTC. The viewer shows the catalog fit. The source list, observer positions, planetary ephemeris and orbit seed are inputs.

CADC SSOIS and the NOIRLab archive supplied potential W84 visits. The selection plan predates inspection of these new dates. We targeted April 2013 r images and longer 2015 and 2021 observations, retaining other available 2023 frames. The survey is incomplete. We excluded short u-band prospects, dates with earlier NSC selection, unusable detector footprints and retrieval failures. We attempted the first eight of 101 VR exposures on May 16 and, after seeing signal, sampled every tenth additional index through 100 (zero-based indices 10, 20, …, 100). Thirteen files returned. Four early visits and index 10 failed. For April 2013, 17 r footprint hits yielded nine usable detector images on two dates. Most later pointings missed the detector. No failed request is a nondetection. Images.csv contains every measured exposure, exact product and detector URL. The analysis is conditional on this subset.

At each FITS UTC midpoint the unaltered 31-point orbit predicts a target position. Propagate Gaia DR3 positions from epoch 2016.0 by proper motion. Reject blended and poor stellar fits, register by median offsets and form the local empirical stellar profile. The per-date TSVs include the original VizieR query URLs. Each flux estimate projects out a plane from a 21-pixel-square template. Normalize by median and 1.4826 times median absolute deviation at 2,047 displaced positions, uniform in area between 4″ and 20″. Reuse the exact offset in tangent-plane coordinates for each image. Require every frame for a control track. The earliest detector edge reduces the common set to 1,025. Clip at ±4, average within each UTC date, then across dates. Sky positions overlap, shifts share pixels, detector mask planes were unavailable and the pair was selected. This is a local check with no global false-alarm interpretation.

Fit a separate circular Gaussian on each image with a four-pixel bound per coordinate about the prediction. After inspection we kept responses at least 3, fitted widths 0.65–1.45 times the header value, and radial miss below 0.65″. The 19 retained positions are on five dates. Every archival position was sought near the catalog prediction, so even the images-only fit is conditional. In the subset tests, weights correspond to 0.08″ per Rubin coordinate, 0.16″ per published DECam coordinate and 0.20″ per archival or NSC coordinate, multiplying the latter errors by the square root of the number included that night. Reported RMS values are unweighted. These weights describe a sensitivity analysis. The unweighted catalog fit and omission tests always use the original MPC data alone. The NSC-only supplements are weak in reverse. The shorter designation plus the ten earlier catalog hits misses the longer designation by up to 75″.

## Figures and limitations

The animation uses a subset of the thirteen VR frames on an identical celestial grid, 0.26″ per pixel. UTC labels use exposure identifiers. The ring is a prediction. Intervals in the animation are compressed, with no interpolated exposures. Motion.py checks all thirteen, including one below the centroid cut. The two-night figure averages each date's separately normalized cutouts at the same April 16 mean coordinate, 0.24″ per pixel. Both figures use north up and east left, Gaussian display smoothing of 1.1 pixels and a separate robust contrast stretch for each panel. They illustrate locations and cannot measure relative brightness. The additional pixels files give individual predicted-position stamps with 0.2″ sampling.

Control.py repeats a narrow-minus-broad Gaussian filter at the April 16 location on both dates. The median scaled response falls from 2.71 to 0.17. At the expected April 17 position a bright source lies 2.2–3.0″ away. Strong negative responses appear in all four template measurements there. The tentative 2013 extension needs another early night. This analysis neither revises the MPC record nor establishes a diameter.

## Sources and acknowledgements

[MPC observations](https://data.minorplanetcenter.net/api/get-obs), [JPL SBDB](https://ssd-api.jpl.nasa.gov/doc/sbdb.html), [CADC Solar System Object Image Search](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/ssois/), [NOIRLab Astro Data Archive](https://astroarchive.noirlab.edu/), [NSC DR2](https://datalab.noirlab.edu/), and [Gaia DR3 via CDS VizieR](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/355/gaiadr3).

We acknowledge the MPC observers, Rubin Observatory, JPL, the Canadian Astronomy Data Centre, the ESA Gaia mission and DPAC, CDS and the NOIRLab survey teams. The images were obtained with the Dark Energy Camera on the Víctor M. Blanco 4-m telescope at Cerro Tololo Inter-American Observatory, NSF NOIRLab, operated by AURA under cooperative agreement with NSF. DECam was constructed by the Dark Energy Survey collaboration. The observing programs are 2013A-0724, 2014B-0375, 2014B-0404, 2019A-0305, 2019A-0337 and 2021A-0149. Full images remain at the archive.

## Previously reported 2021 measurements

After the pixel checks we compared the predictions with the [MPC Isolated Tracklet File](https://www.minorplanetcenter.net/iau/ITF/itf.txt.gz). The December 25, 2026 03:27 UTC snapshot has SHA-256 `7acabd49d0371a24c799f54c1b7715126f5df76e3e260861e60bd9ad2adc7cf6`. For the measured W84 dates we selected rows in a preliminary 0.13-degree coordinate radius of the last prediction per date and evaluated the catalog orbit at their exact times. INiR1Mt is the only group in that screen with a position within 1″. The three lines in INiR1Mt.txt miss by 0.148″, 0.124″ and 0.026″. The time of the last differs from the midpoint of c4d_210516_051848 by 0.11 seconds. The other two are about 298 and 593 seconds from the nearest exposure used. We credit the earlier measurements and use none of these three positions in the orbit fits or frame counts. This is the same observing sequence.

The Skydex proximity check flagged [Aayushman Choudhary’s Hk7Q1Lz](https://skydex.org/tno-candidate-hk7q1lz), 20.69 arcminutes from our first field coordinate. At MJD 59350.1052 the published plot there gives RA 218.7269583°. Here the prediction at essentially that same time is 218.4091105°. That is a different path on the sky.
