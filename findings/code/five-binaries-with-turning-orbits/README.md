# Five eclipsing binaries whose oval orbits are turning

`python3 verify.py` measures every eclipse time again from the photometry in this folder, repeats the fits and compares them with the tables and with the entry (standard library, seconds).

## Data
- ZTF DR23 light curves, g and r, March 2018 to October 2024; only points without a quality flag. Times are heliocentric (UTC).
- Gaia DR4 epoch photometry, G band, 2014 to 2020; times moved by -87 s to the ZTF clock.
- TESS full-frame images, 7 x 7 pixel TESScut cut-outs, sectors 14 to 84; times moved from BJD (TDB) to UTC. Left out because the star lies off the light-sensitive area: ZTF J220228 in sector 76, ZTF J193906 in sectors 41 and 81.

## Measurement
1. `shapes.csv`: one fit per star to all ZTF points gives the period of the fixed clock, the position of both eclipses and their shape, `1-(1-exp(1-cosh(u/width)))^power`, with a straight drift of each eclipse left free. `main` is the eclipse that is deeper in ZTF r.
2. `eclipse_times.csv`: for each calendar year of ZTF and each TESS sector the shift of both eclipses against the fixed clock (minutes, later = positive). Shape fixed, depth and normal level free. At least five ZTF points within 1.5 widths are required; ZTF J200905 (2019, 2024) and ZTF J193719 (2024) lack a main eclipse for this reason. Errors: where the fit gets worse by one, scaled by the scatter. Drawing the nights (ZTF) or the orbits (TESS) at random gives errors of the same size.
3. The interval is the time from the main to the next second eclipse. It does not depend on the period of the clock, on clock errors or on a delay of the light, because these shift both eclipses alike.
4. `results.csv`: straight line through the intervals of each survey by itself. `chi2_no_change` is the misfit if the interval were constant while both eclipses may shift together freely from year to year (wrong period, or delay by a third star): 429 to 5,452 for 5 to 7 ZTF years, 286 to 2,792 for 4 to 8 TESS sectors. `chi2_line` is the misfit of the straight line. `common_max` is the largest departure of the mean of both eclipses from a steady clock.
5. Gaia alone: shift and drift of each eclipse fitted to the Gaia points only. For ZTF J220228 the visits inside the main eclipse all fall between 2016.7 and 2018.3, so no drift can be measured; the interval at 2017.4 lies near the ZTF line drawn back.

TESS is not a blind search: shape and period come from ZTF. The times are free within 90 minutes.

## Ordinary binaries
`comparison_stars.csv`: ten known binaries from the same ZTF files with both eclipses at least 0.15 mag deep and half a period apart (within 0.004 of the period), drawn at random and measured the same way (one more was dropped because its shape fit failed). An orbit that is round shows no change; none does.

## Direction of the drift
The width at half depth of the main (deeper) and second eclipse is 97 and 174 min in Gaia DR3 2005611845916644480, 98 and 147 in ZTF J200905, 101 and 145 in ZTF J193719, 78 and 147 in ZTF J220228, 184 and 225 in ZTF J193906. The shorter and deeper eclipse happens near the closest approach. An orbit turning in the sense of the motion then shortens the time from this eclipse to the other one. All five do.
From the widths and the interval, the orbits are oval by roughly 0.1 (ZTF J193906) to 0.3 (Gaia DR3 2005611845916644480, ZTF J220228). This is an estimate, not a model of the light curve.

## Limits
- No turning period is given: the data cover a small part of a turn, and the oval shape is only estimated.
- The year-to-year scatter in ZTF J193719 is larger than its errors (both eclipses together stray by up to 6 min in ZTF and 3 min in TESS).
- Gaia and ZTF differ in colour; the shapes come from ZTF, so the Gaia fits are not perfect (scatter up to twice the assumed 6 mmag). Their errors are scaled for it.
- Neighbours: ZTF J200905 has a star of G 15.1 at 4.1 arcsec, ZTF J193906 one of G 18.3 at 2.8 arcsec. The TESS aperture holds several stars. The eclipses have the same depth in ZTF and Gaia, so they belong to the listed stars.
- Gaia DR3 gives automatic temperatures of 7,900 to 9,700 K, so starspots are an unlikely cause.
- The five were found while comparing light curves of 4,461 known eclipsing binaries for changes; this search was not made to be complete for turning orbits.

## Files
`turning.py` measuring functions, `measure.py` writes the two result tables, `tess_photometry.py` makes `tess_eclipses.csv`, `make_figure.py` draws the figure, `searches.json` logs the catalogue and literature searches.
