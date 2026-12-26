# Five dwarf novae seen by TESS: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here; `--blind` also searches J114358 from 5 to 60 cycles per day. `make_figure.py` draws the figure (numpy, matplotlib, Pillow).

J114358 is short for 2SXPS J114358.8-690700 = Gaia DR3 (and DR4) 5234187759307526912.

## Tables

| File | Content |
|---|---|
| `stars.csv` | The five stars: positions, other names, quiet brightness, parallax, Gaia DR4 classes |
| `outbursts.csv` | All 39 outbursts we know of. Lines with the same number belong to one outburst. The time is that of the measurement; for TESS it is the peak in Gaia J0856-7423, AT 2022iwn and ZTF19actnsda, and the beginning in ZTF20aavtfxl and J114358 (see the last column) |
| **Gaia J0856-7423, AT 2022iwn, ZTF19actnsda** | |
| `tess_light_curves.csv` | Eight outbursts in TESS, averaged over 2 hours (sector 27: 6 hours), above the quiet level, in electrons per second |
| `tess_checked_days.csv` | Days in each TESS sector on which an ordinary outburst would have been found, and outbursts seen |
| `gaia_dr4_passes.csv` | Gaia DR4 epoch photometry. Quiet BP and RP values are close to noise |
| `gaia_visits.csv` | All passes of Gaia over Gaia J0856-7423 and AT 2022iwn, from the epoch photometry of 14 constant neighbours each, and whether the star was recorded |
| `ztf19actnsda_ztf_points.csv` | ZTF light curve of ZTF19actnsda (IRSA), images marked bad by the survey (catflags 32768) left out |
| `gaia_j0856_tess_sector93.csv` | Gaia J0856-7423 in TESS sector 93, every 200 seconds: quiet days, then the long outburst with superhumps |
| `gaia_j0856_superhump_measurements.csv` | Three measurements of its superhumps, each with its own light curve from the same TESS images |
| **ZTF20aavtfxl** | |
| `ztf20aavtfxl_tess_light.csv` | Brightness of the star and of four empty places 3 pixels away in TESS sectors 24, 48, 77 and 78, in electrons per second above the quiet level. Sector 78 in 10-minute averages, the others image by image |
| `ztf20aavtfxl_tess_sectors.csv` | The 42 TESS sectors with the star's position, and what they show |
| `ztf20aavtfxl_quiet_stretches.csv` | Strongest wave between 75 and 110 minutes in 186 stretches without an outburst |
| `ztf20aavtfxl_ztf_images.csv` | The star measured in 675 ZTF images on 594 nights, March 2018 to February 2026 |
| `ztf20aavtfxl_outbursts.csv` | Length and kind of the nine outbursts |
| **J114358** | |
| `j114358_tess_humps.csv` | Light of the star in every usable 200-second image of the two long outbursts (May 2023: 5,428; January 2026: 4,050), and its smooth level (straight line plus curve plus hump, fitted within 0.35 days) |
| `j114358_tess_hourly.csv` | The same light hour by hour for sectors 11 (images every 30 minutes), 65 and 99 |
| `j114358_hump_times.csv` | One sine wave fitted to every four cycles: `late_by_cycles` counts against a clock of 0.0643 days, larger is later; `half_swing` is a share of the light |
| `j114358_local_periods.csv` | Period (wave with one overtone) in stretches of 1.2 to 1.7 days, errors from redrawing whole cycles |
| `j114358_controls.csv` | Half swing at the mean period at the star and at 16 places per outburst, 63 and 95 arcsec away, each fitted together with the star |
| `j114358_gaia_epochs.csv` | All 92 passes of Gaia DR4 epoch photometry; times are days since 2010.0 (BJD in TCB minus 2455197.5) |
| `j114358_extract_tess.py` | Measures the star in public TESScut files |
| `j114358_leftover_signal.py` | Looks for what is left once the humps are removed |
| **All** | |
| `searches.json` | Log of the catalogue and literature searches, star by star |

TESS times: BTJD = BJD_TDB - 2457000. Magnitude in the TESS band = 20.44 - 2.5 log10(electrons per second); for J114358 minus 0.18 (see there). Lengths in whole days are the time above about a tenth of the peak. In the figure the top of the hump stands at half a cycle.

## Gaia J0856-7423

Ten outbursts: six in Gaia, four in TESS, never both at once.

- **The long outburst.** The rise began at BTJD 3850.23 +- 0.03 (2025-06-23, 17:31 TDB). The top, TESS magnitude 16.6 to 17.0 depending on the method, came on 24 June at about 14 h. The data stop at BTJD 3856.05, before the end. After BTJD 3854.6 scattered light makes the level uncertain. Only TESS recorded this outburst: Gaia's published data and SkyMapper end earlier, ZTF does not reach this declination.
- **Period.** 2.132 +- 0.005 h (0.0888 d) is the mean over BTJD 3851.5 to 3854.8. The light curve shipped here gives 2.1325 +- 0.003 h, the third measurement 2.135 +- 0.01 h. The search covered 1 to 8 hours without a preferred value.
- **Strength and growth.** In the first day and a half of the outburst the wave is weak or absent (about 2%). It is clear two days after the rise began. Half amplitude 12% once grown; 10.6 +- 0.7% as a mean over BTJD 3852.0 to 3854.6 in the light curve here. From top to bottom 0.25 to 0.26 mag. The rise is steeper than the fall.
- **Chance.** In the light curve here the wave improves the fit by 202 in chi-squared. The best of 300 copies with shuffled 40-minute blocks reaches 58, over all periods. At 23 places more than 4 pixels (84 arcsec) away the value at this period is at most 10. Closer in, neighbours within one pixel show the same wave more weakly, because the star's light spills over them; the fitted place (below) belongs to the star.
- **Quiet light** of the same sector shows nothing at this period.
- **Place.** The periodic light lies 1 +- 1.5 arcsec from the star in one measurement and 4 arcsec in the light curve here, on the side away from the nearest Gaia neighbour (7.6 arcsec, G 20.9, constant in Gaia DR4). A further fit, on 25 x 25 pixels with all Gaia stars modelled, gives 0.9 +- 1.3 arcsec; there the neighbour at 7.6 arcsec fits worse by 65 in chi-squared and every other one by 80 or more.
- **Not a neighbour.** In the quiet light of sectors 10, 37, 63, 64, 66 and 90 the wave stays below 0.3 electrons per second at the star's place, against 3 to 4 in the outburst. A pulsating or eclipsing neighbour would show it there too.
- **Why superhumps.** An orbital wave would not grow from almost nothing within two days. One long outburst with superhumps makes the star probably an SU UMa star.
- **Expected orbit.** 0.9192 x 127.9 min + 5.39 min = 123 min = 2.05 h, after Gaensicke et al. 2009 (scatter about 2 min). An estimate, not a measurement; photometry in quiet light could show the orbit itself. The superhump period is long for the class but no record: 8 of 29 stars in arXiv:2609.12461 have similar or longer ones.

## ZTF20aavtfxl

Also AT 2017fpa = ATLAS17ivx. Nine outbursts: one in ATLAS alone, eight in ZTF, three of them also in TESS.

### Outbursts

| First seen | Length | Brightest in ZTF | Seen by |
|---|---|---|---|
| 21 July 2017 | unknown | before our ZTF images (ATLAS reported 18.3) | ATLAS, one alert |
| 21 November 2018 | 14 days or more | r 17.3 | ZTF, two images |
| 22 April 2020 | 16 days | g 17.3 | TESS, ZTF |
| 24 March 2021 | 4 days at most | g 19.0 | ZTF, one night |
| 2 April 2021 | 11 to 13 days | g 17.8 | ZTF |
| 18 February 2022 | 3.5 days | g 17.5 | TESS, ZTF |
| 17 March 2023 | unknown | g 18.8 | ZTF, one night |
| 19 April 2024 | 15 days | g 17.4 | TESS, ZTF |
| 18 January 2025 | under 4 days | g 18.5 | ZTF, one night |

- **Size.** From g 23.4 in quiet to g 17.3, about 280-fold. The quiet star: Legacy Surveys DR9, g 23.43, r 23.43, z 23.13, at 0.1 arcsec from the outbursts. Gaia does not list it.
- **The outburst of 2017** is known only from the alert of ATLAS: AT 2017fpa, 2017-07-21.389, magnitude 18.3, type unknown, no host, 0.6 arcsec from our position. The magnitude is the reported one, without a filter in the list we read, and not measured here. The length is unknown. Our first ZTF image dates from March 2018 and our first TESS sector from August 2019, so neither could show it.
- **No fixed rhythm.** The four long outbursts known began about 520, 345 and 1,113 days apart. Those of unknown length (2017 and 2023) may be long as well.
- **Completeness.** From March 2018 to February 2026 eleven stretches of 13 to 63 days (311 of 2,876 days together) had no usable image from either telescope; a long outburst could hide there. Short ones could also slip between ZTF nights.
- **The outburst of 2018** rests on two ZTF images. That of 21 November (r 17.32) shows a round star as sharp as its neighbours, 0.04 arcsec from the place. That of 5 December, 14.0 days later, is blurred to 5.8 arcsec but shows the star again: g 18.61 +- 0.08, 13 standard errors, 0.5 arcsec from the place, with the neighbour's light taken out. ZTF's own alert records also count a raw detection at that moment. So it was neither a cosmic ray nor an asteroid. It began between 14 and 21 November and was over by 29 December. In 2020 the star stood at much the same brightness (g 18.7) 14 days after it was first seen. Two separate outbursts so close together would be a rare coincidence for a star that erupts about once a year.

### Method

- **TESS.** Cutouts of 13 by 13 pixels from the full-frame images (MAST TESScut), 42 sectors, 40 of them usable (2019 to 2024). In every image a star-shaped profile at the star's place plus a tilted background was fitted to the pixels within 3.7 pixels; the quiet level of the same sector was then subtracted. The neighbour of G 18.8 at 4.6 arcsec stays constant in ZTF and drops out with the quiet level. In sectors 57 and 84 the star lies off the usable pixels. A second measurement, three by three pixels minus a ring, shows the same outbursts and, more weakly, the same period.
- **ZTF.** One image per night and filter around the outbursts, otherwise one about every four days, always the deepest. The star and its neighbour were fitted together at fixed places. The 52 images that also gave a public alert agree with the alert to 0.01 mag (median). Magnitudes need 5 standard errors; the rest are 3-sigma limits. On 17 nights inside the longer gaps, 21 further images (four of them in the i filter) were measured with a second program: the same model, with the brightness scale set by Pan-STARRS1 stars. On ten other images the two programs agree within 0.03 mag in g and 0.08 mag in r.
- **Period.** The slow fading (running median over half a day) was removed, then a sine wave fitted for each period. 2020: BTJD 1963.0 to 1968.1. 2024: BTJD 3421.0 to 3423.6.

### The 89-minute humps

- 2020: 88.89 +- 0.08 minutes, or 89.15 if the stretch runs to BTJD 1970. 2024: 89.46 +- 0.26. Two further extractions from the same TESS images gave 89.0 and 89.1 for 2020 and 89.4 and 89.7 for 2024. The quoted 89.0 +- 0.2 and 89.5 +- 0.3 cover this spread, and the two years agree within the errors.
- Size: 5.6 +- 0.7% and 5.7 +- 0.7% either way. The half-hour images of 2020 flatten an 89-minute wave to about 82% of its true size, so the true value there is near 7%.
- Growth: 3.2 +- 1.3% in the first day of 2020 and 6.5 +- 0.8% on days 2 to 4; 3.1 +- 1.0% and then 8.5 +- 1.1% in 2024. In the second half of the 2020 outburst the star is fainter and the wave is lost in the noise.
- False alarm: none of the 40 quiet stretches of 5.1 days with half-hour images and none of the 146 of 2.6 days with 200-second images, at the star's own place, reaches more than about a third of the strength (7.3% against 22.8%, 1.7% against 5.1%). The four empty places show nothing at this period during the outbursts.
- Alias: half-hour images cannot tell 88.9 from 45.2 minutes, so 45 minutes would also fit 2020. The 200-second images of 2024 rule it out: nothing stands at 45 minutes.
- Shape: with 200-second images the hump has a second harmonic of about a third of its size (2.7 standard errors): a hint of a lopsided hump, common in superhumps.
- The short outburst of 2022 was too faint for a test (3.0 +- 1.7%).
- Single humps cannot be seen one by one in these data. They stand out only when many are averaged.

### Orbit, companion, distance: estimates

- Orbit = 0.9192 x superhump period + 5.39 minutes (Gaensicke et al. 2009, arXiv:0905.3476, equation 1): 87.1 and 87.6 minutes. A usual excess of 1 to 4% gives 85.6 to 88.6. This is just above the 80 to 86 minutes where such pairs crowd at their shortest orbits.
- A star that fills its room on an 87-minute orbit has a mean density of about 53 g/cm3. An ordinary red dwarf with that density has about 0.13 solar masses; the companions in such pairs are somewhat inflated, so lighter: about a tenth of the Sun or less. That is a very light red dwarf, or a brown dwarf if the pair has already passed its shortest orbit.
- Distance from the usual peak and plateau brightness of long outbursts (Patterson 2011, arXiv:0903.1006, equations 7 and 8), with 0.11 mag of dust: 3.1 to 3.7 kpc (10,000 to 12,000 light-years) from 2020, 3.0 from the brighter image of 2018. The rule itself scatters by about 0.4 mag, 20% in distance. Height above the disc of our galaxy: 5,300 to 6,500 light-years.

### Limits

- Late in the 2020 outburst TESS runs up to half a magnitude brighter than ZTF. Its background drifts by one or two electrons per second there.
- TESS has no data for the middle of the 2024 outburst (BTJD 3423.6 to 3434.3).
- The humps are measured by TESS alone; ZTF looks too rarely. A spectrum taken in an outburst, at magnitude 17 to 18, should show the hydrogen of the disc. Fast photometry from the first night of a long outburst would sharpen the period and show how it changes.

## J114358

### Outbursts

| Outburst | Seen by | Brightest | Length |
|---|---|---|---|
| 27 November 2014 | Gaia | G 15.1 | seen in two passes, 1.8 hours apart |
| 18 August 2015 | Gaia | BP 15.3 | seen in one pass, in blue and red light and by the on-board detector (G about 15.2) |
| 11 May 2019 | TESS | T about 15.6 | about 3 days |
| 16 to 31 May 2023 | TESS | T 15.0 | 14.5 days, superhumps |
| January 2026 | TESS | T about 15.3 in the first images | only the fading seen: began before 5 January, ended in a gap between 15 and 22 January; superhumps |

- TESS sectors 37, 38, 64 and 100 (April and May 2021, April 2023, February 2026), measured in 3-hour steps, show no outburst brighter than about T = 16.6. Two small rises in sector 100, each on the last day before a gap, come from stray light: the whole field brightens and no point source appears at the star.
- Gaia DR4 ends in January 2020, so Gaia did not see the outbursts of 2023 and 2026. Gaia passes of 19 May 2016 (G 18.5 and 18.6) and 7 December 2019 (G 18.8, one pass) are brighter than usual and are not counted as outbursts here.
- The outburst of 2015 rests on one pass, seen in blue (BP 15.29) and red (RP 14.95) light, without a G value in the epoch photometry. Gaia's on-board detector saw it as well: table `gaiadr4.onboard_detection_af_xp`, transit 36414894868935943, lists a source 0.1 arcsec from the star with the brightness code 369, the same as in the second pass of 27 November 2014 (G 15.26). The star's 91 passes with a G value turn this code into G = 15.2 +- 0.1. The colour (BP - RP = 0.33) also equals that of 2014 (0.30 and 0.35). In this crowded field single blue or red values can be wrong (RP 15.37 on 4 July 2019 with G 20.0 in the same pass), so one band alone would not count.

### Method

- Every TESS image is fitted with a point source at the Gaia position, the average quiet image of the sector, small shifts and changes of scale of that image, and a sloping background. The pointing columns of these files are zero, so the drift comes from the pixels. Times are the middle of the exposure.
- TESS magnitudes: 20.44 for one electron per second, minus 0.18 for the light outside the narrow source model (from the light within 2.5 pixels at the top of 2023). Uncertain by about 0.15.
- The zero of the light moves by up to about 20 electrons per second when the images drift, because a star of T = 10.7 stands 60 arcsec away. This makes the step on 12 January 2026 and the values below zero at the end of May 2023. It changes the size of the humps in percent when the star is faint, not their period. The table's 2026 swing after the step (10% and more) is therefore not quoted.
- The sum of the light added in the outbursts lies 1.0 arcsec (2023), 6.5 arcsec (2026, pulled by drift) and 1.8 arcsec (2019) from the star; the periodic light alone 2.8 and 1.8 arcsec. One TESS pixel is 21 arcsec. Gaia shows no other star within 13 arcsec, and none brighter than G = 20.5 within 18 arcsec.

### Superhumps

| | May 2023 | January 2026 |
|---|---|---|
| Mean (error of the fit only) | 0.06425(1) d | 0.06431(1) d |
| Same stretch of the fade (45 to 105 electrons per second) | 0.06432 d | 0.06428 d |
| First day | 0.0648(1) d | not seen |
| Then | 0.06404(2) d for three days | 0.06418(2) d for three days |
| Then | 0.06445(4) d for three days | 0.06452(3) d for four days |
| Last | 0.06399(4) d for four days | 0.06409(5) d for three days |
| Lengthening in the middle part (days per day) | 1.3(1) x 10^-4 | 1.0(1) x 10^-4 |

- The two means differ by more than their fit errors because the period drifts and TESS missed the first days of 2026. The quoted 0.0643 d (92.6 minutes) is the rounded average; in short stretches the period runs from 0.0640 to 0.0648 d.
- The first-day value depends a little on the cut, because the humps are still growing: 0.0648 to 0.0650 d. That moves the orbit estimated from it by up to 0.3 minutes.
- Size: 11% (2023) and 13% (2026) of the light either way near the top; in 2023 about half as much a week later.
- A blind search from 0.5 to 60 cycles per day has its strongest peak at 15.56 (2023) and 15.55 (2026). It explains 41 and 47% of the short-term variation; the best of 100 scrambled sets 1.9 and 2.6%. Empty places show less than a tenth of the wave at the star.
- Before the outburst of 2023 the signal is 0.1 +- 0.1 electrons per second, after that of 2026 0.3 +- 0.2 and 0.2 +- 0.2, against 4.8 +- 0.1 during both.
- Images every 200 seconds could also mistake a true period of 193 or 207 seconds for this one, but such a signal would be damped to 3 to 4% and would need to vary by more than 300%. Odd and even humps do not differ.
- Superhumps start long (stage A), become short, lengthen (stage B) and drop to a shorter, steady period (stage C): Kato et al. 2009, PASJ 61, S395. Both outbursts show this order as far as they were seen. An orbit or a spinning white dwarf keeps time.

### Orbit: three indirect estimates

1. The usual relation (Gaensicke et al. 2009, equation 1): 90.5 minutes, for single stars uncertain by up to about 2 minutes. This is the value quoted in the entry.
2. The first-day period with the precession formula of Kato and Osaki 2013 (PASJ 65, 115): 91.5, 90.0 and 88.6 minutes for a companion of 5, 10 and 15% of the white dwarf's mass, so roughly 88 to 92 minutes. Turned around, an orbit of 90.3 to 90.5 minutes means 8 to 9%, about 0.07 Suns beside a white dwarf of 0.8: probably a very light red dwarf; a brown dwarf is not excluded.
3. With the humps removed, both years show a weak signal at the star at 47.46 and 47.45 cycles per day (0.9 and 1.0% half swing, about seven times the typical leftover). Superhump stars often show mixtures of superhump and orbit; superhump plus twice the orbit gives 90.3 minutes in both years. Other mixtures would give 88.1 (twice the superhump plus the orbit) or 91.0 (three times the orbit). All three lie in the range expected from points 1 and 2, so this signal does not decide between them and is not used in the entry. No signal stands out at the orbital period itself (below 0.5%).

A few hours of spectra on a large telescope would give the orbit.

### Eclipses

None seen: folding what is left on every trial period from 85 to 92.4 minutes, the deepest dip lasting a twentieth of a cycle is 1.6%, like the scatter for that many trials. A short or shallow eclipse could hide.

### Distance, brightness, X-rays

- Gaia DR4 parallax 1.781 +- 0.194 mas, plus 0.05 for the listed bias: 546 parsecs, about 1,800 light-years; with usual assumptions on how stars are spread, 500 to 640 parsecs.
- The top of 2023 (T 15.0) had an absolute magnitude of 6.3 without dust. Dust: 90 Gaia DR3 stars within 0.4 degrees and at similar parallax (1.6 to 2.0 mas) have on average A_G = 0.58, about 0.4 in the TESS band, which makes it about 5.9. Such estimates tend to be too high.
- Patterson 2011 gives M_V = 4.6 at the top of long outbursts for short periods, with a scatter of about 0.4, after correcting for the tilt. A tilt of about 77 degrees would explain 1.3 magnitudes, even without eclipses. The reason is open.
- X-ray sources: 2SXPS J114358.8-690700 (Swift) at 1.0 arcsec, 1eRASS J114359.4-690703 (eROSITA) at 4.2 arcsec.

## AT 2022iwn

Nine outbursts: Gaia, SkyMapper, ATLAS and TESS. The star lies 0.9 degrees from the south celestial pole.

- **July 2020, sector 27.** The star is already bright in the first image (BTJD 2036.28, 5 July 2020), stays near magnitude 18.1 and drops within a day around BTJD 2040.9. The drop of 4 e-/s compares with 0.3 at 42 other places. No period of 1 to 6 hours was found, but waves below 12% half amplitude could hide: ordinary superhumps would have escaped us.
- **April 2019.** SkyMapper (18 April, i 17.72) and Gaia (22 April, G 18.27) saw the star bright four days apart: one long outburst or two in a row. TESS was not looking. It is counted once.
- **April 2022.** The ATLAS detection (28 April 2022, 18.8) is taken from the discovery report, not measured here.
- **Quasar candidate.** Gaia DR4's table of quasar candidates holds this star (quasar probability 0.89) and Gaia J0856-7423 (0.01). Repeated outbursts rule that out for both.

## ZTF19actnsda

Six outbursts: Gaia, ZTF and TESS.

- **ZTF against TESS, December 2020.** ZTF r 20.20 +- 0.17 at 0.8 d before the TESS peak, g 18.25 +- 0.04 at 4.2 d and r 19.05 +- 0.08 at 5.2 d after it. As a share of the peak ZTF and TESS agree within 0.08. Two ZTF images of 7 December, 80 seconds apart, give g 18.63 and 16.59 and are marked bad by the survey; they are not used.
- The star was at G 20.19 on 25 November 2019, a week after the outburst seen by ZTF, against a median of 20.77; this may be its tail and is not counted separately.
- No period of 1 to 6 hours was found.
- Gaia DR3 listed the star as a quasar candidate (redshift 5.5) from its coarse spectrum. Its repeated outbursts rule that out, and Gaia DR4 no longer lists it.
- **X-rays.** 1eRASS J055323.3-250957 lies 3.8 arcsec away. 454 eRASS1 sources lie within 1.5 degrees; the chance quoted (about 1 in 1,000) is for an unrelated source within 8.6 arcsec, twice the position error. The source is faint (detection likelihood 12.3); a second one, 1eRASS J055324.8-250912, lies 52 arcsec from the star, too far to belong to it.

## Method for Gaia J0856-7423, AT 2022iwn and ZTF19actnsda

- **TESS.** Cutouts of 13 x 13 or 15 x 15 pixels (TESScut). In every pixel the quiet level is removed (a straight line through quiet days before and after the outburst; sectors 27 and 93: quiet days on one side only), then the remaining sky (a tilted plane). A round star image is fitted at the place of the outburst. Distances of the new light from the Gaia position: Gaia J0856-7423 sector 10: 2.5, sector 64: 2.1, sector 66: 3.6, sector 93: 3.6 arcsec; AT 2022iwn sector 27: 3.5, sector 66: 4.1 arcsec; ZTF19actnsda sector 32: 4.8, sector 109: 0.5 arcsec. A TESS pixel measures 21 arcsec.
- **Magnitudes in TESS** are good to about 0.2. For December 2020 different ways of measuring gave 16.4 to 16.9.
- **Fall** between 75% and 20% of the peak, in magnitudes a day: ZTF19actnsda 0.75 and 1.3 (2020, 2026), AT 2022iwn 1.6, Gaia J0856-7423 0.9, 1.25 and 1.35 (sectors 10, 64, 66). The choice of the stretch and of the quiet level changes these by up to 0.4.
- **Quiet brightness** from the NOIRLab Source Catalog DR2: Gaia J0856-7423 g 21.99, r 22.07 (24 February 2017), with r 21.44 on another date; AT 2022iwn g 22.29, r 22.54 (31 August 2019); ZTF19actnsda g 20.97, r 20.99.
- **Why dwarf novae.** The three rise within a day or so, fade within days, come back, and are blue when quiet (g-r between -0.25 and 0). Flaring red dwarfs are red and fade within hours. Active galaxies do not jump like this, Be stars are too luminous to look so faint, and supernovae happen once. Gaia's automatic tables lean towards Cepheids for Gaia J0856-7423 and AT 2022iwn; Cepheids do not erupt like this. A spectrum with broad hydrogen lines would confirm the class; helium alone would mean an AM CVn star, which is still possible for AT 2022iwn and ZTF19actnsda.
- **Distances** of 1.5 to 4.5 kiloparsecs are a rough guess: they assume an absolute magnitude of 4 to 5.5 at the peak and no dust. Gaia DR4 gives a parallax of 1.1 +- 0.7 mas for ZTF19actnsda and none for the other two.

### How often

We divide the days on which an outburst would have been seen by the number seen. An outburst is taken to stay visible for Gaia for 3 days, for ZTF19actnsda (Gaia and ZTF) 4 days. The 95% ranges are those of a Poisson count.

| Star | From | Outbursts | Days covered | One per | 95% range |
|---|---|---|---|---|---|
| Gaia J0856-7423 | TESS | 4 | 283 | 70 d | 28 to 260 d |
| | Gaia, 55 visits | 6 | 168 | 28 d | 13 to 76 d |
| | both | 10 | 451 | 45 d | 25 to 94 d |
| AT 2022iwn | TESS | 2 | 136 | 70 d | 19 to 560 d |
| | Gaia, 56 visits | 6 | 172 | 29 d | 13 to 78 d |
| | both | 8 | 308 | 39 d | 20 to 90 d |
| ZTF19actnsda | TESS | 2 | 215 | 108 d | 30 to 890 d |
| | TESS, ZTF and Gaia | 6 | 540 | 90 d | 41 to 245 d |

So Gaia J0856-7423 and AT 2022iwn erupt about every one to three months, ZTF19actnsda about every three months (six weeks to eight months). Gaia alone suggests more outbursts than TESS alone, though the ranges overlap. Long outbursts would explain part of this: they stay visible for longer than the 3 days assumed, which makes Gaia's interval too short. TESS finds 7 to 9 of 10 short outbursts of ZTF19actnsda at magnitude 17 to 18.5, which is not corrected for. The count treats outbursts as random in time, which real dwarf novae are only roughly.

## Limits for all five

- No spectrum of any of the five exists in what we could search, and none was taken. The class rests on repetition, size, speed, colour and, for three stars, superhumps.
- The superhumps come from TESS alone, and no orbital period is measured.
- TESS and ZTF saw four outbursts together: one of ZTF19actnsda and three of ZTF20aavtfxl. Gaia and TESS never saw the same one. SkyMapper and Gaia both saw AT 2022iwn in April 2019. The other outbursts were seen by one telescope each.
- Catalogue checks: none of the five was a target of TESS's two-minute mode, so none can be in the period catalogue arXiv:2603.03539. The paper arXiv:2607.08727 also uses only fast-mode targets; Gaia J0856-7423, AT 2022iwn and ZTF19actnsda are not among them. Services that gave no answer are listed in `searches.json`.

## Credits

Earlier reports: Gaia J0856-7423 is listed as a variable by Mowlavi et al. 2021 and in Gaia DR4. AT 2022iwn and ZTF20aavtfxl (AT 2017fpa): discovery reports by ATLAS (Tonry et al. 2018, PASP 130, 064505), read from the Latest Supernovae pages of D. Bishop (rochesterastronomy.org). ZTF19actnsda and ZTF20aavtfxl: public ZTF alerts; ZTF19actnsda also has the class cataclysmic variable from Gaia DR4's classifier. J114358: X-ray source of Swift and eROSITA, cataclysmic variable candidate in Wang and Takata 2025 (A&A 698, A321) and by Gaia DR4's classifier.

TESS: NASA; full-frame images through TESScut at MAST (Brasseur et al. 2019). ZTF: supported by the National Science Foundation and a collaboration including Caltech, IPAC and partner institutions; light curves and images from IRSA (Bellm et al. 2019, PASP 131, 018002; Masci et al. 2019, PASP 131, 018003); alerts through ALeRCE. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). SkyMapper DR4: Onken et al. 2024, PASA 41, e061. NOIRLab Source Catalog DR2: Nidever et al. 2021, AJ 161, 192. DESI Legacy Imaging Surveys DR9. Pan-STARRS1. eROSITA: Merloni et al. 2024, A&A 682, A34. Large-amplitude variables in Gaia DR2: Mowlavi et al. 2021, A&A 648, A44. Superhump and orbital periods: Gaensicke et al. 2009, MNRAS 397, 2170 (arXiv:0905.3476); Kato et al. 2009, PASJ 61, S395; Kato and Osaki 2013, PASJ 65, 115; arXiv:2609.12461. Brightness of outbursts: Patterson 2011, MNRAS 411, 2695 (arXiv:0903.1006). VizieR (CDS, copy at CfA), VSX (AAVSO), Open CV Catalog.
