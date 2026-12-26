# V505 Hydrae: files

`python3 verify.py` recomputes the quoted numbers in a few seconds (standard library only), compares them with the tables and with the text of the entry, and stops with an error if one differs. "Swing" means the full height of a beat's main wave. First beat: 0.362 days; second: 0.368 days; third: 0.346 days.

- `ztf.csv`: 724 measurements in green (zg) and red (zr), March 2018 to October 2025, from the SNAD copy of the ZTF light curves; the last number of `series` is the ZTF field. 73 near-infrared ones are left out.
- `tess.csv`: sectors 8, 34, 61 and 88 (early 2019, 2021, 2023 and 2025), our photometry of full-frame cutouts in a circle of 1.6 pixels, half-hour averages, electrons per second, slow drifts and background taken out. Made by `tess_photometry.py`. Sector 99 is listed for this position as well, but its cutout is empty. The mean light of the star is not known well enough in TESS to turn swings into magnitudes; only comparisons between beats are used.
- `catalina.csv`: 323 unfiltered measurements, 2005 to 2013. `panstarrs.csv`: 57 detections in five filters (g, r, i, z, y), 2010 to 2014. `gaia_dr4.csv`: 76 visits from the epoch photometry of Gaia DR4 (G).
- `swings.csv` and `months.csv`: made by `measure.py`. `tests.csv`: made by `tests.py`. `tess_position.csv`: how far from the star, in TESS pixels, the light of each beat is centred.
- `make_figure.py`: draws the figure. `searches.json`: catalogues and papers searched.

All times are modified Julian dates corrected to the Sun, for TESS to the centre of the chip.

## How the beats are measured

One fit per telescope and season: three waves and one zero point per filter and field. The periods are open from 0.3605 to 0.3632, 0.3670 to 0.3688 and 0.3448 to 0.3468 days, except in TESS and in `months.csv`, where they are held at 0.3616, 0.3679 and 0.3458 days, the values of ZTF. Red ZTF swings are multiplied by 1.43 to match green light; this factor fits all seasons together best. Pan-STARRS filters are scaled with the swings in its RR Lyrae catalogue. Catalina, Gaia and TESS are left in their own light. Errors are the larger of the formal error and the spread of 200 artificial stars: the fitted waves plus the leftovers, whose sign changes at random from night to night. The noise level (`chance95`) is the swing that 95 per cent of artificial stars without that beat stay below. The last two columns give the share of artificial stars in which one beat is stronger than the other.

## The changes

- **Blind.** With one wave and no period assumed, ZTF finds 0.3614 days in 2018/19, 0.3678 to 0.3680 days in the five seasons from 2019/20 to 2023/24 and 0.3457 days in 2024/25. With two waves and no period assumed, TESS finds 0.3615 and 0.3674, 0.3608 and 0.3685, 0.3615 and 0.3682, 0.3455 and 0.3668 days in its four sectors.
- **First to second.** First over second beat: ZTF 1.34 (2018/19), 0.91 (2020/21), 0.44 (2022/23); TESS 1.19, 0.76, 0.40. In 2020/21 the first is ahead in 9 per cent of ZTF's artificial stars, in none of TESS's. TESS's 1.19 of February 2019 holds for three waves only: with the side wave at 0.3554 days (see below) in the fit it is 0.99, level. The other sectors hardly move (0.77, 0.39, 0.52; third over second in 2025: 0.95), nor does ZTF's 2018/19 (1.44). ZTF images within 30 days of that sector give about 1.0 as well (22 images); ZTF's lead comes from autumn 2018.
- **Third.** Third over second beat: ZTF 0.15 (2018/19), 0.31 (2022/23), 0.57 (2023/24), 1.13 (2024/25); TESS 0.23, 0.19, 0.26, 0.92. In 2024/25 the third is ahead in 97 per cent of ZTF's artificial stars and in 13 per cent of TESS's: level. ZTF's last 23 images, of autumn 2025, give 0.20 +/- 0.05 mag for the third and 0.09 +/- 0.04 mag for the second beat: too few to say who leads.
- **Artificial stars with steady beats.** For each survey, stars with constant swings and random phases on the real dates: none of 300 shows a change of ratio as large as the observed one, for the first over the second beat (2019 to 2023; in TESS also 2019 to 2021) and for the third over the second (2023 to 2025).

## Could it be something else?

- **Sampling.** The beats differ by 0.047, 0.126 and 0.174 per day: no day, year or moon pattern. TESS has no daily gaps. A star with the unsteady first beat alone, on ZTF's dates, never shows more than 0.06 mag of either other beat (100 trials).
- **TESS sees two close beats for 23 days only.** The first two lie 1.1 times the resolution apart. Changing the assumed periods within the range seen by ZTF leaves the order of the beats as it is in the first three sectors, for three waves: first over second 1.15 to 1.25, 0.67 to 0.81 and 0.39 to 0.42. In sector 88 the third over the second is 0.91 to 0.98.
- **One beat that drifts.** ZTF of 2020/21 (192 images): two steady waves leave a chi-square of 216 with 6 free numbers, one wave with smoothly changing strength and phase 703 with 19.
- **Two stars in one pixel.** TESS measures light in linear units, so two separate stars give no wave at the sum of their frequencies. It shows 0.65 and 0.92 electrons per second at first plus second in 2019 and 2021 (other places: at most 0.36 and 0.35), 0.38 at second plus third in 2023 (at most 0.30), and 0.44 and 0.36 at first plus third and second plus third in 2025 (one of 334 other places reaches 0.37). ZTF also shows first plus second, 0.06 mag in 2018/19 and 0.05 mag in 2020/21. The light of all three beats is centred within 0.15 TESS pixels of the star. The nearest Gaia star is 18.4 arcseconds away with G 20.0; if it went out completely, ZTF would lose at most 0.05 mag, and ZTF resolves it.

## One beat at 0.362 days, or two?

Catalina (2005 to 2013) and Pan-STARRS (2010 to early 2014) find 0.3624 days, always the same to 0.0001 days. Gaia finds 0.3614 days from late 2014 on, like the catalogues of ASAS-SN and ATLAS. In ZTF alone the beat's period lies between 0.3614 and 0.3619 days from season to season, and its phase wanders by some tenths of a cycle. The QUEST survey of about 2000 lists 0.36126 days from 21 images. A beat that wanders this much needs no second one beside it, but no survey watched the step of 2014, so two separate beats 0.27 per cent apart are possible.

## Side waves

In ZTF a weak wave stands at twice the first minus the second frequency (0.3554 days): 0.038 mag in 2018 to 2021 and 0.034 mag in 2021 to 2025, no other of 139 places being stronger. TESS shows it too, with 0.8 to 1.0 electrons per second, but there the strong beats nearby leak into this place. It fits a first beat that waxes and wanes every 21 days with very unequal side waves; it also fits a mixture of two independent beats. The third beat has nothing at the opposite places (first or second beat as centre).

## Before 2018

Catalina: second beat 0.09 and 0.08, third 0.07 and 0.10 mag (2005 to 2008, 2008 to 2013), at best barely above the noise (0.06 to 0.08) and at periods that do not match ZTF's well. Gaia 2014 to 2016: 0.07 mag each, within the noise. Gaia 2017 to 2019 has 28 visits: first beat 0.27 +/- 0.05 mag, the others within the noise.

## Similar stars

V37 in NGC 6362 has two strong beats with a ratio of 0.984 (arXiv:1702.02172), OGLE-BLG-RRLYR-11754 and OGLE-BLG-RRLYR-15059 have 0.979 and 0.990 (arXiv:1908.07251, section 6). There the authors prefer two independent beats, at least one of them not a simple in-and-out mode. In V505 Hydrae the ratios are 0.983 (first over second), 0.956 (third over first) and 0.940 (third over second). Side waves of very unequal strength are common in RR Lyrae stars of the fast kind (arXiv:1812.05409).
