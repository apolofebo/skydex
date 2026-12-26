# Nine carbon giants with deep, sooty fades: files behind the entry

`python3 verify.py` recomputes the quoted numbers from the tables here and compares them with the result tables and with the entry (standard library, a second). `python3 measure.py` makes the result tables again. `python3 make_figure.py figure.webp` draws the figure (matplotlib, Pillow).

| File | Content |
|---|---|
| `stars.csv` | Names, Gaia DR4 number and position, VSX type and period (VizieR copy), Gaia DR4 class with its probability, parallax and radial velocity (Gaia DR4), J and K (2MASS), the years counted as usual and as fade, and the LAMOST spectral type where there is one |
| `lightcurves.csv` | `mjd`, magnitude, error, number of measurements. Gaia: one row per visit (G, BP, RP). SkyMapper: single images without warning flags. ZTF: median of a night. NEOWISE: median of a half-yearly visit. OGLE-III and VISTA (VMC DR7, one star): as published |
| `spectra.csv` | Gaia DR4 low-resolution spectra, 3 nm steps, largest value 1, for the nine stars and an M giant |
| `fades.csv` | Gaia: usual level (median) and usual swing (5th to 95th percentile) in G, depth and date of the faintest visit, steepest drop between visits 20 to 100 days apart, and the median fade in BP and RP while the star was below half depth |
| `same_fade.csv` | Fade in the second telescope between a bright and a faint date, and Gaia's change between the same dates (straight line between visits). For NEOWISE the bright level is the median of the usual years |
| `pulses.csv` | Best period between 80 and 900 days next to a slow curve: full swing and the share of the remaining scatter it explains |
| `bands.csv` | Depth of the carbon bands near 516 and 563 nm (C2) and 800 nm (CN), and of titanium oxide near 765 nm, against the light on both sides |
| `others.csv` | Further numbers quoted |
| `colours.csv` | J, H, Ks (2MASS, II/246) and mean BP minus RP (Gaia DR3) of the nine, of DY Persei and of the 28 confirmed R CrB stars of the Magellanic Clouds that have all three 2MASS values (list: doi:10.5281/zenodo.24200207, without the hot ones); J, H, Ks of 147 carbon stars drawn at random from the Large Cloud list of Kontizas et al. 2001 (J/A+A/369/932) |
| `searches.json` | Catalogue and literature searches |

## How the stars were chosen
- Start: stars that Gaia DR4's variability classification calls RCB (its class for R Coronae Borealis stars) and that VSX lists under another type.
- Kept: a fade in Gaia of at least 1.7 mag, carbon bands in Gaia's spectrum, and the same fade in the data of a second telescope.
- This is a choice by eye among known candidates, not a complete survey. No numbers per volume or per galaxy follow from it.

## Not counted
| Star | Reason |
|---|---|
| 2MASS J05575213-6527148 | The deepest fade, 5.6 mag; it has its own entry, lmc-carbon-star-j055752-deep-fade |
| OGLE-LMC-LPV-65769, OGLE-LMC-LPV-33688 | Already marked "DY Per candidate" in the OGLE-III remarks of 2009 |
| V1010 Mon | Published as a Mira in 2016 (arXiv:1611.08614) |
| GDS_J1626273-462251 | Fades of 4.6 and 3.3 mag seen by Gaia only; SkyMapper caught a small dip of 0.9 mag |
| SSS_J074505.9-530526 | SkyMapper saw only the end of the fade |
| ASASSN-V J215434.28+524820.9, OGLE-GD-LPV-001824 | Regular Mira pulsation goes on in the infrared: an ordinary carbon Mira behind a dust veil |
| OGLE-BLG-LPV-255125 | Weaker case: SkyMapper's fade is deeper in z (2.4 mag) than in i (1.4 mag), which does not fit dust |
| OGLE-BLG-LPV-008121 | Weaker case: SkyMapper saw only the way back, 0.9 to 1.2 mag |

## Limits
- G magnitudes: 25.80 minus 2.5 log10(flux), which reproduces Gaia DR4's mean magnitudes. BP and RP are used for differences only.
- SkyMapper and ZTF filters differ from Gaia's broad G, and dust dims blue light more, so depths in two telescopes agree only roughly. In `same_fade.csv` SkyMapper i, r and z give 0.8 to 1.05 times Gaia's change, ZTF r 1.1 to 1.6 times (the 1.6, J0823, compares dates up to two months apart while the star also pulsates).
- Three comparisons begin or end outside Gaia's coverage, and Gaia's first or last visit stands in: J1816 in i (August 2014, 75 days before the first visit, while the star swings by 1.5 mag), C* 2479 (61 days) and J0823 in ZTF. For J1816 the g images of August 2017 and June 2018, almost one pulsation apart, are the better test: 1.3 mag, and 1.45 in Gaia.
- Colours: H−K minus 0.6 times J−H hardly changes with dust in the Milky Way. It is -0.26 to -0.01 for nine in ten of the 147 carbon stars and 0.07 for DY Persei, 0.2 or more for 26 of the 28 R CrB stars (the other two are warm, J−H below 0.4). The nine: J0112 -0.25, C* 2479 -0.09, J0553 -0.07, CGCS 4435 -0.04, J0054 -0.01, J1741 0.10, J0633 0.17, J0823 0.24, J1816 0.38. Dusty Miras also reach the higher values.
- NEOWISE saturates near magnitude 8 at 3.4 microns. C* 2479, J1741, CGCS 4435, J1816 and J0633 are brighter: their infrared rows are rough and not used in the entry. J0823, at 8.0, sits at the edge.
- J1741: the 3.8 mag of 18 May 2020 is a single SkyMapper r image without warning flags; four months later the star was 2.0 mag down in r. Gaia alone saw an earlier dip of 1.2 mag in early 2015.
- CGCS 4435: ZTF began in March 2018, close to the minimum, and shows the climb back. The ZTF catalogue's 580 days (J/ApJS/249/18) were fitted to this climb.
- J0553: VISTA (VMC DR7) saw the star steady near Ks 11.2 from 2012 to early 2015 and at 11.8 on 28 December 2020, three months after SkyMapper's last image. These points are near the saturation limit of VISTA.
- Radial velocities: 134 km/s (J0054) and 140 (J0112) fit the Magellanic Clouds. J0823 moves at 215 km/s, 19 degrees above the plane of the Milky Way.
- Hydrogen: Gaia's low-resolution spectra cannot test it. LAMOST has public spectra of J0823 (DR11, among others 1086216144) and J0633 (268012235, 274307246, 286014245); we have not analysed them. Their published types are C-N and C-J(N) (Li et al. 2018).

## Credits
Gaia DR4 (ESA/Gaia/DPAC). SkyMapper Southern Survey DR4 (Australian National University). Zwicky Transient Facility, light curves from IRSA and from the SNAD viewer. NEOWISE (NASA, JPL-Caltech, UCLA) from IRSA. OGLE-III catalogue of variable stars (Soszynski et al. 2009, 2011). ESO VISTA, VMC survey (Cioni et al. 2011, A&A 527, A116). 2MASS and AllWISE. LAMOST types from J/ApJS/234/31. VSX through VizieR. SIMBAD.
