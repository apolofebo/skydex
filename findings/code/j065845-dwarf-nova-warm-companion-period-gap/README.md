# J065845.43-574348.3 (Gaia DR3 5483860113784288384): data, method and limits

## Files
- `verify.py`: recomputes the quoted numbers from the tables here (standard library, seconds).
- `tess_quiet.csv`: quiet light in 12 TESS sectors, half-hour means, minus the running half-day median. TESS electrons per second (magnitude 20.44 = 1 e-/s; the star at rest is 4.75, TESS magnitude 18.75 from its Gaia colour).
- `tess_minima_by_sector.csv`: size and timing of the double wave and depth of the minimum at 0 against the one at half an orbit, one sine wave each, in 20 sectors: the twelve used for the orbit and eight others. Separate photometry (point source of Gaussian shape).
- `tess_folded.csv`: the ten sectors with exposures of 10 minutes or less, unbinned images folded on the orbit (figure).
- `tess_outbursts.csv`: both TESS outbursts, two-hour medians above the quiet level.
- `gaia_epochs.csv`: Gaia DR4 epoch photometry of the star (G, BP, RP) and of its neighbour (G).
- `atlas.csv`: every ATLAS image used, star and neighbour; 1 = a star of Gaia magnitude 20.
- `tess_photometry.py`, `atlas_photometry.py`, `companion.py`, `make_figure.py`: how the numbers and the figure were made. `searches.json`: catalogue and literature searches.

How the TESS light was searched: images with a bright or uneven background dropped, running half-day median removed, points beyond 4.5 standard errors dropped; then a least-squares periodogram from 1 to 8 hours in each sector by itself, and one fit to all sectors together, corrected for the blur of the exposures. Gaia and ATLAS: the same periodogram on the whole data set, ATLAS filters scaled to their own medians, the December 2022 outburst left out.

Times are BJD(TDB) minus 2457000. The neighbour is Gaia DR3 5483860049361616000, G 18.4, 12.6 arcsec to the south-east.

## The wave
| | TESS | Gaia | ATLAS |
|---|---|---|---|
| Data | Sectors 3, 9, 28, 30, 33, 36, 39, 62, 66, 90, 94, 98 | 70 visits, 2014 to 2020 | 605 quiet images, 2021 to 2026 |
| Best period, searched blind | 1.31512 h (1 to 8 h) | 1.315129 h (0.6 to 24 h) | 1.315120 h (0.8 to 12 h) |
| Strength against scrambled copies | highest peak in each sector alone | 0.725; 60 copies at most 0.43 | 0.147; 40 copies at most 0.057 |
| Half amplitude | 12.4 ± 0.2 % | 12.0 ± 0.9 % | 13.4 ± 1.4 % |
| Phase against TESS | | -2.5 ± 1.1 min | -1.7 ± 1.3 min |
| Neighbour on the same clock | 0.2 ± 0.2 % | 0.1 ± 0.6 % | 1.2 ± 0.6 % |

- **Orbit.** 0.10959361 ± 0.00000002 d. Deeper minimum BJD 2459700.0074 ± 0.0004. The wave at the full orbit is 0.13 ± 0.01 e-/s; 400 other periods within 20 % reach at most 0.05. Two separate analyses of 38 and 40 quiet sectors, each with its own photometry, give 2.630246 and 2.630247 h and minima 0.2 min from ours.
- **Unequal minima.** 8.5 ± 0.7 % in TESS with the full shape of the wave (unbinned images; the half-hour means here give 9 ± 1). With the two sine waves that Gaia and ATLAS can bear: TESS 5.4 ± 0.5, Gaia 5.5 ± 2.0, ATLAS 7.4 ± 2.9 %. Neither Gaia nor ATLAS shows the full orbit in a blind search; the 2.63 h rest on TESS. The difference is not the same in every sector: measured with one sine wave at the orbit it runs from about zero (Sectors 3, 28 and 62) to 8 or 9 % (Sectors 9, 66, 90, 94 and 98), more than the formal errors allow. No sector has the other minimum significantly deeper.
- **Test in other sectors.** Sectors 29, 32, 35, 37, 38, 63, 65 and 89 were not used above. With the orbit held fixed, all eight have the same minimum deeper, on average by 4.8 ± 0.7 % (one sine wave; the twelve sectors give 5.0 ± 0.6 % in the same photometry). A blind search near half the frequency of the double wave ends within 0.0001 cycles per day of exactly one half.
- **False halves.** A pure 1.3151-hour wave put into the real noise at the real times of the images 200 times gave at most 0.04 e-/s at the full orbit; 0.13 are seen. Medians over 0.2 to 2 days instead of half a day change nothing. The light with one wave per orbit lies 1 ± 3 arcsec from the star; the neighbour is excluded. No signal stands at two orbits or at two thirds of an orbit.
- **Gaia and ATLAS at the full orbit.** Taken together they lean the same way as TESS by 3.5 to 3.8 standard errors, in two separate measurements of the ATLAS images.
- **An orbit of 1.3151 h** would leave the alternating minima unexplained. Dwarf novae with such orbits are also usually much bluer and fainter than this star.
- **Clock.** Our Sectors 3 to 39 predict our five later sectors to 4 min or better.
- **BP and RP alone** are too noisy for a blind search: 14 ± 6 % and 8 ± 3 % at the known period.
- **Place.** The wave in the TESS pixels lies 0.6 arcsec east and 0.9 north of the star (± 0.5, twelve sectors).
- The TESS percentages assume TESS magnitude 18.75 at rest; an error of 0.1 mag changes them by a tenth of their value. A second photometry with another image profile gives 13.1 ± 0.3 %.

## The outbursts
- **TESS, Sector 31.** Already bright at the first image (22 October 2020, 00:25 UT), magnitude 15.6; back at rest four days later. Light centred 0.6 arcsec from the star.
- **TESS, Sector 97.** 22 to 27 September 2025, peak 15.7 on 23 September. Light centred 3.7 arcsec west-north-west of the star, away from the neighbour; positions of bright light in TESS are good to a few arcsec. Another reduction gives peaks fainter by 0.1 to 0.2 mag.
- **How often.** TESS: two in about 900 checked days (95 % range: one per 125 to 3,700 days).
- **ATLAS, December 2022.** At most slightly brighter than at rest on 7 December (06 UT), 25 times brighter on 8 December (23 UT), last bright on 23 December (06 UT), 2.4 times brighter than at rest on 25 December, bright again (8 times) on 28 December (three images within ten minutes, all bright, the neighbour as always), at rest by mid-January 2023. 27 images give a place 0.1 arcsec from the star, scatter 0.1. TESS was not looking at this field then. On 19 December the cyan image is brighter against rest (35 times) than the orange one 2.4 hours later (17 times): the new light is bluer than the star at rest, as expected of a hot disc. On 15 December the star faded by 0.24 mag within an hour. Four images a night are too few to look for superhumps.
- **Other ATLAS nights.** 567 nights, 558 deep enough for magnitude 17.5; no other outburst. One of five images of 25 November 2022 is high (8.4 against 1.4 to 2.1 in the other four), a flaw of that image. ATLAS has no public image between 10 September and 6 November 2025.
- **SkyMapper** (19 magnitudes in 2014 to 2021) and Gaia show the star at rest only.

## The companion (`companion.py`)
- **Size of the wave.** A star that fills its Roche lobe makes a half amplitude of at most 17, 15 and 14 % for companion-to-white-dwarf mass ratios of 0.1, 0.2 and 0.3, seen edge-on. The 12.4 % therefore need at least 75, 83 and 89 % of the light from the companion. Stronger limb darkening (0.75) raises the largest wave to 18, 17 and 15 %, a still lighter companion (ratio 0.05) to 20 %; so the entry says "roughly two thirds or more". Much stronger gravity darkening (0.2 to 0.25, expected only for stars above about 7,000 K) would give up to 22 to 29 %.
- **Temperature.** With a disc giving 0 to 30 % of the light, BP-RP, G-W1 and G-W2 give 4,575 to 4,150 K. A separate fit with other models, more colours and the parallax gives 4,200 K (3,900 to 4,700).
- **A normal donor** (3,300 K; Knigge et al. 2011, table 2: 3,290 K at 2.15 h, 3,300 K at 3.18 h, none listed between) fits the colours only beside a cool disc (4,500 to 5,000 K) that outshines it. It then gives at most 29 % of the red light and a wave of at most 5 %. This does not depend on the distance. It does assume that the disc shines like a black body; real discs have emission lines.
- **A test without any disc model.** A 3,300 K star that gave more than 0.4 of the light in the TESS band would alone be brighter at 3.4 microns than WISE measured (W1 16.89). Whatever the disc is made of, its wave stays at 7 % or less (up to 12 % only with the lightest companion, the strongest gravity darkening and no infrared light from the disc). For two thirds of the light the companion must have about 4,000 K or more. The entry quotes this test.
- **Size.** Roche lobe: 0.21, 0.26 and 0.30 solar radii for 0.1, 0.2 and 0.3 solar masses. From light and distance: 0.26 to 0.41 for 4,700 to 3,900 K, ± 25 % from the distance.
- **Distance.** Gaia DR4 parallax 0.70 ± 0.16 mas, corrected by +0.055: 1,320 pc (1,090 to 1,660). Gaia DR3 gave 1.25 ± 0.23 mas, 780 pc. There the companion would be smaller, and a normal donor could by its size give about 60 % of the light and a wave near 9 %; the 3.4-micron test above still limits it to 40 % and 7 %.
- **Dust.** E(B-V) 0.075 (IRSA map), the full column.

## Other readings of the wave
- A disc with a steady double pattern of its own, on the clock of the orbit, could add to the wave and would then lower the share and the temperature asked of the companion.
- An ordinary close pair (contact pair, white dwarf with a red dwarf that loses no gas) could make a double wave but not outbursts of 4 to 15 days; the flares of red dwarfs last minutes to hours. Two sources in one place are unlikely: wave and outbursts lie on the same star within 1.1 ± 0.5 (TESS) and 0.1 arcsec (ATLAS).
- Double humps from the disc occur in short-period dwarf novae. Here the wave keeps shape and phase for eight to twelve years, and the light is red.

## Not possible from here
No spectrum is known to us. No 2MASS source. ASAS-SN was not searched yet.
