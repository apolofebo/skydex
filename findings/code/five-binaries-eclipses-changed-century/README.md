# Five stars whose eclipses changed over a century: data, method and limits

`verify.py` (standard library, about ten seconds) fits all eclipses again, checks the quoted numbers, compares them with the text of the entry and writes `depth_per_era.csv`. `tilt_estimate.py` holds the rough estimate for the tipping orbits.

## Tables

| File | Content |
|---|---|
| `stars.csv` | Positions (Gaia DR4, J2000 frame, epoch of Gaia), names, period, middle of a main eclipse (MJD, seen from the Sun) for the plates and for today, spans of years used, Gaia DR4 brightness, colour, parallax, RUWE and outer orbit |
| `depth_per_era.csv` | Depths in magnitudes on Harvard plates and in Gaia, all five stars, written by `verify.py`. For AN Puppis `main_plates` counts plates near mid-eclipse instead of eclipses |
| `other_surveys.csv` | Depths in Bamberg plates (APPLAUSE DR4), ASAS-3 (V) and TESS (own photometry of full-frame images), all five stars |
| `plates.csv` | The four stars besides AN Puppis: Harvard plates (DASCH DR7) deep enough for the star's eclipses. `dimming`: magnitudes below the median of the plate series in blocks of five years. `neighbours`: the same for the middle of up to three neighbour stars on the same plate. `plates`: sharp or coarse camera |
| `eclipse_shape.csv` | The four: main and second eclipse as seen by TESS, each scaled to 1, against orbital phase |
| `gaia_visits.csv` | The four: Gaia DR3 epoch photometry (July 2014 to May 2017) in G, BP (blue) and RP (red) |
| `second_fit.csv` | The four: Harvard depths from a second reduction: other zero levels, other neighbour stars, other eclipse shape |
| `same_plate_neighbours.csv` | The four and 72 other known binaries within 9 degrees: depth to 1940 on the very plates that show the star, against Gaia DR4 |
| `normal_brightness.csv` | The four: median blue magnitude outside both eclipses, against the neighbours |
| `comparison_stars.csv` | 3,505 known binaries, all five stars among them: depth on plates before 1955, depth in the Gaia DR4 table of eclipsing binaries |
| `outer_orbits.csv` | The 416 searched stars with an outer orbit in the Gaia DR4 table of two-body orbits (types Orbital, OrbitalAlternative, VIMO, AstroSpectroSB1; period above 30 days) |
| `an_pup_plates.csv` | AN Puppis: 1,690 Harvard plates (1889 to 1989) that reach at least 1.07 mag fainter than the star, and 52 Bamberg plates (1963 to 1974). 0 = median of the plate series, for Harvard in blocks of five years |
| `an_pup_visible_light.csv` | AN Puppis: ASAS-3 (V, grades A and B) and Gaia DR3 epoch photometry (G, BP, RP). 0 = median |
| `an_pup_tess_folded.csv` | AN Puppis: TESS brightness against the hour from the middle of the main eclipse, one curve per sector, two apertures (1.6 and 2.6 pixels). 0 = median |
| `an_pup_tess_eclipses.csv` | AN Puppis: time and depth of each of 119 eclipses in TESS, depth against the level just outside the eclipse |
| `an_pup_tess_brightness.csv` | AN Puppis: median brightness in an aperture of 3.6 pixels |
| `an_pup_tess_clock_check.csv` | Mean eclipse time and depth per TESS sector for AN Puppis and the nearby binary V610 Puppis, measured alike |
| `an_pup_comparison_stars.csv` | 96 other known binaries measured like AN Puppis on Harvard plates, with their depth in Gaia DR4; eight of them also in TESS |

## Depths

- Depth means the same for all five: how much fainter the star is at the middle of the main eclipse than its usual (median) brightness.
- **Before 1940** is the weighted mean of the spans up to 1940 (from 1889 for AN Puppis, from 1912 for DN Cep and ASAS J065416-0751.8, for lack of earlier plates). In magnitudes: AN Puppis 1.13, DN Cep 0.97, CW Vel 1.05, V1216 Sco 0.21, ASAS J065416-0751.8 0.23. Gaia, blue: 0.36, 0.34, 2.04, 0.44, 0.72.
- **1965-1993** is for AN Puppis the plates from 1972 on. Those in eclipse all come from one camera (Damon, blue), 1982 to 1989: 12 near the middle.
- Plates whose time is uncertain by more than 0.05 days were dropped for the four. Every span has its own small shift of the clock, because the periods are not perfectly constant.
- An eclipse of the four is counted once, however many plates show it; the errors come from drawing whole eclipses at random, 300 times.

### AN Puppis was measured in another way

| | The other four | AN Puppis |
|---|---|---|
| Eclipse shape on plates | as seen by TESS | a smooth dip, 9.6 hours long |
| Neighbour stars on the same plate | subtracted | not used |
| Zero level | fitted | median of the plates |
| Error | whole eclipses drawn at random | plates drawn at random, scatter at other times of the orbit, and the effect of a wider or narrower dip; not divided by the number of spans, because they share the shape |
| Second reduction | `second_fit.csv` | two other eclipse shapes with a free zero level, not shipped: 1.02 to 1.06 +- 0.03 mag for 1889-1954 (here 1.10 +- 0.08) and 0.64 +- 0.03 mag for 1970-1989 (here 0.64 +- 0.05) |
| Same-plate test with nearby binaries | 72 stars | not done; 96 binaries of similar brightness, period and depth instead |
| Brightness between eclipses | on plates, 1885 to 1993 | in TESS only, 2019 to 2026 |

A free zero level would make the old eclipses of AN Puppis deeper by 0.00 to 0.08 mag, so the difference in method does not make its change. The simple fit of `comparison_stars.csv` (a smooth dip of free width) gives 1.13 +- 0.03 mag before 1955. The shape matters a little: for the plates before 1940 a triangle or a cosine gives 1.11 to 1.15 mag, the eclipse as TESS sees it today, only stretched in depth, 1.04 to 1.08 mag, or 62 to 65% of the light. The 65 +- 3% of the entry allows for this; its statistical error alone is 2.5.

### Notes on single stars

- **Second fit of the four** (`second_fit.csv`; raw DASCH light curves, up to five other neighbour stars, eclipse shape from other TESS light curves): before 1940 DN Cep 1.19 +- 0.07, CW Vel 1.00 +- 0.03, V1216 Sco 0.21 +- 0.01, ASAS J065416-0751.8 0.14 +- 0.04 mag; in 1965-1993 0.46, 1.35, 0.32 and 0.45 mag. In light lost it differs from the table of the entry by 9 percentage points at most (ASAS J065416-0751.8 1965-1993: 34 instead of 25%; DN Cep before 1940: 67 instead of 59%), more than the statistical errors. The direction of every change is the same. Plates within a third of the eclipse around its middle, without any fit, give for DN Cep 1.4 mag before 1940 (6 eclipses) and 0.4 after 1965.
- **Can a drifting clock hide deep eclipses?** No. Today's depths (times 0.86) were compared with the plates of every span up to 1955 at every phase and for periods up to 100 parts per million off. Summed over the spans the misfit is larger than for free depths by 760 (CW Vel), 290 (V1216 Sco), 180 (ASAS J065416-0751.8) and, for DN Cep with today's shallow eclipse, 280. Eclipses of the tested depth planted in the shuffled plates give 20 to 70. The clock drifts by up to a tenth of a period in a century. For AN Puppis every span has its own clock too.
- **CW Vel:** the plates of 1885 to 1912 give 0.88 mag (12 eclipses), those of 1912 to 1955 about 1.2 mag. Eight Bamberg plates of 1964 to 1970 give 1.85 +- 0.11 mag, today's depth. Harvard's 1.39 mag for 1965 to 1993 (almost all from 1980 to 1993) disagrees with it by 3.5 errors. Either it is too shallow, and with it perhaps the older values, or the eight Bamberg plates mislead; so we do not say when the change ended. If Harvard underrates the star at all times as it does in 1965 to 1993, the old eclipses took about 76% of the light, against 85% today. That they were shallower still holds: the late plates all come from coarse cameras, which tend to make eclipses shallower, yet show them deeper than the early ones, and neighbours within 100 arcsec give only 7% of the light. Two binaries of similar brightness on the same plates, RX Vel and FU Vel, show 89 and 87% of their Gaia depth before 1940, CW Vel 47%. The GCVS lists 1.02 mag in V for an eclipse of 1980, which does not fit either; we do not know its source.
- **ASAS J065416-0751.8:** four fainter stars stand 44 to 50 arcsec away. Their light makes the eclipse look shallower on coarse plates. Sharp plates alone, which separate them, give 0.18 mag before 1955 (`verify.py`), so the claim rests on these. ASAS-3 and TESS blend the neighbours as well, or partly, and still show 0.56 mag or more. On plates alone the change is not significant; it shows against ASAS-3 (0.56 to 0.64 mag, 2001 to 2009), Gaia and TESS. Nine Bamberg eclipses around 1967 are still shallow (0.20 +- 0.10 mag).
- **V1216 Sco** also pulsates (beta Cephei star), which adds scatter on plates. In TESS its main eclipse goes from 0.39 mag (2019) to 0.43 mag (2026); neighbour light and pulsation could cause part of this, so the entry does not claim it.
- **DN Cep:** a neighbour 0.7 mag fainter at 59 arcsec dilutes TESS and coarse plates. Gaia separates the two. The 4th edition of the GCVS (VizieR II/214A) lists 12.0 to 13.0 mag on photographic plates, with an eclipse of 1951; the current one 11.98 to 12.47 mag in V, with an eclipse of 2006. Neither has a remark on a change. Zakirov, Azimov & Umarov (1993, IBVS 3926) measured the star in 1990 to 1992: 11.98 to 12.47 mag in V, the range the GCVS now gives, and an eclipse of 0.5 mag in B; they note that the photographic one was near 1.0 mag. This agrees with the plates of 1965 to 1993 (0.45 mag). A list of 766 ASAS-SN binaries with extra features (Rowan et al. 2023, J/MNRAS/520/2386) counts it among the spotted ones, with a second period of 3.27 days. That is no rival report of a change. Spots strong enough to turn eclipses of 0.97 mag into 0.34 mag would also change the brightness between eclipses, which stayed the same within 0.08 mag.
- **TESS** otherwise sees no clear change of the four since 2019. Its values include neighbour light.

## AN Puppis in detail

- **The spans on Harvard plates:** 1.18 +- 0.10 mag (1890-1904), 1.15 +- 0.07 (1905-1919), 1.10 +- 0.06 (1920-1931), 1.13 +- 0.08 (1932-1938), 1.02 +- 0.07 (1939-1945), 1.00 +- 0.08 (1946-1954), 0.64 +- 0.05 (1982-1989). Four Bamberg plates near mid-eclipse in 1964 and 1965 give 0.92 +- 0.10 mag. Few plates cover the decades after 1954, so when the fading began is unknown. Before 1954 the depth fell by 0.17 +- 0.10 mag in 50 years: slow fading is possible but not shown.
- **The shallow value of 1982-1989 is only support.** Late plates sometimes make eclipses look too shallow: in a wider set of 480 binaries eight have an even lower ratio of late to early plate depth than AN Puppis (0.59), and seven of these are back at 80% or more in Gaia DR4. The firm test is old plates against today: in Gaia DR4 (the larger of brightness range and main eclipse) all 96 comparison binaries have at least 69% of their depth before 1955, with a median of 110%; AN Puppis has 32%.
- **ASAS-3** gives 34, 34 and 32% of the light (2000-2003, 2003-2006, 2006-2009); alone it shows the fading at 2.6 times its error.
- **TESS** (sectors 7, 34, 88, 108, 109, 110 and 111, our own photometry of the pixels, background from the faintest pixels, averaged to 15 minutes): main eclipse 0.323 mag in 2019, 0.306 in 2021, 0.277 in 2025, 0.262 to 0.269 in late 2026; second eclipse 0.079, 0.075, 0.061, 0.059 mag. Against the level just outside, the main eclipse took 22.9% of the light in 2019 and 18.6% in late 2026, the second 8.4 and 6.7%. A wider aperture or fixed background pixels change the depth by about 0.005 mag. Neighbours within 60 arcsec add about 3% of the star's light. In sector 61 the star lies too close to the edge of the detector.
- **Added light:** about a quarter more would be needed since 2019 to make both eclipses this shallow; the brightness in the widest aperture is the same within 5% in all sectors. For the time before 2019 this was not tested.
- **Colour:** for the deep old eclipses the step from blue to red matters. With 17,200 K for the hot star (Gaia DR4) and about 9,700 K for the side of the companion that we see at second eclipse, an eclipse of 1.05 mag on blue plates would be 0.8 to 0.9 mag deep in TESS: at most about a third of the drop.
- **Clock:** 2.668238 d, middle of a main eclipse at 59240.519 (BJD_TDB minus 2400000.5). Against it the main eclipse comes 2.2 hours early in 1890-1904, 2.0 in 1905-1919, 1.2 to 1.3 in 1920-1945, 0.8 in 1946-1954 and 0.4 +- 0.3 in the 1980s. In TESS both eclipses run up to 3 minutes early or late against the best steady clock (chi-square 390 for 119 times; 152 with a free shift in each sector); V610 Puppis, 3 degrees away and measured alike, stays within 0.6 minutes. Main and second eclipses move together, so a slowly turning oval orbit is not the reason. A third star with an orbit of months to a few years could do this and also tip the orbit; the visits are too few to find its period. Gas flowing between the stars could also distort the times.
- **Tipping, a simple model (not part of `verify.py`):** two round stars, sizes 0.31 and 0.26, 0.29 and 0.29 or 0.27 and 0.32 of their distance, fit all seven sectors equally well with only the tilt changing, by 0.26 to 0.28 degrees per year, from about 68-70 degrees in 2019 to 66-68 in late 2026. The depths on the plates correspond to roughly 80 to 85 degrees around 1950 and 74 to 78 in the 1980s, so the pace before 2019 was slower, roughly 0.2 degrees a year. At such a pace the eclipses would end later this century. The stars have not been measured and are probably not round, so this is an illustration.
- **No third star is listed:** Gaia DR4 has no orbit and no acceleration for AN Puppis (RUWE 1.11). A star of G = 17.24 at 3.0 arcsec moves with it, about 9,300 times the distance from Earth to the Sun away, much too far out to tip the orbit in a century.
- The GCVS and VSX give 0.78 mag in V without a date. We do not know its source and do not use it.

Next main eclipses, middle as seen from Earth, UT, good to about 10 minutes. They last about 10 hours in all, about 6 at half depth, and are about 0.27 mag deep in red light. V = 10.5, highest around midnight in January.

| Near 3 h UT (the Americas) | Near 11 h UT (Australia, Pacific) | Near 19 h UT (Africa, Asia) |
|---|---|---|
| 2027 January 2, 03:06 | 2027 January 7, 11:10 | 2027 January 4, 19:08 |
| 2027 January 10, 03:12 | 2027 January 15, 11:17 | 2027 January 12, 19:14 |
| 2027 January 18, 03:19 | 2027 January 23, 11:23 | 2027 January 20, 19:21 |
| 2027 January 26, 03:26 | 2027 January 31, 11:30 | 2027 January 28, 19:28 |

## Colour

The comparison is made in Gaia's blue band BP (centre near 510 nm); the plates are bluer still (near 430 nm). Gaia measured each eclipse in blue and red at the same moment. For the three deepening stars the eclipse is as deep or deeper in blue than in red, so on today's plates it would be slightly deeper than in BP: the step in colour hides part of the change and does not make it. DN Cep and AN Puppis have the same depth in all three bands within 0.03 mag. The deep old eclipses of AN Puppis would be shallower in red light, see above; the step from the plates to BP is a small part of this.

## Comparison stars

- Rule: for each star all other binaries with 0.67 to 1.5 times its Gaia depth, within 1.2 mag in G, 0.4 to 2.5 times its period and at least 0.4 times as many plates. Measured is the depth on plates before 1955, without correction by neighbours, divided by the depth in Gaia DR4 (G).
- The middle ratio is 0.86 for all 3,505 stars. Further out than ours: 0 of 344 (AN Puppis, ratio 3.23), 1 of 1,012 (DN Cep, 2.85), 0 of 19 (CW Vel, 0.52), 2 of 276 (V1216 Sco, 0.39), 3 of 1,147 (ASAS J065416-0751.8, 0.24). For CW Vel 19 stars are few. Among 85 binaries of any period above 0.9 days with eclipses of 1.3 mag or more, within 2 mag of its brightness, only V0654 Cas is lower, which changed itself; the next stands at 0.60.
- **What chance alone gives:** at these shares, the 3,505 stars would hold about 3 cases like DN Cep, 25 like V1216 Sco and 9 like ASAS J065416-0751.8. So for the last two the ratio alone does not prove a change; they also rest on their second eclipses and on the same-plate test. But the six stars further out nearly all have a cause that ours lack. V1032 Mon does change. ASAS J012726-4928.4 (neighbour with 71% of its blue light 11 arcsec away), ZTF J015346.83+603142.5 (a star brighter than itself within 30 arcsec), ASASSN-V J054518.39+340302.3 (62% within 30 arcsec) and ASASSN-V J060525.22+365136.8 (about 50% within an arcminute) blend. ASASSN-V J134012.35-651247.9, further out than DN Cep, stays open. Of our five none has neighbours with more than a tenth of its light within 30 arcsec; ASAS J065416-0751.8 has some at 44 to 50 arcsec, see above.
- **Same plates** (`same_plate_neighbours.csv`): other binaries of the list within 9 degrees and 1 mag, without a bright neighbour, measured only on plates that show the star (at least 6 eclipses, ratio known to 0.15). Plate depth over Gaia depth, same simple fit: DN Cep 2.90 against 0.05 to 1.21 (34 stars), CW Vel 0.47 against 0.56 to 0.89 (4), V1216 Sco 0.35 against 0.57 to 0.97 (13), ASAS J065416-0751.8 0.18 against 0.50 to 0.95 (21).
- **Late plates alone mislead:** of 36 stars that seem to have faded on plates of 1965 to 1993, 29 show their old depth in Gaia.
- **Known fader recovered:** V0699 Cyg, 1.00 +- 0.05 mag in 1936-1942, 0.20 +- 0.07 mag in 1980-1993, 0.14 mag in Gaia (measured with a smooth dip, not part of `verify.py`).

## Left out

- **V2806 Ori** (1.818007 d; Gaia DR4 3221252070734546560) probably changed too, but we are not sure. Its main eclipse was 0.36 +- 0.05 mag deep on plates before 1940 and is 0.67 mag in Gaia's blue light, the second 0.28 and 0.55 mag. Yet 27 of 1,248 ordinary binaries (2%) look as shallow on old plates, 13 of 872 (1.5%) if all with neighbour light above a tenth within an arcminute are removed; among 3,505 stars about 50 to 75 would look like it by chance. On the same plates another binary comes close (QT Ori, 0.42 of its Gaia depth against 0.38). On Harvard plates alone both eclipses grew from 0.52 +- 0.05 to 0.90 +- 0.10 of today's depth, 3.4 errors, and about 25 other stars of the list show a similar step. A star with a quarter of its blue light stands 44 arcsec away. Gaia lists no outer orbit, but a poor position fit (RUWE 6.1). In its favour: sharp plates show the shallow old eclipses too, and among 538 comparable binaries only one other without a known cause is as shallow in both eclipses (ASASSN-V J224019.90+570709.0).
- **V0399 Gem** (0.35 mag on plates before 1955, 0.64 mag in Gaia): 9 of 486 comparison stars differ more, most of them with a close neighbour. The plates alone show at most a weak trend. Gaia lists no outer orbit.
- **V0416 Cen** (main eclipse 0.78 mag before 1912, 0.63 around 1940, about 0.46 after 1965; 0.42 in Gaia): between eclipses the star brightened by 0.15 mag from 1885-1912 to 1926-1940, and the second eclipse grew while the main one shrank. A cooler star that was darker a century ago, for example through spots, could explain all three. Its orbit is nearly round (0.02 in Gaia DR4), so a turning axis is an unlikely reason. Gaia lists no outer orbit.

## Outer orbits

- Gaia DR4, table nss_two_body_orbit: DN Cep 464.0 +- 2.4 d (eccentricity 0.42), CW Vel 1,255 +- 10 d (0.70), V1216 Sco 750 +- 11 d (0.60), ASAS J065416-0751.8 316 +- 4 d (0.18). Significance 19, 22, 7 and 9. For CW Vel the solution allows for the changing light of the star (type VIMO). None for AN Puppis.
- 416 of 5,352 searched stars with a Gaia DR4 number have such an orbit (7.8%). Four or more of five would happen by chance in about 0.02% of cases. With the three stars left out it is four of eight, and four of six with V2806 Ori alone. Together with V2806 Ori and five other changing stars (V1032 Mon, HD 319866, V0654 Cas, NSVS 1908490, QX Cas) it is six of eleven: V0654 Cas and QX Cas have one. Among 867 searched stars of similar brightness, period and distance the share is 12%. We looked for the orbits only after the stars were chosen.
- **How sure are they?** All four stand in the class "Orbital" or "VIMO". The weakest are V1216 Sco (significance 6.8, goodness of fit 2.3) and ASAS J065416-0751.8 (9.1; 1.1); the fit of CW Vel is poor (10.9). Eclipses shift the common centre of light of a pair, but the pairs measure only 0.01 to 0.07 mas across, half of which is the most their light can move, against 0.08 to 1.09 mas in Gaia's orbits: at least ten times too little. Light of an unresolved third star together with the eclipses can still disturb such a fit. None of the periods lies near a year or half a year (the closest is 316 +- 4 days).
- **Estimate** (`tilt_estimate.py`, without AN Puppis): with two equal round stars and a third star of a fifth of the total mass, one turn of a tipped orbit takes about 700 years (ASAS J065416-0751.8) to 4,400 years (CW Vel). The pairs tipped by about 9, 4, 8 and 12 degrees (order of the script); with unequal stars that fit both eclipses 9, 5, 8 and 13. Tipping is fastest when the orbits stand at 45 degrees to each other: about 20 (DN Cep), 4 (CW Vel), 13 (V1216 Sco) and 25 degrees (ASAS J065416-0751.8) in a century. So the listed stars can do it from strongly tilted orbits, CW Vel's only just. The same tipping predicts second eclipses of 0.13 and 0.10 mag before 1940 for V1216 Sco and ASAS J065416-0751.8; the plates show 0.13 +- 0.01 and 0.07 +- 0.05. All numbers are rough: the stars are not round, and the start and end of the changes are poorly known.

## How common

- 8,535 known binaries were asked for at Harvard; 5,405 have enough plates, a usable period and no neighbour of like brightness.
- Eight changed by about 0.3 mag or more: AN Puppis, DN Cep, CW Vel and ASAS J065416-0751.8 here, and V1032 Mon, HD 319866 (entry hd-319866-eclipses-on-and-off), V0654 Cas and NSVS 1908490. V1216 Sco changed less, and V2806 Ori is not counted because it is not sure. QX Cas, V0699 Cyg, FW Vul and MNIC V69 were added as known cases and are not counted.
- The count was made afterwards. A rule fixed beforehand (plate depth known to 15%, change of at least 0.3 mag and a factor 0.6 or 1.7) keeps three of 3,635 stars: AN Puppis, CW Vel and V0399 Gem. It rejects stars that change while the plates were taken.
- It is a lower limit: smaller changes are missed, and a star whose eclipses had stopped before it was catalogued is not in such a list.
- For comparison: 43 of 2,878 Kepler binaries in four years (1.5%, any size, some perhaps from spots; Kirk et al. 2016), 51 of 26,121 in the Large and 21 of 6,138 in the Small Magellanic Cloud (0.2 and 0.3%, about a decade; Jurysek et al. 2018).
