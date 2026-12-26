# RDC0001 · Evidence and limitations

The working name has no designation authority. The scientific claim is the proposed Euclid precovery of the earlier Rubin linkage. Apparent activity and a masked pair of older positions require independent scrutiny.

## Measurements

Each row of measurements.csv represents one exposure. Treat observation IDs as text. The sky positions are measured in degrees. Mid-exposure times are UTC. The Euclid keys are relative to the [IRSA archive](https://irsa.ipac.caltech.edu/euclid-archive-documentation/data-access/), observation 6287. The geocentric ICRF vectors in au are interpolated from JPL Horizons for spacecraft −680 relative to Earth. Do not use the geocentre in place of the spacecraft. DECam product names refer to the [NOIRLab Astro Archive](https://astroarchive.noirlab.edu/). The two 2019 measurements are on S3. Each Rubin ID selects a DIA source from the alert stream.

The reference solution includes the 18 Rubin alerts from June 28 through July 14, 2026, and 13 Euclid measurements from one observing sequence. A previously known June 26 alert (170587117010288756) was outside the selected baseline. It cannot serve as an independent prediction test. The extended trial adds only DECam exposures 818050 and 818051. Tentative peaks from 2022 informed the first search and are absent from both fits. Repeating the 2019 search from the shorter solution recovers the pair after selection. That replay is subject to hindsight bias.

The residual columns give observed minus predicted east and north in arcseconds. The research fits use six-parameter solar gravity with planetary perturbations, ASSIST, DE440 and GR through PyRoOrb 0.9.5. Input scales per coordinate are 0.100″ for Rubin, 0.151″ for Euclid and 0.200″ for DECam. Repeated images can share systematic offsets. Formal uncertainties from the least-squares solution exclude that source of error. Elements are heliocentric osculating, ecliptic J2000, epoch JD TDB, angles in degrees and lengths in au. The viewer shows the reference orbit.

## Light distribution

Magnitudes use the native filters and scales indicated in the table. Faint light in the DECam neighbourhood persists in later imaging after the target has moved away. On Rubin difference images the antisolar minus sunward contrast between 1.0″ and 2.4″ reaches 1.34 and 2.84 nominal noise units under flat and tilted sky estimates. Without July 9 these values fall to 0.48 and 1.38. A search over related orientations and shapes does not yield a calibrated discovery significance.

In the Euclid VIS simulations a PSF-convolved 1/ρ component containing 20% of the total flux was detectable in about 83% of held-out realizations for a 1.2″ outer radius, and about 2.6% at 0.4″. This is sensitivity to specific profiles at a known position. A compact, weak or time-variable coma remains possible. Selection, quality flags and one shared visit limit the evidence. Independent astrometry and tests on other images are welcome.

The fixed-location simulation summary uses a single frozen cut. Among 2,560 held-out four-frame point-source trials, 15 pass. With a 20% coma the corresponding counts are 2,128 for 1.2″ and 67 for 0.4″. The same field backgrounds and stellar controls enter multiple realizations. In rubin-contrast.csv, D indicates difference imaging and no09 omits July 9. The formal z values describe repeats of a statistic on shared data. They are correlated.

## Checking the Euclid linkage

The Rubin-only prediction used a uniform 0.10″ scale per coordinate. A previous VIS inspection had covered part of this field. Relative to the saved prediction, the mean offset was −56.77″ east and +6.95″ north. Two Y images informed the selection. A short VIS exposure has a clean core, and the moving pattern also appears in the original detector images. With three J-band starting points the same track crosses all nine NISP exposures. The best of 171 rotated directions matched four of nine within 0.16″. This diagnostic was devised after detection and the trials share data. It gives no calibrated false-alarm probability.

The Euclid time convention was MJD-OBS plus 7.7 seconds and half the exposure for VIS, and MJD-OBS plus half ELAPTIME for NISP. Spacecraft positions were interpolated in TDB from a five-minute Horizons series. Image timing, absolute astrometry, mask interpretation and calibration need independent checks. All 13 exposures sample one visit. The fit without Euclid using the selected DECam pair and Rubin predicts this visit to within 0.53″, a retrospective consistency check.

The three Y-band views show NISP21, NISP22 and NISP23 in time order on the same 15″ square centred at RA 64.1599352°, Dec −42.4019503°. North is up and east is left. Each calibrated frame was resampled onto the same sky grid with a common inverse hyperbolic sine stretch in units of local background noise. Markers indicate measured centroids. Positions were measured on the native images. The 6.68″ displacement in the text refers to the full VIS and NISP sequence.

## Data and acknowledgements

This work has made use of the Data Release (DR1) data from the Euclid mission of the European Space Agency (ESA). The Euclid Consortium processed these data, accessed via NASA/IPAC IRSA. See [Euclid Collaboration, The Euclid surveys at DR1](https://arxiv.org/abs/2611.17040) and the [IRSA DR1 overview](https://irsa.ipac.caltech.edu/data/Euclid/docs/overview_dr1.html). The table gives the relative archive keys for calibrated and raw exposures.

The original alert measurements come from NSF–DOE Vera C. Rubin Observatory. The DECam images were taken with the Víctor M. Blanco 4 m telescope at Cerro Tololo Inter-American Observatory and retrieved from the NSF NOIRLab Astro Data Archive. Background checks used [DESI Legacy Imaging Surveys DR11](https://www.legacysurvey.org/acknowledgment/). Orbit fits used [PyRoOrb](https://github.com/petervanwylen/PyRoOrb). Thanks to the survey teams and public archives that made these measurements possible.
