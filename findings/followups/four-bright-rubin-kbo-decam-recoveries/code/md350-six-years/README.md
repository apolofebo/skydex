# A June 2019 image could extend the record of 2025 MD350 to 6.27 years

Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

**Status — candidate precovery.** The [earlier Skydex survey by Nikhil Vinay Sharma](https://skydex.org/four-bright-rubin-kbo-decam-recoveries) listed 2025 MD350 among seven targets without a clean lock. The similarly named 2025 MB350 is one of its four successes. MD350 is a previously designated object. Its MPC absolute magnitude is 5.59. We have no physical diameter, shape measurement, new object or dwarf-planet classification.

## What changed

Thirty-one public Rubin reports span 78.01 days from 21 June to 7 September 2025. Five candidate DECam positions on 2 June 2019, 17 and 27 July 2021, and 23 and 24 August 2024 would bring the span to 6.267 years. I used no Rubin pixels. A fit to the five DECam positions alone predicts the 31 Rubin reports with 0.148 arcsec radial RMS. Six starting distances from 32 to 65 au all converge to that fit. The joint barycentric solution at MJD 61200 TDB gives a = 62.62 au, q = 34.36 au and i = 24.58°. These are experimental estimates.

The most important result is a point in a 90-second g exposure from 2 June 2019. Its detector arrived after the forecast was fixed with the 2021 and 2024 points plus the Rubin reports. It passes the fixed-position test at a displacement of 0.21 arcsec. A refit omitting each DECam date in turn misses this one by 0.208 arcsec, and the four others by 0.027–0.055 arcsec. The five early points were located with help from Rubin. The reverse fit is a consistency check and shares the selection information. A fit to the 2021 and 2024 DECam points alone misses 2019 by 5.27 arcsec and Rubin by 3.67 arcsec RMS. The seemingly precise reverse prediction depends on the single early point.

## Challenges to the interpretation

- At the 2019 position the fixed score is 5.48 local scatter units. Of 432 translated positions in the same image, 16 have at least that score, five pass the full cuts and four pass with a score at least as large. Searches of different objects and paths make these local comparisons unsuitable as a global false-alarm probability.
- Prior Pan-STARRS stacks show scores of −0.51, +0.17 and +0.13 in g, r and i at the measured 2019 point. These are background checks. A moving object would occupy different sky at those dates. Earlier stacks at three of the four other accepted sites are unremarkable. At the 23 August 2024 site, r reaches +2.90, suggesting possible background contamination. In the next day's DECam field the site has a weak score of +0.37.
- No direct measurement passes on 28 June 2014 or 17 May 2017. Searching along the formal uncertainty direction gives 72 and 411 of 432 displaced paths at least as strong on those nights. No usable detector was obtained on the final path for 2015 or 2018. There is no supported earlier extension.
- In the 2019 August i image the fixed score is −0.59. None of the measured July 2023 images passes. A 2022 candidate used provisionally to guide the search coincided with a much earlier Pan-STARRS i source at +11.80. That candidate and path were discarded.
- A second z exposure 32 minutes after the first on 27 July 2021 does not pass directly. The prediction has moved 1.52 arcsec toward a bright neighboring source. Cross-convolving the two images by one another's local stellar profiles, subtracting a fitted background and scale and testing the signed two-position template gives a score of 9.07. Two of 216 translated templates score at least as high. The 3 September 2022 difference gives 4.93, with zero of 216 comparable translations. Both are exploratory diagnostics after inspecting the data. Neither supplies an additional position.
- A second strong 2019 date or an independent telescope measurement would strengthen this substantially. Confirm the June point in independent data and inspect the 2024 background before submitting to a clearing house.

## Analysis and files

The exploratory pool came from fresh short arcs in [MPCORB](https://minorplanetcenter.net/iau/MPCORB/MPCORB.DAT.gz) at epoch K2669 and earlier campaigns. Preliminary searches on 2026 HZ22, 2026 EK137 and 2026 HA23 did not supply a vetted result. This package reproduces the MD350 result from its chosen training positions and detector list. It does not replay the whole target selection. The timestamped notes in plan.txt preserve local decisions and failed paths. They were not externally preregistered.

I first found a single consistent pair in August 2024 by matching point-like peaks in the 2025 orbit's error region. After rejecting the stellar 2022 alternative, I searched DECam frames from 2019–23 around the pair plus Rubin solution, over two principal uncertainty directions. The grid covered ±8 and ±4 formal errors in steps of 0.01 and 0.20. Scores were clipped between −2 and 5, unusually bright peaks over 45 scored −3, and a quadratic penalty of 0.17 times the squared grid distance was subtracted. The leading region near (3, 0) singled out the two July 2021 positions. The 2019 August, 2021 April, 2022 September and 2023 July fields in that search are exploratory. The June 2019 g chip was absent. The prespecified early test set covered dates before 2019. The separate late-arriving June 2019 point was evaluated after the four-position freeze.

The forecast uses all Rubin reports and the four preliminary DECam centroids in training.csv. The frozen.csv table records pointings, 1-sigma error ellipse axes and detector metadata. coverage.csv lists 37 candidate exposures within 3,930 arcsec of a field center. Gaps and missing files do not count as nondetections. For 26 usable detectors on 14 UTC dates, I calibrated the WCS offset and point-source template on Gaia DR3 stars propagated by proper motion. I used a background-subtracted template at the prediction and compared it to translations over a ±18 arcsec grid excluding the inner 3.5 arcsec. The local scale is 1.4826 times the median absolute deviation. Each adopted position requires a fixed score over 3, a fitted score over 4.5, width between 0.65 and 1.4 times nominal, a median absolute normalized residual below 1.15 and a displacement under 0.6 arcsec. All positions and failures remain in complete.csv. Formal errors assume independent 0.11 arcsec errors per coordinate and omit common-mode and selection effects.

The two-body initial state is propagated with the Sun and eight planets using a DE440s grid at five-day spacing, 10-day integration steps, observer geometry and light time. The online [MPC service](https://data.minorplanetcenter.net/api/get-obs) supplied OBS80 reports using GET with JSON body `{"desigs":["2025 MD350"],"output_format":["OBS80"]}`. The 31 records are archived in 2025MD350.mpc. [JPL SBDB](https://ssd-api.jpl.nasa.gov/sbdb.api?sstr=2025%20MD350) listed only 13 measurements ending 19 July 2025. Public Skydex and designation searches located the prior negative survey. OpenAlex and Zenodo returned no designation-specific works. The arXiv endpoint returned HTTP 429. Priority and alternative designations remain unverified.

## Reproduction

Run in a scratch copy of this directory with Python 3.12, NumPy, SciPy, pandas, Astropy, Pillow, requests, DejaVu Sans and a C++17 compiler.

    python replay.py
    python seeds_test.py
    python archive.py
    python check_pixels.py
    python null.py
    python uncertainty.py
    python diff.py
    python visual.py

The first command refits the orbit, checks the forecasts, selection and stored fits, and prints omission tests. The others recompute sensitivity to initial conditions, all 26 fixed-position measurements and the five accepted centroids, the June controls, the two early scans, the difference tests and the visuals. The archive command rebuilds the local det directory from the public inputs. It requires network access. The offline fit, initial-distance and image rendering checks work without det. To rebuild any one detector, run e.g. `python archive.py c4d_190602_070012-50`. Without arguments it requests all 26 [NOIRLab DECam](https://astroarchive.noirlab.edu/) detector files and the [Gaia DR3](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=I/355/gaiadr3) reference tables. It verifies SHA-256 of decompressed float32 pixels. Then run the tests above. `python pscheck.py` verifies the Pan-STARRS background scores and 2019 reference panel using the public STScI stack URLs in psfinal.csv, ps2019.csv, psband.csv and panstarrs.csv. The complete stacks require hundreds of MB. Archive contents and reference catalog ordering can change.

## Images

**first.webp** alternates the 2 June 2019 DECam g image with the earlier Pan-STARRS g stack of the same field. The ring marks the frozen forecast. North is up and east left. The 13.4 arcsec field is smoothed and displayed with independent false-color stretches. Dark pixels include masked values.

**second.webp** shows five different sky fields, with a bar for each omitted date's angular residual. The bars share a 0 to 0.25 arcsec scale. They illustrate a candidate orbit for the previously designated 2025 MD350.
