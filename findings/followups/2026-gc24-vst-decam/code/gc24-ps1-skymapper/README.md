# A fixed-path test for 2026 GC24

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Replay

Run `python3 -B replay.py` in this directory with NumPy, pandas and a C++17 compiler. It refits three orbits, checks all 138 positions against each fit, repeats the shift experiments and tests stricter masks. For the two main orbits, results.csv records unrounded-input results. The ten sky tables give 4,095 comparison values per exposure and orbit in thousandths of a robust scatter unit, with blanks for masks. The portable replay differs by at most five ranks out of 65,535 in the supplied run. The exploratory VST comparison uses the rounded reverse.csv values throughout. Run `python3 visuals.py output` with Pillow and Matplotlib for the figures.

To start with public data, in a working copy with SciPy, requests and Astropy, run these commands in order. Use a fresh directory in place of cache. Allow several GB for transfer. No login is required. Services may recompress files, in which case inspect the hash discrepancy before proceeding.

```
python3 maps.py cache
python3 tracks.py cache
python3 reverse.py cache
python3 masks.py cache
python3 visuals.py output cache
python3 replay.py
```

## Selection and orbit

The local plans in plan.md and skyplan.md describe the decisions made before inspecting the y and SkyMapper images respectively. They have no external timestamp. The combined test, stricter masks, alternative paths and leave-one-date-out tests are diagnostics. The 2014-inclusive comparison in the earlier griz work was motivated by an offset in the original stack. The 2014 points had already been measured on a single DECam night. They are weak and share systematics. An earlier motion test on repeated Pan-STARRS1 r and i exposures did not discriminate well against a stationary source within a night. Some prior ESO WFI imagery also gave orbit-dependent results and is excluded.

We used the [parent astrometry and integrator](https://github.com/macrogrants/skydex/tree/5abb323ef3a178913752832e0fe24ecb51005242/findings/code/2026-gc24-vst-decam). The 55-point solution has 48 MPC Rubin positions and seven selected DECam positions. The 58-point fit adds three exploratory 2014 i centroids. The 52-point check takes the 48 Rubin positions and four 2019 VST centroids from the parent, which were localized with the help of the first solution. It is a sensitivity check. None of the three fits uses any PS1 or SkyMapper point. The last 138 rows of observations.csv are predictions from the first orbit. The two additional paths are in visits.csv. Formal weights use 0.08, 0.16 and 0.30 arcsec per coordinate for Rubin, DECam and VST.

At epoch MJD 61200 TDB, states.json contains barycentric ICRS states in au and au/day. Time in observations.csv counts TDB days from this epoch. Planets.csv gives DE440s barycentric XYZ in au for the Sun and systems 1–8 every five days from 10 × lo to 10 × hi relative to that epoch. We interpolated two-day samples with a cubic spline. Topocentric positions combine DE440s Earth and rotated MPC station vectors, ignoring polar motion and using UTC for UT1. The 10-day integrator accounts for light time. The observer, planetary coordinates and initial seeds are frozen inputs. We do not marginalize ephemeris uncertainty.

## Search and extraction

We sampled the track every 12 days in November–July over the PS1 survey interval, then checked returned warp times at the predicted F51 positions. At SkyMapper we searched DR4 SIAP fields along the Q55 track and requested small FITS cutouts. We kept distinct returned images. These samples are incomplete. Footprint hits can fall between detectors. Failed cutouts contribute no measurements. A 2015 Subaru candidate exposure HSCA02773200 was not available anonymously and contributes no data. Times are FITS MJD-OBS plus half the exposure, interpreted as UTC. We used extension 1 of PS1 warps and SkyMapper primary cutouts. Detector coordinates use the archive WCS with a local linearization and no target recentering.

Subtract Gaussian smooths at three times and once the seeing sigma (narrow minus broad). Require support greater than 0.999 and 0.90 respectively for the narrow and broad kernels at the two main predictions. Estimate local center and scale by median and 1.4826 times median absolute deviation on 4,095 offsets uniform in area from 6 to 28 arcsec. Clip responses to ±4 and divide the sum by the square root of the image count. This is a ranking statistic. A draw chooses one valid displacement shared across exposures on each UTC date, independently across dates, with replacement. best_of_two_ge takes the better of the 55 and 58 fits for both the target and shifted sets on common valid offsets. It does not compensate for earlier selection. Neighboring trials share pixels. The leave-one-date-out test removes the same date from target and controls without redrawing. For 17 frames with complete support within a square of half-width 2 arcsec the full-precision comparison gives 152 ties or exceedances.

Stack.csv holds measured response sums divided by the square root of local frame count on an 81 × 81 grid per orbit, 0.1 arcsec sampling, north up and east left. Coverage ranges from 17 to 21 and equals 21 at center. Each animation frame aligns the same 21 exposures on a different orbit. Colors use the same scale from −2.5 to 4.5. The ring marks the fixed prediction. These are filtered survey images and do not establish individual centroids.

## Sources and credit

[Pan-STARRS1 Surveys](https://panstarrs.stsci.edu/) and [STScI image service](https://ps1images.stsci.edu/), Chambers et al. 2016 and Magnier et al. 2020. The Pan-STARRS1 Surveys and public archive were made possible by the Institute for Astronomy, the University of Hawaii, the Pan-STARRS Project Office, the Max-Planck Society and participating institutes, Johns Hopkins University, Durham University, the University of Edinburgh, Queen's University Belfast, Harvard-Smithsonian Center for Astrophysics, Las Cumbres Observatory, National Central University of Taiwan, STScI, NASA grant NNX08AR22G, NSF grant AST-1238877, the University of Maryland, Eötvös Loránd University, the Los Alamos National Laboratory and the Gordon and Betty Moore Foundation.

[SkyMapper Southern Survey DR4](https://skymapper.anu.edu.au/data-release/dr4/), Onken et al. 2024. SkyMapper is operated by the Australian National University at Siding Spring Observatory on the lands of the Gamilaraay people. We acknowledge the Australian Research Council and Australian Government infrastructure support and the National Computational Infrastructure for the archive. Rubin, CTIO/DECam, ESO VST ATLAS, MPC and JPL credits are described on the parent page. Only derived responses and limited metadata are included here.
