---
id: nine-white-dwarfs-moving-companion-lines
name: "Nine white dwarfs whose small, heated companions show moving emission lines"
batch_count: 9
short_description: "ZTF and SDSS or DESI independently detected the baked companions of nine white dwarfs, in light and in speed."
claim: "ZTF sees nine white dwarfs brighten once every 2.4 to 11.4 hours. SDSS (65 spectra) or DESI (12) independently shows why: the glow of a heated companion swings by 90 to 200 km/s either way, in step with ZTF's clock. SDSS alone shows the motion in seven stars, DESI alone in two. The periods were known or suspected, and seven stars were listed as pairs; we found no earlier report of these orbits."
claim_type: measurement
kind: white dwarfs with heated close companions
uat:
  - White dwarf stars
  - Close binary stars
  - Spectroscopic binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: "findings/assets/nine-white-dwarfs-moving-companion-lines/figure.webp"
  figure_caption: "Top: three of the nine stars, each seen in two ways. Left, ZTF's brightness (red light); right, speeds of the companion's line in single SDSS (circles) and DESI (diamonds) spectra, filled for hydrogen and open for calcium. At 0 the heated side faces us. Bottom: the half swings of all nine, with bars of 30 km/s."
coords:
  ra_deg: 104.497985
  dec_deg: -5.081757
  epoch_mjd: null
identifiers:
  - "MGAB-V1222"
  - "WDJ065759.51-050454.23"
  - "2MASS J06575948-0504545"
  - "TIC 32846072"
  - "Gaia DR4 3101596034218137728"
  - "Gaia DR3 3101596034218137728"
  - "WDJ052821.12-072254.87"
  - "TIC 710304270"
  - "Gaia DR4 3016593267011757952"
  - "Gaia DR3 3016593267011757952"
  - "GALEX J161003.8+561350"
  - "WDJ161003.84+561351.20"
  - "TIC 1201166062"
  - "Gaia DR4 1621878538298121984"
  - "Gaia DR3 1621878538298121984"
  - "HE 1346-0632"
  - "WDJ134848.36-064720.90"
  - "GALEX J134848.3-064720"
  - "CSS_J134848.3-064721"
  - "2MASS J13484835-0647208"
  - "EPIC 212756842"
  - "TIC 187311138"
  - "Gaia DR4 3620040196483894400"
  - "Gaia DR3 3620040196483894400"
  - "UVEX J202659.21+411644.1"
  - "WDJ202659.18+411643.87"
  - "SDSS J202659.19+411643.9"
  - "TIC 15131739"
  - "Gaia DR4 2067689237315646848"
  - "Gaia DR3 2067689237315646848"
  - "CSS_J050943.9+020650"
  - "WDJ050943.91+020651.11"
  - "GALEX J050943.9+020651"
  - "2MASS J05094389+0206506"
  - "TIC 455072135"
  - "Gaia DR4 3234830931961892224"
  - "Gaia DR3 3234830931961892224"
  - "BMAM-V446"
  - "GALEX J181824.3+465721"
  - "WDJ181824.35+465721.46"
  - "TIC 1551006932"
  - "Gaia DR4 2121629147470776704"
  - "Gaia DR3 2121629147470776704"
  - "GALEX J214454.8-040918"
  - "WDJ214454.89-040918.07"
  - "SDSS J214454.89-040918.2"
  - "2MASS J21445491-0409180"
  - "TIC 269427296"
  - "Gaia DR4 2672992211134257152"
  - "Gaia DR3 2672992211134257152"
  - "CSS_J093441.7-025143"
  - "WDJ093441.60-025141.73"
  - "SDSS J093441.60-025141.7"
  - "TIC 841921867"
  - "Gaia DR4 3825733494618293248"
  - "Gaia DR3 3825733494618293248"
summary_rows:
  - label: ZTF
    value: "nine steady brightness waves, 2.4 to 11.4 hours"
    dim: "2018 to 2025; they set the clock, good to 0.025 laps or better for every spectrum"
  - label: SDSS
    value: "65 spectra; alone it shows the motion in seven stars"
    dim: "2021 to 2024, Apache Point and Las Campanas"
  - label: DESI
    value: "12 spectra; alone it shows the motion in two stars"
    dim: "J1610+5613 and J2144-0409; it also confirms one speed each in HE 1346-0632 and BMAM-V446"
  - label: Half swings
    value: "90 to 200 km/s"
    dim: "Single values are good to about 30 km/s; J0528-0722's hydrogen (205) only to 50"
  - label: Companions
    value: "0.06 to 0.26 and 0.1 to 0.5 suns in two stars"
    dim: "MGAB-V1222, J1610+5613; 95 per cent ranges if the white dwarf has 0.3 to 0.6 suns (assumed)"
viewer_data:
  export_pill: "Nine heated companions, seen in light by ZTF and in speed by SDSS or DESI"
reproduce:
  command: "python3 findings/code/nine-white-dwarfs-moving-companion-lines/verify.py"
  files:
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/verify.py
      label: "Recomputes the quoted numbers and compares them with the text (standard library, seconds)"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/stars.csv
      label: "The nine stars and one control: positions, clocks, swings, credits"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/exposures.csv
      label: "Line speeds and strengths in every single spectrum"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/calcium.csv
      label: "The spectra around the three calcium lines"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/light_curves.csv
      label: "ZTF brightness in twelve steps of the lap"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/planted.csv
      label: "Lines planted at rest and moving, and how clearly each looked like motion"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/control_pb6914.csv
      label: "Six speeds of PB 6914 beside the published ones"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/nine-white-dwarfs-moving-companion-lines/README.md
      label: "Data, method, limits, stars left out and acknowledgements"
  data_inputs: "SDSS DR20 and DESI DR1 spectra; ZTF light curves (IRSA); Gaia DR4"
credit:
  observed_by: "Sloan Digital Sky Survey; Dark Energy Spectroscopic Instrument; Zwicky Transient Facility; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Periods and pairs: Gaia DR3 (2022), VSX, Chen et al. 2020, Swan et al. 2026, Koester et al. 2009, Rebassa-Mansergas et al. 2013 and 2025, star by star in the table; periods of six stars also in Jestin et al. 2026 or the data of Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess (@joce). Moving lines and orbits: Josh Ludan, with AI agents (Claude)"
data:
  survey: "SDSS; DESI; ZTF; Gaia"
  release: "SDSS DR20; DESI DR1; public ZTF data releases to October 2025; Gaia DR4"
  usage_rules: "Credit SDSS, DESI (CC BY 4.0), ZTF, IRSA and ESA/Gaia/DPAC. Acknowledgements are in the README"
known_check:
  date: "2026-12-23"
  sources: ["VizieR (by position; catalogues in the log)", "VSX (VizieR copy)", "arXiv 2609.04314, 2407.13525, 2509.02906 (full text and tables)", "arXiv and Zenodo (exact names)", "Skydex (by position)"]
  result: "Periods: Gaia DR3 (VizieR I/358, table of short-period variables: J0528-0722, J2026+4116, J0509+0206, BMAM-V446, J0934-0251, all equal to ours), VSX (seven stars; twice our value for HE 1346-0632 and J0509+0206, a one-day alias for J0934-0251), 2020ApJS..249...18C (table of suspected variables: J1610+5613, HE 1346-0632, MGAB-V1222 and BMAM-V446 with our periods, J0509+0206 with another), 2026A&A...712A.243J (J0509+0206, BMAM-V446) and arXiv 2609.04314 (HE 1346-0632, BMAM-V446, J2144-0409). Pairs: 2009A&A...505..441K (HE 1346-0632), arXiv 2007.15389 (J2026+4116: white dwarf spectrum, companion of about type M5 from photometry), 2013MNRAS.433.3398R (J0934-0251, by colour), 2025A&A...699A.153R (HE 1346-0632, J2026+4116, J0509+0206, J2144-0409), arXiv 2404.02201 (Steen et al. 2024: BMAM-V446 as a likely binary, 3.736 hours from ZTF), arXiv 2609.04314 (J1610+5613, HE 1346-0632, BMAM-V446, J2144-0409). VSX types MGAB-V1222 and BMAM-V446 as reflection variables. Gaia DR3 also classes J0934-0251 as an eclipsing binary with an ellipsoidal model at twice our period; the speeds speak against it (README). Five stars are rows in the data of Skydex white-dwarf-periodic-candidates-gaia-dr4-ztf-tess, and J0934-0251 in its follow-up. arXiv 2601.00439 shows the ZTF curve of J0509+0206 as an example of a smooth variation without eclipses. We found no earlier report of a moving companion line or an orbit for any of the nine. NASA ADS full text (23 December 2026): no earlier report of this result under any of their names. SIMBAD did not answer. Full log: findings/code/nine-white-dwarfs-moving-companion-lines/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Nine white dwarfs were known or suspected to brighten once every few hours (credits in the table). Public spectra now show why: a small companion, baked on its near side, glows, and the glow races towards us and away again once per lap.

## Introduction

Such pairs are survivors: the white dwarf was once a giant that swallowed its companion, which spiralled into a tight orbit. Brightness gives the length of the lap; only moving lines show the orbit itself. Seven of the nine were listed as pairs and MGAB-V1222 as a reflection variable; J0528-0722 had only its period. A sister entry treats four more such stars.

## Methods

ZTF gives each star a clock. We placed 77 single spectra on it, 65 from SDSS and 12 from DESI, and measured hydrogen and calcium separately. As a test, we planted 300 lines at rest and 300 moving ones in each star's spectra. The control J1611+4017 gives 225 km/s in calcium against the published 230 ± 7 (Myung 2026, doi 10.5281/zenodo.24720702), but only 173 ± 15 in hydrogen; six speeds of PB 6914 match Ren et al. (2018, MNRAS 477, 4641) within 12 km/s.

## Results

**Light and speed keep the same time.** The glow recedes before maximum light and approaches afterwards, as a heated near side must. No planted line at rest imitated a star's own signal. SDSS alone shows the motion in seven stars, DESI alone in two; DESI also confirms one speed each in HE 1346-0632 and BMAM-V446. A random clock for each observing run fits as well in about 2 per cent of tries or fewer, for J0528-0722 (three nights only) in 6 per cent; among all 25 stars tested, less than one such match is expected.

**It fades on the dark side.** Where it can be measured (five stars), hydrogen drops to a third or less of its strength near maximum light.

| Star | One lap (hours) | Spectra, SDSS / DESI | Hydrogen (km/s) | Calcium (km/s) | Known before |
|---|---|---|---|---|---|
| MGAB-V1222 | 3.121 | 11 / 0 | 198 | 185 | reflection variable and period: VSX |
| J0528-0722 | 2.446 | 11 / 0 | 205 | 195 | period: Gaia DR3 (2022), VSX |
| J1610+5613 | 8.477 | 8 / 6 | 90 | – | pair: Swan et al. 2026; period suspected: Chen et al. 2020 |
| HE 1346-0632 | 5.056 | 10 / 1 | 132 | 100 | pair: Koester et al. 2009; period: Chen et al. 2020 (suspected), Swan et al. 2026 |
| J2026+4116 | 6.139 | 10 / 0 | – | 185 | pair: Rebassa-Mansergas et al. 2025; period: Gaia DR3 (2022), VSX |
| J0509+0206 | 11.380 | 5 / 0 | 144 | – | pair: Rebassa-Mansergas et al. 2025; period: Gaia DR3 (2022) |
| BMAM-V446 | 3.734 | 2 / 1 | 183 | 185 | pair: Steen et al. 2024, Swan et al. 2026; reflection variable: VSX; period: VSX, Gaia DR3 (2022) |
| J2144-0409 | 7.276 | 0 / 3 | 173 | – | pair: Rebassa-Mansergas et al. 2025; period: Swan et al. 2026 |
| J0934-0251 | 5.225 | 8 / 1 | 160 | 180 | pair, by colour: Rebassa-Mansergas et al. 2013; period: Gaia DR3 (2022) |

Speeds are half swings. Hydrogen and calcium differ by up to 32 km/s, so we trust each to about 30 km/s, J0528-0722's hydrogen to 50. A dash: line too weak or, in J2026+4116, hidden by a nebula.

## Discussion

- **Masses.** In two stars the white dwarf's own lines swing the opposite way: by 69 ± 20 km/s in MGAB-V1222 and 60 ± 18 in J1610+5613. The companion's mass is the white dwarf's times the ratio of the two speeds, whatever the orbit's tilt. With an assumed 0.3 to 0.6 suns for the white dwarf, the companions have 0.06 to 0.26 and 0.1 to 0.5 suns (95 per cent). The border between star and brown dwarf is near 0.075, so the first can be either.
- **Partial view.** In MGAB-V1222, J0528-0722 and J2026+4116 the glow is clear only on the bright half of the lap, J0934-0251's receding half is hardly covered, and BMAM-V446 was caught at two points only: there the full swing rests on a round orbit.
- **Left out.** Of 25 stars with a moving line, 23 passed the test; 14 of them are not listed: in four a motion was already reported, in ten a doubt remains (README).

An infrared spectrum of MGAB-V1222, taken while the dark side faces us, would show whether its companion is a star or a brown dwarf.
