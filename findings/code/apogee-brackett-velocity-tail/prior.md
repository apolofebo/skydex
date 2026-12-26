# Known emission and velocity checks

[Campbell et al. (2023), §2.2.1](https://doi.org/10.3847/1538-4357/aca324) explicitly warned that strong emission can degrade APOGEE visit velocities. Their Table 2 covers Brackett emitters across DR17, including sources outside their young-star sample. [Chojnowski et al. (2015)](https://doi.org/10.1088/0004-6256/149/1/7) had already characterized APOGEE Be stars. The contribution here is to quantify the discrepancy in the extreme hot-template velocity tail and test it on additional visits. No new emitters or corrected stellar velocities are claimed.

Matching exact APOGEE identifiers to Campbell and 2MASS identifiers to Chojnowski gives the following counts. A catalog match can be on a different date.

| DR17 selection | Sources | Chojnowski | Campbell | Either |
|---|---:|---:|---:|---:|
| Extreme hot templates | 352 | 38 | 252 | 254 |
| First visit passes emission rule | 219 | 26 | 205 | 207 |
| Both visits pass | 120 | 20 | 118 | 118 |

Requiring the same identifier, plate, MJD and fiber gives 242 first visits in Campbell, with 235 tabulated neural-network line centers. All 235 differ from VHELIO1 by over 300 km/s. Campbell flags 194 as double-peaked. Among the 219 first-visit positives there are 198 published centers, 181 within 120 km/s of our median peak. For the 35 with NN-Good = 1, all 35 agree within 120 km/s. Median absolute differences from the published centers are 14 km/s for our peaks and 839 km/s for VHELIO1.

These are alternative measurements on the same exposures. Campbell used rest-centered windows and a selected training sample. Their center estimates can differ from peaks in split profiles. Neither method gives the stellar center-of-mass velocity.

[Quispe-Huaynasi et al. (2022), §2.2](https://doi.org/10.3847/1538-3881/ac90bc) imposed strict quality cuts before selecting high Galactocentric speeds. Applying just three of their cuts in sequence leaves eight of our 352 with VERR below 1 km/s, five with multiple visits and zero with VSCATTER below 1 km/s as well. This checks only the selected tail. It cannot measure completeness for genuine high-speed stars.

Checked 2026-12-25 UTC against Skydex’s index, arXiv, Crossref, OpenAlex and CDS VizieR. Several literature queries timed out or were rate limited. We found no identical audit in the results inspected and claim no priority. Missing catalog overlaps do not establish novelty.

Run `python prior_match.py` offline alongside first.csv, last.csv and prior_matches.csv with pandas and requests. Add `--fetch` to rebuild the matches from VizieR J/AJ/149/7/tablea1 (261 rows) and J/ApJ/942/22/table2 (9,733 rows).
