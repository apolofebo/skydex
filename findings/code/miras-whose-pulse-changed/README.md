# Four red giants whose pulse changed: what each file is

Times in the light curves: Julian date minus 2,450,000 (plates before 1995 are therefore negative).

| File | Content |
|---|---|
| stars.csv | the four stars: Gaia DR4 position, names, period in the Gaia DR4 table of long-period variables, older published periods |
| light_blg225280.csv, light_lmcv1325.csv, light_lmc66916.csv, light_v0646cra.csv | light curves. OGLE I and Gaia G in magnitudes as published; ASAS-SN V and g in millijansky, medians of 5 days, cameras brought to one level; Harvard plates in magnitudes (DASCH DR7, detections without quality flags) |
| windows.csv | which years of which survey each period uses, and the range of periods searched |
| verify.py, quoted.py | measure all periods, write periods.csv and compare every quoted number (standard library, a few seconds) |
| periods.csv | the 28 periods with errors: the points of the figure |
| ogle_bulge_miras.csv | periods of 6,417 Miras that are in both OGLE catalogues of the bulge |
| make_figure.py | draws the figure from these tables |
| searches.json | log of the searches |

## How the numbers come about
- **Period:** the best single sine through 4-day means (3 days for plates) of one survey between two dates. No survey is mixed with another. For OGLE-LMC-LPV-66916, whose pulse has two maxima, a sine and its double frequency are fitted together (column waves of windows.csv): in the OGLE years this explains 0.95 and 0.88 of the variance, a single sine 0.75 and 0.49; the single sine would give 314 and 352 days.
- **Error:** the data are cut into blocks of 20 days, blocks are drawn again at random 200 times, and the error is half the range that holds 68 percent of the periods found. It does not include the true wandering of the star from cycle to cycle, a few percent, in some Miras up to 10 percent over decades (arXiv:2302.02206).
- **No other period fits as well:** within the range searched the next best period explains at most 0.22 of the variance of OGLE-BLG-LPV-225280 in any stretch before 2020, against 0.55 to 0.98 for the best.
- **Two harmonics or a steadily changing period** instead of a sine give the same picture: OGLE-IV alone (2010 to 2016) 221.8 days in mid 2013, falling by 4.2 days per year; Gaia alone 205.9 days in spring 2017, falling by 6.8 days per year.
- **The two OGLE catalogues:** 18 of 6,417 Miras differ by 10 to 40 percent; 5 more differ by a multiple of the period and are left out.
- **Radius:** period proportional to radius to the power 1.94 at constant mass, for pulsation in the fundamental mode (Vassiliadis & Wood 1993, ApJ 413, 641).

## Limits
- OGLE-BLG-LPV-225280: no OGLE data between 2006 and 2010. ASAS-SN is measured at a catalogue star 7 arcseconds away; its images do not separate the two, but until 2020 its flux follows Gaia's magnitudes date by date. After 2020 the period is so close to half a year (182.6 days) that a seasonal effect cannot be told apart by the period alone. The nearest star brighter than Gaia magnitude 16 is 7.9 arcseconds away.
- V0646 CrA: plates from April to October only, none after 1952. ASAS-SN values between 367 and 391 days show the scatter from year to year.
- LMC V1325: grows in steps, not smoothly; OGLE alone gives 421 and 428 days for its two halves. Neither Gaia nor ASAS-SN shows a change by itself.
- OGLE-LMC-LPV-66916: its pulse has two maxima in the OGLE years; the change inside OGLE alone (322 to 339 days) is only 5 percent, the rest comes from the comparison with Gaia. An RR Lyrae star 3.4 arcseconds away is much fainter.
- Lists of changing Miras exist for bright stars; a list we do not know may name one of these four.
