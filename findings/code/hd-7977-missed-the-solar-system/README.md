# HD 7977 missed the Solar System: code and tables

Everything needed to repeat the result. The first step needs no download.

```
python3 reproduce.py            # orbit, true motion, closest pass and all tests, about 1 minute (numpy, scipy)
python3 fetch.py DATA           # raw Gaia DR4 files, about 500 MB
python3 image_model.py DATA           # from Gaia's images to the input tables, about 3 minutes (also numba, astropy)
python3 image_model.py DATA --plant   # plants 393 companions into single stars and recovers them, about 10 minutes
python3 companion_spectrum.py DATA2     # the companion's light in the 2022 APOGEE spectrum, about 3 minutes after downloading 900 MB
python3 plates.py DATA3                 # the star on Harvard plates, under a minute after downloading (numpy, scipy)
```

| File | What it is |
|---|---|
| `reproduce.py` | Orbit fit, trace back through the Galaxy, tests with one ingredient changed |
| `image_model.py` | Finds the companion in Gaia's images; learns the image shape from 131 single stars |
| `fetch.py` | Downloads the raw files from the ESA archive |
| `results.json` | Every number `reproduce.py` prints |
| `gaia_positions.csv` | Gaia's position of the star along the scan at 114 visits, and how far a companion at a given offset would drag it, per unit flux ratio |
| `image_likelihood_a.csv`, `image_likelihood_b.csv` | What the images say at 109 visits: the log-likelihood gain of a companion with flux ratio f at along-scan offset w is f b(w) - f² a(w) / 2. Columns are offsets in mas |
| `companion_track.csv` | Position of the companion in eight time bins, images only, next to the fitted orbit |
| `orbit_samples.csv` | 1,500 draws from the orbit fit |
| `planted_companions.csv` | The 393 planted companions: true and recovered position, motion and flux ratio |
| `real_pairs.csv` | Eleven known pairs in the same field, measured with the first version of the image model, with the largest motion their gravity allows |
| `reference_stars.csv` | The 131 single stars used for calibration |
| `companion_spectrum.py`, `companion_spectrum_output.txt` | Search for a red dwarf's light in the public SDSS-V APOGEE spectrum, and what it prints |
| `companion_spectrum.csv`, `spectrum_stars.csv` | Signal against velocity, and the comparison stars and red dwarfs used |
| `plates.py`, `plates_output.txt` | Place of the star on Harvard plates (DASCH DR7), and what the script prints |
| `plate_epochs.csv`, `plate_offsets.csv` | The star in five periods, and the same measurement for every comparison star |

## Choices that matter

- **Sign and size of the correction.** The light of the pair sits on the bright star, which circles the common centre of mass. So the true motion of the pair is the motion of the light plus (B - β) times the companion's motion relative to the star, where B is the companion's share of the mass (0.30) and β its share of the light (0.014).
- **Errors of the images.** Resampling the visits gives errors 1.7 times larger than the formal ones, so all image errors are multiplied by 1.7.
- **Masses.** Star 1.02 ± 0.05 Suns. Companion 0.46 ± 0.05 Suns from its brightness (M_G = 9.1, an M2 dwarf). Without this prior the orbit alone gives 0.42 (0.38 to 0.48).
- **Orbit priors.** Flat in the logarithm of the orbit size and in eccentricity, random orientation, flat in the true motion.
- **1991 position.** The Tycho-2 position enters with an error of 10 mas. Leaving it out changes nothing.
- **Velocity.** The star was measured three times: Gaia DR3 (26.76 km/s), Errmann et al. (2020, 26.93 in the arXiv version, the 29.93 in the journal table is most likely a misprint; 26.97 ± 0.41 on the scale of Gaia) and APOGEE in 2022 (27.49, corrected by -0.33 for its offset from Gaia DR3 for similar stars and by +0.21 because the companion's lines pull it). A common error of 0.3 km/s is added. The companion's own velocity comes from `companion_spectrum.py`. Together they weigh the two mirror images of the orbit, which the motion on the sky cannot tell apart.
- **Plates.** They are compared with the fitted orbit, not used in it.
- **Visits.** Gaia left 63 of the 114 visits out of its own solution. They are used here.
- **Colour of the companion.** Taken as BP-RP = 2.3, which the images prefer. Anything from the star's own 0.76 to 3.0 changes the companion's motion by less than 0.3 mas/yr.
- **Pull on Gaia's positions.** The companion's light drags Gaia's position of the star. The size of this pull is left free in the fit and comes out at 0.94 ± 0.03 of what the brightness in the images predicts.
- **Corrected on 2026-12-25.** `image_model.py` first added the correction learned from single stars to the companion as well. That correction is only known up to a change of brightness and blur, so the companion came out 15% too faint and seemed to pull 16% too strongly. A second change uses the bright star's own fitted brightness and blur when computing the pull. With the first change alone the pull was still 10% too strong (1.10 ± 0.04). The image tables, the planted companions and all fits were made again. `real_pairs.csv` was not: it still holds the older measurement, whose brightness differences are too large by up to about 0.2 magnitudes. Five of its eleven pairs move faster than their gravity allows, each by less than two of its errors.

## Sources

- Gaia DR4 epoch images and epoch astrometry, ESA archive.
- Line-spread library: Marquart (2026), arXiv:2612.32202, doi:10.5281/zenodo.25374000. Its online catalogue of close pairs lists the companion of HD 7977.
- Tycho-2: Høg et al. (2000).
- APOGEE spectra: SDSS-V Data Release 19. Plates: DASCH Data Release 7, Harvard College Observatory.
- Galaxy models: Irrgang et al. (2013), García-Sánchez et al. (2001), Bovy (2015).
