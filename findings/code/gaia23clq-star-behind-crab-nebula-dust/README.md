# A star fading behind a dusty filament of the Crab Nebula (Gaia23clq): what each file is

"Usual" brightness: median before 2022 for Gaia and ZTF, median after mid-2014 for Hubble. Positions J2000.

| File | Content |
|---|---|
| ztf.csv | ZTF magnitudes (AB) of the star in g and r and of a neighbour star (83.613597, 22.001432) in r; flagged and smeared images left out |
| gaia_alerts.csv | G magnitudes from the Gaia alert page; times are TCB at the solar system's centre |
| hubble_f550m.csv | ACS F550M, 0.5 arcsec aperture: the star and a neighbour (83.616498, 22.011550); empty where the neighbour is not on the image |
| hubble_2024.csv | WFC3 F547M of 23 February 2024 minus ACS F550M of 21 January 2015, for the star and six others |
| hubble_1994_2008.csv | WFPC2: the star against the median of 1994 to 2001 (outer light, F547M) or against its neighbours in 2015 (other rows); the F547M row of 24 October 1999 is from hubble_1999.py, relative to 2008; last three rows WFC3 of 23 February 2024 |
| soar.csv | SOAR: the star against the stars around it, relative to 5 January 2013, one row per image |
| jwst_stars.csv | JWST fluxes in fixed small apertures (0.16, 0.25, 0.35 and 0.45 arcsec at 1.6, 4.8, 5.6 and 11.3 micrometres), not corrected for the light outside: compare stars with each other, not bands |
| sitelle_spectrum.csv | CFHT SITELLE, 26 December 2022: light within 1 arcsec of the star and median of the ring from 1.6 to 2.8 arcsec, same area, 1e-16 erg/s/cm2/A |
| gas_path.csv | brightness of the gas, in units of the median, at the places in three old Hubble images from which it reaches the star in the given year |
| map_*.csv | the three maps of the figure, 0.08 arcsec per value, 4.8 arcsec to each side, first row south, first column west; scaled to 0 to 999. Bad pixels of the JWST image are filled from their neighbours |
| gaia_dr4_stars_near_crab.csv, gaia_fading_alerts.csv | for the estimate of chance |
| results.json | measured values that verify.py takes as given |
| searches.json | log of the searches in catalogues, archives and papers |
| verify.py | recomputes the quoted numbers (standard library) |
| image_measurements.py, early_hubble.py, hubble_1999.py, sitelle_reader.py, soar_photometry.py | from the public images and spectra to the tables |
| make_figure.py | draws the figure from these tables |

## How the quoted numbers come about
- **g on 14 September 2023:** the catalogue value is 2.53 magnitudes below normal, on a blurred image (2.5 arcsec). Subtracting later images gives less, so the entry says "about 2 to 2.5".
- **28 July 2024:** two clean images four minutes apart, 1.27 and 1.49 magnitudes, taken low in the sky; the neighbour star is steady to 0.05 in both. The night before the star was 0.5 to 0.7 below normal.
- **Hubble, March 2012:** the star lies near the gap between the two detectors; two of the four exposures lose it there. The two good ones agree to 0.01 magnitudes. In February and April it lay on the same rows and was 0.25 brighter, so the gap is not the cause.
- **Hubble, 1994 to 2001:** exposures of about 800 seconds and more overfill the pixels at the star's centre, so its light is measured from 0.5 to 1.6 arcsec from the centre. The drizzled images of the archive (hst_*_drz.fits) lose part of the star's core and make it look too faint. The level of these dates is tied to that of 2008 and later to about 0.15 magnitudes only, and this outer light changes with the place on the detectors, so the entry says "within 0.2".
- **24 October 1999:** in the single F547M image (u5d10301r) three pixels at the centre of the star stand at the limit of the converter (4095 counts in the raw file), so a plain sum loses 0.45 magnitudes. The outer light is 0.35 low as well, but the light around the comparison stars is also weaker on this image than on the others. A profile made from eight stars on the same image and fitted to the pixels that are not full gives 0.09 magnitudes against them, 0.06 more than in 2008 with the same method (scatter 0.07); the three F631N images that begin six minutes later give 0.03 to 0.09. The star is normal on all eight images of that night.
- **SOAR, 28 December 2011:** eight images in V; 0.02 with a scatter of 0.03. 5 February 2012: one image in Stromgren y; 22 other stars scatter by 0.05.
- **Motion of the gas:** the filament in the light of [O I] in October 1999 and February 2024, both images centred on the star. The expansion centre is from arXiv:2502.19632.
- **Radial velocity:** one velocity fitted to H-alpha, [N II], He I and [S II]. Half a parsec behind the centre: velocity times the age that follows from distance to the centre and motion (890 years).
- **Forecast:** the 1994 and 1999 images are read along the way back of the gas. All three maps peak between 2034 and 2036; an error of 5 percent in the motion shifts this by about 2 years. The [O I] image of 2024, with a shorter way to go, peaks between 2033 and 2034.5; there the same error counts for half a year. The JWST image at 21 micrometres brightens along the same way until about 2030 and then stays bright. It supposes that dust and bright gas go together.
- **Chance:** Gaia DR4 has 1,092,492 stars brighter than G 17.5 among the 10,000,000 lowest random indices of 2,000,033,276, so 218 million in the sky. The alerts run to January 2025. The region was chosen after the event. The star was found in a look through 1,110 fading alerts of all brightnesses.
- **Kind of star:** BP - RP 1.11 less about 0.65 for the dust in front of the Crab (E(B-V) about 0.5) is about 0.45; G 16.86 at 2.6 kpc behind 1.3 magnitudes of dust is an absolute magnitude of about 3.5. Both fit a star of type F.
- **An orbiting body:** for returns after 11.3 to 12.4 years at least one of the ten Hubble dates from October 1999 to April 2001 falls into the dimmed time. Clouds that are not there at every return are not excluded.
- **Position of the tip in 2012:** 0.071 arcsec per year over the 12 years to February 2024.

## Limits
- The star lies behind the nebula only with a probability that 1.5 standard errors give. If it lies in front, the Crab cannot be the cause.
- Random tracks across the old maps fit the dates of the two fades as well in 3.5 to 10 percent of cases (25 to 36 percent for the 1994 map).
- [O I] light around the star in 2024 is brighter than about 90 percent of the sky nearby: a filament lies on one star in ten there by chance.
- Drop in g over drop in r: 1.9 to 2.15 by the choice of the normal level, against 1.43 for ordinary interstellar dust. The nebula's light makes both levels uncertain. Hubble, which separates the star from the nebula, points the same way in February 2024: 0.31 magnitudes at 502 nm against 0.18 at 631 nm.
- XMM-Newton's optical monitor (catalogue XMM-SUSS6.0) has the star on 13 dates from 2001 to 2022, but in the nebula its magnitudes scatter by a magnitude and more for many sources, so they say nothing about fades.
- The SITELLE cubes of 2020 and 2022 are too noisy for a type of the star. Near-infrared images of 12 March 2012 (Mont-Megantic, 2.17 micrometres) do not reach it.
