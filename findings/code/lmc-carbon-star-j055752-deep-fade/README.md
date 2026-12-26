# Deep fade of the carbon star 2MASS J05575213-6527148 in the Large Magellanic Cloud: files behind the entry

`python3 verify.py` recomputes the quoted numbers (standard library, a second). `python3 measure.py` writes `results.csv` again. `python3 make_figure.py figure.webp` draws the figure (numpy, matplotlib, Pillow).

| File | Content |
|---|---|
| `lightcurve.csv` | `mjd`, magnitude, error, number of measurements. Gaia DR4: one row per visit (G, BP, RP). VISTA: VMC DR7, one row per night and band (Ks, J, Y). NEOWISE: median of each half-yearly visit. SkyMapper: catalogue magnitudes without warning flags. OGLE-IV: I band as published |
| `older.csv` | J and Ks from 2MASS and DENIS, 1996 to 2001; AllWISE, 2010 |
| `colours.csv` | J, H, Ks (2MASS, II/246) and mean BP minus RP (Gaia DR3) of this star, of DY Persei and of the 28 confirmed R CrB stars of the Magellanic Clouds that have all three 2MASS values (list: doi:10.5281/zenodo.24200207, without the hot ones; EROS2-SMC-RCB-4 has no Gaia DR3 colour); J, H, Ks of 147 carbon stars drawn at random from the Large Cloud list of Kontizas et al. 2001 (J/A+A/369/932) |
| `comparison_stars.csv` | Eight stars of similar Ks brightness within 5 arcmin, from the same VISTA tables |
| `skymapper_i.csv` | Six SkyMapper i images of 10 seconds: counts of the star within 2 arcsec, scatter of 200 empty spots, counts of a bright neighbour 27 arcsec away |
| `cutouts.csv` | Three of these images, 35 arcsec wide, north up, east left, first row south |
| `spectra.csv` | Gaia DR4 low-resolution spectrum, largest value 1, with an M giant for comparison: the star shows the carbon bands (C2) near 516 and 563 nm |
| `results.csv` | All measured numbers |
| `searches.json` | Catalogue and literature searches |

## Tests and limits
- Usual level in the infrared: mean of five values each in J (12.04 to 12.35) and Ks (10.08 to 10.43) from 1996 to 2001. VISTA itself saturates near Ks 11: its Ks of 2014, late 2018 and 2022 (10.4 to 11.2) are lower limits to the brightness and are not used for the usual level.
- VISTA's Ks series starts on 23 November 2017, already at its faintest value, so the true infrared minimum may have come earlier.
- SkyMapper, 14 February 2018: the star has 94 counts with a scatter of 90; in December 2014 it had about 15,000. The neighbour is as bright as before. The limit of 4.1 mag is three times the scatter, scaled with the neighbour. The g image of the same night is too shallow to help.
- Colours: one 2MASS visit each. Many of the known R CrB stars were probably in a fade, which reddens them; the star here is still redder in BP minus RP. DY Persei itself is reddened a little by dust in the Milky Way.
- Gaia's faintest visit rests on two passes that agree (G 20.9 and 21.0). That is close to Gaia's limit, so the true minimum may be deeper. BP and RP are unreliable at that level.
- Colour: the star fell almost without reddening in Gaia's own colours (BP minus RP 3.1 before and on the way down) and was 0.2 mag redder on the way back.
- Soot: the column "expected" takes the light loss (in mag) in inverse proportion to wavelength, as for grains much smaller than the wavelength, and scales it to J. It is a yardstick, not a fitted dust model. Dates differ by up to ten days in that column of the table.
- NEOWISE pixels are large; neighbours can only make a fade look shallower, not cause one that follows Gaia.
- OGLE-IV: observations begin on 6 March 2010 with the star already faint, so depth and start of that fade are unknown.
- After the 2017 fade Gaia's last visit (November 2019) was still 0.8 mag below the usual level; SkyMapper found the star back at its 2014 brightness in September 2020 (i 14.6).
- ASAS-SN was not used: at V near 17.6 the star is too faint for it. No DECam image of the place exists in the NOIRLab archive for July 2017 to December 2018.

## Credits
Gaia DR4 (ESA/Gaia/DPAC). VMC, the VISTA survey of the Magellanic Clouds (ESO programme 179.B-2003, Cioni et al. 2011), DR7 through the ESO catalogue facility. WISE and NEOWISE (NASA, JPL-Caltech, UCLA), IRSA. SkyMapper Southern Survey DR4 (Australian National University). OGLE-IV Gaia South Ecliptic Pole field (Soszynski et al. 2012, AcA 62, 219). 2MASS, DENIS. VizieR, SIMBAD.
