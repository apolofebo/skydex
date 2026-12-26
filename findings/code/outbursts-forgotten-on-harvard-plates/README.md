# Outbursts forgotten on Harvard plates: what each file is

Plates: scans, plate lists and light curves of DASCH Data Release 7 (dasch.cfa.harvard.edu). Magnitudes are blue (B). Dates are the start of the exposure in UT (PDS 35: middle).
Letters in front of a plate number name the telescope: b = 8-inch Bache, i = 8-inch Draper, ac = 1.5-inch Cooke, mf = 10-inch Metcalf, a = 24-inch Bruce, dsb = Damon South blue camera. The 8-inch Bache telescope stood in Arequipa, Peru, in 1901 and in Bloemfontein, South Africa, from 1927.

| File | Content |
|---|---|
| objects.csv | the three stars: names, positions, dates, telescopes |
| nova_1901_plates.csv | ZTF24aaadpke: magnitudes from DASCH, limits, distance from the Gaia star |
| uy_vol_plates.csv | UY Vol: light on 206 plates, 1 = a star of B 17.0; two empty control places |
| pds35_plates.csv | PDS 35: DASCH magnitudes from blue, yellow and red plates |
| other_measurements.csv | Gaia, Tycho-2, IAU Circular 4039 |
| stamps.json | the small pictures of the figure (0 to 99, north up, east to the left) |
| uy_vol_field_stars.csv | Gaia DR3 stars of the field, input of plate_photometry.py |
| plate_photometry.py | from a plate cutout to the light at a given place; the cutouts are public but not in this folder |
| verify.py, make_figure.py, searches.json | recomputes the quoted numbers; draws the figure; log of the searches |

## How the quoted numbers come about
- **Nova, 6 September 1901 (b28464, 60 minutes):** the plate is scratched, but three stars of B 14.7 to 14.9 at 2 arcminutes from the place stand out clearly (peaks of 160 to 310 scan units; typical empty spots 42; the place itself 48).
- **Nova, 17 September (i27498):** few stars on this plate are as bright, so 9.4 is good to about 0.4 mag. The image is as wide as that of a star of 7.1 and far stronger than that of a star of 11.6 on the same plate.
- **Nova, position:** 0.3, 1.5 and 1.6 arcseconds from the Gaia star on i27498, i27672 and b28804. The images of the 1.5-inch telescope are too coarse for that.
- **Nova, brightness, second way:** plate_photometry.py gives 13.7 +- 0.4 (4 October) and 15.2 +- 0.2 (14 November), as DASCH does within the errors.
- **Nova, today:** B 17.2 from Gaia's G 17.14 and colour 0.06.
- **Nova, 1902:** plates of 27 June (limit 15.1) and 7 July (limit 14.7) show no clear image. Those of 7 July have a weak trace (2.5 standard errors) near 15.0; the deeper one of 27 June does not.
- **Later entries in DASCH** near the place (1928, plate rh00374; 1975, plate dnb01100) are not eruptions: the pictures show no star there.
- **UY Vol, means:** weighted by 1/error^2, no plate counted with an error below 0.1, plates with errors above 1 left out. The means of the control places stay within 2 standard errors of zero.
- **UY Vol, two telescopes:** December 1937 (b62694, b62704). None of the 37 plates of the 8-inch telescope from the quiet years exceeds 2.1 standard errors. A 24-inch plate of 13 November 1937 (a19842) shows nothing, but it is too shallow to say more than fainter than about 17.1.
- **UY Vol, not counted:** four 8-inch plates from April 1939 to May 1940 add up to 0.22 +- 0.08 and one 10-inch plate of 31 December 1942 has 0.80 +- 0.23. An 8-inch plate of 19 January 1944 shows nothing (-0.2 +- 0.3).
- **UY Vol and eclipses:** the exposures of 45 minutes are longer than the eclipses (8 minutes), which change the light by less than 20 percent.
- **PDS 35:** DASCH magnitudes without flagged measurements. One plate (mf26392, May 1939, 12.8) is a double exposure on which every star is doubled; it is left out. The ten blue plates of 1971 to May 1979 have a median of 13.7, one magnitude brighter than before 1955. Other cameras took them, but thirteen neighbours of similar brightness show no such step between the cameras (median 0.02 mag, scatter 0.17), so the star had brightened before 1971. No plates from 1954 to 1971.

## Limits
- UY Vol in 1941 to 1944 rests on one telescope.
- The top of the nova is not covered; its class rests on brightness, distance and speed of the fade, not on a spectrum of 1901.
- Plate magnitudes of single bright stars can be off by some tenths.

This work has made use of data provided by Digital Access to a Sky Century @ Harvard (DASCH), which has been partially supported by NSF grants AST-0407380, AST-0909073, and AST-1313370. Work on DASCH Data Release 7 received support from the Smithsonian American Women's History Initiative Pool.
