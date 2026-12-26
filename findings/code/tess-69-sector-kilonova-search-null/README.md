# No kilonova in 69 TESS sectors: what each file is and what the numbers mean

Magnitudes are TESS magnitudes T at the peak. Times: BTJD = BJD (TDB) minus 2,457,000; UT beside it. 1 pixel = about 21 arcseconds.

| File | Content |
|---|---|
| verify.py | recomputes the limits from the number of open events, the found share and the exposure, and every count in the text (standard library) |
| LIMITS.md, limits.json | the upper limits, 90 and 95 percent, with the open events counted, with the weakly backed ones counted too, and with none, with the range of the found share |
| open_events.csv | the 23 open events: place, time, listed magnitude, bin, what they lean to, why open, and whether the same event was inspected in our earlier entry tess-ffi-79k-glade-galaxies-kilonova-null (six, among its 659 candidates) |
| followed_up.csv | all 329 candidates we followed up: place, time, kind, cause, object, evidence in words. In that column e/s means electrons per second, S5 Sector 5, G the Gaia magnitude, S/N signal to noise, chi2 the misfit of a model to the image (smaller is better) |
| recall_injected.csv | injected signals: how many, the share that reached the list, the share kept by eye, and the found share |
| real_events_score.csv | real outbursts, supernovae and asteroids: how many were found at each stage, and by chance at shifted places; also the same dwarf novae in quiet times |
| exposure_by_sector.csv | area, time and volume of each sector |
| earlier_searches.csv | limits of earlier TESS searches on Skydex, of ASAS-SN, ZTF and other optical surveys, and the merger rate from gravitational waves, with what each assumes |
| sector_outlines.csv, make_figure.py | outlines of the sectors (24 by 96 degrees, approximate, only for the map) and the program that draws the figure |
| searches.json | what was looked up, where and when |

## How the search worked
- **Sectors:** 69 of the 70 planned; Sector 43 was left out because of a technical fault in preparing its star-catalogue data, before anything in it was looked at.
- **Shapes:** four kilonova shapes, above half their peak for 1.7 to 4.8 days, and slower events. The column `shape` says which one a candidate had.
- **Lists:** "near a galaxy" means within 6 pixels of a GLADE+ galaxy nearer than 150 megaparsecs, "hostless" everything else.
- **Final list:** all candidates left after the program's own checks, known asteroids taken out. Known variable stars rank lower on purpose. The highest-ranked 1,449 (21 per sector), all of them real candidates, were judged by eye.
- **By eye:** AI agents judged pages with images and light curves. Another 147 pages with injected signals (91 for the galaxy list, 56 for the hostless list) were mixed in with the 1,449, and the agents didn't know which.
- **Event:** candidates within 1.5 pixels and 1.5 days are one event. So one object can have several events: the 28 supernova events are 27 supernovae, the 29 dwarf nova events 28 stars.
- **Explained (270 events):** the follow-up names an ordinary cause, and a measurement of ours or a known object at the place backs it (for supernovae and dwarf novae the time fits too). A candidate that shows no significant light in a second measurement, and has no other named cause, counts as explained only if that measurement would have shown its re-measured brightness at 3 sigma in each of four variants. Plus and minus light of similar size side by side counts as the mark of an image shift, also where a fit of star and shift together keeps some light (events 10, 53, 140 and 275); event 22 shows no such pair and stays open.
- **Weakly backed (32 of the 270):** the cause is likely, but the measurement behind it is weak, belongs to another moment, or fits another cause nearly as well. In followed_up.csv these have `low` under `how_sure`; the second set of limits counts them as open.
- **Open (23 events):** everything else, also where a cause is likely but no measurement of ours shows it. J2152-8035 has an ordinary cause, a giant star that varies every 47.4 days; it was found after the limits had first been computed, so the event stays counted as open.
- These counts were revised after the magnitudes and limits had been read; the revision made the limits weaker.

## How a limit comes about
Limit = U(N) / (exposure x found share). U(N) is the largest mean number of events that would still give N or fewer in 10 percent of cases (90 percent, one-sided): 2.30, 3.89, 5.32, 6.68 for N = 0, 1, 2, 3.
- **N:** open events whose listed magnitude lies in the bin. The first limits count them, the second ones count the 32 weakly backed events too, the third ones count none. An event whose rows lie in two bins counts in both. This happens once, among the weakly backed ones (event 243), so the 29 counts of the second volume limit are 28 events.
- **Exposure:** area x time. Area: the image without a border of 15 pixels; for the hostless list, also without 15 pixels around each catalogued galaxy. Time: good images only, from 0.5 days after the first to 1.0 day before the last one of each camera chip, because injected signals peaked in that range.
- **Images:** TESS takes full-frame images every 30 minutes in Sectors 1 to 26, every 10 minutes in Sectors 27 to 55 and every 200 seconds from Sector 56 on. On average 17.8 days per sector are counted.
- **Found share:** the share of injected signals that reached the final list's top places, times the share kept by eye. A bin needs 20 injected signals in both. Its range comes from drawing the eight test sectors again or from the binomial range, whichever is wider.
- **Per volume:** for a peak like that of AT 2017gfo (absolute magnitude -15.8 in the TESS band, plus dust) in three shells (18.2 to 28.8, 28.8 to 45.7, 45.7 to 72.4 megaparsecs), more than 15 degrees from the Milky Way's plane, times two shares: kilonovae within 6 pixels of their galaxy, and the share of the expected galaxy light in our list: 0.91, 0.47 and 0.36, counting only galaxies with measured distances.

## Limits of the result
- Recall was not measured in Sectors 97 and 98 (they have about twice as many time steps); they count in the search, not in the limits.
- The found share comes from nine camera chips and holds for all. One of them has 45 percent of the recovered hostless signals, so the ranges can be too narrow.
- The 107 real outbursts are known from ASAS-SN on the ground, none from TESS: 85 from its Sky Patrol light curves of dwarf novae listed in VSX, 22 from its list of transients. They belong to 48 stars and lie in 18 of the 69 sectors (1 to 6, 9 to 12, 27, 29, 66, 67, 69, 96 to 98), so they test the search in these only; 22 of them lie in Sectors 97 and 98, which are not in the limits. In V or g they peak at 11.9 to 17.4; 80 are brighter than 15.5, the bright end of the injected signals.
- 39 of the 107 reached the final list, but only 9 the pages looked at: known variable stars rank lower on purpose. Of 16 known supernovae 4 were detected, 1 reached the final list and was looked at.
- In 62 quiet times of the same dwarf novae the program detected something in 10, 4 of them on the final list, none among the pages looked at.
- Real dwarf nova outbursts of the kind the injected signals cover: 8 of 26 reached the final list, against 57.5 percent of the injected ones, a factor of 0.54 (0.21 to 0.99). The limits are not changed by it. The plan was to give counts only; the comparison factor was added after the result was known.
- For slower events no recall was measured. Of the 1,449 candidates judged by eye 73 had a slower shape, all near galaxies; of the 329 followed up 36. On the galaxy list they took places from kilonova-like candidates, and the found share is not scaled for that.
- **Weakens the limits:** open events count; events near the border and the Milky Way's plane count; no background taken off; the worst value of nine camera chips for masked pixels (1.6 percent) and noise (79.5 percent of the time kept); the shortest time of the sector for a chip without a time table; many injected signals near bright stars; only galaxies with measured distances; rounding up.
- **Could make them too strong:** slower events in the places of others; a real event explained away.
- **Can go either way:** one found share for all chips; the mix of shapes and places; an even spread in magnitude; one brightness for all kilonovae; kilonovae following galaxy light; injected instead of real events.
- Comets were not checked by the program; one was found in the follow-up.
