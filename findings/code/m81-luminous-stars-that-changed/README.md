# Three luminous stars of M81 that changed: what each file is

Star 1 = M81 J095619.39+690234.3 = Nova M81 2024-12a; star 2 = M81 J095601.44+690416.4; star 3 = M81 J095512.32+685911.9.

| File | Content |
|---|---|
| stars.csv | positions, other names, Spitzer magnitudes (Vega, J/ApJS/219/42), Gaia DR4 class |
| pairs.csv | star and neighbours in two images each (AB magnitudes in fixed small apertures) |
| brightness.csv | brightness of the three stars in every Hubble and Euclid image used, same apertures |
| spitzer_star1.csv | star 1 at 3.6 and 4.5 micrometres, 2003 to 2019, divided by its median; scatter of stars of like brightness in the same image |
| ztf_stacks_star1.csv | star 1 in stacks of 8 or 9 ZTF images each, minus the stack of December 2022 to February 2024 |
| gaia_dr4.csv | Gaia DR4 light curves of stars 2 and 3 (G, Vega) |
| ztf_star3.csv, ztf_star3_and_neighbours.csv | ZTF points of star 3; medians per season (centred on 1 January) of star 3 and six neighbours, r |
| colours_star2.csv | star 2 and neighbours in Hubble F606W, F814W and Euclid VIS, Y |
| cutouts.csv | the six small pictures of the figure as a grid of whole numbers without a header, 0 (white) to 255 (black), on one brightness scale per pair; 258 rows of 387 pixels; stars 1 to 3 from left to right, Hubble above, Euclid below |
| results.json, searches.json | numbers that verify.py does not recompute; log of the searches |
| verify.py, make_figure.py | recompute the quoted numbers (standard library); draw the figure (numpy, matplotlib, pillow) |

## How the numbers come about
- **Changes between images:** star minus the median of 18 to 34 neighbours that both images show as single. This also takes out most of the difference between the filters, except for star 1 near 1.7 micrometres (next point). The error is the scatter of the neighbours (1.48 times the median deviation). Apertures: radius 0.15 arcsec (Hubble, visible), 0.2 (Euclid VIS), 0.4 (1.6 and 1.8 micrometres).
- **Star 1, "1.8 ± 0.3 mag" near 1.7 micrometres:** 2.09 ± 0.20 against the neighbours. The star is much redder than they are: along a power law between its Hubble point at 1.54 and its Spitzer point at 3.6 micrometres it is 0.3 mag brighter in Euclid H than in F160W without any change. Other shapes of its spectrum give 0 to 0.4, hence 0.3 ± 0.2 is taken off.
- **Images:** Hubble F160W (1.54 micrometres) against Euclid H (1.77); Hubble F814W and F606W against Euclid VIS (0.55 to 0.9). Euclid observed M81 on 20 October 2024, 05:19 UT.
- **Star 2, "2.2 to 2.4 mag":** 2.19 with all 28 neighbours, 2.36 with 44 stars of like colour in a slightly larger field.
- **Star 1 in ZTF:** flux in a circle of 2 arcsec radius on the difference of the stacks; magnitude = 25 - 2.5 log10(1.35 x flux). Limits are 3 sigma. A bright foreground star 8 arcsec to the north leaves a residue but does not reach the star. Single ZTF catalogue points from before November 2024 (magnitude 21 to 21.4) lie at the detection limit and are not used.
- **Star 1 in the figure:** ZTF is drawn above Hubble's F606W magnitude of 2006 (23.7), a slightly different filter.
- **Star 1 in Spitzer:** 18 dates at 3.6 and 17 at 4.5 micrometres, aperture 2.4 arcsec, scaled with stars of the same images.
- **Power of star 1:** sum over Hubble and Spitzer points from 0.8 to 8 micrometres (50,000 Suns) and to 24 micrometres (90,000), at 3.63 million parsecs, no dust correction. Spitzer's 24 micrometre beam (6 arcsec) also holds neighbours.
- **Dust in front of star 2:** 2.2 mag of ordinary dust at 0.7 micrometres would leave about 1.1 mag at 1.1 micrometres and redden VIS - Y by about 1 mag. Measured: VIS - Y = -0.13; five neighbours that had its colour in 2004 to 2006 have 0.15 in the median and lie between -0.45 and 0.24.
- **ZTF and star 3:** ZTF cannot separate it from fainter neighbours, so its true swings are larger. Gaia and Hubble do separate it.

## Credits and licences
- Hubble: NASA/ESA Hubble, programmes 9353, 10250, 10584 and 11731, through MAST.
- Euclid: data from ESA Euclid/Euclid Consortium/NASA/DR1-2026, doi:10.57780/esa-d079c51, CC BY-NC 3.0 IGO. The pictures drawn from Euclid data and cutouts.csv carry the same licence.
- Gaia: ESA/Gaia/DPAC. ZTF: Samuel Oschin Telescope, Palomar Observatory, supported by the U.S. National Science Foundation; data through NASA/IPAC IRSA. Spitzer: NASA/JPL-Caltech, Spitzer Heritage Archive at IRSA. Chandra Source Catalog 2.1: CXC/SAO. SDSS DR7.
- This work used VizieR and SIMBAD (CDS, Strasbourg) and the Latest Supernovae pages.
