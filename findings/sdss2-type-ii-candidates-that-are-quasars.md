---
id: sdss2-type-ii-candidates-that-are-quasars
name: "Quasar spectra at the places of 653 SDSS-II candidates for Type II supernovae"
batch_count: 653
short_description: "BOSS and DESI spectra show quasars at 653 of 1,628 SDSS-II light-curve candidates for Type II supernovae"
claim: "Of the 1,628 candidates that SDSS-II sorted as Type II supernovae from their light curves alone (class pSNII), 653 (40%) have a quasar spectrum within 1 arcsecond, against fewer than 0.1 expected by chance. The BOSS spectrographs show 350 and DESI, an independent instrument on another telescope, 517; DESI observed 225 of the 350 again and finds 220 at the same redshift."
claim_type: measurement
kind: quasars among light-curve candidates for Type II supernovae
uat:
  - Quasars
  - Type II supernovae
  - Active galactic nuclei
  - Sky surveys
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 30
  survey: auto
  figure: "findings/assets/sdss2-type-ii-candidates-that-are-quasars/figure.webp"
  figure_caption: "Top: share of SDSS-II candidates with a quasar spectrum within 1 arcsecond, for four classes. Middle: distance from the centre of the host galaxy; the curves show the share of objects closer than a given distance. Bottom: redshifts of the 653 quasars. Data: SDSS-II Supernova Survey, SDSS DR18, DESI DR1."
coords:
  ra_deg: 12.711805
  dec_deg: 0.201610
  epoch_mjd: null
identifiers:
  - "SDSS-II SN 1394"
  - "SDSS J005050.83+001205.7"
  - "SDSS-II SN 1706"
  - "SDSS-II SN 17339"
  - "SDSS-II SN 17509"
  - "SDSS-II SN 17756"
  - "SDSS-II SN 19395"
summary_rows:
  - label: On quasars
    value: "653 of 1,628 (40.1%)"
    dim: "Quasar spectrum within 1 arcsec; two matches in 32 shifted copies of the list"
  - label: By instrument
    value: "BOSS 350, DESI 517, both 214"
    dim: "DESI observed 225 of the 350 again: 220 at the same redshift"
  - label: With the DR16Q catalogue added
    value: "679 of 1,628 (41.7%)"
    dim: "26 more whose SDSS redshift carries a warning"
  - label: Redshifts
    value: "0.20 to 3.58, median 1.50"
    dim: "18 below 0.5; 134 from 0.5 to 1; 346 from 1 to 2; 155 above 2"
  - label: Colours in WISE
    value: "quasar-like for 81 of 145 (56%)"
    dim: "3 of 118 (3%) for Type II supernovae and candidates with a known redshift and no quasar spectrum"
  - label: Example at the map position
    value: "SDSS-II SN 1394, quasar at redshift 2.12"
    dim: "All 653 with positions in quasars_653.csv"
viewer_data:
  export_pill: "653 SDSS-II candidates for Type II supernovae with a quasar spectrum within 1 arcsecond"
reproduce:
  command: "python3 findings/code/sdss2-type-ii-candidates-that-are-quasars/verify.py"
  files:
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/quasars_653.csv
      label: "The 653: candidate, position, redshift, and which instrument shows the quasar"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/desi_spectra.csv
      label: "DESI DR1 spectra of the candidates of four classes"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/desi_quasars_near.csv
      label: "DESI quasars around the candidates, for the chance test"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/quasars_350.csv
      label: "The 350 from SDSS: candidate, quasar, positions, separation, redshift, spectrum, dates"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/candidates_1628.csv
      label: "All 1,628 candidates and what SDSS shows at their places"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/quasar_spectra_near.csv
      label: "All SDSS quasar spectra around the candidates, for the chance test"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/comparison_421.csv
      label: "Type II supernovae and candidates with a known redshift, for comparison"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/classes.csv
      label: "The same count for every class of the SDSS-II list"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/matches_all_classes.csv
      label: "All 2,277 candidates of any class with an SDSS quasar spectrum"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/verify.py
      label: "Recomputes every quoted number from the tables (standard library, a few seconds)"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/recount.py
      label: "Repeats the SDSS count straight from VizieR and SkyServer"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/make_figure.py
      label: "Draws the figure from the tables"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/sdss2-type-ii-candidates-that-are-quasars/README.md
      label: "Data, method, limits and acknowledgements in more detail"
  data_inputs: "SDSS-II Supernova Survey candidate list (VizieR II/333); SDSS DR18 spectra (SkyServer SpecObj); DESI DR1 redshifts (Astro Data Lab, desi_dr1.zpix); SDSS quasar catalogue DR16Q (VizieR VII/289); CatWISE2020 (IRSA); Gaia DR3 variable active galaxies (VizieR I/358/vagn)"
credit:
  observed_by: "SDSS-II Supernova Survey; SDSS-III and SDSS-IV (BOSS spectrographs); DESI; NASA WISE and NEOWISE"
  measured_by: "Josh Ludan, with AI agents (Claude), from public tables"
  found_by: "Candidates and classes: SDSS-II Supernova Survey (Sako et al. 2018). Quasars: SDSS (Lyke et al. 2020, DR16Q) and DESI (DR1, arXiv:2503.14745). Five of the 653 named as likely quasars: Pruzhinskaya et al. 2019. Count and list: Josh Ludan, with AI agents (Claude)"
data:
  survey: "SDSS; DESI; WISE"
  release: "II/333 (version of 20 April 2018); SDSS DR18; DR16Q; DESI DR1; CatWISE2020"
  usage_rules: "Public data. Credit SDSS, DESI, the Astro Data Lab, WISE and NEOWISE, IRSA and VizieR; full wording in the README"
known_check:
  date: "2026-12-23"
  sources: ["Sako et al. 2018 (full text)", "Olmstead et al. 2014 (full text)", "Taylor et al. 2014 (full text)", "Pruzhinskaya et al. 2019 (full text)", "NASA ADS", "arXiv", "Zenodo", "web search", "Latest Supernovae lists 2000 to 2026", "Skydex"]
  result: "Pruzhinskaya et al. 2019 (MNRAS 489, 3591) name six candidates of this class as likely quasars; five are among our 653, the sixth (SDSS-II SN 4652) has a spectrum with a warning. Taylor et al. 2014 (ApJ 792, 135) report stars or quasars at fewer than 5% of the host galaxies that BOSS observed, over all classes. Olmstead et al. 2014 (AJ 147, 75) find likely active nuclei in 22 hosts of likely Type Ia candidates. The survey itself set 906 candidates apart as active galaxies. We found no earlier count for the Type II class and no list. NASA ADS full text (23 December 2026), eight questions on the subject: no such count found, by title. The Latest Supernovae lists have one other report at the 653 places: AT 2023adgw, type unknown, at SDSS-II SN 20357. Skydex: no entry on this sample. Full log: findings/code/sdss2-type-ii-candidates-that-are-quasars/searches.json."
reported_to: "not yet"
---

## Plain-language summary

From 2005 to 2007 the SDSS-II Supernova Survey watched a strip of sky for exploding stars. It found far more than it could follow with spectra, so it sorted many by their changing light alone. Later spectra show that two in five of those sorted as Type II supernovae, the deaths of massive stars, sit on a quasar: a distant galaxy whose central black hole flickers.

## Introduction

The survey offers its light-curve classes as a guide, not as proof (Sako et al. 2018, PASP 130, 064002). It set aside 3,225 objects that varied in more than one season and 906 whose spectra show an active galaxy. Its team found stars or quasars at under 5% of the host galaxies BOSS observed, all classes together (Taylor et al. 2014, ApJ 792, 135), and likely active nuclei in 22 hosts of Type Ia candidates (Olmstead et al. 2014, AJ 147, 75). Pruzhinskaya et al. (2019, MNRAS 489, 3591) named five of our 653 as likely quasars. We found no count for the Type II class.

## Methods

We compared the 1,628 candidates of class pSNII ("p": from the light curve alone, no redshift) with all quasar spectra without serious warning in SDSS DR18 and DESI DR1, and with CatWISE2020 colours. For chance matches we shifted the list 32 times by 30 to 120 arcseconds.

## Results

| Class in the SDSS-II list | Candidates | Quasar spectrum in SDSS | in SDSS or DESI |
|---|---|---|---|
| Type II, light curve alone (pSNII) | 1,628 | 350 (21.5%) | 653 (40.1%) |
| Type II, light curve and galaxy redshift (zSNII) | 357 | 20 (5.6%) | 29 (8.1%) |
| Type II, proven by a spectrum | 64 | 0 | 0 |
| Type Ia, light curve alone (pSNIa) | 624 | 4 (0.6%) | 7 (1.1%) |

**Two instruments agree.** The BOSS spectrographs took all 350 SDSS spectra. DESI observed 225 of them again, finds 220 at the same redshift, and adds 303.

**Not chance.** The median separation is 0.13 arcseconds; none lies between 1 and 3. The 32 shifted lists together give two matches.

**Too far for normal supernovae.** All but 18 have redshifts above 0.5. An explosion there would have to reach magnitude -20.3 or brighter, typically -23.1; common Type II supernovae reach about -17 (arXiv:1403.5755).

**In the centre.** The 653 lie 0.13 arcseconds (median) from the centre of the listed host, here the quasar itself. Type II candidates with a galaxy redshift lie 1.1 away, proven ones 3.4.

**WISE agrees.** Of 145 brighter than W1 = 16.5, 81 have quasar-like colours (W1-W2 above 0.6), against 3 of 118 Type II objects with a known redshift and no quasar spectrum.

**The other 975.** DR16Q, the SDSS quasar catalogue, lists 26 more (679, 41.7%). Another 82 show a galaxy or star, 45 an uncertain spectrum, 822 none.

## Discussion

**What the share means.** It holds for this class only: candidates with a known redshift stand in others, which raises it. 653 is a lower limit: half the class has no spectrum in these releases, and 24% of the WISE-bright ones without a quasar record have quasar-like colours. DESI prefers likely quasars, so its share (517 of 589) does not hold for the rest.

**Limits.** A match does not exclude a supernova: SN 2007ns, a proven Type Ia, lies 0.75 arcseconds from a quasar of the same redshift. We did not reanalyse the light curves.

**Use.** Light-curve sorters trained or tested on this class can drop these 653, or use them as quasars that pass for supernovae. The Open Supernova Catalog lists 642 as Type II.

Spectra of the other 822 would show the full share: broad lines for quasars, narrow ones at low redshift for hosts of supernovae.
