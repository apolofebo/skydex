# Methods

**Images.** NOIRLab DECam InstCal CCD images. Archive MD5 sums and exposure numbers are in astrometry.csv. Times are UTC mid-exposure from the header DATE-OBS.

**Calibration.** Each CCD was tied to Gaia DR3 (proper motion and parallax applied) with a cubic polynomial. Cross-validated star residuals in 2023 are 8 to 14 mas per axis. The point-spread function is an average of field stars. Magnitudes use a Gaia-based r-like zero point, with no colour term for the object. N662 magnitudes are therefore only indicative.

**Measurement.** For each filter, the fixed sky was modelled from images of several epochs and marginalised in a least-squares fit, together with a trailed point source moving at the predicted rate. No image was resampled or subtracted. Positions are per-exposure maxima of the likelihood. Their errors come from its curvature.

**Checks.** 144 synthetic sources injected into the 2023 images were all recovered, with bias below 10 mas and scatter about 10 percent above the formal errors. The search was repeated at shifted sky positions. The highest shifted value was 8.5 in January 2023 (117 positions, object 18.7 for both nights together), 3.4 in 2013 (72 positions, object 11.3) and 3.1 in 2020 (66 positions, object 5.5).

**Prediction.** The columns pred_* and ext_* come from an orbit fitted only to 18 Rubin positions (MPC) and the 16 HSC0381 positions in Table S4 of Giorgi. None of the DECam positions listed here entered that fit. This comparison was made after the detections, which were first found with an orbit from Rubin and Subaru data.

**Orbit.** Barycentric integration with the Sun, planets, Moon and Pluto from JPL DE440s, light time and observatory positions included. It reproduces JPL Horizons to 0.1 mas for five distant objects between 2008 and 2026. A common error per night (0.05 arcsec for Rubin, 0.10 for others) was added. orbit.json gives the state and covariance.

**Exclusions.** Two January 2023 exposures (1169141, 1169143) fall at the CCD edge. The April 2013 exposures below S/N 3 (three in g and one in i) are not listed as positions, but they are included in the 2013 map.

**Attribution.** HSC0381 positions: F. M. Giorgi, doi:10.5281/zenodo.25157200, CC BY 4.0.
