# White dwarfs that change as they turn: what each file is

Times are barycentric (TDB), as MJD (BJD minus 2,400,000.5), middle of the exposure. Brightness in microjansky.

| File | Content |
|---|---|
| exposures.csv | the single exposures of SDSS J1630+2724 and CSO 572: instrument, time, length |
| spectra_j1630.csv, spectra_cso572.csv | red part of these spectra: wavelength, flux, error (1e-17 erg/s/cm2/A) |
| ztf_points_two_stars.csv, ztf_points_pairs.csv, gaia_points.csv | ZTF (g, r, i) and Gaia DR4 (G, BP, RP) measurements |
| tess_j1838_sectors.csv, tess_j1838_folded.csv | WD J1838-4113 in TESS: blind period of each sector, and the folded wave |
| pairs.csv | the seven pairs: position, distance, period, half swings, one-colour test |
| spectrum_j0452.csv | SDSS-V spectrum of J0452-0228 |
| verify.py | recomputes the quoted numbers (standard library) |
| results.json, searches.json | numbers that verify.py does not recompute; log of the searches |
| build_tables.py, tess_j1838.py | from the public files to these tables |
| make_figure.py, verify_tools.py | draw the figure |

## Public files behind the tables
- SDSS J1630+2724: SDSS spec-1408-52822-0547, BOSS spec-5005-55751-0254 (single exposures inside both), DESI DR1 healpix coadd main/bright, SDSS-V DR20 field 101418, MJD 60119.
- CSO 572: BOSS spec-4720-55691-0160, DESI DR1 healpix coadd main/bright.
- J0452-0228: SDSS-V DR20 field 103645, MJD 60233.
- ZTF light curves from the SNAD copy of the public releases; Gaia DR4 epoch photometry; TESS two-minute light curves of TIC 1697348546 (MAST).

## How the numbers come about
- **Turn 0** is BJD 2,459,000.5 for SDSS J1630+2724 and CSO 572.
- **Strength of a line:** the light missing between two wavelengths, against a straight line through the spectrum on both sides, in Angstrom. For H-alpha of SDSS J1630+2724 the three Zeeman groups are added: 6110 to 6260, 6440 to 6580 and 6830 to 6970 A. Errors include 0.6 percent for the level of that line. Values below zero on the dark side come from broad, shallow waves in the spectrum.
- **Dip centres of CSO 572** are good to 4 to 6 A.
- **One-colour test:** no hot spot, however hot, can pulse more than (6436/4746)^2 = 1.84 times stronger in g than in r per unit frequency. A swing in percent would mislead, because the red dwarf is faint in g. A dark star spot on the red dwarf, half a turn away, could hide part of the pulse in the second colour: J0000+6418 would need a spot of 2 percent, the others 6 percent or more.
- **Field of J0452-0228:** 10,710 A x 100 MG / (wavelength x harmonic number); the harmonic is not known.

## Acknowledgements
SDSS I to V (Sloan Foundation, the Participating Institutions, Heising-Simons Foundation, NSF, DOE), DESI DR1 (CC BY 4.0), ZTF (NSF AST-1440341, AST-2034437), ESA Gaia/DPAC, NASA TESS and MAST, SNAD, VizieR and SIMBAD (CDS, Harvard mirror).
