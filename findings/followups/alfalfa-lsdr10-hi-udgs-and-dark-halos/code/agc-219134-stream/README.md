# Testing the environment of AGC 219134

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI). 25 December 2026 UTC.

## Replay

Run from this directory with Python 3.12. The two replay commands work offline after installation. The second redraws the two figures under the corresponding assets directory in the Skydex tree.

```sh
python3 -m pip install -r requirements.txt
python3 replay.py
python3 replay.py --plot
```

To check every input, work in a spare copy of this directory. The following command downloads about 58 MB into a cache, verifies the archive products in sources.csv and regenerates the other CSVs. Run replay.py again to compare results.

```sh
python3 rebuild.py ../../../../../../agc-219134-cache
```

SHA-256 refers to the uncompressed FITS for NED. For both VizieR TSVs it refers to first-table lines beginning with J1, right-trimmed and joined by single line feeds without a trailing line feed. This excludes variable query headers. Other digests cover the complete files. Inspect any archive change before relying on a fresh rebuild.

## Why this field

The [parent](https://skydex.org/alfalfa-lsdr10-hi-udgs-and-dark-halos) reports five optically blank candidates. This one has the largest lower bound on H I mass relative to optical light. It alone had a reciprocal FAST association in [our earlier comparison](https://skydex.org/fashi-alfalfa-position-dependence#followup-kwon-recovery). The [Kwon et al. table](https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J%2FApJS%2F279%2F38%2Ftable1&AGC=219134) already says “near Z097-027”. [Scott et al.](https://arxiv.org/abs/1111.7144) discuss disturbed galaxies there. Their published VLA panels do not establish a sensitive upper limit here.

We checked the parent and related Skydex H I findings, the two AGES releases, ALFALFA, FASHI, the Kwon paper and table, and Zenodo searches for AGC 219134 and CGCG 097-021. Some broader search endpoints were unavailable, including OpenAlex and arXiv API rate limits. No priority claim. [Cortese et al.](https://arxiv.org/pdf/0711.0684#page=19) identified the stream and the two gas peaks. Here we register the later candidate on their map and test beam overlap and velocity consistency.

## Map and resolution

* AGES observed this region in 2006–07. Its observing program and the ALFALFA survey both used Arecibo and ALFA. We treat them as separate survey observations with common instrumental limitations. The [expanded AGES catalog](https://arxiv.org/abs/2206.13533) overlaps the original survey. Its J113617+195839 has a narrower W50 of 75 km/s and lies 105″ away at +93 km/s relative to the candidate. The two AGES catalogs cannot be counted as two independent confirmations.
* ages.csv comes from Cortese et al. Table 1. Flux S and its quoted error dS are in Jy km/s. The dv column is the quoted uncertainty on cz. Their Figure 14 left integrates 6500–6850 km/s. We use optical heliocentric cz as in their catalog. The appendix describes 6500–6800 km/s.
* The embedded raster in the cited PDF is 300 × 277. Fit linear axes to manually read tick centers, omitting the obscured 11h36m20s and +20°10′ ticks. Residuals are 0.29 and 0.27 pixels rms at about 6.08″ per pixel. These measure tick fit, not source astrometry. Identify the 0.3 level by the order of the three published levels. Flood fill light pixels from (233,125) using four neighbors. Reject traces reaching an image edge or the outer region at (210,111). Fill enclosed holes. Of 76 gray thresholds from 150 to 225 inclusive, 26 yield closed separate outlines. outlines.csv records half-open column runs on each row for those cuts. At cut 195 it adds the two inner lobes for display.
* AGC and both AGES positions share a component at every accepted cut. The estimated clearance at AGC exceeds 61″ after allowing half a pixel diagonal and center rounding. At cut 195 the 60″, 90″ and 180″ offset circles retain 360, 266 and 76 of 360 sampled bearings. Threshold and offset trials are correlated sensitivity checks. Membership at 0.5 is ambiguous. Eroding the 0.3 mask by five pixels, about 30″ per edge, separates the peaks. The projected connection is sensitive to thin lines in a printed map. sky.csv is display context only, a 3 × 3 binned DR10 grz mean with a clipped asinh stretch. The plot smooths outlines by 0.72 raster pixel and clips near +19°50′ to avoid printed labels.
* Any connecting path must cross the perpendicular bisector of the two peaks. There both angular offsets are at least half the separation d. For a unit-peak circular Gaussian beam of full width at half maximum θ, the sum at the bisector is at most **(S₁ + S₂) × 2^(−d²/θ²)** in Jy km/s per beam. This uses all catalog fluxes even if the window loses some. With 0.68 and 0.57 Jy km/s the bound is 0.0186 at 3.5′ and 0.0352 at 3.8′. Reaching 0.3 requires at least 6.01′ under these assumptions.
* AGES reports native beams near 3.3′ × 3.8′, median gridding and sidelobes near 5–10%. Adding a simultaneous 10% response from each source at 3.8′ gives 0.160. Substituting the entire ALFALFA flux for the north gives 0.249. Also moving both positions 30″ inward raises this to **0.313**. These are illustrative stress tests. No measured beam, noise realization, extended source model, unrelated emitters or velocity continuity enters this calculation. It cannot establish the significance or origin of diffuse emission.

## Field and spectral checks

* controls.py uses all 49 code-1 ALFALFA entries inside the original AGES rectangle in §2 and all 100 original AGES entries including uncertain detections. field_alpha.csv and field_ages.csv hold positions and velocities. Three expanded AGES rows give context. Select reciprocal nearest positions within 180″ and 100 km/s. Among 42 other matches the median offsets are 29.94″ and 8.5 km/s. Only one reaches both target offsets. The target match disappears at 60 km/s. Shift the target by 8′, 12′, 16′ and 20′ along 16 evenly spaced bearings each. Five of 63 in-bounds positions have any match at the original gates. Correlated shifts in a cluster and post-selection preclude a false-match probability.
* alpha.csv and fast.csv give catalog rows. [Haynes et al.](https://arxiv.org/abs/1805.11499) supply the same ALFALFA observation as the [NED spectrum](https://ned.ipac.caltech.edu/) in radio.csv. All 1024 channels have positive weight. Sum flux density times the exact overlap of channel bins with each window. Infer bin edges halfway between successive VHELIO samples. For 12 non-overlapping windows of equal width outside 6200–7100 km/s the range is −0.086 to +0.075 Jy km/s. No additional baseline subtraction. [FASHI DR2](https://arxiv.org/abs/2606.31539) gives a separate telescope measurement with identical tabulated coordinates.
* optical.csv holds SDSS DR17 coadds on plate 2502, MJD 54180, fibers 550 and 559. These are the optical positions associated with AGES J113653+195943 and J113625+194823 respectively in the expanded catalog. Use positive inverse variance and zero AND mask, vacuum Hα at 6564.614 Å, and a Gaussian plus linear continuum fit over ±9 Å centered on cz = 6640 km/s. Errors use the fitted covariance, inflated by the square root of reduced χ² when above unity. Varying the window to ±8 and ±11 Å moves the fitted centers by less than 5 km/s. Pipeline redshifts give 6641.3 and 6642.0 km/s. The second line center differs appreciably. Fiber emission can trace local gas velocities. Errors exclude calibration and model systematics. Projected separations are angular separation times the parent's distance of 99.5 Mpc.

## Credits

Arecibo observations by AGES and ALFALFA, with data served by Cornell, CDS VizieR and NASA/IPAC NED, operated by Caltech under contract with NASA. Spectra by [SDSS and its participating institutions](https://www.sdss4.org/collaboration/citing-sdss/), supported by the Sloan Foundation, U.S. Department of Energy Office of Science and participating institutions. Optical context from the [DESI Legacy Imaging Surveys DR10](https://www.legacysurvey.org/acknowledgment/), including DECam data. See [Dey et al.](https://doi.org/10.3847/1538-3881/ab089d) and the linked survey credits.

FAST measurements by the FASHI collaboration. This work has used the data from the Five-hundred-meter Aperture Spherical radio Telescope (FAST). FAST is a Chinese national mega-science facility, operated by the National Astronomical Observatories of Chinese Academy of Sciences (NAOC).
