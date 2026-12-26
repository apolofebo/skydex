# Nine white dwarfs with heated companions: data, method and limits

`verify.py` (standard library, a few seconds) recomputes the quoted numbers from the tables here, compares them with the text of the entry and ends with an error if one does not fit.

| File | Content |
|---|---|
| `stars.csv` | Position, Gaia number, clock from ZTF (time of maximum in MJD, TDB, at the centre of the Solar System), half swings of the brightness, fitted speeds, margins of the tests, credits |
| `exposures.csv` | 77 single spectra of the nine stars and 9 of the control J1611+4017: middle of the exposure, lap with its clock error, speeds and strengths. A gain of 9 or more counts as clearly seen; below that the speed means little |
| `calcium.csv` | The spectra around the three calcium lines, divided by their median, for six stars and the control |
| `light_curves.csv` | ZTF brightness in twelve steps of the lap |
| `planted.csv` | 300 lines planted at rest and 300 moving ones per star: how clearly each looked like motion |
| `control_pb6914.csv` | Six H alpha speeds of PB 6914 beside those of Ren et al. (2018) |
| `searches.json` | Log of the literature and catalogue searches |

## Clock

One frequency and one time of maximum per star, fitted to all ZTF points (IRSA; g, r and i with their own swings); errors from 60 redraws of the nights. ZTF times are Sun-centred and at mid-exposure; 69.2 s are added for TDB. The lap's error at the time of the spectra is at most 0.023 (J2026+4116) and below 0.007 in the other eight. The lap's zero point found from the lines alone agrees with ZTF's to 0.06 laps or better.

## Spectra

SDSS: single exposures inside the DR20 files, all from SDSS-V, 2021 to 2024; those of HE 1346-0632 and J0934-0251 come from Las Campanas, the others from Apache Point. DESI DR1: single exposures of 2021. Wavelengths are vacuum and Sun-centred as delivered; the night sky's oxygen line at 6302 Angstrom sits where the Earth's motion puts it. Times are moved to the middle of the exposure, to TDB and to the centre of the Solar System.

## Speeds

- **Calcium:** three lines (8500.36, 8544.44, 8664.52 Angstrom) of one speed and 50 km/s width, smeared over the exposure, on a smooth background; strength follows the lit part of the companion. Points more than 9 sigma off are dropped.
- **Hydrogen:** joint fit of H alpha to H delta with the white dwarf's own line (three widths, moving on its own) and one emission line. The table of the entry quotes the wave through the single H alpha speeds with a gain of 9 or more; the joint fits agree within their errors (`stars.csv`).
- **Second fit:** two programs written independently of each other agree on every swing within its error.
- **Third fit:** a separate program with its own treatment of the white dwarf's line gives calcium within 15 km/s of the table and hydrogen within 27, with one exception: for J0528-0722's hydrogen it finds 240 to 275 km/s instead of 205, so that value is good to about 50 only (calcium: 185 against 195). Lines planted on known orbits come back within 4 to 18 km/s (hydrogen) and 7 to 22 (calcium). Its clocks agree to 0.01 laps.
- **J2026+4116:** H alpha is not used. The star lies in Cygnus, and the sky beside it is up to 14 times brighter at H alpha than next to it (a nebula). H beta to H delta alone give 128 ± 36 km/s.
- **J0509+0206, J2144-0409, J1610+5613:** calcium is not strong enough to follow.

## Tests

- **Lines at rest.** The star's own lines were taken out, the leftover noise shifted along the spectrum, and lines of the measured strength planted at rest or moving. The margin is the drop in chi-square between a moving line and one at rest (which may have a constant strength), the larger of hydrogen and calcium. None of the 300 lines at rest reaches the star's own margin, so the chance is below 1 in 100 per star. At least 98 per cent of the moving ones exceed 25.
- **Single surveys.** `margin_SDSS_alone` and `margin_DESI_alone` give the same margin with one survey at the fixed clock; 25 or more counts as showing the motion. BMAM-V446 has only two SDSS spectra; this strict test, which follows a clock and lets a resting line keep a strength of its own, gives them 14. But their speeds, +130 and -190 km/s in hydrogen, differ by far more than the errors: one constant speed is worse by a chi-square of 350, and by 131 in the third fit, whatever that speed is. So SDSS alone shows the motion there too. DESI's single spectra of BMAM-V446 and HE 1346-0632 lie within 20 km/s of the orbit that SDSS alone gives.
- **Random start of the lap** in every observing run: how often speeds and strengths fit as well as with ZTF's clock (chi-square at most 1 higher). J0528-0722 has only one run of three nights, so 6 per cent fit as well. The mean over the nine stars is 1.2 per cent, so among the 25 stars tested about 0.3 chance matches are expected.
- **Controls.** J1611+4017 (published: 229.5 ± 7.0 km/s in calcium, Myung 2026): 225 (210 to 225) in calcium, but only 173 ± 15 through four hydrogen speeds and 189 ± 12 in the joint fit. Hydrogen can therefore read low; we trust single values to about 30 km/s.

## Masses

The white dwarf's own swing (H beta to H delta) is fitted twice, with the strength of the glow tied to the lit part and free in every spectrum: MGAB-V1222 69 ± 18 and 69 ± 20, J1610+5613 69 ± 16 and 51 ± 15 km/s. A glow a little wider than assumed could fake such a swing. So the third fit cut out everything within 300 km/s of the glow: 53 ± 17 and 74 ± 19 km/s remain. The control J1611+4017 gives 36 ± 11 in the same fit (published: 53 ± 11). Companion = white dwarf's mass times the ratio of the speeds, so these are neither minimum masses nor averages over the tilt. The white dwarf's mass is ASSUMED to lie evenly between 0.3 and 0.6 suns; published fits for four of the other stars give 0.35 to 0.52 (Rebassa-Mansergas et al. 2025). The glow comes from the near side; its centre may lie anywhere between the companion's centre and its inner edge. No mass is given for the other seven. In J0528-0722 the white dwarf's swing comes out between 42 and 108 km/s, depending on the fit. In HE 1346-0632 (50 to 96), J2026+4116 (68 to 132), J0509+0206 (62 to 147) and J2144-0409 (39 to 108) it also changes by more than its error; in BMAM-V446 and J0934-0251 it is not clearly seen.

## Limits

- J1610+5613 has a red neighbour 2.6 arcseconds away. It can add steady light, not a line that moves with ZTF's clock, but the faint glow left on the dark side may be partly its own, and the listing as a pair rests on a spectral class.
- In MGAB-V1222, J0528-0722 and J2026+4116 the glow is clear only between laps -0.22 and +0.16, in J2026+4116 for a fifth of a lap.
- BMAM-V446 and J2144-0409 have three spectra each. Those of BMAM-V446 lie at only two points of the lap (0.71 and 0.12), so its swing rests on ZTF's clock and a round orbit.
- J0934-0251: the receding half was seen only just before maximum light (lap 0.97).
- One calcium speed of J0934-0251 (exposure of lap 0.18, gain 10) lies far off; hydrogen in the same spectrum is on the orbit.
- J0934-0251: Gaia DR3 classes it as an eclipsing binary with an ellipsoidal model at twice our period. Our data speak for a heated companion instead. The brightness swings by 7, 17 and 28 per cent in g, r and i, much more in the red; odd and even waves are equal to 0.3 per cent in r; and the glow passes from receding to approaching right at maximum light, when the companion stands behind the white dwarf; in an ellipsoidal pair its speed would then be at an extreme. (The strength of the glow alone does not decide: all spectra with a strong glow fall on even laps.) Twice the lap would need a white dwarf of at least 1.4 suns.
- Twice the lap, for all nine: `verify.py` fits this too. It fails outright for J1610+5613 and HE 1346-0632. In six others it needs a white dwarf of at least 1.0 suns (J0528-0722) to 5.7 suns (J2144-0409), which is unlikely or impossible. In BMAM-V446 (at least 0.8 suns) the speeds alone do not exclude it; there the lap rests on the shape of a heated companion's light.
- We did not look for eclipses.

## Moving lines left out

The test with planted lines was run on 25 stars with a clear moving line. 23 passed. Gaia DR3 4319799701688937600 and GALEX J1019+5317 did not and are left out. Of the 23, nine are listed. A star is listed if at least 90 per cent of its planted moving lines are recovered, its margin is 25 or more in both fits, the line is clear in three or more spectra, its own zero point fits ZTF's clock, hydrogen and calcium agree, and nobody has reported its motion yet. The other 14:

Motion or orbit already reported:

| Star | Reason |
|---|---|
| J1611+4017 | orbit published (Myung 2026); used as control |
| ZTF J001751.00+275133.5 | on Skydex (desi-dr1-gaia-dr4-compact-binary-survey) |
| PB 6914 | changing H alpha speeds in the same SDSS spectra published by Ren et al. (2018); used as control |
| Gaia DR3 3126919298834022528 | own lines reported as moving (Adamane Pallathadka et al. 2025, arXiv 2509.02906); its calcium also lags the light by 0.06 to 0.08 laps |

Our data leave a doubt:

| Star | Reason |
|---|---|
| GALEX J224539.3+201633 | two spectra; calcium and hydrogen disagree |
| GALEX J072146.7+564408 | two spectra; calcium and hydrogen disagree |
| Gaia DR3 3231916676392958464 | two spectra |
| Gaia DR3 2714650400312838400 | two spectra with a clear line |
| SDSS J090824.10-012521.7 | the hot star may be a hot subdwarf (Geier et al. 2020) |
| SDSS J144801.37+215342.7 | clock good to 0.09 laps only; half of the planted moving lines are recovered |
| GALEX J095826.4+183604 | clock good to 0.17 laps only; 63 per cent of the planted moving lines are recovered |
| SDSS J002926.82+252554.0 | the line's clock is 0.09 laps off ZTF's; up to a quarter of random clocks fit as well |
| GALEX J015939.6-085559 | swing uncertain (185 to 310 km/s); margin below 25 in our second fit |
| GALEX J184506.3+505412 | hydrogen gives 120, calcium 180 km/s; margin below 25 in our second fit |

## References

Chen et al. 2020, ApJS 249, 18. Gaia DR3 variability tables: VizieR I/358 (Gaia Collaboration 2022). Geier et al. 2020, A&A 635, A193. Jestin et al. 2026, A&A 712, A243. Koester et al. 2009, A&A 505, 441. Rebassa-Mansergas et al. 2013, MNRAS 433, 3398; 2025, A&A 699, A153. Ren et al. 2018, MNRAS 477, 4641. Swan et al. 2026, arXiv 2609.04314 (period table and classes). VSX: VizieR copy of B/vsx.

## Acknowledgements

Funding for the Sloan Digital Sky Survey has been provided by the Alfred P. Sloan Foundation, the Heising-Simons Foundation, the National Science Foundation, the U.S. Department of Energy Office of Science and the Participating Institutions. This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), Data Release 1 (CC BY 4.0), managed by the Lawrence Berkeley National Laboratory. Based on observations obtained with the Samuel Oschin 48-inch Telescope at the Palomar Observatory as part of the Zwicky Transient Facility project; light curves from IRSA. It uses data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC), and the VizieR catalogue service (CDS, Strasbourg; mirror at the CfA).
