# WISE J0458+6434AB in the radio: what each file is

| File | Content |
|---|---|
| verify.py | recomputes every number quoted in the entry from the tables here (standard library, seconds) |
| vla_epochs.csv | VLA Sky Survey, 2 to 4 GHz: brightness at the expected place on each of four dates, and the nearest peak |
| vla_tests.csv | the four dates together, the test for motion, the comparison with empty tracks, the LOFAR place against the expected one |
| vla_stack.csv, vla_dates.csv | the images of the figure as numbers: four dates added along the path of the pair; each date on the same patch of sky |
| lofar_epochs.csv | LOFAR, 120 to 168 MHz: circular polarisation (V) and total light (I) in four images; leakage from bright neighbours |
| lofar_tests.csv, lofar_stack.csv | the four images together, and that image as numbers |
| lotss_sources_1deg.csv | sources of the LoTSS DR3 catalogue within 1 degree, for the chance of a random match |
| radio_t_dwarfs.csv | T dwarfs with a radio detection in print that we know of, with types, temperatures and references |
| track.py | where the pair is on a date: CatWISE2020 place and motion (2015.4), parallax 108.3 mas |
| fetch_lofar.py, measure_lofar.py, measure_vla.py, export_vla_dates.py | from the public images to the tables |
| make_figure.py | draws the figure from the tables |
| searches.json | log of the catalogue and literature searches |

The images themselves are public but not in this folder: VLASS quick-look images 1.1, 2.1, 3.1 and 4.1 of tile T26t04 (cutouts from the Canadian Astronomy Data Centre), LoTSS DR3 images of the pointings P072+64, P072+67, P078+64 and P078+67 (repository.surf.nl).

## How the numbers come about
- **Expected place:** six Spitzer positions of 2010 to 2018 (Kirkpatrick et al. 2021) lie within 0.2 arcsec of the path used here.
- **Brightness:** every pixel near the expected place, weighted with the shape of the telescope's beam (LOFAR: 6 arcsec). The error is the scatter of the same measurement elsewhere in the image. No place is fitted.
- **VLA in 2020:** the value is negative and agrees with zero; the 3-sigma limit is 0.44 mJy.
- **Motion:** the sum of (signal/noise) squared over the dates, with a free brightness on each date. VLA alone: 60.4 on the path of the pair, 47.0 for the best source that stands still, 64.9 for a free straight path. With the LOFAR place added: 57.7 against 35.6.
- **Empty tracks:** the same path laid over 397,155 other places in the same images. They overlap: from the correlation of the noise, about 3,000 of them are independent, and about 4,000 of the 70,604 LOFAR pixels.
- **How the pair was found:** the places of 2,605 dwarfs of late type (north of -3 degrees) were compared with the LoTSS DR3 catalogue. By chance 0.25 matches within 1 arcsec are expected (12 shifted copies of the list; at most 0.44 from the density of sources near the pair). Circular polarisation and motion were then measured at the place of the pair.
- **Constant source:** chance 6 in 100,000 with the errors above, 7 in 10,000 if each brightness may also be off by 15 percent.
- **LOFAR place:** ILTJ045854.31+643455.8 in the LoTSS DR3 catalogue; its fit error (0.33 and 0.24 arcsec) and 0.24 arcsec for the survey added in quadrature. The images behind it date from December 2022 to August 2023; the comparison uses 2023.2.
- **Sign of V:** as in the published LoTSS images; negative on 2022-12-29 and 2023-07-14. The values of 2022-12-28 and 2023-08-20 are below 1 sigma.
- **Total light:** 0.90 +- 0.09 mJy in the catalogue, 0.67 +- 0.09 mJy in the same four (not cleaned) images as V. The polarised part is therefore given as a range.
- **Leakage:** ten unrelated sources above 40 mJy in the same strips; the median of |V|/I per image is 0.1 to 1.1 percent (one source far from the pair reaches 1.7).
- **A second VLA product:** the single-epoch continuum image of 2023 gives 0.50 +- 0.14 mJy, the same as the quick-look image.

## Limits
- The two dwarfs are about 0.3 arcsec apart; the VLA beam is about 2.5 arcsec wide, that of LOFAR 6.
- Quick-look images of the VLA survey can be off by about 10 to 15 percent in brightness and 0.2 to 0.5 arcsec in place.
- We found no public VLA image of the circular polarisation here.
