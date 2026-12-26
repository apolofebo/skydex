# WDJ212045.12+143207.11: red swing every 79 minutes

`python3 verify.py` recomputes every number quoted in the entry (standard library, seconds).

## Files
- `ztf.csv`: ZTF light curves from IRSA (catflags 0, error below 0.35 mag), g, r and i, May 2018 to October 2024. `change_mag` is measured from the median of each ZTF object number; points beyond 4.5 robust sigma are left out (4 of 1,562).
- `panstarrs.csv`: Pan-STARRS DR2 detections from MAST (psfQfPerfect above 0.9), May 2010 to May 2014, g, r, i and z; 0.02 mag added to the errors in quadrature.
- `gaia_dr4.csv`, `gaia_dr4_period.csv`: Gaia DR4 G photometry, and the frequencies in `gaiadr4.vari_classifier_feature`.
- `comparison_ztf.csv`, `comparison_panstarrs.csv`: comparison stars (below). `colours.csv`: mean brightness in three surveys.
- `compare.py` makes `comparison_ztf.csv` from ZTF files; `make_figure.py` draws the figure; `searches.json` logs the searches.

## Fits
One sine per colour at 78.72596 minutes. Errors are enlarged where the scatter is larger than the quoted errors. The table in the entry measures every colour in step with the phase of ZTF's green and red light, so no colour chooses its own phase. With free phases Pan-STARRS gives 0.17 ± 0.03 (g) and 0.31 ± 0.05 (r). Times are counted at the Sun; Pan-STARRS times are taken as mid-exposure (TAI). An error of half a minute there would not matter.

## Comparison stars
The 24 stars nearest to the target and the 8 bluest others within 0.2 degrees, with Gaia G 19.6 to 20.3 and no Gaia neighbour (G below 21) within 6 arcseconds. Each was tested at our period and at its own strongest period in red.
- 27 have at least 100 points in both g and r. In none is red significant (5 sigma) and above green as clearly as in our star (5.7 sigma).
- At 78.7 minutes none of the 27 swings by more than 0.04 mag in red. At their own strongest period most show waves of 0.2 to 1 mag at one sidereal day (1,436 minutes) or half of it, echoes of the nightly rhythm; there red is nowhere above green as clearly as in our star.
- Resampling the ZTF points of our star (bootstrap) gives red above green at 4.9 sigma instead of 5.7.
- The closest is Gaia DR3 1759422121468471552 with 5.68 sigma. Its period, 359.0 minutes, is a quarter of a sidereal day, an echo of the nightly rhythm, and its red swing is 0.04 mag.
- The other 5 have too few green points. In red none of them shows a wave at our period (at most 1.8 sigma).
- 25 stars have at least 8 Pan-STARRS exposures in each of g, r and i. The quoted errors describe them well: red minus i scatters by 0.9 of its error.

## Limits
- Pan-STARRS red rests on 12 exposures in 7 nights. Alone it gives red above i at 3.2 sigma and red above green at 2.2 sigma.
- ZTF has only 67 points in i.
- At twice the period (157.45 minutes) ZTF's red light shows 0.04 ± 0.02 mag, not significant. An orbit of 157 minutes with two equal humps is not excluded.
- Colours: the filters of one survey were not all used at the same moment, so mean colours of a varying star are uncertain by some hundredths of a magnitude.
- The comparison with a smooth spectrum uses a blackbody, not a model of a white dwarf atmosphere.
- Gaia DR3 lists no other star within 6 arcseconds. The infrared source seen by WISE near the star is blended with a faint neighbour 5 arcseconds away and is not used.
