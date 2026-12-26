# What is sure and what is not

Strength and S/N mean light divided by its noise. ZTF: the Zwicky Transient Facility, a 1.2 m telescope on Palomar. CFHT: the Canada-France-Hawaii Telescope. "The search" found the body; "the second session" checked it with code of its own.

## In one paragraph

Sure: a point of light stands in eleven single pictures of two larger telescopes, on five nights from March 2014 to March 2016, on one orbit beyond Neptune, and at none of these spots is there anything of its brightness on another date. Sure within the errors of that orbit: it keeps step with Neptune, two rounds for Neptune's three. Not sure: its size, whether somebody else has it already, and any word like "discovery": the Minor Planet Center has not answered yet. Weak on their own: the single ZTF places.

## How it was found, and out of how many tries

- 93 ZTF pictures of one night, 2018-12-17 (field 512, chip 10, quadrant 2, 30 s each, 4.3 hours), were added along trial motions: every motion that a bound body between 28 and 120 au can have, going forward around the Sun.
- For this portion of sky that was **77 motions** at each of 9.5 million pixels, about 729 million trial paths. For the whole night and field: 4,635 motions in 61 portions, about 44 billion. For the whole search as counted on 2026-12-25, still at work: 9,528 motions in 326 portions, about 90 billion.
- The find: strength **10.90**, where 7.0 was the threshold.
- **Its brightness that night came out too high in the search**: V 21.54, against V 22.48 from the nights around it. The second session summed the same night anew and has **V 22.35 to 22.5**. A find is picked for being high, so some of this is expected.
- The second session, told where to look by the eleven single pictures alone, found the body in that night's sum at strength 13.6, and 15.1 with standing light taken out. But 17 of 37,420 places were as strong when the motion was left free: **this night alone, as a blind search, would not prove a body.**

## ZTF's other nights

The path was followed to other ZTF nights, with demands written down before each span was opened. In one step of the first span up to 24 million paths were possible.

| days from the find | strength | best elsewhere | expected at V 22.48 | demand | outcome |
|---|---|---|---|---|---|
| up to 85 | 10.61 | 7.75 | | 7, and 1.5 above elsewhere | met |
| 85 to 130 | 6.48 | 2.08 | 7.42 | 5, and 1 above elsewhere | met |
| 250 to 420 | 7.25 | 2.42 | 8.77 | 5, and 1 above elsewhere | met |
| 600 to 850, orbit held | 10.65 | 3.09, the highest of 432 empty places | 12.4 | 5, no empty place as strong | met |
| 950 to 1600, orbit held | 8.97 | 3.77, the highest of 432 empty places | 11.6 | the same | met |

**How weak ZTF's single places are**
- They are sums of up to 8 nights, never single pictures. 91 such sums were looked at beside the night of the find; 30 gave a place for the orbit (strength 3 and up), 61 were too weak to say anything. All are in `nights.csv`.
- In the first span only 0.4 of the light came that the too bright find had promised.
- With the errors first reckoned, one orbit through the 31 ZTF places fits badly (chi-square 194 for 56). With errors measured on bodies planted in another field it fits (59.0 for 56); that these would be used was written down before those nights were opened.
- The second session finds 7 of the 42 places the search claims in ZTF's sums more than four of their stated errors from the orbit of the single pictures.
- No ZTF place is in the orbit given here, nor in the report to the Minor Planet Center.

## Other telescopes: what decides

Before a picture was opened, the place was reckoned from what was known by then, and what would count was written down. Step 1 used **ZTF alone**, three years later than these pictures. Step 2 used ZTF and step 1; step 3 all before it. "Off" is found minus reckoned, east and north. S/N and magnitude: the search's, then the second session's.

| step | night, UTC | telescope | filter | off (arcsec) | spread reckoned (arcsec) | S/N | mag | highest S/N at the same spot on another date | sent |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2015-10-15 10:54 | CFHT 3.6 m, Maunakea (MegaCam) | r | +1.87, -0.06 | 1.1 x 0.4 | 17.8, 22.0 | 22.18, 22.23 | 0.9 where it would give 10 or more | yes |
| 1 | 2015-10-15 14:53 | CFHT 3.6 m, Maunakea (MegaCam) | r | +1.94, -0.04 | 1.1 x 0.4 | 25.6, 34.7 | 22.15, 22.21 | 0.6 where it would give 11 or more | yes |
| 1 | 2015-10-18 10:19 | CFHT 3.6 m, Maunakea (MegaCam) | r | +2.01, -0.01 | 1.1 x 0.4 | 9.7, 10.2 | 22.13, 22.24 | 1.3 where it would give 18 or more | yes |
| 1 | 2015-10-18 14:43 | CFHT 3.6 m, Maunakea (MegaCam) | r | +1.93, -0.10 | 1.1 x 0.4 | 20.2, 25.6 | 22.20, 22.21 | -0.2 where it would give 20 or more | yes |
| 2 | 2014-03-28 23:49 | Blanco 4 m, Cerro Tololo (DECam) | r | -1.46, 0.00 | 0.68 x 0.09 | 13.9, 13.8 | 22.24, 22.23 | -1.0 where it would give 17 | NO |
| 2 | 2015-02-06 02:25 | Blanco 4 m, Cerro Tololo (DECam) | VR | -1.03, -0.04 | 0.48 x 0.07 | 20.1, 21.8 | 22.11, 22.05 | 3.0 where it would give 23 | NO |
| 2 | 2016-03-03 00:44 | Blanco 4 m, Cerro Tololo (DECam) | VR | -0.74, +0.02 | 0.36 x 0.05 | 23.9, 20.5 | 22.20, 22.10 | -0.4 where it would give 19 | NO |
| 3 | 2015-10-15 13:44 | CFHT 3.6 m, Maunakea (MegaCam) | r | 0.01 in all | 0.07 x 0.05 | 17.1, 18.0 | 22.14, 22.24 | 1.0 where it would give 10 or more | yes |
| 3 | 2015-10-18 10:22 | CFHT 3.6 m, Maunakea (MegaCam) | r | 0.12 in all | 0.07 x 0.05 | 12.5, 13.3 | 22.13, 22.20 | 1.2 where it would give 18 or more | yes |
| 3 | 2015-10-18 11:46 | CFHT 3.6 m, Maunakea (MegaCam) | r | 0.02 in all | 0.07 x 0.05 | 18.3, 22.3 | 22.15, 22.20 | 0.5 where it would give 19 or more | yes |
| 3 | 2015-10-18 13:12 | CFHT 3.6 m, Maunakea (MegaCam) | r | 0.01 in all | 0.07 x 0.05 | 21.0, 24.2 | 22.10, 22.12 | 0.9 where it would give 21 or more | yes |

- The four of step 1 all lie about 1.9 arcsec east of the reckoned place, which was itself uncertain by 1.1: one common error of the reckoned orbit, 1.7 times its spread.
- On 2015-02-06 a star stands about 2.3 arcsec beside the body; the 3.0 left at that spot in 2016 is its wing.
- On 2015-10-18, picture 1838267p has a dead column 1.3 arcsec from the body. It was bridged; the place moved by 0.006 arcsec.
- Magnitudes are rough, 0.1 to 0.2; the filter VR is wider than r.
- Says nothing: CFHT 1837920p of 2015-10-15, taken at dawn. On no usable part of a chip: 1837919p, four CFHT pictures of 2015-10-19, and the other pictures the Blanco telescope took on these dates and later. No picture that should show the body is without it.

## Two sessions, one body

- All eleven pictures were measured twice, with separately written code. The places agree within **0.044 arcsec**, less than their joint errors.
- They differ in one thing: all five pictures of 2015-10-18 lie 0.034 arcsec further north in the second set. That is a common shift in tying these pictures to Gaia's stars; on 2015-10-15 there is none.
- One orbit fitted to each set with one program: chi-square 14.8 and 13.6, both for 16; no element differs by more than 0.3 of its error.
- An error of 0.023 arcsec is added to each of the search's places, measured on 36 bright asteroids. It was added after the fit was seen to be poor without it (chi-square 28.5 for 16, chance 2.7%); the orbit is the same.
- Any one of the five nights, left out, is foretold by the other four (lowest chance 33%).

## Only two nights have two or more pictures

- 2015-10-15 has three, 2015-10-18 has five. The other three nights have **one picture each**.
- **A third such night was looked for in the archives' lists**: Subaru, ESO, NOIRLab, the Isaac Newton Telescope and Calar Alto, and CFHT's as the search had them. There is none. Subaru has one more single picture (2019-12-03); it needs an account, so it was not opened. Not asked: Keck, Gemini, GTC, Pan-STARRS.
- **ZTF's night of the find, cut in two halves**, would have been a third. The second session finds the body in both, on the orbit: strength 6.9 in the first, 14.3 in the second. It was **not used**, because the first half misses the demand written beforehand: one of 1,000 false paths is as strong. The halves also differ by half a magnitude, which is not understood.

## What was reported, and what is here beyond that

- Reported to the Minor Planet Center on 2026-12-25, submission 2026-12-25T14:46:07.091_0000CS20: eight positions on two nights, 2015-10-15 and 2015-10-18, CFHT.
- **In this entry but not in the report**: the single positions of **2014-03-28, 2015-02-06 and 2016-03-03** (Blanco telescope). `zls0013.psv` and `exposures.csv` mark every line.
- No designation, no answer yet.

## The orbit

- Eleven positions on five nights over 705 days, nothing of ZTF; chi-square 14.8 for 16, chance 54%; largest left over 0.09 arcsec.
- About the Sun, epoch JD 2458484.5: **a 39.2178 +- 0.0019 au, e 0.26890 +- 0.00010, i 11.02221 +- 0.00010 degrees**, node 203.7712, perihelion argument 197.14, closest approach 28.67 au. It was 31.21 au from the Sun then.
- With the two halves of ZTF's night: 15.3 for 20. With 31 ZTF places: 81.7 for 78, a 39.2173 +- 0.0010. The same orbit.
- a changes by up to about 0.1 au from one epoch to another, as Neptune and Jupiter pull. Compare orbits at one epoch only.

## In step with Neptune

- **What was tested**: 100 orbits drawn from the errors of the fit were carried through 10 million years with the Sun and the four giant planets. In 100 of 100 the angle that tells whether a body keeps step with Neptune (3:2) swings to and fro, about 42 degrees to either side of 181, and never goes round. With errors 30 times larger: 100 of 100. The search had 100 of 100 in 1 million years, and none in seven other resonances.
- **What it can say**: the errors of the orbit are too small to put it outside the resonance.
- **What it cannot say**: it is not 100 bodies and not a chance of over 99 %. All start from one fit; if a position belonged to something else, all 100 would be wrong together. 10 million years are not the age of the solar system, and nothing here says how it came there.
- Many bodies of this kind are known. The Minor Planet Center's file of 2026-12-24 has 889 orbits with a between 39.0 and 39.9 au. This is one more, not a new kind.

## Size

Not measured. From r about 22.2 and the distance, H is about 7.1 in r. **If** it reflects 4 to 16 % of the light, it is about **110 to 230 km** across; 160 km at 8 %. Darkness, colour (V - r 0.25) and the change of brightness with angle are assumed.

## Seen again

- Now, until about the end of March 2027, best around 15 January: r about 22.3, RA 109.5552, Dec +10.8009 on 2027-01-15 at 0 h UTC, seen from Cerro Tololo. It needs a telescope of about 2 m or more.
- **That place is good to about 6 arcsec along its path** and 1 across, because the eleven pictures end in 2016. With the ZTF places the orbit puts it 2.0 arcsec further east, well inside that.
- Then again from about November 2027 (r 22.5), best in January 2028. More dates are in `orbits_with_errors.json`.

## Who may have it already

- 1,603,986 catalogued orbits and 8,869,184 unlinked observations of the Center: none is zls0013. Asked at its places of 2015-10-15 and 2015-10-18, each time with a known asteroid of the same picture as control:
  - All 1,603,986 orbits of the Minor Planet Center's file of 2026-12-24, carried to its places by our own program: 2015-10-15: nearest 3.8′ away, control (42755) back 0.1″ from its place; 2015-10-18: nearest 4.5′ away, control (159238) back 0.3″ from its place; none beyond 15 au within 30′.
  - the Minor Planet Center's checker (30′ around): asked 2026-12-25, no answer: it timed out, then refused.
  - JPL's small-body identification (half-box 3′): 2015-10-15: nearest body 3.8′ away, control (42755) back 1.4″ from its place; 2015-10-18: no body in the box, control (159238) back 0.6″ from its place.
  - IMCCE's SkyBoT (10′ around): 2015-10-15: nearest body 3.8′ away, control (42755) back 3.1″ from its place; 2015-10-18: nearest body 4.5′ away, control (159238) back 5.8″ from its place (over the 5″ we had allowed, so this night does not count).
- **OrbitSift** (Cerati 2026), a search of public DECam pictures, says that it holds back the places of about 110 of its bodies. zls0013 may be one of them. Anybody who reported it and is not yet in the public files would not show either.

## Who did it

The search, the second session and this text are the work of AI agent sessions directed by one person. The programs were written separately; nobody outside has repeated the work. The same search found zls0003, which is on Skydex. More candidates of it exist; they are not reported and not described here.
