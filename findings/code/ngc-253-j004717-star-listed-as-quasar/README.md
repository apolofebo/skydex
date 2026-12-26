# Data, method and limits

J004717.78-251956.9 (RA 11.824085, Dec -25.332465) in the galaxy NGC 253: listed as a quasar candidate in Gaia DR3 and DR4, a luminous star by its spectrum. Run `python3 verify.py` to recompute every quoted number.

## Two telescopes see it fade

- **Gaia:** `gaia_g.csv`, DR4 epoch photometry in G, 63 crossings. Typical error of one crossing 0.026 mag; the points scatter by about 0.04 mag, and three of them (2016 and 2017) stand 0.2 to 0.4 mag too bright.
- **DECam:** `decam.csv`, single exposures from the NOIRLab Source Catalog DR2 (Nidever et al. 2021, AJ 161, 192), object 140048_9857, magnitudes in a circle of 1 arcsec diameter; `decam_exposures.csv` names the images. The star is compared, filter by filter, with field stars within 3.6 arcmin that in December 2014 were within 1 mag of its brightness, had errors below 0.08 mag and the same shape (difference between the circles of 1 and 2 arcsec within 0.35 mag of the star's). Their median takes out seeing and zero point, their scatter is the error (0.05 to 0.16 mag). The entry's table quotes g and r only, and the claim rests on g. In i and z the measured centre lies 0.3 to 0.55 arcsec from the star, because a redder neighbour is blended in, and it moves by up to 0.16 arcsec between the dates; that alone can cost up to 0.3 mag, so the larger values there (0.34 to 0.58 mag) are not used. In g and r the centre lies within 0.3 arcsec and moves by up to 0.14 arcsec, worth 0.01 to 0.03 mag. Without the condition on shape the fading in g and r comes out at 0.45 to 0.60 mag, so single values are good to about 0.15 mag. The size of the circle matters in r: against field stars of the same brightness and shape within 6 arcmin, circles of 1, 2 and 4 arcsec diameter give a fading in g of 0.36, 0.36 and 0.42 mag (December 2015) and 0.36, 0.33 and 0.25 mag (September 2016), but in r of 0.26, 0.13 and -0.21 mag and of 0.37, 0.22 and -0.11 mag (minus: brighter). The r image of December 2014 is the sharpest, and in blurred images the neighbour's light leaks into the wide circles: two i images of 15 and 22 December 2014 differ by 0.07, 0.12 and 0.27 mag in the three circles, brighter in the more blurred one. This leak hides fading, it does not make it, but it leaves r as weak support only. One or two field stars per filter fade as much in that filter; of the nine measured in both none fades by more than 0.15 mag.
- **Colour:** dust that dims green light (g) by 0.37 mag would dim red light (r) by about 0.26; DECam measured 0.41 with an error of about 0.1. This is too coarse to tell dust from a change of the star itself.

## The spectrum

ESO archive, MUSE, programme 108.2289: a combined cube (ADP.2025-07-06T07:52:11.871, 845 s) and two single exposures of 211 s of 26 September 2022 (ADP.2022-10-11T17:21:27.147 and .151). `muse_spectrum.csv`: light within 0.6 arcsec of the star minus the median of a ring from 1.0 to 1.8 arcsec; air wavelengths, corrected for the motion of the Earth. `surroundings` is that ring, scaled to the same area. In the single exposures the coordinates of the cube are off by 1.1 arcsec; the star is identified by its neighbour (0.4 arcsec west, 1.4 north), which stands in the same place in Hubble's image of July 2025.

- H alpha: equivalent width 10.1 nm within 230 km/s, peak 30 times the starlight, wings to at least 600 km/s; width at half height 170 km/s, close to the resolution. [N II] 658.3 nm 2.3 nm. With wings and both [N II] lines about 15 nm.
- H beta 0.88, He I 587.6 nm 0.27, [N II] 575.5 nm 0.29, Fe II 531.7 nm 0.38, 501.8 nm 0.26, 492.4 nm 0.17, [Fe II] 515.9 nm 0.24, O I 844.6 nm about 0.5 nm. [O III] 500.7 nm, [O I] 630.0 nm and [Ca II] 729.1 nm: not seen.
- [S II] 671.6 and 673.1 nm about 0.5 nm each: thin gas within 0.6 arcsec (10 parsecs) of the star adds to the narrow lines. The ring's H alpha is 18% of the star's.
- Speeds: 441 to 479 km/s, median 449. The gas around the star: 434 to 441 km/s.

## Gaia's lists and Gaia's own spectrum

`gaia_lists.csv`: what Gaia says about the star. `gaia_line_test.csv` and `gaia_low_resolution_spectrum.csv`: our reading of the mean RP spectrum of DR4 (pseudo-wavelength and bases from GaiaXPy 3.0.0). The coefficients were fitted, with their full errors, by a mean stellar shape, four principal components of 3,106 bright sources and one narrow bump at 656.7 nm. The bump comes out at 12.1 +- 2.1 nm of equivalent width, 5.7 times its error (4 to 5 times if the errors are enlarged to match the residuals); its best place is 659.5 +- 1.5 nm. Two of 658 sources of like brightness show one as strong. The same fit gives 12.2 +- 0.6 nm for J125045.84+410408.3 in M94, whose DESI spectrum has the line (Skydex m94-massive-star-listed-as-quasar). The spectrum is noisy, so this is support, not proof. Lyman alpha at Gaia's DR3 redshift would lie at 651 nm. The redshift of DR4 (0.926) has no strong quasar line there; Gaia marks it as uncertain (probability 0.64).

## Earlier records

- Bailin et al. 2011 (ApJ 736, 24, J/ApJ/736/24) list V 18.88 and I 17.95 for a source 0.6 arcsec away, and XMM-Newton's optical monitor (II/378) a source of 20.3 mag in blue light 0.7 arcsec away. So the star was there before Gaia, and it is no nova or supernova of the last decade. In both, neighbours may be blended in; no trend is derived.
- Dark Energy Survey: DES J004717.77-251956.8, and a very unlikely RR Lyrae candidate (score 0.04) in Stringer et al. 2019 (J/AJ/158/16), that is, a source whose brightness changed.
- Gaia DR4 marks it as variable, class active galaxy (probability 0.999).
- Hubble F814W, 19 July 2025 (programme 17809): 21.1 (AB, 0.15 arcsec circle), a single sharp point. If the colour has not changed, the star has faded further since 2019; there is no second good image to compare. A Hubble image in F657N of 7 July 2026 (programme 18086) covers the star but was not used: its stars are blurred.
- Spitzer lists an infrared source at the place (Williams & Bonanos 2016, J/A+A/587/A121: 16.8 mag at 3.6, 16.1 at 4.5 micron). With images 2 arcsec wide it can't be assigned to the star alone; warm dust would fit a B[e] supergiant.

## X-rays

`chandra_neighbours.csv`: Chandra Source Catalog 2.1 (VizieR IX/70) within 90 arcsec. The nearest entry is 25 arcsec away; within 80 arcsec it lists sources down to 2.3e-15 erg/s/cm2. A typical quasar of this brightness at Gaia's DR4 redshifts would give 1.4e-14 to 3.9e-14 (Steffen et al. 2006, AJ 131, 2826; photon index 1.9). Some quasars are ten or more times weaker in X-rays, so this is support only.

## Light

Distance 3.5 million parsecs, dust of the Milky Way 0.05 mag. Absolute G at the end of 2014 -8.4, or 160,000 Suns without a correction for invisible light or for dust in NGC 253.

## What verify.py does not redo

The extraction of the MUSE spectrum, the photometry of Gaia and DECam, the choice of the field stars, the fit to Gaia's low-resolution spectra and the catalogue look-ups are taken as given in the tables.

## Acknowledgements

Based on observations collected at the European Southern Observatory under ESO programme 108.2289. This work has made use of data from the European Space Agency (ESA) mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), and of the Python package GaiaXPy, developed and maintained by members of DPAC. This research uses services or data provided by the Astro Data Lab, which is part of the Community Science and Data Center (CSDC) Program of NSF NOIRLab. DECam data were obtained with the Dark Energy Camera, constructed by the Dark Energy Survey (DES) collaboration, on the Blanco telescope at Cerro Tololo. Based on observations made with the NASA/ESA Hubble Space Telescope, obtained from the data archive at the Space Telescope Science Institute. This research has made use of data obtained from the Chandra Source Catalog, provided by the Chandra X-ray Center (CXC), of the SIMBAD database and the VizieR catalogue access tool, CDS, Strasbourg, and of the list of bright supernovae kept by D. Bishop (Rochester Astronomy Club).
