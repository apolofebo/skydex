# J180536.45+620510.5: data, method and limits

## Files
- `verify.py`: recomputes the quoted numbers from the tables here (standard library, seconds).
- `tess_s75.csv`: light of the star in every usable TESS image of Sector 75 (200 s each). Times are BJD(TDB) minus 2457000, corrected to the star. Flux in TESS electrons per second (magnitude 20.44 = 1 e-/s), relative to the quiet days before 3343.6.
- `tess_3h.csv`: the same, three-hour medians (figure).
- `folded.csv`: light against minutes from mid-eclipse for 4 to 8 and 20 to 26 February, with one empty place and the 5 to 95% range of 24 empty places (figure).
- `control_places.csv`: size of the dip on the same clock at the star, 10 nearby Gaia stars and 24 empty places, before, during and late in the outburst.
- `atlas.csv`: ATLAS brightness, image by image.
- `atlas_nights.csv`: ATLAS brightness, one image per night, 2017 to 2026.
- `tess_photometry.py`, `atlas_photometry.py`: how the light curves were measured. `make_figure.py`: draws the figure.
- `searches.json`: catalogue and literature searches.

## TESS
A quiet-days image is subtracted, then one linear fit per image gives the star's light, the drift of the camera, a free level for each pixel column and a smooth background. A star of TESS magnitude 14.9 lies 28 arcsec (1.3 pixels) away; being constant, it drops out.
- **Position.** The outburst light lies 1 to 2.5 arcsec from the Legacy Surveys star. The light missing in the dips: 1.9 ± 1.1 arcsec west and 1.7 ± 1.1 north (first days), 6 ± 3 west and 5 ± 3 north (after 13 February, two standard errors).
- **Period.** Every sensible choice of fit gives 83.338 to 83.350 min; adopted 83.344 ± 0.007 (0.0578778 ± 0.000005 d). From the dips after 13 February alone: 83.349 ± 0.010 min; that clock, run back, meets the dips of 4 to 8 February within 2 ± 3 min. A separate analysis with its own extraction gives 83.350 ± 0.007 min and a mid-eclipse 1.2 min earlier at the reference time; in 480 scrambled copies of its data the same search reached at most half the star's score.
- **Blind search** (50 to 220 min) in 20 to 26 February alone: dip at 83.31 min, 9.0 standard errors; the best of 34 comparison places reaches 4.8. A second extraction with a simpler star shape finds 83.35 min at 6.9 standard errors; the best of its 72 comparison places reaches 5.3.
- **25 images.** One period is 25.003 TESS images. The folded curve therefore holds only 25 distinct moments, 3.3 min apart, which limits the width. A fault on board locked to the exposures cannot be excluded by the period itself; it is excluded because the dip is missing at 34 comparison places and before the outburst (Sector 74 included).
- **Width.** 6 min at half depth after removing the 200-s blur (fits range from 5 to 8). In the first days the minimum is 12 to 14 min wide: eclipse and the trough between two humps together. The two cannot be separated there.
- **Depth, 20 to 26 February.** 2.1 ± 0.3 e-/s of about 2.1 e-/s. The zero level is uncertain by about 1 e-/s, so the share is about two thirds or more. ATLAS on 23 February corresponds to 3.1 ± 0.8 e-/s for a blue disc, which also gives two thirds. Even and odd dips are equal (2.0 ± 0.3 and 2.1 ± 0.3).
- **Humps.** With the dip left out, the double wave from 4 to 11 February has 83.27 ± 0.02 min, slightly faster than the eclipses. Swing about 0.4 mag at the top.
- **Second rhythm.** 84.95 ± 0.13 min, 11 to 16 February, with the dips left out: improvement in chi-square 64, against at most 17 at 34 comparison places at any period from 60 to 110 min, and at most 27 in 200 scrambled copies. Mostly from the first days of that stretch; a separate analysis finds 85.1 ± 0.05 min at lower significance. We call it tentative because it rests on about five days.
- **Sectors 74 and 76** (before and after): no dip in Sector 74 (0.0 ± 0.2 e-/s). In Sector 76 the same clock gives 0.4 ± 0.13 e-/s, a fifth of the late dip and no stronger in the first days; we do not count it.

## ATLAS
33 public images from Haleakala, 15 February to 19 April 2024, and 16 cyan images from 2023 as reference. Four images on each of the first two nights, five on the third. 15 February: c = 19.29 ± 0.11, 0.4 ± 0.4 arcsec from the star. 19 February: c = 20.5 ± 0.3. 23 February: o = 19.5 ± 0.3 (3.7 standard errors). 2 March: o fainter than 20.4. Two other measurements of 15 February give 19.41 ± 0.12 and 19.55 ± 0.10. The single images are too few and too noisy to show eclipses.

**No other outburst.** `atlas_nights.csv` holds one public image per night, the deepest, for 826 nights from 11 May 2017 to 12 November 2026 (Haleakala and Mauna Loa; left out: nights with a 5-sigma limit brighter than 18, eight whose image the server did not return, one defective image). A stack of quiet images in the same filter is subtracted; the brightness scale comes from Pan-STARRS1 stars. The typical 5-sigma limit is magnitude 19.1. On the 823 nights outside February 2024 nothing exceeds 3.5 standard errors, as expected by chance; 15 February 2024 stands out with 6.7 in a single image. An outburst like that of 2024 would have been caught at 5 sigma for 72% of all starting days; the others fall into gaps of up to 112 days.

## Mass ratio and distance
Kato and Osaki (2013, arXiv:1307.5588) link the superhump period to the mass ratio: 0.049 if the disc wave was still growing (their equation 5), 0.094 if it was fully grown (equations 9 and 5). We cannot tell which, hence 5 to 10%.
Distance: peak magnitude 16.9 and a usual peak absolute magnitude of 5.3 give 2.0 kpc; edge-on systems look fainter (6.7 for WZ Sge itself, Kato 2015, arXiv:1507.07659), which gives 1.0 kpc. A white dwarf of about 12,000 K at g = 23.1 would lie near 1.6 kpc.

## Not possible from here
No public ZTF image exists between 15 December 2023 and 9 April 2024 at this place. The star is not in Gaia DR3 or DR4. The clock is lost about half a year after February 2024.
