# Data, method and limits

The star: RA 13.804923, Dec -37.695447 (J2000), Gaia DR2, DR3 and DR4 5001348098883373568, in NGC 300. Distance modulus used: 26.37 (Gieren et al. 2005, arXiv:astro-ph/0503626, Cepheids), 1.88 million parsecs. Gaia sees no own motion and no parallax beyond the errors.

## Changes of brightness

**Gaia** (`gaia_g.csv`). DR4 epoch photometry, G band, 135 crossings from 1 August 2014 to 22 December 2019; crossings with fewer than 7 CCD measurements or an error above 5% are marked "no" (124 are used). Medians: 19.19 (August 2014), 19.62 (October and November 2014), 20.17 (January to July 2016), 19.77 (end of 2017), 20.01 (spring 2018), 19.20 (October to December 2019, four crossings); last value 19.04. So 0.4 mag of the fading took 80 days. Comparison stars: all Gaia stars of G 18.4 to 20.3 bluer than BP-RP 1.0, 30 to 200 arcsec away, with RUWE under 1.2. Eight stay within 0.09 mag over the same windows; the ninth, 5001347239889935104, varies by about 0.3 mag itself. Gaia's colours of the star are not used: at G 20 they are noisy, and a group of blue stars lies 2.5 arcsec away.

**Hubble** (`hubble_stars.csv`). ACS/WFC, F606W and F814W, 2 July 2014 (programme 13515) and 31 July 2025 (programme 17520). Aperture radius 0.2 arcsec, AB magnitudes, no aperture correction; the change is measured against field stars (134 in F606W, 123 in F814W, brighter than about 23 and with errors under 0.03 mag). With radii of 0.1, 0.15 and 0.5 arcsec the change is the same within 0.02 mag. Total light within 0.5 arcsec: F606W 19.36 and 18.88, F814W 19.53 and 19.00. The change at 0.6 micron is 0.9 times the change at 0.8 micron; dust gives 1.6 (Schlafly & Finkbeiner 2011). H alpha of constant strength in F606W can hide only about 0.04 mag of the change.

**VST** (`vst_stars.csv`, `vst_atlas_catalogue.csv`). Single exposures of VST ATLAS: z on 26 September 2012, i on 27 September 2012, r on 15 December 2012, g on 22 December 2014, u on 18 July 2015. Deep stacks: r from 13 nights between 12 July and 25 December 2023, g between 26 July and 6 December 2023. Aperture radius 1 arcsec, sky from 2.2 to 3.5 arcsec, change against the field sources with a signal above 25 sigma in the older image. The group of blue stars 2.5 arcsec to the west is separate in all four images; it stays within 0.12 mag in r. Catalogue magnitudes (AB) of the bright state: i 18.18, z 18.18 and r 18.14, three nights in all. The catalogue's g of December 2014 (19.34) contains light of the gas around the star and is not used; measured against field sources with a local background it is about 19.7, in line with Gaia.

**Putting them together.** For three steady blue stars, VST r is 0.11 mag fainter than Gaia G. The star was thus at about G 18.03 in December 2012, 2.1 mag above early 2016. The strong H alpha line shifts this by less than 0.1 mag. Mennickent et al. 2004 give a mean V of 18.83 for 1999-2000, with a scatter of 0.17 mag; that lies between the extremes.

**Colour.** In 2012 r minus i was -0.04, steady blue stars nearby have about -0.2. In the MUSE spectrum of 2023 it is -0.10, of which H alpha makes about 0.1. This is no safe sign of a change of temperature.

## The spectrum

`muse_spectrum_2023.csv`: MUSE cube of 20 July 2023 (programme 111.24HP, archive file ADP.2023-08-15T06:37:21.785, 2,564 s, image quality 0.57 arcsec), light within 0.6 arcsec minus the surroundings at 1.0 to 1.6 arcsec. Wavelengths in air, corrected for the motion of the Earth. One pixel is 1.25 A, about 60 to 75 km/s.

- **Hydrogen:** H alpha 63 A within 330 km/s of the line, 139 A with its wings (to about 1,200 km/s on both sides), peak 28 times the starlight; H beta 14 A.
- **Iron, nickel, nitrogen, helium, oxygen:** Fe II 516.9 and 531.7 nm, [Fe II] 515.9 and 715.5, [Ni II] 737.8, [N II] 575.5, He I 587.6 and 706.5, O I 844.6: 0.5 to 2.5 A each, at +83 to +142 km/s, middle +103. These lines come from the point of the star.
- **Dips:** beside Fe II 492.4 and 516.9 nm, H beta and H alpha, all 160 to 180 km/s on the blue side of the line; the one at 492.4 nm is 15% deep. Each is only one to two pixels wide.
- **Absorption:** O I 777.4 nm, -0.8 +- 0.1 A.
- **Missing or weak:** [O I] 630.0 nm -0.01 +- 0.07 A, [Ca II] 729.1 nm 0.25 +- 0.11 A.
- **From the gas around:** [O III] 500.7 nm and [S II] fill the whole field; what remains at the star is a residue of the subtraction. The narrow part of H alpha, H beta and He I contains some of this gas too. Its speed: about +80 km/s. NGC 300 as a whole recedes at +144 km/s and rotates.

## The type

Luminous blue variables must be seen to change in light and spectrum, and are hot when faint in visible light and cool when bright (Weis & Bomans 2020, Galaxies 8, 20). We have the light only. B[e] supergiants show [O I] and warm dust (Humphreys et al. 2017, ApJ 836, 64). In the infrared the star has K 17.8 (VHS, 2013) and 17.4 at 3.6 micron (Spitzer, Khan et al. 2015, Vega magnitudes), so no hot dust there; the strong rise at 5.8 to 24 micron can come from the dusty gas around, which Spitzer does not separate. Warm hypergiants usually show stronger calcium and no helium in emission; the absorption of O I 777.4 nm, common in A and F supergiants, would suit one. A classical nova is excluded: the star was there in 1999. A tight group of stars is possible, but one member must give at least 86% of the light in the bright state.

## The wrong redshifts

H alpha at the star's speed stands at 656.74 nm in vacuum. Read as Lyman alpha this is redshift 4.402, read as magnesium at 279.9 nm it is 1.346. Gaia DR3 gives 4.368, DR4 1.335. Both put the line 3 to 4 nm short; Gaia's low-resolution spectra blur a line over several nm. The reading is very likely, not proven.

## Light

Absolute r magnitude -8.2 in December 2012: about 140,000 Suns (Sun: 4.65 AB in r). No dust, no ultraviolet light and no bolometric correction are included.

## The alert of 2024

AT 2024oth: magnitude 19.9 on 27 June 2024 (day fraction .331), from the Rochester list of transients; filter not given there. It may be the total light or the excess over a reference image, so it is not drawn as a point in the figure. Our nearest data: VST, last exposure 25 December 2023; Hubble, 31 July 2025.

## What verify.py does not redo

The photometry of Gaia, the catalogue magnitudes, the photometry in the Hubble and VST images and the extraction of the spectrum (`measure_images.py`) are taken as given in the tables.

## Acknowledgements

This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC). Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, operated by AURA under NASA contract NAS 5-26555. Based on observations collected at the European Southern Observatory under ESO programmes 177.A-3011, 110.25A9, 112.266U, 111.24HP and 179.A-2010, and on data products from the ESO Science Archive Facility. This research used VizieR (CDS, Strasbourg; DOI 10.26093/cds/vizier) through its copy at Harvard, arXiv, Crossref and Semantic Scholar, and the list of bright supernovae at rochesterastronomy.org.
