# Stars probably torn apart by black holes: what each file is

Times are MJD (UTC). Magnitudes are AB, WISE magnitudes Vega. 1 microjansky = magnitude 23.9 (AB). Errors are 1 standard error.

| File | Content |
|---|---|
| objects.csv | one row per object: position, redshift, status, what flared, instruments, first report |
| at2022czy_visible.csv | AT 2022czy with its galaxy in single ATLAS and Catalina images, and a neighbouring galaxy 11 arcsec away measured the same way |
| at2022czy_ultraviolet.csv | the same in Swift images (uvm2, 225 nm; u, 350 nm); stars_light_kept = light of three stars within 5 arcsec compared with sharp images |
| at2022czy_xrays.csv | Swift XRT counts per visit (30 arcsec circle); NICER rates per quiet interval, sky background of about 0.22 per second left in |
| at2022czy_radio.csv | VLASS at 3 GHz, from Skydex at-2022czy-radio-brightening |
| at2022jai_visible.csv | ZTF, field 467, clean images, nightly means, galaxy included |
| at2022jai_infrared.csv | WISE stacks to 2020 and to 2024, AT 2022jai and neighbours |
| candidates_xrays.csv | XMM-Newton and eROSITA for the three candidates |
| j1304_panstarrs.csv, j1304_panstarrs_neighbours.csv | 2MASX J13042654-2027357 in single Pan-STARRS images; the same change for its neighbours |
| j1304_ztf_r_by_year.csv | 2MASX J13042654-2027357 in ZTF red light, median per year |
| wise.csv | WISE medians per visit for the last two galaxies and four neighbours of WISEA J061745.68-581822.6 |
| results.json, searches.json | numbers that verify.py does not recompute; log of the searches |
| verify.py | recomputes the quoted numbers (standard library) |
| make_figure.py | draws the figure from these tables |
| other scripts | from the public files to the tables; each names the files it needs, which are public but not in this folder |

## How the quoted numbers come about
- **Flare over quiet:** median of the flare (MJD 60452 to 60505 for AT 2022czy) over the median of the quiet months, galaxy included. ATLAS uses the orange filter, the Catalina 1.5 m telescope on Mt Lemmon no filter, so the two ratios need not be equal. The noisier Catalina 0.7 m telescope on Mt Bigelow agrees.
- **Ultraviolet:** 28 May 2024 over 5 July 2023, both corrected by three stars. The images from 30 November 2023 to 14 March 2024 are smeared by unsteady pointing (the stars lose 45 to 90 percent of their light in the circle) and are not used. Against 6 August 2023 the ratio is 5.1.
- **X-rays of AT 2022czy:** the Swift visit of 25 January 2024 shows about half the usual rate. Before the loss, 17 visits gave 2,058 counts; after it, 19 visits gave 20, with 9 expected from the background. At least six other sources in the field stay on.
- **AT 2022jai:** 46 times = sum of the bands 0.2-0.5, 0.5-1 and 1-2 keV in 5XMM over the same bands in eFEDS; at least 23 times with the eFEDS flux 3 sigma high.
- **2MASX J13042654-2027357:** 0.91, 0.60, 0.53 and 0.40 mag brighter in r, i, z and y in 2012 and 2013 than before mid-2011 and after 2013; 25 to 41 neighbours change by 0.01 mag or less, with a scatter of 0.01 to 0.05. PSF magnitudes of a galaxy depend on the sharpness of the image, so the quiet level is uncertain by about 0.1 mag.
- **X-rays of 2MASX J13042654-2027357:** eROSITA DR2 (sum of three surveys, December 2019 to June 2021) lists a weak source at its centre, 3eRASS J130426.5-202737, 12 counts, most of them between 1 and 2 keV. The rise is about 70 times, and at least 9 with the XMM-Newton counts 3 sigma low and the eROSITA flux 3 sigma high. The first survey alone has 1 count where 0.75 are expected from the background.
- **eROSITA limit for WISEA J061745.68-581822.6:** 3 counts within 30 arcsec in the first survey (0.2 to 2.3 keV, 2.63 expected from the background), 3-sigma upper limit, 9.31e-13 erg/cm2 per count, 75 percent of the light in the circle. DR2 lists no source there either, but neighbours down to about 0.7e-14 erg/cm2/s, 300 times below the XMM-Newton flux; that is the depth of a catalogue, not a measured limit.
- The flux scales of both telescopes assume a power law; a very soft spectrum would change the ratios.
- **Luminosities** (flat universe, H0 = 70): 0.2 to 2 keV about 4.7, 1.2 and 2.7 x 10^43 erg/s for the three candidates during the flares, too much for an ordinary supernova; the last one rests on a distance from colours.

## Limits
- eROSITA DR2 lists no source at AT 2022czy (December 2019 to June 2021, before its first flare).
- AT 2022czy: the return of the same star is an interpretation; a second star, a change in the disc or gas that covers the X-ray source are not excluded, and we have no spectrum of the second flare. Only one interval is known, and no third flare is seen in images up to August 2026 and in November 2026.
- AT 2022jai: the spectrum of 2021 shows narrow lines only; [O III] is about five times H-beta (H-beta itself is only 1.7 +- 1.0 against 9.1 +- 1.1 in 1e-17 erg/cm2/s), so young stars or a faint active nucleus can make them, and the weak X-ray source of 2019 is in the eFEDS catalogue of active nuclei. The infrared rise is diluted: only about a third of the WISE images in the newer stack were taken after 2020.
- 2MASX J13042654-2027357: two infrared peaks (January 2014, July 2015) but only one visible flare is covered; no visible data were found for 2015. The red light did not fade between March 2012 (r = 16.36) and May 2013 (16.28), and the weak X-ray source of 2019 to 2021 (about 2 x 10^41 erg/s) has 10 of its 12 counts between 1 and 2 keV: an outburst of a faint active nucleus is at least as likely as a torn star. The type Ia supernova SN 2019dzn, 13.8 arcsec away, is unrelated.
- WISEA J061745.68-581822.6: no visible light curve and no spectrum were found.
