# Two RR Lyrae stars whose second beat led for a while: files

`python3 verify.py` recomputes the quoted numbers in seconds (standard library only), compares them with the tables and with the text of the entry, and stops with an error if one differs. `make_figure.py` draws the figure from the two tables `seasons.csv` (matplotlib, pillow). `searches.json`: catalogues and papers searched for both stars.

Each star has its own folder with its light curves, its tables of results and `measure.py` (numpy), which makes those tables: `j194314/` for PS1-3PI J194314.20+014633.2 and `j083402/` for CSS J083402.0+342405. "Swing" means the full height of the main wave of a beat. ZTF began in spring 2018; in both stars its first full season already shows the second beat ahead, so only ATLAS (J194314) and ASAS-SN (J083402) reach back before the lead.

## PS1-3PI J194314.20+014633.2, folder `j194314/`

In the tables "usual" is the beat of 0.3125 days and "visitor" the second beat of 0.3212 days.

- `ztf.csv`: 1,566 measurements in green (zg) and red (zr), March 2018 to October 2025, from the SNAD copy of the ZTF light curves.
- `atlas.csv`: 3,915 images from Hawaii, Chile and South Africa, cyan (c) and orange (o), 2015 to 2026. A star profile taken from bright stars of the same image is fitted to the star and its Gaia neighbours together; steady stars nearby give the zero point. Magnitudes relative to the median per site and filter.
- `atlas_comparison.csv`: two steady stars of the same brightness (G 15.23 and 15.24, 86 and 289 arcseconds away) that were kept out of the zero point.
- `tess.csv`: sectors 54 (July 2022) and 81 (July and August 2024), half-hour averages in electrons per second. `flux`: light of one pixel, the one of the star farthest from a star of magnitude 10.4 that lies 38 arcseconds away, minus the background. `flat`: the same with slow drifts taken out. Made by `tess_photometry.py` from 11 x 11 pixel cutouts.
- `gaia_dr4.csv`: 74 visits (G), September 2014 to December 2019. `panstarrs.csv`: 43 single images in five colours, 2009 to 2013.
- `measure.py` (numpy) makes `seasons.csv`, `mirror.csv`, `blind.csv`, `arrival.csv`, `limits.csv`, `sampling.csv`, `scale.csv`, `comparison.csv` and `tess_waves.csv`.

Times are modified Julian dates corrected to the Sun, for TESS and Gaia to the centre of mass of the solar system.

### How the beats are measured

One fit per telescope and season: both beats, their first overtones, the wave at the sum of both frequencies and one zero point per series. Both periods are open, 0.3118 to 0.3131 and 0.3202 to 0.3222 days. Gaia and Pan-STARRS have too few points for the extra waves and get the two beats alone. ZTF green counts as green light; ZTF red, ATLAS cyan and ATLAS orange are multiplied by 1.43, 1.08 and 1.52. These factors come from the usual beat in 2021 to 2025 (`scale.csv`, scatter 0.06 to 0.08 from year to year). They act on both beats alike, so no comparison of the two beats depends on them, but the absolute swings carry another 5 per cent of uncertainty. The factors for Gaia (1.25) and Pan-STARRS (r 1.40, i 1.75, z 1.90, y 1.95) are typical values, not measured here. Errors are the scatter of 200 artificial stars with the fitted beats on the same dates, with the leftovers as noise, their sign drawn night by night. `weaker_by_chance95` is what a star without the weaker beat shows in 95 per cent of such trials at most.

### Is the lead of 2018 real?

- **Blind.** One wave, no period assumed, 1.5 to 6 beats per day (`blind.csv`): 0.32114 days in ZTF and 0.32116 days in ATLAS in 2018; 0.3124 to 0.3125 days in every season of both surveys since 2021. In 2019 and 2020, with two equal beats, a daily echo of one of them wins in one survey.
- **Mirrored waves.** A beat that waxes and wanes can have side waves on both sides. `mirror.csv` adds waves at 2u - v (0.3042 days) and 2v - u (0.3304 days) to every fit. In 2018 they have 0.011 and 0.010 mag in ZTF, 0.015 and 0.020 mag in ATLAS, each with an error of 0.007 to 0.009. The lead of the visitor stays: 0.123 +/- 0.012 mag (ZTF), 0.138 +/- 0.018 mag (ATLAS). No swing since 2017 changes by more than 0.01 mag. The ties of 2017 (ATLAS), 2019 and 2020 (both) stay ties. Gaia and Pan-STARRS change by up to 0.05 mag, ATLAS in 2016 by 0.06 mag.
- **Dates.** On the dates of 2018, 1,200 artificial stars with a usual beat of 0.47 mag, alone or with a visitor of 0.08 mag, never show the visitor ahead. 600 stars with two equal beats show a lead of 0.066 mag at most (`sampling.csv`).
- **Comparison stars.** At most 0.017 mag at either period in any season.

### One star, one beat with a side wave, or two beats?

- **Neighbours.** Gaia lists 822 stars brighter than G 20.5 within 200 arcseconds. The nearest is 13.3 arcseconds away (G 19.8), then 15.6 (G 18.0) and 20.7 arcseconds (G 16.1). ZTF resolves about 2 arcseconds, ATLAS about 4 to 5; there none of them falls on the star. In TESS they share its pixels, so TESS swings are not turned into magnitudes. Both beats swing on the pixels of the star (`tess_place.csv`). RUWE is 1.08, no sign of a close companion.
- **Sum wave.** TESS measures light in linear units, where two separate stars give no wave at the sum of their frequencies. It shows 0.35 +/- 0.06 electrons per second there in 2024 (300 other places: at most 0.19) and 0.83 +/- 0.22 in 2022 (95 per cent of other places below 0.34, the highest 1.03).
- **Side wave.** One star whose strength and timing vary together in a regular cycle gives one strong wave on one side and little on the other. The two waves we see are, on paper, the same thing as such a star with a cycle of 11.6 days; no fit can separate the readings. If only the strength or only the timing varied, both mirrored waves would be equally strong, which is excluded. The spacing is 0.0854 to 0.0872 beats per day in every season of ZTF and ATLAS. In 2018 the visitor would be the stronger wave (1.6 times the usual beat in ZTF, 1.7 times in ATLAS), so the star kept time with the visitor in that year.
- **Two modes.** The ratio of the periods is 0.973. Neighbouring radial modes of RR Lyrae stars have about 0.74 to 0.80, so the visitor would have to be a non-radial wave.
- **TESS** also shows a weak wave at 0.3304 days in 2024 (0.33 +/- 0.10, a twentieth of the usual beat) and none at 0.3042 days (0.20 +/- 0.10). The ratio of visitor to usual beat is higher than from the ground (0.40 against 0.29 in 2022, 0.27 against 0.21 in ZTF and 0.25 in ATLAS in 2024). The difference in 2022 is 1.7 times the error of TESS; TESS also sees redder light.

### Before 2018 and after 2025

- **Pan-STARRS, 2009 to 2013**, 22 nights, most of them in 2010 and 2011: usual beat 0.50 +/- 0.04 mag. The visitor does not stand out (12 of 60 other frequency ranges fit better). A steady visitor of 0.2 mag would look as weak as seen in 1 per cent of trials, one of 0.15 mag in 6 per cent (`limits.csv`). A visitor present only in 2012 or 2013 could have been missed.
- **Late 2014 and 2015.** Gaia (34 visits in 13 nights) and ATLAS (30 images in 12 nights) each find the visitor better than 60 other frequency ranges of the same width (`arrival.csv`).
- **ATLAS, 2016**: 138 images in 28 nights, errors of 0.05 mag; the order of the beats is open.
- **2026.** ATLAS finds the visitor with 0.058 +/- 0.011 mag, alike in both halves of the season; chance reaches 0.033 mag.
- **Harvard plates.** 65 usable plates from 1906 to 1952 with a scatter of 0.24 mag decide nothing.

## CSS J083402.0+342405, folder `j083402/`

In the tables "main" is the usual beat of 0.3442 days and "side" the second beat of 0.3523 days. "Mirror" is a wave at the same distance on the other side of the main beat (0.3365 days), "far" one a step further out than the side beat (0.3608 days).

- `asassn.csv`: 2,369 measurements in V (until November 2018) and g (since October 2017), January 2012 to November 2026, from ASAS-SN Sky Patrol V3, default aperture and default quality mask, errors below 0.25 mag.
- `ztf.csv`: 1,446 measurements in green (zg) and red (zr), March 2018 to October 2025, from the SNAD copy of the ZTF light curves.
- `steady_light.csv`: two stars of G 14.7 and 14.9 (target: 14.8), 6 and 8 arcminutes away, from the same two sources.
- `tess.csv`: 3,384 ten-minute averages of sector 47 (December 2021 to January 2022), our photometry in a circle of 1.5 pixels from public full-frame images, as relative flux times 1.0857, one series per orbit.
- `catalina.csv`: 460 measurements, 2005 to 2013. `gaia_dr4.csv`: 55 G measurements, 2014 to 2019 (magnitudes without zero point).
- `seasons.csv`, `halves.csv`, `steady_stars.csv`, `earlier.csv`, `tests.csv`, `tess_fit.csv`, `sum_wave.csv`, `factors.csv`: made by `measure.py` (numpy, about a minute in all).

All times are modified Julian dates corrected to the Sun (ZTF, Catalina) or to the centre of the solar system (ASAS-SN, TESS, Gaia). ASAS-SN's clock runs 69 seconds ahead of ZTF's; this is not corrected.

### How the beats are measured

One fit per survey and season (August to July): main beat with one overtone, side beat, mirror and far wave, one zero point per camera or field and filter. The two beats are free by 0.0002 days, the other two waves sit at the places the spacing demands. Points more than 4.5 sigma off are left out. Seasons with fewer than 50 points are not used: ZTF's 15 points of spring 2018, ASAS-SN's 7 of early 2012, 26 of 2012/13 and 38 of autumn 2026.

Errors come from artificial stars: the fitted waves plus the leftovers, with the sign of the leftovers drawn night by night, 200 per season. `chance95_of_weaker` is what a star without the weaker beat shows in 95 per cent of such trials.

**Green light.** Red ZTF light shows 0.72 +/- 0.01 of the green swing (`factors.csv`). V light lies between the two; from this ratio we expect 0.84 (V = g - 0.58 (g - r)) and use it for the V points of ASAS-SN. Their own ratio, 0.72 +/- 0.07 from the winters 2017/18 and 2018/19, is less certain; with it the ASAS-SN swings before 2018 would be up to 17 per cent larger. One factor acts on both beats alike and does not change their order. The change of filter does not make the takeover: camera br measured in g light on both sides of it and alone shows the main beat ahead in 2017/18 and the side beat far ahead in 2018/19. ASAS-SN and ZTF are not matched to each other: their common size is a result.

### The lead of the side beat

- **Each survey alone, blind.** Among periods from 0.30 to 0.40 days a single wave fits best at 0.3523 days in the seasons 2018/19, 2019/20 and 2020/21 and at 0.3442 days in all others, in both surveys. A wider search (0.2 to 1 day) gives the same in every season except ZTF's last (2025/26, 55 points), where the daily echo of the main beat, 0.2561 days, fits slightly better.
- **Within the seasons** (`halves.csv`). If the main beat had only slipped in phase during a season, a fit of the whole season would show it too weak. In halves of the seasons the picture is the same: the side beat leads in every half from autumn 2018 to winter 2020/21. In spring 2021 the beats are about equal (ASAS-SN 0.17 against 0.19 mag, ZTF 0.18 against 0.16 mag).
- **Start.** In 2017/18 ASAS-SN has 0.21 +/- 0.01 mag for the main and 0.18 +/- 0.01 mag for the side beat; both halves of that winter have the main beat slightly ahead. The dates of equal strength (2018.2, 2021.27, 2021.17) come from straight lines between the seasons; their errors do not include the shape of the change.
- **Timing.** At common periods the surveys see the peaks of the main beat within 0 to 11 minutes of each other (2020/21 to 2025/26), those of the side beat within 1 to 17 minutes (2018/19 to 2021/22).
- **Gaia DR4** has only 23 G points in 2018 and 2019, but its strongest period there is 0.3523 days too; before 2017 it is 0.344 days.

### Could it be something else?

- **Sampling.** The frequencies differ by 0.0666 per day (15.0 days): no day or year pattern. Half a month of the Moon is close, 14.8 days, but the images of the dark half and of the bright half of the month, each fitted alone, show the side beat ahead in all three seasons in both surveys, and TESS sees both beats from space. `tests.csv`: on the real dates of 21 season light curves, 200 artificial stars each with a steady leading main beat (0.25 against 0.10 mag) and with a steady leading side beat (0.09 against 0.23 mag) were read the right way round in 8,399 of 8,400 cases. A star with only one of the beats shows at most 0.06 mag of the other (0.14 mag in 2013/14, 54 points).
- **Mirror waves.** With or without them in the fit the order of the beats is the same in every season; the largest shift is 0.013 mag.
- **The instrument.** The two steady stars show at most 0.045 mag (ASAS-SN) and 0.030 mag (ZTF) at either period.
- **A neighbour.** The nearest source in Gaia DR3 (to G 21) is 49 arcseconds away and has G 18.6. ASAS-SN measures in a circle of 1.5 pixels of 8 arcseconds. Gaia sees a single, point-like source (RUWE 1.00 in DR4).
- **Two pulsating stars in one point of light.** Both beats would simply add up and in linear light there would be no wave at the sum of the two frequencies. TESS shows it: 0.0067, none of 300 other places is as strong (95 per cent lie below 0.0015). ZTF shows it in 2020/21 and 2021/22, ASAS-SN only as a hint (`sum_wave.csv`).

### Blazhko effect or two modes?

- The mirror wave is found without telling the search where to look: in 14 of the 17 season light curves since 2017/18 the strongest further wave on that side is at 0.3363 to 0.3367 days, expected 0.3365 days. It has 0.015 to 0.057 mag in these seasons. In TESS it has 0.027, the far wave 0.001.
- Main beat, side beat and mirror wave at equal distances are the pattern of a modulated (Blazhko) star with a cycle of 15.0 days. Since 2022/23 the two side waves are about equally strong. From 2015 to 2022 the one of longer period was much stronger than the other.
- Two modes of nearly equal period that disturb each other produce the same three frequencies (arXiv:2609.30881). Two radial modes cannot lie so close together (ratio 0.977), so one of them would have to be non-radial.
- Double-mode RR Lyrae stars (RRd) swing in the fundamental mode and the first overtone. For a first overtone of 0.3442 days the fundamental beat lies near 0.46 days. TESS shows no wave above 0.002 between 0.455 and 0.470 days (main beat: 0.19).

### Earlier years

`earlier.csv`: Catalina measured the star on 13 to 16 nights each winter, four images per night. The main beat had 0.38 and 0.34 mag in the first two winters, 0.09 +/- 0.01 mag in 2008/09, 0.32 mag in 2010/11 and 0.02 +/- 0.01 mag in 2012/13, when the star hardly varied (full range 0.09 mag). Artificial stars with the beats of 2018/19 (0.09 and 0.23 mag) are recognised on the dates of every winter in at least 199 of 200 cases, so the side beat did not lead with 0.2 mag then. So few nights cannot separate weak beats well. The 26 ASAS-SN points of 2012/13 allow no more than about 0.2 mag for either beat.

### Limits

- The time before autumn 2018 rests on ASAS-SN and Catalina; ZTF began in spring 2018.
- TESS observed the star in one sector only, after the change.
- ATLAS images of the star exist from 2015 on and are not used here. Pan-STARRS has 72 points spread over 2010 to 2015, too few to tell the beats apart.
