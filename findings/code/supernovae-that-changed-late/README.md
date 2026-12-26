# Three supernovae that changed late: what each file is

Fluxes are in millijansky (radio, SPHEREx, WISE) or microjansky (ZTF; AB magnitude = 23.9 - 2.5 log10 of the flux). Errors are 1 standard error. Days of SN 2024pkt count from its top in ZTF r, MJD 60511.4 (20 July 2024).

| File | Content |
|---|---|
| objects.csv | one row per supernova: position, type, distance, date of the explosion, sources |
| radio.csv | SN 2004et and PTF10xfl: every radio value used |
| vlass_inband.csv | SN 2004et: brightness (tt0) and brightness times spectral index (tt1) of the single-epoch VLASS images |
| vlass_field_sources.csv | five other sources in the same images |
| webb.csv | SN 2004et in Webb MIRI: 2023 (25 August) over 2022 (20 September), relative to other sources in the field |
| ztf_images.csv, ztf_means.csv | SN 2024pkt: single difference images; means after the zero levels are taken off |
| ztf_positions.csv, galaxy_centre.csv | place of the light in stacked images; middle of the galaxy in five catalogues; both as offsets from the supernova |
| spherex_exposures.csv | SN 2024pkt with its galaxy, and four other galaxies: each SPHEREx exposure between 3.8 and 4.95 micrometres |
| host_level.csv | the same five galaxies in SPHEREx (medians of single exposures of 2026, circle of 18.45 arcsec) and in unWISE images from before the explosion |
| neowise_visits.csv | the galaxy of SN 2024pkt, visit means, December 2013 to June 2024 |
| verify.py | recomputes the quoted numbers (standard library) |
| vlass_photometry.py, ztf_photometry.py, ztf_lightcurve.py, ztf_position.py, spherex_photometry.py | from the public images to these tables |
| make_figure.py | draws the figure |
| searches.json | log of the searches |

The measuring scripts expect image cutouts, which are public but not in this folder.

## How the quoted numbers come about
- **VLASS:** a point source with the beam of the image is fitted at the place of the supernova; the noise is the scatter of the same fit at 300 random places. Standard errors of rise and fade include 8 percent for the flux scale of each image. SN 2004et: single-epoch images; the quick-look images give 1.13, 1.59 and 2.82 mJy. PTF10xfl: quick-look images, for 2020 the single-epoch image (quick look: 1.12 mJy).
- **Spectral index:** tt1 / tt0, both fitted in the same way; mean of the three dates (+2.7 +- 0.6, +1.9 +- 0.5, +1.7 +- 0.3).
- **LOFAR:** LoTSS map with images from August 2019 to February 2023; at the supernova 0.04 mJy, noise 0.23 mJy on the diffuse light of the galaxy.
- **ASKAP:** peak fluxes of the RACS catalogues at 888, 1,367 and 943.5 MHz (RACS-low, RACS-mid, RACS-low3); all three sources lie 2 arcsec from PTF10xfl, on the side of the galaxy's centre. The LoTSS DR3 catalogue gives 1.0 +- 0.2 mJy at 144 MHz for the galaxy together with the supernova; with an ordinary slope (index -0.7) the galaxy adds at most 0.12 mJy at 3 GHz and 0.3 mJy at 0.9 GHz.
- **Distance of PTF10xfl:** redshift 0.05 (222 Mpc, from the supernova papers) or 0.0416 (184 Mpc, GLADE+); H0 = 70 km/s/Mpc. The luminosities use the VLASS flux of 2017.
- **ZTF:** a point source is fitted at the fixed place of the supernova in every difference image. ZTF sees the galaxy in two fields (598 and 1594) with different reference images. The level before the explosion (r: -8.1 +- 1.7 and 0.2 +- 1.4 microjansky; g: -0.9 +- 1.3) is taken off each field. The public alerts do not contain this correction; they run from r 20.0 to 19.1 because most of the last ones come from field 1594. The rise is quoted for each field alone, because days 315 to 450 were seen in field 598 only: 45.5 +- 1.0 to 62.1 +- 4.2 microjansky in field 598 (days 315 to 450 against 630 to 690), 57.9 +- 2.3 to 69.1 +- 2.1 in field 1594 (days 290 to 315 against 630 to 690). The yearly means from before the explosion scatter by about 3 microjansky in field 598, which is not in these errors.
- **Radioactive decay:** the red light of days 150 to 185 times exp(-t / 111.3 days), the decay of cobalt-56 with nothing lost.
- **Place of the late light:** the stacked image from before the explosion is taken off first, because the galaxy leaves a faint pattern in field 598. The same method puts the light of the first 125 days at 0.05 arcsec from the alert position. Single periods scatter by up to 0.2 arcsec (days 450 to 560).
- **SPHEREx:** the rise compares the visits around days 330 and 700 of SPHEREx alone. The excess at 4.6 micrometres compares SPHEREx with WISE; four other galaxies give the ratio of the two (1.18 +- 0.07).

## Limits
- SN 2004et: only VLASS shows the rise and the spectrum. The VLA archive was offline when this was written, so other VLA images could not be looked for. Hubble and Chandra images end before the radio rise.
- PTF10xfl: the fade is seen by VLASS only; the last image shows the source at 1.7 standard errors. ASKAP detected it three times; its two values near 0.9 GHz (1.40 +- 0.24 and 0.95 +- 0.20 mJy) allow a fade but do not show it.
- SN 2024pkt: no late spectrum known to us; no ZTF image between days 550 and 632 (the Sun).
