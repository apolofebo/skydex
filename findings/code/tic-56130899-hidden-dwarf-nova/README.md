# TIC 56130899: what each file is

Times: BTJD = BJD(TDB) minus 2,457,000. TESS magnitudes are not used; TESS light is in electrons per second.

| File | Content |
|---|---|
| tess_sector005, 032, 109.csv | light of TIC 56130899 in two apertures: radius 1.5 pixels (flux_small: clock, eclipse) and 2.2 pixels (flux_large: superhumps) |
| tess_sector098, 110.csv | the same, small aperture only (no outburst in these sectors) |
| comparison_star_sector098.csv | a star of similar brightness 10 arcminutes away (71.054244 -10.568571, G 11.98), measured in the same way |
| tess_controls.csv | strength of the 125-minute clock (Lomb-Scargle power) beside the strongest wave of any period in 16 stars and at 24 empty places |
| asassn_nights.csv | ASAS-SN: brightening of the star and its hidden neighbour together, half-day medians |
| gaia_brightness.csv | Gaia DR4 epoch photometry of TIC 56130899 (a second record of 8 March 2017 with G 13.2 is left out: a duplicate window on the same star) |
| gaia_scans.csv | offset of the extra light along four scan directions of Gaia, in outburst |
| offsets.csv | offset of the extra light by season; errors as fitted |
| bright_star_counts.csv | Gaia DR3 stars with G < 11.83 for each 10 degrees of galactic latitude (ESA archive: SELECT FLOOR(ABS(b)/10), COUNT(*) FROM gaiadr3.gaia_source WHERE phot_g_mean_mag < 11.83 GROUP BY 1) |
| galex_sunlike_stars.csv | the 90 Gaia stars with G 10.8 to 12.8 and BP-RP 0.83 to 1.03 within 2 degrees that have a match within 4 arcsec in the GALEX all-sky survey (VizieR II/335); an empty far-ultraviolet field means not detected |
| ztf_image_positions.csv | place and brightness of TIC 56130899 in 177 ZTF images |
| searches.json | log of the searches |
| verify.py | recomputes the quoted numbers (standard library) |
| tess_photometry.py, make_figure.py | from public TESS cutouts to the tables; the figure |

## How the numbers come about

- **Clock and eclipse:** light between the outbursts, minus a running median of 0.6 days. Width and depth: a smooth wave of four harmonics plus a dip with sloping sides, both blurred by the 200-second exposure. Significance: mean light within 0.03 cycles of mid-eclipse against the light on both sides.
- **Eclipse during outbursts:** five stretches of 3 to 4 days in the two long outbursts; a slow trend, superhumps with four harmonics and drifting strength, and one dip on the orbital clock are fitted together. The dip is wider than in quiet light (15 to 20 minutes) and its middle comes 0.01 to 0.03 cycles earlier. On clocks 8 to 20 per cent faster or slower the same dip stays below 7 sigma.
- **Shuffled cycles:** every cycle gets its own random phase; 400 sets in sector 98 and 400 in sector 110 reach at most 4.4 sigma; verify.py repeats 60 sets for each.
- **Gaia:** on 21 March and 6 September 2015 the star brightened and its measured centre moved along the scan; the size of both gives the offset. On 24 July 2016 and 8 March 2017 the offset comes from the shift of the extra light in the blue and red spectra. Companions placed into quiet spectra came back within 14 milliarcseconds. The four offsets are results of these fits; verify.py combines them. On 8 March 2017 Gaia has two records of the star. The second is left out of the brightness table; whether it touches the spectra used for the offset of that day is not settled, so the entry rests on the other three scans and on ZTF and says 0.3 to 0.4 arcsec. Those together predict 0.33 +- 0.03 arcsec along the scan of March 2017; the value found there is 0.373.
- **ZTF:** place of TIC 56130899 minus that of a G 12.4 star 75 arcsec away, in outburst minus quiet nights of the same season, inner 1.9 pixels left out. ZTF g: 35 outburst and 118 quiet images, 10 outbursts; ZTF r: 32 and 75. Two G 15.4 stars without an outburst scatter by twice the fitted errors, so the entry doubles them. In r the centre of the star is saturated and the share of the extra light is assumed; in g the centre reaches saturation in about three of ten images. Refraction in the air lifts the blue outburst light by about 0.05 arcsec to the north in g, which is not taken out. The positions in the ZTF alerts are no measure of the place: they follow the motion of the G star against an old reference image. The offsets by season are results of these fits; verify.py combines them.
- **Chance:** space density of cataclysmic variables 4.8e-6 per cubic parsec, scale height 280 parsecs (Pala et al. 2020, MNRAS 494, 3799), to 1.5 kiloparsecs; circle of 0.45 arcsec. For the whole sky the same sum runs over bright_star_counts.csv, because most bright stars lie nearer to the plane of the Milky Way.
- **Common motion:** the three Gaia scans and the ZTF offsets by season (first fit, errors doubled) are fitted together, for a star that moves with the G star and for one that stands still; with a free scale, all ZTF offsets are multiplied by one free factor. verify.py also gives the numbers with the scan of March 2017.
- **ZTF, second fit:** 177 images on nights that ASAS-SN shows in outburst (19 in g, 16 in r) or quiet; same comparison star, one star shape shared by both stars in each image, inner 1.9 pixels left out. The share of the extra light is measured in the same images. ztf_image_positions.csv holds the place of the star in each image (minus the comparison star, own motion taken out), its brightness and the direction of refraction; verify.py does the fit. Here r agrees with g; the assumed share may be why r comes out at half of g in the first fit. Errors are as fitted.
- **Distance:** Gaia DR4 parallax 3.0631 mas, minus its listed bias of -0.0638 mas, error 0.012 mas.
- **Sun-like companions in Shariat et al. 2025:** absolute magnitude in G from 3.3 to 6.2 (12 of 48 rows).
