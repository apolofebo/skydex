# What is sure and what is not

Strength and S/N mean light divided by its noise. ZTF: the Zwicky Transient Facility, a 1.2 m telescope on Palomar.

## In one paragraph

Sure: a point of light stood on nine single pictures of three larger telescopes, on five nights from 2010 to 2023, on one orbit beyond Neptune; at none of the five spots is there anything of its brightness in another year. Sure within the errors of that orbit: it keeps step with Neptune, two rounds for Neptune's three. Not sure: its size, whether somebody else has it already, and any word like "discovery": the Minor Planet Center has not answered yet. The ZTF data alone would not have been enough: one test there failed.

## How it was found, and out of how many tries

- 143 ZTF pictures of one night, 2020-01-16 (field 513, chip 6, quadrant 2, 30 s each, 1.5 hours), were added along trial motions: every motion that a bound body between 28 and 120 au can have, going forward around the Sun.
- For this portion of sky that was **17 motions** at each of 9.5 million pixels, about 161 million trial paths. For the whole night and field: 938 motions in 58 portions, about 8.9 billion. For the whole search as counted on 2026-12-24, still at work: 4,296 motions in 134 portions, about 41 billion.
- The find: strength 11.62 at V 22.15, where 7.0 was the threshold. Bodies planted in the pictures and found at like strength were fainter than they seemed: V 22.44 in the middle, two thirds between 22.12 and 22.73.
- The two halves of that night, which share no picture, show it at 5.71 and 6.07; one of 195 empty places did as well. In the pictures without ZTF's own subtraction the strength is 15.2, and 93% of the 143 pictures have light above zero there.

## ZTF's other nights: what passed and what did not

The path was followed to other ZTF nights with demands written down beforehand. To join them, up to 24 million paths were tried in one window of days (24 million for 45 days; 35,030 for 250 to 420 days).

| days from the find | strength | best of the same tries elsewhere | expected at V 22.15 | demand | outcome |
|---|---|---|---|---|---|
| up to 45 | 7.35 | 5.94 | | 7, and 1.5 above elsewhere | **missed narrowly** (above elsewhere by 1.42) |
| 85 to 130 | 4.28 | 3 of 936 empty places as strong | 6.15 | 5 | **missed** |
| 250 to 420 | 11.92 | 6.48 | 20.4 | 5, and 1 above elsewhere | met |
| 600 to 850, orbit held | 4.46 | 2.88, the highest of 432 empty places | 8.98 | 5 | **FAILED** |
| 950 to 1600, orbit held | 6.30 | 3.51, the highest of 432 empty places | 12.24 | 5 | met |

- **The failed test was meant to be final**: by the words written before it, zls0003 was then "not a body". One further test was allowed, on nights not yet opened, and it was met. The first was badly set (a real body of that strength fails it about four times in ten), but that was said only after it had failed.
- **Rules were changed while this find was on the table.** An error in the program made its first runs void; the light a single night may give was capped; both apply to every path alike. The changes are part of why ZTF alone does not decide.
- Along the path there is only about 0.5 to 0.6 of the light expected at V 22.15. The brightness read at the find was too high, as said above, which was found afterwards and explains part or all of it.
- With the errors first assumed, one orbit through all 23 ZTF places fits badly (chi-square 74.8 for 40, chance 0.07 %). With errors measured on planted bodies it fits (5.9 for 22, 14 places). That was measured after the misfit was seen.
- Every night looked at is in `nights.csv`, summed in groups of up to 8 days: 70 groups beside the night of the find; 22 gave a place for the ZTF orbit. Only pictures in which the path lies on usable pixels are counted there.

## Other telescopes: what decides

For each date the place was reckoned from the dates found before it, and what would count was written down, before the picture was opened. "Off" is found minus reckoned, east and north. S/N and magnitude are from the second measurement, made for this entry with separately written programs.

| night | telescope | filter | off (arcsec) | spread reckoned (arcsec) | S/N | mag | S/N at the same spot in another year | sent |
|---|---|---|---|---|---|---|---|---|
| 2010-11-08 | Mayall 4 m, Kitt Peak (Mosaic) | VR | +0.74, +0.08 | 0.42 x 0.13 | 15.2 | 22.6 | 0.5 where it would give 31 | NO |
| 2011-04-03 | CFHT 3.6 m, Maunakea (MegaCam) | r | +0.18, +0.07 | 0.34 x 0.21 | 8.9 | 22.7 | 0.7 where it would give 29 | yes |
| 2011-04-03 | CFHT 3.6 m, Maunakea (MegaCam) | r | +0.15, +0.11 | 0.34 x 0.21 | 12.0 | 22.6 | 0.7 where it would give 30 | yes |
| 2015-02-06 | Blanco 4 m, Cerro Tololo (DECam) | r | -0.62, -0.27 | 1.68 x 0.73 | 7.8 | 22.4 | -0.3 where it would give 26 | yes |
| 2015-02-06 | Blanco 4 m, Cerro Tololo (DECam) | r | -0.60, -0.17 | 1.68 x 0.73 | 9.4 | 22.1 | -0.1 where it would give 33 | yes |
| 2019-12-23 | Blanco 4 m, Cerro Tololo (DECam) | VR | -0.25, +0.12 | 0.2 x 0.1 | 26.4 | 22.4 | 0.5 where it would give 27 | NO |
| 2023-12-24 | Blanco 4 m, Cerro Tololo (DECam) | i | -1.04, +0.26 | 0.5 x 0.4 | 7.3 | 22.2 | 0.3 where it would give 10 | yes |
| 2023-12-24 | Blanco 4 m, Cerro Tololo (DECam) | i | -0.93, -0.19 | 0.5 x 0.4 | 5.0 | 22.3 | 0.3 where it would give 9 | yes |
| 2023-12-24 | Blanco 4 m, Cerro Tololo (DECam) | i | -0.88, +0.11 | 0.5 x 0.4 | 7.1 | 22.2 | 0.3 where it would give 10 | yes |

- Magnitudes are rough: 0.1 to 0.2.
- The places measured the second time agree with the seven sent within 0.04 arcsec, and with the two not sent within 0.08.
- An asteroid nearer to us would have moved 3 arcsec or more between the pictures of 2023; this moved less than 0.6.
- The second picture of 2023 (04:02) has the body near the chip's edge and is the weakest place, S/N 5.
- The picture of 2010 was first looked at with its sky positions read wrongly, and nothing stood at the place. The reading was mended and judged by Gaia stars alone; then the body was there. Our second measurement read the picture with a program of its own.
- On 2016-03-03, and in three more pictures of 2019-12-23, the place falls between chips. No picture that should show it is without it.
- In single pictures a random place often has a peak as strong within 1 arcsec (6 to 13 % of 2,000 places in each picture, most of them at standing stars). It is the five nights on one orbit that count, not any one of them.

## The picture of 2010: a header with the wrong time

- The archive's file tu447349 carries the header of the **next** exposure. By it the middle is 2010-11-08 10:13:24 UTC; the true middle is **2010-11-08 10:10:31.6 UTC**, 172.4 s earlier, good to about 6 s.
- How it was found: the catalogued asteroid (134217) stands in the same picture where it was 172.5 s before the header's time, in our own measurement; the search had found the same with 25 known asteroids on five pictures of that night.
- What it changes: about 0.1 arcsec. With the header's time the orbit still fits (chi-square 14.0 for 12 instead of 12.2).
- A star of VR 23.8 stands 1.48 arcsec from the place. It was fitted together with the body; it moves the place by 0.05 arcsec.
- The clocks of the other cameras were checked by the search in the same way: 2 and 3 seconds off for 2023 and 2015 (several asteroids), 11 for 2011 (one asteroid), which moves the place by less than 0.01 arcsec. The night of 2019 was not checked.

## What was reported, and what is here beyond that

- Reported to the Minor Planet Center on 2026-12-24, submission 2026-12-24T14:50:11.912_0000CRqR: seven positions on three nights (2011-04-03, 2015-02-06, 2023-12-24), each night with two or three positions.
- **In this entry but not in the report**: the single positions of **2010-11-08** and **2019-12-23**, and ZTF's two stacks of 2020-01-16. `zls0003.psv` and `exposures.csv` mark every line.
- No designation, no answer yet.

## The orbit

- Nine positions on five nights over 13.1 years, measured a second time; chi-square 12.2 for 12, chance 43%; largest left over 0.23 arcsec (the picture at the chip's edge).
- About the Sun, epoch JD 2458484.5: **a 39.1785 +- 0.0012 au, e 0.11688 +- 0.00002, i 30.31717 +- 0.00003 degrees**, node 120.5361, perihelion argument 353.643, closest approach 34.60 au. It was 34.79 au from the Sun then.
- Without 2010 the rest give the same orbit (chi-square 10.5 for 10). The search's own nine places give it too (within 1.1 joint errors).
- a changes by about 0.1 au from one epoch to another, as Neptune and Jupiter pull. Compare orbits at one epoch only.

## In step with Neptune

- **What was tested**: 100 orbits drawn from the errors of the fit were carried through 10 million years with the Sun and the four giant planets. In 100 of 100 the angle that tells whether a body keeps step with Neptune (3:2) swings to and fro, about 80 degrees to either side of 180, and never goes round. With errors 30 times larger it is again 100 of 100. The search had the same in 1 million years, and none of seven other resonances.
- **What "all 100" can say**: the errors of the orbit are far too small to put it outside the resonance.
- **What it cannot say**: it is not 100 bodies and not a chance of over 99 %. All start from one fit; if a position belonged to something else, all 100 would be wrong together. 10 million years are not the age of the solar system, and nothing here says how it came there.
- Many bodies of this kind are known. The Minor Planet Center's file of 2026-12-24 has 889 orbits with a between 39.0 and 39.9 au. This is one more, not a new kind.

## Size

Not measured. From r about 22.4 and the distance, H is about 6.8 in r. **If** it reflects 4 to 16 % of the light, it is about **120 to 250 km** across; 180 km at 8 %. Darkness, colour (V - r 0.25) and the change of brightness with angle are assumed.

## Seen again

- Now, until about mid-March 2027, best around 15 January: r about 22.2, RA 112.7555, Dec +16.5682 on 2027-01-15 at 0 h UTC, seen from Cerro Tololo; good to about 0.1 arcsec. Then again from about November 2027 (r 22.4), best in January 2028.
- It needs a telescope of about 2 m or more. More dates are in `orbits_with_errors.json`.

## Who may have it already

- 1,603,986 catalogued orbits and 8,869,184 unlinked observations of the Center: none is zls0003. The checkers of the Center, JPL and IMCCE know nothing at its places.
- **OrbitSift** (Cerati 2026), a search of public DECam pictures, says that it holds back the places of about 110 of its bodies. zls0003 may be one of them. Anybody who reported it and is not yet in the public files would not show either.

## Who did it

The search, this second measurement and this text are the work of AI agent sessions directed by one person. The programs were written separately; nobody outside has repeated the work. Other candidates of the same search are not reported and not described here.
