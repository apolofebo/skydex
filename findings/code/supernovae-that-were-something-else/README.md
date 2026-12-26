# Five supernovae that were probably something else: what each file is

MJD = JD - 2,400,000.5. BTJD = BJD (TDB) - 2,457,000. All brightnesses are AB unless a line says otherwise. TESS magnitude (Vega) = 20.44 - 2.5 log10(electrons per second). 1 microjansky = 23.9 mag.

| File | Content |
|---|---|
| neowise_visits.csv | mean brightness per half-yearly visit at 3.4 and 4.6 micrometres, mJy, with errors |
| spherex_exposures.csv | single SPHEREx exposures of 2026 in an 18.45 arcsecond circle |
| host_level.csv | the same circle in WISE images from before 2021 |
| ztf_alerts.csv | ZTF alerts of the three events of 2022 (ALeRCE): brightness of the added light and place |
| gaia_dr4_sources.csv | nuclei and star in Gaia DR4, with the class from vari_classifier_result |
| sn2022wqo_lines.csv | lines measured in the public classification spectrum of SN 2022wqo: Palomar 200 inch, DBSP, 26 October 2022, observers S. Anand and T. Ahumada, reduced by Y. Sharma, ZTF. The spectrum itself stays with its owners: WISeREP object 22023 (Yaron & Gal-Yam 2012, PASP 124, 668). Fluxes in the relative units of that file; centres and widths from Gaussian fits, fluxes and equivalent widths added up above a straight continuum |
| sn2022gzi_host_desi_2021.csv | DESI DR1, target 39633119044698933, 26 June 2021, two windows |
| ugc3660_light.csv | added light of the nucleus against a quiet reference image: PTF and ZTF difference images; Gaia alert photometry minus G 17.35 |
| ugc3660_tess_january_2020.csv | TESS sector 20, change against the first four days |
| at2016isf_light.csv, at2016isf_tess.csv | Gaia alert photometry (G, Vega), SkyMapper DR4, ASAS-SN (V, ATel 9827); TESS sectors 5 and 31 |
| verify.py, make_figure.py | recompute the quoted numbers; draw the figure (saved as PNG, then turned into webp; its second panel needs the Palomar spectrum from WISeREP) |
| *_photometry.py, ugc3660_difference_images.py | from the public images to the tables; given for reading, they expect the image cutouts, which are public but not in this folder |
| searches.json | log of the searches |

## How the quoted numbers come about
- **Infrared excess:** NEOWISE: visit minus the mean of all visits more than 100 days before the ZTF top (18 to 20 visits). SPHEREx: median brightness minus the brightness in the older WISE images, times the mean ratio SPHEREx/WISE of four ordinary galaxies nearby (1.18 at 4.6 micrometres, scatter 0.07). The error holds the scatter of the exposures and that of the ratio.
- **Infrared energy:** a blackbody through the excess at 3.4 and 4.6 micrometres at each date (temperatures 1,860 falling to 760 K), added up in time; flat cosmology, H0 67.66, matter 0.311. Two bands only, so dust colder than about 500 K is not counted. The quoted energies use the NEOWISE visits alone (to March 2024, SN 2022saz to July 2024). A straight line on to the SPHEREx point of 2026 would give 4.8 and 4.1 x 10^51 erg for SN 2022wqo and SN 2022saz, but no visit covers the two years between. Dust that radiates less well at long wavelengths (emissivity index 1.5) lowers the energies by about 20 percent.
- **Iron lines:** light above a straight continuum, added up. [Fe X] lies at 6970.2 angstrom, 7 angstrom from the place of [O I] 6364, and [O I] 6300, three times stronger by atomic physics, is absent (it falls on the weak end of the telluric B band, where at most a tenth of the light is lost). The three iron lines share one redshift (0.0934 to 0.0939; oxygen, sulphur and hydrogen 0.0938 to 0.0944). The luminosity of [Fe X] uses the ZTF r magnitude of the added light alone (18.59) on the night of the spectrum; the galaxy's own light would raise it. No correction for dust. SN 2005ip: table 4 of arXiv:0809.5079, 28.6e-16 erg/s/cm2 at 29.7 Mpc.
- **SN 2022gzi before the event:** H beta is weak (8 +- 5), so verify.py gives a lower limit of [O III]/H beta with H beta raised by three errors. Starlight absorption of 1.5 to 3 angstrom under H beta would bring the ratio to 4.0 to 2.9, still above the usual border of active nuclei.
- **Classification spectra of the other two (WISeREP, not shipped):** SN 2022gzi (Liverpool Telescope, 28 May 2022) and SN 2022saz (NTT, 22 September 2022) show H alpha about 1,300 and 2,500 km/s wide. Supernovae in dense gas and active nuclei both do that.
- **Active periods of UGC 3660:** December 2012 to January 2013, December 2013 to January 2014, late 2014 to 2015, December 2018 to November 2020, August 2021 to April 2022, September 2025 to at least January 2026.
- **Motion of AT 2016isf:** Gaia DR4: +1.93 +- 0.11 and +1.74 +- 0.12 milliarcseconds a year; parallax 0.62 +- 0.20 milliarcseconds.

## Limits
- The Gaia class of the nucleus of SN 2022wqo comes from brightness alone: changes of about 6 percent at G 19.7, which the scanning of an extended nucleus can partly mimic. NEOWISE saw no change there before 2022 (scatter 4 percent). No spectrum from before 2022 was found in SDSS DR19 or LAMOST; DESI DR1 gave no answer for this place.
- SN 2022wqo was itself about ten times brighter in visible light than SN 2005ip (about -19.9 against -17.4 mag), so [Fe X] per visible light is only some five times stronger.
- SN 2022aecy, a fourth event of the same kind, is not claimed: it had brightened slightly a year before, a neighbour lies 5.9 arcseconds away, and its SPHEREx excess is only 2 standard errors.
- No useful X-ray observation of the three galaxies after the events in the logs of Swift, XMM-Newton, Chandra and NICER.
- UGC 3660: quiet levels of the difference images differ by about 100 microjansky from season to season. The changes in TESS sectors 60 and 73 are not real (ZTF is quiet on the same days) and are not used.
- AT 2016isf: no orbital period and no superhumps found in the TESS outbursts (waves of 3 to 5 percent would have been found at 1.45 to 5.5 hours).
