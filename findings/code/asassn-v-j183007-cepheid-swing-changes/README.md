# ASASSN-V J183007.85-124008.1: data, tests and limits

`python3 verify.py` recomputes every quoted number from these tables (standard library, some seconds) and stops with an error if a number or its wording in the entry differs.

| File | What it is |
|---|---|
| asassn.csv, asassn_comparison.csv | ASAS-SN Sky Patrol V3, bands V and g, good images only, one median for each camera and night; the star and a steady star 2.7 arcmin away (Gaia DR3 4152927298691199616) |
| asas3.csv, asas3_comparison.csv | ASAS-3, V band, grades A and B, smallest aperture; the same two stars |
| gaia_dr4.csv, gaia_dr4_neighbour.csv | Gaia DR4 epoch photometry in G, BP and RP; the neighbour 9.4 arcsec away in G |
| gaia_dr4_velocity.csv | Gaia DR4 epoch velocities of the star (product EPOCH_PARAMETERS_RVS_SINGLE), km/s, with Gaia's outlier flag |
| bochum.csv | Bochum Galactic Disk Survey, r and i bands, star and neighbour as separate sources (GAVO data centre, tables bgds2.lc_r and lc_i) |
| tess.csv | our photometry of TESS sectors 80 and 92, half-hour averages, circles of 1.5, 2.5 and 3.5 pixels, electrons per second |
| light_shares.csv | brightness of star and neighbour in each kind of light |
| cepheids.csv | 399 classical Cepheids of Gaia DR4, 2.5 to 9 days, parallaxes good to 5% |
| swings.csv | swing by telescope and season, with errors (made by measure.py) |
| cycles.csv, trials.csv | search for a cycle in each telescope by itself, other readings, 3,000 artificial steady stars (cycle.py) |
| joint.csv, curve.csv | one cycle for ASAS-SN, Gaia and ASAS-3 together (joint.py) |
| fetch_light.py, tess_photometry.py, make_figure.py | fetch the light curves, measure TESS, draw the figure |

Times are Sun-centred modified Julian dates. ASAS-SN light: Sky Patrol V3 (Shappee et al., in prep.; Kochanek et al. 2017; Shappee et al. 2014), release 85548276addd484b.

**Swing** is the full height of one sine wave with a beat of 5.2306 days, fitted to half a year at a time, with a separate mean brightness for each camera or field. The true range from peak to trough is up to 5% larger when the star is loud. Errors come from 300 artificial stars with the same wave on the same dates and the noise of that season. In ASAS-SN the comparison star gives at most 0.015 mag. ASAS-3 is noisier: there the comparison star gives 0.003 to 0.05 mag, and 0.10 mag in one half year (early 2003), so a single quiet value of ASAS-3 is little more than an upper limit. The case for ASAS-3 rests on the whole of its light curve (next paragraph), in which the comparison star shows no cycle.

**The cycle, each telescope by itself.** Model: the beat plus one side wave on either side at the same distance in frequency, which is the simplest way to write a wave whose size and timing change with one cycle. Cycles from 120 to 6,000 days were tried, with the beat free.

| Telescope | Points | Cycle (d) | Gain over a steady wave (chi-square) | Highest gain of 1,000 artificial steady stars |
|---|---|---|---|---|
| ASAS-SN | 1,304 | 1,388 ± 8 | 1,657 | 33 |
| Gaia | 83 | 1,356 ± 39 | 160 | 72 |
| ASAS-3 | 735 | 1,449 ± 36 | 71 | 32 |

The artificial stars have the steady mean wave and the noise of the real star, shuffled in blocks of 15 nights. The comparison star gains 15 in ASAS-SN and 11 in ASAS-3. Errors are for random noise only. The simple model reads a little short, because the real swell is lopsided; with two side waves on either side ASAS-SN alone gives 1,403 to 1,410 days, so the entry quotes 1,390 to 1,410. Gaia covers little more than one cycle: one swell that never repeats fits its light as well as a cycle does. Gaia by itself therefore shows that the swing changes, and its number only says that it agrees with the cycle of the others.

**Two filters in ASAS-SN.** The change from V to g in 2018 fell into a low. V by itself saw the rise to 2017 and the fall to 2018, g by itself the two swells after that. In spring 2018, when both were in use, they gave the same swing (0.048 and 0.044 mag). The change of filter cannot make a swell.

**One cycle for all.** ASAS-SN, Gaia and ASAS-3 share the beat, the cycle and its shape (two side waves on either side); each keeps its own size and timing offset. Best cycle 1,430 days; 1,410 days costs 20 in chi-square and 1,450 days 22. Three separate fits are better by 66 in chi-square for 20 more free numbers, so the cycle is not perfectly regular: single cycles may differ by some weeks. Between ASAS-3 (last maximum 2009.2) and ASAS-SN (first maximum 2017.0) lie two cycles; one or three would need cycles of 7.8 or 2.6 years, which each telescope alone rules out. Bochum was left out of this fit. Its five i-band swings (2010 to 2018) agree with the curve with one size factor (1.08): chi-square 1.0 for 4 degrees of freedom. Its r band shows the same: 0.32, 0.05, 0.23 and 0.06 mag in 2013, 2014, 2017 and 2018.

**Two close beats?** Two steady waves of free period and size would beat every 1,375 days (3.8 years), for example 5.2306 and 5.2506 days. The chi-squares quoted in the entry are in units in which the best model has one per point. In all three telescopes the two waves fit worse than the cycle: ASAS-SN 2,060 against 1,430, Gaia 209 against 107, ASAS-3 782 against 742. The reason can be seen in the light: (1) side waves are needed on both sides of the beat, with 0.33 and 0.43 of its size in ASAS-SN; (2) two waves would grow as fast as they fade, but the swing rises for 2.4 years and falls in 1.5; (3) two waves keep the same time at the loudest and the quietest moment, but the star's quiet beat is late by 0.09 to 0.13 beats (three lows in ASAS-SN, one in Gaia). Many evenly spaced waves can copy any repeating shape; that is another way of writing down one modulated beat.

**Dates and gaps.** The beat is not near a whole number of days. Its daily echoes (1.236 and 0.841 days) fit clearly worse in ASAS-SN and Gaia, whose images come from many longitudes or from space, and TESS sees five beats in a row. The star is not observed for about three months around each New Year. The swing changes by up to a factor of 1.8 between the halves of a single season in ASAS-SN, so the gaps cannot make the change, and the steady star on the same images does not show it.

**The neighbour** (Gaia DR3 4152927818397899392, G 12.89) is bluer than the star. It gives 21% of the light of the pair in G, 13% in TESS, about 45% in V and 59% in g. A steady neighbour makes every swing smaller by the same factor and cannot make the swing change. Gaia and Bochum measure the two stars separately; Gaia shows the neighbour steady to 0.002 mag, with a swing of 0.0004 mag at the beat. The V value uses the neighbour's V from its Gaia colours (13.09) and the measured V of both (12.24). Taking its light out, the star's swing in V goes from 0.09 mag (2018) to about 0.5 mag (2017). In TESS the light that varies is centred on the star to 0.16 pixels (3 arcsec).

**TESS** adds two things: the unbroken beat, and a second look at the fall after the maximum of 2024. The swing drops from 2,521 to 1,808 electrons per second (28%; 26 to 30% in the three circles). Both dates are in the louder half of a cycle; TESS has not seen the star quiet and by itself shows no cycle.

**Which kind of Cepheid?** Brightness free of dust W = G - 1.9 (BP - RP) with Gaia DR4 distances (0.03 mas added to all parallaxes): the star is 0.12 mag brighter than the line of first-overtone Cepheids (scatter 0.15) and 0.71 mag brighter than that of fundamental ones (scatter 0.17). The star is strongly reddened, so the factor 1.9 matters: a change of 0.1 moves it by about 0.17 mag. VSX gives the overtone, Gaia DR4 the fundamental. ASAS J160125-5150.3, the nearest relative, is a first-overtone Cepheid of 5.02 days in the OGLE list.

**Velocities.** Gaia DR4 has 25 velocities of the star: 16 from three days in August 2017, when the beat was loud (7.0 to 22.1 km/s), and four from February and May 2018, when it was quiet (13.3 to 16.4 km/s). Two of the 25 carry an outlier flag and are left out of the fits. With one mean velocity and one timing, motion that shrinks like the swing of the light fits far better than steady motion (chi-square 50 against 231 for 23 velocities). This is not proof. The four values of 2018 cover little of the beat. Taken alone they would also allow motion as large as in August 2017, a tenth of a beat late, if the mean velocity had dropped by about 3 km/s, as it can in a double star.

**Not settled:** what drives the cycle; whether successive cycles differ; whether the moving surface changes as much as the light.
