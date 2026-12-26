# Six galaxy centres that flared in infrared light: what each file is

Years are decimal years (UT). Short names: J0139 = WISEA J013922.54+015817.9, J2245 = WISEA J224501.65+505607.1, J1532 = WISEA J153239.62+443203.0, J0216 = WISEA J021640.95-033747.1, J1226 = WISEA J122651.90+403710.3. AT 2019thh = WISEA J222758.44+181918.5.

| File | Content |
|---|---|
| objects.csv | one row per galaxy: position, redshift, end of the steady years, second telescope, earlier publications of the flare |
| wise_exposures.csv | NEOWISE single exposures within 3 arcseconds: Vega magnitudes at 3.4 (W1) and 4.6 micron (W2) |
| radio.csv | VLASS, 3 GHz: flux at the place of the nucleus in every epoch, error from blank sky |
| spherex_j2245.csv | SPHEREx, 4.4 to 5.0 micron: J2245 and four neighbour stars, fitted together in each image |
| ztf_half_years.csv | ZTF g and r: medians per half-year from single-exposure catalogues (SNAD) |
| spectrum_*.csv | spectra near the lines: vacuum wavelength as observed, flux and error in 1e-17 erg/s/cm2/A |
| j1532_desi_and_manga.csv | J1532: DESI brought to the resolution and wavelength steps of MaNGA (aperture of 3 arcseconds), rest wavelengths in vacuum |
| verify.py | recomputes the quoted numbers and the line fluxes; standard Python only |
| refit_lines.py | the line fits with numpy and scipy; writes velocities and widths of H alpha and of [O III] in J0139 to results.json |
| results.json, searches.json | the fits of refit_lines.py and numbers that verify.py does not recompute; log of the searches |
| make_figure.py | draws the figure from these tables |

## How the quoted numbers come about
- **Rise in the infrared:** median of the steady visits minus the brightest visit, at 4.6 micron, with the steady light of the galaxy included. One visit = the median of 7 to 48 exposures within some days, every half year. The top is the brightest visit; the true top can lie up to half a year beside it.
- **J1226 before the flare** is too faint for single exposures (they read too bright so close to their limit). The level from before, 16.2 mag, comes from co-added images (CatWISE2020); the rise of 3.3 mag is good to about 0.1 mag.
- **Iron lines:** a Gaussian of fixed velocity and width on a smooth continuum within 60 A. The error is the larger of the formal one and the scatter of the same measurement 20 to 110 A away, where there are no lines. In J0139 the line [O I] 6364 beside [Fe X] is taken off as a third of [O I] 6300. Velocity and width used (km/s): J0139 -30, 220; J1532 -60, 70; J0216 -30, 150; AT 2019thh -105, 170; J1226 135, 280.
- **J1532, DESI minus MaNGA:** the MaNGA spectrum is scaled to the continuum of DESI, so that the stars cancel. Errors are enlarged by the scatter at 308 places without lines (times 1.32).
- **Broad H alpha:** one broad Gaussian next to narrow H alpha, [N II] and [S II]. In J0216 [O III] is the same in SDSS and DESI (66 +- 5 and 65 +- 8), so the scales of the two spectra agree. How much its broad H alpha grew depends on the line model: 2.75 with each spectrum fitted alone or with the same narrow lines in both, 3.7 with the same broad width too, 2.05 from the published flux of 2014 (572.5, arXiv:2408.16183) and the growth of all light in the line. The entry says 2 to 4 times.
- **Radio:** VLASS quick-look images; their scale is good to about 10 to 15 percent. Single-epoch images give the same: J0139 1.14 +- 0.14 mJy (January 2023), J2245 0.84 +- 0.11 mJy (June 2024). The sources lie within 0.35 arcseconds of the nuclei. The other four galaxies show no secure radio source; J0216 reaches 3.7 sigma once (March 2023).

## Limits
- J0139: [Fe X] is clean, [Fe XI] lies among lines of the night sky. The flux of [Fe X] depends on the width: 35 for 180 km/s, 41 for 220 km/s as in [Fe XI], 60 for a free width of 350 km/s. DESI's own automatic table calls the object a quasar.
- J2245: a star 2.1 arcseconds south dominates the visible light, so ZTF cannot tell whether the nucleus flared there. In NEOWISE the light moves to the nucleus during the flare. Its infrared colours before the flare (W1-W2 = 0.71, W2-W3 = 3.1) are those of an active nucleus behind dust, and it is in the candidate list 2012ApJ...751...52E. LOFAR sees 3.7 mJy of extended emission of the galaxy at 144 MHz (LoTSS DR3). NEOWISE and SPHEREx have slightly different passbands.
- J1532 in 2002: the published search 2023ApJS..265...21R finds no iron line in the same SDSS spectrum; its limit for [Fe X] is 1.0e38 erg/s, against about 7e38 erg/s in DESI.
- J0139 is a faint, extended LOFAR source (2.5 mJy at 144 MHz, LoTSS DR3), as expected from a star-forming disc; a normal spectrum turns that into about 0.3 mJy at 3 GHz, spread out.
- J1532 and J0139 each have one DESI exposure. The iron lines of J1532 are wider than cosmic-ray hits in the same spectrum, and none of the other spectra taken with the same part of the instrument shows them.
- AT 2019thh: [Fe XI] is seen at 4 sigma too (20.5 +- 5.1), but the night sky makes this place unsafe; it is not used. Pan-STARRS reported another transient 4 arcseconds from the nucleus in July 2024 (AT 2024opi); it is not used here either.
- J1226: the two iron lines differ in velocity and width; read them as "broad", not as measured shapes.
- The nearness of J1532 and AT 2018dyk was noticed afterwards; we give no probability for it.
