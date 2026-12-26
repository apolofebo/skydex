# Data, method and limits

Two objects that Gaia DR3 and DR4 list as quasar candidates (probability above 0.99, with a redshift) and that are most likely luminous stars in nearby galaxies. `stars.csv` holds positions, names, redshifts and distances. Run `python3 verify.py` to recompute every quoted number.

| Star | Galaxy | Swings, each telescope alone | What else speaks for a star |
|---|---|---|---|
| J133654.85-294815.3 = M83-9306 | M83 | Hubble 2004 to 2012, DECam 2013 to 2018, Gaia 2015 to 2020 | Hubble's filters (narrow line at H alpha, ultraviolet light, redder when brighter); no Chandra source |
| J122809.11+440640.3 = AT 2019ejn = kait-19Q | NGC 4449 | Gaia 2015 to 2019, ZTF 2023 to 2025 | Hubble's filters (light at H alpha, ultraviolet light); light curve; no Chandra source |

## Hubble's filters

`hubble.csv`: AB magnitudes in a circle of 0.15 arcsec, sky from 0.45 to 0.8 arcsec, no correction for light outside the circle (0.13 to 0.2 mag, much the same in all filters of one camera). Images from MAST, programmes 9774 (2004), 10585 and 10522 (November 2005), 12513 (July and August 2012), 13364 (July 2014). `photon_error` is the noise of the sky only; realistic errors are 0.02 to 0.05 mag. `hubble_neighbours.csv` holds other point sources of the same images. In M83, 11 of 12 comparisons of 2004 with 2012 agree within 0.05 mag, one differs by 0.11.

- **Line strength:** excess in the narrow filter against the mean of the neighbouring filters, times the width of the filter (F658N 7.5 nm, F660N 3.6 nm, F657N 12.1 nm; filter curves of the SVO Filter Profile Service). M83: 13 nm from F658N, 12 nm from F657N, no line in F673N or F502N. NGC 4449: 8 nm from F658N, and 2.8 nm in F660N. F660N hardly transmits H alpha at the speed of NGC 4449 (3%), so its excess must come from [N II] 658.3 nm, from a broad wing, or from a broad line. Per nanometre it is 0.72 times that of F658N; a single line 9 nm wide centred at 655 nm would give 0.70. Magnesium (279.9 nm) of a quasar at redshift 1.34 would look like that, so the filters alone do not settle the case of NGC 4449.
- **Ultraviolet:** at redshift 4.35 to 4.40, light seen at 336 nm would have started at 62 nm, far beyond the edge at 91.2 nm where neutral hydrogen swallows it. The other possible redshifts are not excluded by this, but at 1.624 and 1.027 (Gaia DR4, NGC 4449) no strong quasar line falls near 657 nm. For M83, 1.360 would put magnesium (279.9 nm) at 660.5 nm, inside F658N and F657N. A line 9 nm wide there would come out 1.17 times as strong in the wider F657N as in F658N; we measure 0.91 with an error of about 0.1, and a narrow line would give 1.00.
- **Colour:** the star in M83 brightened by 1.10 (F435W), 1.22 (F555W) and 1.49 mag (F814W) from 28 July 2004 to 27 August 2012. In July 2012 it was about 0.1 mag brighter than in August.
- **M83 in 2006:** WFPC2 images of 23 July 2006 (programme 10608) already show the star bright, about 20.3 in F439W, 20.1 in F606W and 20.2 in F814W, so most of the rise came within two years. Not used in the entry.
- **NGC 4449 before 2005:** in WFPC2 images of 9 January 1998 (programme 6716) the star is about 23.3 in F555W and 23.8 in F814W, but it stands at the very rim of the picture, where light may be lost. Not used in the entry.
- **1.4 mag brighter from 2005 to 2019:** F555W 20.51 minus 0.17 for light outside the circle, against ZTF g 19.06 and r 18.80 turned into V. Good to about 0.1 mag.

## Gaia, DECam and ZTF

`gaia_g.csv`: Gaia DR4 epoch photometry in G. Typical error of one crossing 0.02 to 0.04 mag. A neighbour in M83 of like brightness stays within 0.13 mag from year to year; its single crossings scatter by 0.14 mag, so in crowded M83 the quoted errors are too small. The Gaia numbers are the same in DR3 and DR4. DR4 marks both stars as variable, class active galaxy (probability 0.998 for M83, 0.74 for NGC 4449), and marks its own redshifts as uncertain (probability 0.36 and 0.53). For the star in NGC 4449 Gaia DR4 gives a motion of 0.57 +- 0.11 milliarcsec a year, formally 5 sigma. A star in that galaxy cannot move so fast, a quasar neither. Hubble shows a fainter star 0.5 arcsec away (F555W 22.9), whose light Gaia partly blends in; when the star brightens, the common centre shifts. Among the 368 variable quasar candidates near galaxies that we looked at, 10% have a formal motion above 5 sigma.

`decam_m83.csv`: NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192), object 147490_552, filter g: the three exposures with the smallest errors of 11 and 12 May 2013 and of 28 March 2018 (universal time), in circles of 1 and 2 arcsec diameter, with 62 neighbours within 1 mag of its brightness. The star fades by 0.73 mag in the small and 0.61 mag in the large circle; the neighbours scatter by 0.04 to 0.06 mag. Exposures of July 2014 give a much larger fading, but there the measured centre is 1 arcsec off the star; they are not used.

`ztf_ngc4449_star.csv`: public light curve at IRSA, one field, no flags, errors under 0.25 mag. Yearly medians in g: 19.07, 19.06, 19.08, 19.13, 19.09, 19.09, 19.34, 19.5 (2018 to 2025). When the Lick Observatory Supernova Search reported it (30 April 2019, 18.8 mag) the star stood at its new steady level; the rise had come in 2016 and 2017. No ZTF curves of neighbours were compared; the fading after 2023 shows in g and in r.

## X-rays

`chandra_neighbours.csv`: Chandra Source Catalog 2.1 (VizieR IX/70) within 90 arcsec. The nearest entries are 21 (NGC 4449) and 19 arcsec (M83) away. Within 80 arcsec it lists sources of 3e-16 (NGC 4449) and 1e-16 erg/s/cm2 (M83). The expected flux uses the relation of Steffen et al. 2006 between ultraviolet light and X-rays, photon index 1.9 and Gaia DR4's two redshifts. Some quasars, above all those with broad absorption lines, are ten or more times weaker in X-rays, so this is support, not proof. One further list has a weak source, seen once in 12 observations (10 counts), 4.3 arcsec from the star in M83: CXOGSG J133654.8-294811 (Wang et al. 2016, J/ApJS/224/40). Its position error is 1.3 arcsec, and neither the Chandra Source Catalog nor the deep survey of Long et al. 2014 (J/ApJS/212/21) has it.

## Gaia's own low-resolution spectra

`gaia_line_test.csv` and `gaia_low_resolution_spectra.csv`: our reading of the mean RP spectra of DR4 (GaiaXPy 3.0.0 bases), fitted with a mean stellar shape, four principal components of bright sources and a narrow bump at 656.7 nm. M83: 13.5 +- 3.9 nm of equivalent width, 3.5 times its error (9 of 1,366 sources of like brightness show one as strong). NGC 4449: 1.7 +- 1.1 nm, no detection; as the star was three times as bright as in 2005, a line of constant light would have shrunk to about 3 nm. Not used as evidence in the entry.

## Light

Distances 4.0 (NGC 4449) and 4.8 (M83) million parsecs, dust of the Milky Way 0.05 and 0.16 mag. Absolute G at Gaia's brightest season -9.0 and -8.4, or 290,000 and 180,000 Suns without a correction for invisible light or for dust in the galaxies.

## Known stars in Gaia's quasar tables

`known_stars.csv`: 2,711 stars from catalogues of known kinds, found in Gaia DR3 within 2 arcsec, and whether their number stands in the quasar candidate table of DR3 and of DR4. Numbers that changed between the releases would be missed, so the DR4 counts are lower limits. `comparison_stars.csv`: Gaia sources of like brightness (0.25 mag) and colour (0.3 mag) 20 to 180 arcsec away; for DR4 only a part was looked up. Standing in the table means "candidate": it is built to miss few quasars. Lists: symbiotic stars J/ApJS/240/21, J/A+AS/146/407; Wolf-Rayet stars III/215, J/ApJ/863/181, J/A+A/565/A27; cataclysmic variables and novae B/cb; helium pairs J/A+A/620/A141; carbon white dwarfs J/ApJ/885/74; nuclei of planetary nebulae J/A+A/640/A10.

## What verify.py does not redo

The photometry on Hubble's images, the photometry of Gaia, DECam and ZTF, the fit to Gaia's low-resolution spectra and the catalogue look-ups are taken as given in the tables.

## Acknowledgements

Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the data archive at the Space Telescope Science Institute (programmes 9774, 10522, 10585, 12513, 13364). This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), and of the Python package GaiaXPy, developed and maintained by members of DPAC. This research uses services or data provided by the Astro Data Lab, which is part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab. DECam data were obtained with the Dark Energy Camera, constructed by the Dark Energy Survey (DES) collaboration, on the Blanco telescope at Cerro Tololo. Based on observations obtained with the Samuel Oschin Telescope 48-inch at the Palomar Observatory as part of the Zwicky Transient Facility project, supported by the U.S. National Science Foundation and a collaboration of partner institutions; light curves from the NASA/IPAC Infrared Science Archive. This research has made use of data obtained from the Chandra Source Catalog, provided by the Chandra X-ray Center (CXC), of the SVO Filter Profile Service, of the SIMBAD database and the VizieR catalogue access tool, CDS, Strasbourg, and of the list of bright supernovae kept by D. Bishop (Rochester Astronomy Club).
