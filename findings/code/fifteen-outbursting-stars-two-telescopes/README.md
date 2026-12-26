# Fifteen outbursting stars, each seen by two telescopes: what each file is

The files come in three groups, marked by the first letters of their names:
- `ml_`: KMT-2017-BLG-1653 and CX154, two stars on lists of microlensing events;
- `wz_`: four likely WZ Sagittae stars and three candidates that TESS saw from the start of the outburst;
- `dn_`: five dwarf novae and the WZ Sagittae star candidate J143705.3-415945.

`fifteen_stars.csv` has one row per star for all of them.

Times: `ml_` files give HJD minus 2,450,000 (days), MJD for VVV, and JD (TCB) minus 2,450,000 for Gaia. `wz_` and `dn_` files give BTJD = BJD (TDB) minus 2,457,000. "Day 0" = the top in TESS. Dates are UT.
Magnitudes: TESS (Vega) = 20.44 - 2.5 log10(electrons per second); add 0.36 for AB. ATLAS, ZTF and DECam are AB, ATLAS = 23.9 - 2.5 log10(microjansky). Gaia G and NEOWISE W1 are as published (Vega). KMTNet I has an approximate zero point.

| File | Content |
|---|---|
| fifteen_stars.csv | the table of the entry: position, date, rise, telescopes, period, type and its grade, what was known before |
| verify.py | recomputes the quoted numbers (standard library, a few seconds) |
| results.json | numbers that verify.py does not recompute |
| searches.json | log of the catalogue and literature searches, and what was not checked |
| make_figure.py | draws the figure from these tables |
| ml_stars.csv, ml_outbursts.csv | the two stars and their six outbursts |
| ml_kmt1653_ogle2.csv | OGLE-II difference flux and I magnitude, 1997 to 2000 (object 193 of field BUL_SC4). The magnitudes include the light of a reference star |
| ml_kmt1653_vvv_ks.csv | Ks magnitudes of the star and three neighbours (VVV, VIRAC2 reduction), one row per image |
| ml_kmt1653_kmtnet_2017.csv, ml_kmt1653_kmtnet_2021.csv, ml_cx154_kmtnet_2019.csv | KMTNet pySIS difference flux, nightly means per telescope and field, with the median I magnitude. C = Chile, S = South Africa, A = Australia |
| ml_kmt1653_gaia_dr4.csv | Gaia DR4 G band |
| ml_cx154_ogle.csv | OGLE-IV I band, February 2016 to September 2019 |
| ml_cx154_swift.csv | Swift XRT counts (0.3 to 10 keV) within 47 arcsec of CX154, and in a ring of 60 to 300 arcsec |
| ml_lens_test.py, ml_lens_test.json | single-lens fits (needs numpy and scipy) |
| wz_stars.csv, dn_stars.csv | one row per star: position, start or top, quiet brightness, rise, periods, second telescope, who reported it |
| wz_tess_*.csv | TESS light curves: electrons per second above the quiet level, error, brightness of the sky. 200-second images for J200349.9-713648 and AT 2025hop, 10 minutes for J054133.0+345246, 30 minutes for AT 2019rj, AT 2019box and AT 2019sbx, one-hour means for J180613.2-680513 |
| dn_tess_*.csv | the same with the sector. 30-minute images as they are for J143705.3-415945, J054712.5-522121 and all sectors before 27; 10-minute means for sectors 87 and 94; 20-minute means for sector 106; 30-minute means for sectors 34, 68 and 95; sector 39 in 10-minute images |
| wz_atlas_nights.csv, dn_atlas_nights.csv | ATLAS brightness, nightly means, with 3-sigma limits where the star is not seen |
| wz_atlas_images_with_tess.csv | single ATLAS images of AT 2019rj and AT 2019box taken while TESS watched |
| wz_ztf_alerts.csv | ZTF alerts of AT 2025hop, AT 2019rj and AT 2019sbx (ALeRCE) |
| dn_gaia_dr4_brightness.csv | Gaia DR4 brightness of three stars at each passage |
| dn_decam.csv | DECam brightness of J063440.4-481213 (own measurement) and J045733.6-360218 (NSC DR2; time = start of the exposure) |
| dn_asassn_nights_j045733.csv | ASAS-SN: extra light of J045733.6-360218 and its bright neighbour together, night by night |
| dn_neowise_j054712.csv | NEOWISE single exposures near J054712.5-522121 |
| dn_period_search.py | the superhump periods with errors (needs numpy and scipy) |
| measuring_scripts/ | from the public files and images to these tables. Given for reading: they expect the image cutouts, which are public but not in this folder. wz_j200349_*.py were written separately from the other wz_ scripts |

## How the quoted numbers come about
**Grade of the type** in the table: how sure the type is, from the light alone (high, middle, low).

KMT-2017-BLG-1653 and CX154
- **Length:** time between the first and last night brighter than a tenth of the top (1998, 2017). For 2012: first and last night brighter than Ks 16.25.
- **Single lens:** a point lens in front of a point source. The lensed light may be any part of the quiet star's light, up to 1.2 times all of it; every telescope has its own scale and zero level. The typical misfit is the median distance in magnitudes on nights above a tenth of the top. The scatter compares each night with the two around it.
- **Extra light in 1998:** the top minus the quiet level, turned into a magnitude: I 17.3.
- **Swift:** six visits to CX154 in 2019, 689 seconds in all, 3 photons. The ring gives 0.6 background counts in the circle with the same energy cut and 0.9 without it: "about 1".

WZ Sagittae stars and candidates in TESS from the start
- **Start:** first of two points in a row above 3 times the scatter of the quiet days. Points are 30 minutes long (20 minutes for AT 2025hop, one hour for J180613.2-680513). It is the time when TESS shows the light for sure; the true start is earlier by hours, for AT 2019box perhaps by a day.
- **Rise:** quiet magnitude minus top, both AB. i band where there is one; r limits for AT 2025hop (Legacy Surveys DR10) and AT 2019sbx (faintest Pan-STARRS neighbours). AT 2019box: V and R from KS4.
- **Periods:** a smooth curve is taken off, then a wave with one or two harmonics is fitted; errors from resampling the data.
- **47.1 and 48.1 minutes:** images 30 minutes long show such waves exactly like waves of 82.65 and 79.73 minutes. ATLAS images last 30 seconds and tell them apart. AT 2019rj: chi-squared 12 for 79.7 minutes, 181 for 48.1, 32 without a wave (10 degrees of freedom). AT 2019box: 6, 25 and 7, so ATLAS disfavours 47.1 minutes but does not show the wave by itself.
- **Wave heights:** 0.06 mag for J200349.9-713648, 0.2 to 0.3 mag for the others, corrected for the blur of 30-minute images. The second hump is sure for J200349.9-713648 and AT 2025hop; for AT 2019rj ATLAS wants it too (its chi-squared falls by 10 with it); for AT 2019box it is only a hint.
- **Later wave of AT 2025hop:** none of 54 empty places and other stars shows one as strong. With the residuals scrambled in blocks of 2.4, 6 and 12 hours, 0, 0 and 3 of 400 sets reach its strength. For AT 2019box (84.0 +- 0.3 minutes, days 10 to 22) it is 1, 6 and 15 of 400: only a hint, not used in the entry.
- **Other stars in the same images:** highest power between 75 and 90 minutes 0.116 for AT 2025hop against 0.022 for the best of 92 stars, 0.390 against 0.075 (134 stars) for AT 2019rj, 0.143 against 0.047 (195 stars) for AT 2019box. J200349.9-713648: gain in chi-squared 174 against less than 24 for 72 stars on the same detector and 224 on another detector of the spacecraft.

Dwarf novae and J143705.3-415945
- **Top:** the brightest quarter-day mean in TESS. **Rise:** quiet i magnitude minus top, both AB. Quiet i from the Legacy Surveys DR10; for J143705.3-415945 the 3-sigma limit of DECam images of 2015 (r fainter than 24.8 in 2013 gives a rise of more than 6.7).
- **Superhumps:** a smooth curve with a knot every half day is fitted together with a wave of one or two harmonics; errors from exchanging the residuals in blocks of one cycle.
- **J143705.3-415945 in ATLAS:** o 19.6 on 8 to 16 May 2019 (5.8 sigma), o 20.6 on 22 to 28 May (3.4 sigma, four nights together). In 582 other week-long windows and places the highest value is 2.6 sigma.
- **J054712.5-522121:** images 30 minutes long show waves of 43.2 and 23.0 minutes exactly like one of 98.1 minutes. Two Gaia measurements 107 minutes apart inside the outburst differ by 0.018 +- 0.007 mag; the 98-minute wave predicts 0.00, the 43.2-minute wave 0.14 +- 0.02, the 23.0-minute wave 0.12 +- 0.04. Second, on the first day the period is 100.7 minutes, then 98.1, as superhumps do; read the other way it would grow from 42.7 to 43.2 minutes. Both speak for 98 minutes.
- **J063440.4-481213 in DECam:** ten z images in 28 minutes on 8 January 2025. Against the wave measured in TESS alone (level free, 0.004 mag added to the errors) chi-squared is 17, against steady light 179. The images cover a quarter of one cycle.
- **J045733.6-360218:** eleven long outbursts in ASAS-SN began on 2018-04-13, 2019-02-02, 2020-01-04, 2020-09-17, 2021-07-07, 2022-03-07, 2022-11-11, 2023-09-18, 2024-05-08, 2025-01-09 and 2025-08-28; those of 2020-09, 2024-05 and 2025-01 are cut by gaps.
- **J034712.2-825447:** intervals between the first bright nights of the 16 outbursts, from 86 to 135 days, mean 111; 9 of 14 lie within two weeks of the mean. One interval of 206 days contains a hole of 14 days in the data (May 2024) where an outburst was due.

## Limits
- KMT-2017-BLG-1653, 2012: the neighbours, too, come out up to 0.2 mag brighter on the brightest nights, so the true rise in Ks is 0.4 to 0.6 mag. Against the average of 45 neighbours within 30 arcsec the star is 0.55 mag brighter on three nights of August 2012, 0.34 mag on 1 September and 0.68 mag on 9 October 2014; quiet nights scatter by 0.09 mag.
- KMT-2017-BLG-1653, 2014: two dates with three images each. 2021: only the rise; taken alone, a lens would fit it as well.
- KMT-2017-BLG-1653: public light curves have gaps from 2001 to 2009 and after 2021, so there may be more outbursts. KMTNet pages give the position of the nearest catalogue star, not a measured centre. That all five outbursts belong to one star rests on the OGLE-II, VVV and Gaia positions and on the small chance (0.0002) of a second event so near. The quiet star is blended; its colours in catalogues are not safe. The faint X-ray source 4XMM J175451.1-301018 may be this star or a neighbour.
- CX154: an unresolved star adds light to the quiet level, so the rise of 3.75 mag is a lower limit. An M giant lies 3.5 arcsec away. OGLE ends on 28 September 2019 and KMTNet on 21 October 2019, before the end of the outburst. Its colour stayed the same to about 0.1 mag, as in a lens; the case against a lens rests on the shape. Lenses made of two bodies were not fitted. Two sources behind one lens were: chi-squared per night 90, against 109 for one source.
- J200349.9-713648: TESS data end two days after the top. No ATLAS image from the first 13 days. In ATLAS the 83-minute wave can be neither confirmed nor excluded. Images are 1 to 6 days apart, so there may be more than four rebrightenings. After day 95 a single point of 4.4 sigma (day 141) stands alone among limits and is not counted.
- J180613.2-680513: a wave of 0.07 mag (60 to 100 minutes) would have been found; none is there up to day 9. The last TESS days depend on the treatment of the sky by about 0.3 mag.
- J054133.0+345246: no wave of 2 percent or more (half amplitude) in the first 3.5 days. The outburst ended after 16 days, short for a WZ Sagittae star. ATLAS has no image between days 18 and 25 nor between days 28 and 41, so a short rebrightening could be missed.
- AT 2019sbx: no wave of 3 percent or more (half amplitude) in the first 4 days. Swift BAT lists no X-ray source at the place in October 2019; a faint or soft one would have been missed. Gaia's coarse spectrum is smooth and blue. An X-ray binary is unlikely but not excluded.
- J143705.3-415945: the TESS zero level comes from the images before the outburst and from those of 11 to 20 May 2019 (BTJD 1614.8 to 1623.9), so the values of dn_tess_j143705.csv in those days are zero by construction: a tail of 2 to 3 electrons per second, as ATLAS suggests, would vanish there, and the TESS values from day 2 on would then be too low, by up to 1.5 electrons per second on day 5. TESS can neither show nor exclude the late light, which is in ATLAS alone.
- J143705.3-415945: no superhumps, but in 30-minute images only half amplitudes of about 12 percent would have been found reliably. ATLAS would have met a second outburst since 2016 with a chance of 57 percent.
- J023100.5-791320: ATLAS has gaps of up to 62 days, so outbursts can be missing. The orbit is estimated from the superhumps (2.19 to 2.25 hours), not measured. A steadily changing superhump period describes the data nearly as well as two periods.
- J045733.6-360218: the outburst of August 2026 is in TESS alone. TESS and ASAS-SN measure the star together with its neighbour of G 15.4; Gaia and DECam separate the two. The two may be a pair: their motions agree within 1.8 sigma (by chance in about 2 of 10,000 cases), but Gaia flags the faint star's astrometry as unreliable.
- J034712.2-825447: no wave of 4 percent or more (half amplitude) between 36 minutes and 8 hours.
