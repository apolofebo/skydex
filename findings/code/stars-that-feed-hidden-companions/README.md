# Three ordinary-looking stars that most likely feed a hidden dense companion, and two candidates: what each file is

BJD = barycentric time (TDB). Magnitudes: Gaia and Swift UVOT in the Vega system, GALEX in AB. Photon energies in keV.

| File | Content |
|---|---|
| stars.csv | one row per star: position, distance, X-ray flux with its band and source, orbit, the two telescopes that show the companion |
| j1742_tess.csv | SWIFT J1742.9+1842 in TESS, sectors 26, 52, 53 and 79, divided by the median of each sector; sector 79 in 10-minute means |
| j1742_swift.csv | its X-ray photons (0.3 to 10 keV, 47 arcsec circle) in pieces of about 250 seconds, with the expected background |
| gaia_velocity.csv | Gaia DR4 single velocities of SWIFT J1742.9+1842 (53), CK Lyn (50) and SWIFT J1447.0-5814 (13) |
| cklyn_gaia_light.csv | CK Lyn in Gaia's G band |
| cklyn_giants_galex.csv | CK Lyn and 388 other red giants with a far ultraviolet magnitude in the GALEX all-sky survey (II/335) |
| cklyn_bright_giants_erosita.csv | 260 stars with K below 3.2 and J - K above 1.0 (2MASS) that have a flagged source in the main list of eROSITA DR2: photons in four energy bands |
| cklyn_tess_hourly.csv | CK Lyn and three ordinary giants in TESS sector 47: one-hour means after taking off slow changes |
| j1447_uvot_u.csv, j1447_uvot_u_exposures.csv, j1447_red_stars_gaia.csv | SWIFT J1447.0-5814 and 17 other red stars in Swift's u images of 22 December 2010; five are too faint for a magnitude |
| xray_photons.csv | X-ray photons of SWIFT J1447.0-5814, ASASSN-V J084825.85-533303.8 and J161506.5-515100 by telescope, visit and energy, with the expected background |
| verify.py | recomputes the quoted numbers (standard library) |
| measure.py | from the public files to these tables; for reading, the public files are not in this folder |
| make_figure.py | draws the figure from these tables |
| searches.json | log of the catalogue and literature searches |

## How the quoted numbers come about
- **Eclipse of SWIFT J1742.9+1842:** middle at BJD 2460459.9123 + 0.3475113 E, the ordinary star in front. TESS alone gives 0.347512 days and predicts the phase of the Swift visits to about 0.01 orbits. Swift looked during the eclipse on 31 October 2010 and 25 January 2011 (phases -0.057 to +0.030). A third visit, 13 January 2011, also touches the eclipse, but the star was faint in X-rays all through that day, so it is not counted.
- **Mass of the hidden star there:** mass function 0.24 Suns from Gaia's velocities. Assumed: an ordinary star of 0.6 to 1.1 Suns that fills its Roche lobe, and X-rays hidden for 8 to 10 percent of the orbit. The single velocities scatter by 34 km/s around the curve, more than their formal errors; the error of the swing includes this.
- **CK Lyn:** orbit and swing from a circle through the 50 velocities; Gaia DR4 lists 398.75 +- 0.87 days. The inclination, 55 +- 5 degrees, is that of Gaia's orbit on the sky, which fits poorly (goodness of fit 12.9), so the companion's mass is soft; edge-on it would be 0.35 Suns for a giant of 1 Sun. Gaia DR4 (nss_masses) lists 0.31 Suns (0.27 to 0.36) with a giant of 0.56 (0.44 to 0.69). The light repeats after half an orbit (0.045 mag each way) and is brightest when the giant moves fastest along the line of sight, as in a stretched star. TESS shows flickering of 330 parts per million from hour to hour in sector 47, against 60 or less in three ordinary giants; in sector 20 it is quiet.
- **SWIFT J1447.0-5814:** the orbit, 774.2 +- 4.7 days with an inclination of 138 +- 4 degrees, is Gaia DR4's. Its own mass estimate for the companion is 0.97 Suns (0.73 to 1.27).
- **Far ultraviolet excess of CK Lyn:** colour FUV - RP against the median of the 254 giants whose BP - RP lies within 0.45 mag of its own; one of them is bluer, T CrB, whose white dwarf is known; the next is 2.7 mag redder than CK Lyn.
- **J161506.5-515100:** 2 to 10 keV, 15 arcsec circle for XMM-Newton (quiet times only), 30 arcsec for Swift.
- **X-ray power:** flux times 4 pi distance squared, in the bands given in stars.csv, without correction for absorbing gas. Distances: Gaia DR4 parallaxes with their known offset removed; CK Lyn from the parallax of the orbit (0.51 kpc; 0.60 without it).

## Limits
- No spectrum that shows the falling gas is known to us for any of the five.
- CK Lyn: 26 X-ray photons, all from eROSITA. Its catalogue flags very bright stars because their visible light can leak into the detector. The other 259 flagged stars are softer, and leaked light would show at the lowest energies.
- SWIFT J1447.0-5814: Swift's X-ray position is 2.3 arcsec from the giant with an error of about 3.5; a star of G 20.6 lies 3.0 arcsec away. Its ultraviolet light sits on the giant.
- ASASSN-V J084825.85-533303.8: judged by its X-ray power alone. No orbit, no flickering, no spectrum. A star of G 20.4 lies 2.1 arcsec away.
- J161506.5-515100: 8 photons in the Swift detection. A star of G 16.3 lies 1.4 arcsec away; the X-ray position favours the bright star (0.9 against 2.1 arcsec, error 0.4). Gaia DR4 lists 4,713 K, which does not fit its infrared colours (J - H 0.42, H - K 0.31): these belong to a hot star behind dust, and two published lists of hot stars (Zari et al. 2021; Huson et al. 2025) contain it.
