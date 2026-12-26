# AT 2018maf: data, method and limits

## Files
- `verify.py`: recomputes the quoted numbers from the tables here (standard library, seconds).
- `tess_s85.csv`, `tess_s48.csv`: light of the star in the TESS images around the outbursts of October 2024 (200 s each) and February 2022 (10 minutes each). Times are BJD(TDB) minus 2457000, corrected to the star. Flux in TESS electrons per second (magnitude 20.44 = 1 e-/s) above the quiet days before.
- `tess_quiet_by_sector.csv`: the quiet days of each of 21 sectors, folded on the reference clock in 36 steps. `tess_quiet_folded.csv`: all together, with the range of 8 empty places (figure).
- `ztf.csv`: every ZTF point; the median of each light curve, that is the constant neighbour, is taken off. `ztf_alert_positions.csv`: places of the outbursts in ZTF difference images (from ALeRCE).
- `gaia_dr4_star.csv`: Gaia DR4 passes of the faint star. `known_gap_dwarf_novae.csv`: eclipsing dwarf novae with periods of 2.15 to 3.18 h in VSX.
- `tess_photometry.py`, `make_tables.py`, `ztf_photometry.py`, `make_figure.py`: how the light curves, tables and figure were made.
- `searches.json`: catalogue and literature searches.

Reference clock: mid-eclipse = BJD(TDB) 2459799.9995 + 0.1214548 x E.

## The clock
| Measurement | Period (d) | Mid-eclipse near BTJD 2800 |
|---|---|---|
| This entry, quiet days and both outbursts | 0.12145480 ± 0.00000008 | 2799.99952 ± 0.00043 |
| This entry, quiet days alone | 0.12145481 ± 0.00000010 | 2799.99977 ± 0.00046 |
| Second analysis, other extraction | 0.12145482 ± 0.00000006 | 2799.99925 ± 0.00032 |
| Third analysis, other extraction | 0.12145479 ± 0.00000006 | 2800.00020 ± 0.00053 |

All three use TESS data of the same star, so they test the method, not the sky. The mid-eclipses differ by up to 1.4 minutes; we quote ± 0.0007 d (1 minute). In December 2026, 13,000 orbits later, the error of the period brings this to about 2 minutes.
- **Blind searches, 1 to 6 h.** Quiet days alone: 1.45746 h (half the orbit, because there are two humps) at power 218, where noise has a mean of 1; the 8 empty places reach at most 16. Outburst of 2024 alone, 12-minute dips: 2.916 h at 13.4 standard errors (12.3 at 2.913 h on the coarser steps of `verify.py`); empty places at most 5.6, 60 scrambled copies at most 5.0. The outburst of 2022 alone is too short: 5.5, scrambled copies reach 5.4.
- **Prediction.** Against the clock of the quiet days the 2024 eclipses come 0.7 to 0.9 ± 0.5 minutes early (clock ± 0.8), those of 2022 2.6 to 3.3 ± 1.9 minutes early. The second analysis finds 0.3 ± 0.5 and 1.0 ± 1.7 minutes early.
- **Not twice the period.** Even and odd eclipses of 2024 have equal depths (difference 0.0 ± 0.6 e-/s; 4.63 ± 0.60 and 4.61 ± 0.53 in the second analysis).
- **Slightly long.** The 2024 eclipses alone give 2.9159 ± 0.0005 h (2.9165 ± 0.0005 in the second analysis, 2.9158 ± 0.0006 in a further one), 1.3 to 3 standard errors longer than the orbit. This may be chance, or the changing shape of the disc.

## The eclipse
Depth in 2024: 3.9 ± 0.4 e-/s here, 4.6 ± 0.4 in the second analysis (another flux scale). Width at half depth 11.5 ± 1.3 minutes. Share of the outburst light: 16% at the top, 32% at a third of the peak; the second analysis finds 11 to 27%, and about half in the faintest days, where our error is too large to tell (42 ± 22%). Shares below 10 e-/s depend on the zero level.
Quiet days: a double wave of ± 0.16 e-/s, as expected from a companion stretched by the white dwarf, plus an eclipse of 0.25 to 0.29 ± 0.04 e-/s (0.33 ± 0.05 in the second analysis). It is a narrow dip, not just an uneven wave: with free waves of one and two per orbit it is still 0.25 ± 0.04. By date: 0.11 ± 0.07 in Sectors 40 to 53 (June 2021 to July 2022, not certain), 0.24 ± 0.06 in 55 to 77, 0.36 ± 0.06 in 78 to 85; the wave stays the same (0.18, 0.15, 0.16). A further analysis with the official TESS star images finds 0.11 ± 0.08 (Sectors 40, 48, 49, 52, 53) and 0.43 ± 0.08 (76, 78, 79, 84, 85). Either the eclipse grew, or chance made it look so (2 to 3 standard errors).

## Which star
A constant star of magnitude G 16.2 (Gaia DR4 2161604714491955840) lies 0.73 arcsec away, in the same TESS pixel.
- Outbursts: six ZTF alert positions average 0.11 arcsec from the faint star and 0.83 from the bright one.
- Eclipses: 0.3 e-/s in quiet, 4 to 5 in outburst. A constant star cannot do that.
- Gaia DR4 resolves the pair. The bright star scatters by 0.40% over 84 passes and is flagged as not variable; folded on the orbit it changes by -0.14 ± 0.08%, where 0.24 to 0.27% would be needed (second analysis).
- ZTF g and r, both stars together: double wave 0.05 ± 0.04%; the bright star would need 0.21%. A cool companion is faint in g and r, so its own wave need not show.
- TESS: the quiet signal lies 0.0 ± 0.9 arcsec east and 0.2 ± 0.9 north of the faint star. In 2024 the eclipsed light and the outburst light lie 3.0 ± 1.4 arcsec apart (both 4 arcsec north of the star, an error of our simple point-source model). TESS cannot tell the pair apart.
- With the official TESS star images, and the pointing taken from Gaia stars in the same cutout, the outburst light lies 1.0 arcsec from the star in 2024 and 1.5 in 2022. The eclipsed light, quiet days and both outbursts together, lies 1.3 ± 1.0 arcsec east and 0.4 ± 1.0 north of it.
- That rules out the next star, Gaia DR3 2161604778915908736 (G 18.1), 7.5 arcsec west and 5.0 north. All others within 60 arcsec are at least 19 arcsec away. The nearest catalogued eclipsing or contact binary is 13 arcmin away (VSX, ZTF, ASAS-SN, Gaia DR3).
- The growth of the dips is not an effect of different sectors: inside Sector 85 alone the dip is 0.8 ± 0.2 e-/s on the quiet days and 4.0 in outburst, and within the outburst it rises and falls with the light.

## ZTF
Four outbursts in about 1,890 days on which ZTF would have seen one (an image counts for three days): one per 470 days, but four events allow anything from about 260 to 900 days (68 per cent range).

Two outbursts were seen by TESS and ZTF. 2024: ZTF images of 1 and 4 November fall inside the TESS data. 2022: ZTF images of 11 and 13 February fall in a gap of the TESS data, 10 hours after its start and 3 hours before its end. Blue colour g-r: -0.2 in 2018, -0.30 ± 0.09 in 2022. 14 January 2021 is a single i image (17.4, 20 standard errors). In the figure all ZTF points share one scale factor (21.5 microjansky per e-/s).
- **Eclipses in ZTF.** Of 14 images in outburst only that single one lies within 5 minutes of a mid-eclipse, and alone it shows nothing. In quiet, the ZTF points at the TESS mid-eclipse are fainter by 4.7 ± 1.2 microjansky (g 5.8 ± 1.6, r 4.0 ± 1.9, i -4.7 ± 5.8), the size TESS suggests; other parts of the orbit reach 3.3 standard errors by chance, so this is a hint only.

## Period gap
Edges 2.15 ± 0.03 and 3.18 ± 0.04 h: Knigge et al. 2011 (arXiv:1102.2440), equation 17. VSX (VizieR copy): 144 of 1,440 cataclysmic variables with periods of 1.2 to 12 h lie inside, and 13 of 197 eclipsing dwarf novae (types UG and E).

## Not possible from here
Gaia DR4 gives no useful distance (parallax -0.99 ± 0.78 mas). Without distance or spectrum we give no masses or tilt. SIMBAD did not answer.
