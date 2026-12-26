# Data, method and limits

## The lists

- **Candidates.** VizieR II/333, table `master`, version of 20 April 2018, the machine-readable list of the SDSS-II Supernova Survey (Sako et al. 2018, PASP 130, 064002): 10,258 candidates in 15 classes. We use class `pSNII`: "p" means that the type comes from the light curve alone, without a redshift. The survey numbers its candidates (CID); other catalogues write "SDSS-II SN" and the number, and so do we.
- **Quasar spectra.** SDSS DR18, table `SpecObj` (SkyServer): all spectra of class QSO with declination -1.3 to +1.3 and right ascension above 300 or below 62 degrees: 67,660. We keep the 39,250 whose redshift flag `zWarning` is 0 or 16 (16 means many outlying points, common in quasars with broad lines). For the "other candidates" we also used the spectra of class GALAXY and STAR in the same strip.
- **DESI DR1** (DESI Collaboration 2025, arXiv:2503.14745), table `desi_dr1.zpix` at the Astro Data Lab: all spectra with redshift flag `zwarn` = 0 in the same strip. DESI is another instrument on another telescope (Kitt Peak). A quasar is a spectrum of class QSO. Query, in pieces of right ascension: `SELECT targetid, mean_fiber_ra, mean_fiber_dec, z, zwarn, spectype, survey, program FROM desi_dr1.zpix WHERE mean_fiber_dec BETWEEN -1.3 AND 1.3 AND mean_fiber_ra BETWEEN 0 AND 15`.
- **DR16Q.** VizieR VII/289, the SDSS quasar catalogue (Lyke et al. 2020, ApJS 250, 8). Column `QSO` = 1 is counted as a quasar; 2 means questionable.
- **CatWISE2020** (IRSA, table `catwise_2020`), columns `w1mpro_pm`, `w2mpro_pm`.

The versions on arXiv of the survey's paper have another count for the class (1,841); 1,628 is the number in the published paper and in VizieR.

## Files

- `quasars_653.csv`: all 653 candidates with a quasar spectrum in SDSS (350) or DESI (517); 214 are in both. Redshift and separation are from SDSS where it has a quasar spectrum, else from DESI; `redshift_desi` and `class_desi` give the DESI result.
- `desi_spectra.csv`: the DESI DR1 spectrum of every candidate of classes pSNII, zSNII, SNII and pSNIa that has one within 1 arcsecond. `redshift_margin` is DESI's `deltachi2`: how much better the chosen redshift fits than the next one.
- `desi_quasars_near.csv`: DESI quasars within 135 arcseconds of a pSNII candidate, for the shifted lists.
- `quasars_350.csv`: the 350 from SDSS. Positions in degrees (J2000); separation in arcseconds; redshift, plate, day and fibre of the spectrum; `peak_r_mag` and `date_peak` are the survey's. `checked_by_eye_dr16q`: "yes" when DR16Q records a visual check as a quasar with confidence 2 or 3 (109 objects). For the 20 quasars outside DR16Q the name is built from the position of the spectrum; its last digit may differ from the official name.
- `candidates_1628.csv`: the whole class. `record_within_1_arcsec`, from SDSS and DR16Q only: `quasar` (the 350), `quasar in DR16Q only` (53), `questionable in DR16Q` (3), `galaxy` (30, a galaxy spectrum without a serious warning), `spectrum with a warning` (58), `no spectrum` (1,134). `nearest_quasar_arcsec` is filled up to 10 arcseconds.
- `quasar_spectra_near.csv`: all 1,368 quasar spectra within 135 arcseconds of a candidate; enough for the shifted lists.
- `comparison_421.csv`: classes `zSNII` (357, light curve and redshift) and `SNII` (64, proven).
- `classes.csv`, `matches_all_classes.csv`: the same count for all classes.
- `verify.py`: every quoted number from these tables. `recount.py`: the SDSS count straight from the archives; with DR16Q alone it gives 383 of 1,628.

## The match with DESI

DESI DR1 has a good spectrum for 589 of the 1,628 candidates; 517 are quasars, 303 of them without a quasar spectrum in SDSS. It observed 225 of the 350 SDSS quasars again and gives the same redshift (within 0.01 times 1 + z) for 220. Eleven of the 225 carry the class "galaxy" in DESI; nine of these have the SDSS redshift. The five with another redshift are SDSS-II SN 2527, 4955, 7467, 18680 and 18726; for 7467 DESI finds a galaxy at 0.18.

Of the 303 quasars from DESI alone, 33 have a redshift margin below 40 and are less certain. DESI chose many of its targets as likely quasars by their colours, so 517 of 589 is not the share of quasars in the class.

The list moved 32 times (see below) gives 2 matches with SDSS or DESI quasars, fewer than 0.1 per list.

## The match with SDSS

Nearest quasar spectrum within 1 arcsecond. Of the 350, 348 lie within 0.5 arcseconds; the two others at 0.5 to 1; none between 1 and 3. Chance: the list was moved by 30, 60, 90 and 120 arcseconds in eight directions each. The 32 moved lists give one match together, 0.03 per list.

The spectra were taken from 17 December 2009 to 7 January 2018, all with the BOSS spectrographs, about two to twelve years after the candidates peaked (September 2005 to November 2007).

DR16Q contains 330 of the 350. For three of them it gives another redshift: SDSS-II SN 1649 (1.927 in DR18, 0.617 in DR16Q), 4626 (0.673 and 1.427), 18726 (1.185 and 0.600). All three remain quasars.

## How bright an explosion would have to be

Peak r magnitude minus distance modulus (flat universe, H0 = 70 km/s/Mpc, matter 0.3), without a correction for the shift of the band or for dust. For the 635 objects at redshift 0.5 and more: -20.3 to about -26, median -23.1. The mean blue peak magnitude of Type IIP supernovae is -16.75 (Richardson et al. 2014, arXiv:1403.5755); events brighter than -21 are about 0.1% of all supernovae there. The 18 objects below redshift 0.5 (-18.0 to -20.9) are not excluded by this argument alone.

## Distance from the host

Column `Sep` of the survey's list. For a candidate on a quasar the "host" is the quasar itself, so a small distance is expected; 570 of the 653 have an entry. Proven Type II supernovae are nearby and their galaxies large on the sky; the class with galaxy redshifts (median 1.1 arcseconds) is the fairer comparison.

## WISE

Nearest CatWISE2020 source within 1.5 arcseconds, W1 brighter than 16.5, both magnitude errors below 0.1. Among fainter sources the limit on the W2 error lets mostly red ones through, whatever they are, so they are left out. Colour W1 - W2 above 0.6 is called quasar-like here: 81 of 145 quasars, 3 of 118 objects of the comparison classes without a quasar spectrum, 65 of 276 candidates without a quasar record. With the stricter bound 0.8 the counts are 38, 0 and 26. Three quarters of the list moved by 40 arcseconds give 5 sources among 1,230 places. Galaxies at redshift above about 0.5 can also be red in W1 - W2, so the third group is not a count of quasars.

## Variability in other surveys

The Gaia DR3 list of variable active galaxies (VizieR I/358/vagn) contains only three of the 350 and eight other candidates of the class; most are too faint for Gaia. We did not measure new light curves.

## What the share does not say

- It is not a share of all Type II candidates of the survey. Candidates with a known redshift stand in class `zSNII` (29 of 357 with a quasar spectrum in SDSS or DESI). Taking pSNII, zSNII and SNII together gives 682 of 2,049 (33%).
- It is no contradiction to the purity given in the survey's paper. That number was measured on simulated supernovae of Types Ia, Ib/c and II and describes how well these types are told apart.
- We make no statement about published work that used the sample.

## Acknowledgements

This research used data obtained with the Dark Energy Spectroscopic Instrument (DESI), managed by the Lawrence Berkeley National Laboratory and supported by the U.S. Department of Energy, Office of Science (full text: https://data.desi.lbl.gov/doc/acknowledgments/), and services of the Astro Data Lab at NSF NOIRLab. DESI DR1 is released under CC BY 4.0. Funding for the Sloan Digital Sky Survey IV has been provided by the Alfred P. Sloan Foundation, the U.S. Department of Energy Office of Science, and the Participating Institutions (www.sdss.org). This work uses data products from the Wide-field Infrared Survey Explorer and NEOWISE, funded by NASA, through the NASA/IPAC Infrared Science Archive; the VizieR catalogue access tool, CDS, Strasbourg; the Open Supernova Catalog (Guillochon et al. 2017, ApJ 835, 64); NASA's Astrophysics Data System; and data from the ESA mission Gaia, processed by DPAC.
