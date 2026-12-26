# KiDS timing test, before obtaining any new ephemerides

Question. Does the timing match matter for finding objects that the catalog already identifies? This is an external calculation using new ephemerides. The target names came from SkyBoT, and JPL solutions can use overlapping observations. This checks crossmatching, not independent astrometric confirmation, innocence of selection or any orbit change.

Freeze the sample before requesting JPL Horizons. Within large then small table and g,i,r,u in order, use complete provisional asteroid designations recorded by SkyBoT. Rank names by the SHA256 of KiDS-285| followed by the name and select the first three unused names per cell. Use the lowest Number measurement per chosen name in that cell. No replacing misses or failed calls. Show all identities, duplicate nights and rejected rows. Use station 309 (Paranal) observer ephemerides, astrometric positions ICRF, UT. Compare observed J2000 coordinates with predicted coordinates at the following interpretations.

* Epoch as a linear Julian year and independently as a decimal calendar year.
* Epoch as a Julian year minus 364.25 times half the nominal duration for the band. Also use the matched actual ESO midpoint, start and end.
* The 60 arcsecond comparison is motivated by a published Skydex exclusion radius, not by the sample. Compare paired changes and separately report 1 and 5 arcseconds, all distances, including unscored failures. Hold the claim of practical impact unless at least one case in each band is outside 60 arcseconds at the nominal Julian time and within 5 arcseconds at both the adjusted and ESO midpoint times. Do not extrapolate to the full population. Do not claim the published Skydex exclusion used this time test.
