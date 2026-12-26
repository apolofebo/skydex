---
id: magnetic-white-dwarfs-that-change-as-they-turn
name: "Ten white dwarfs that change as they turn, led by SDSS J1630+2724, whose hydrogen lines vanish and return, and J0452-0228, a blue-glowing pair"
batch_count: 10
short_description: "SDSS and DESI independently detected the side of a white dwarf where its hydrogen lines fade; nine more change too"
claim: "SDSS and DESI independently detected the side of the magnetic white dwarf SDSS J1630+2724 where its hydrogen lines fade: 50 to 70 Å strong on one side, H-alpha is missing (SDSS) or nearly gone (DESI) on the other, as the star turns once in 14.85 hours. J0452-0228, probably a magnetic white dwarf fed by a red dwarf, pulses every 5.88 hours in ZTF and Gaia, almost only in blue-green light; eight more stars follow, six of them candidates."
claim_type: characterization
kind: white dwarfs whose light or spectrum changes with rotation or orbit
uat:
  - White dwarf stars
  - Magnetic stars
  - Stellar rotation
  - Close binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: ps1
  figure: "findings/assets/magnetic-white-dwarfs-that-change-as-they-turn/figure.webp"
  figure_caption: "Top: the region of H-alpha in SDSS J1630+2724, ordered by date and turn, and the strength of the lines along the turn (shown twice). Second row: the two line patterns of CSO 572; WD J1838-4113 in Gaia and TESS. Below: the blue hump of J0452-0228, and the brightness of the seven pairs along the orbit, in microjansky around the mean: green the colour that pulses, grey its neighbour. J0223+2329 also pulses in i, not drawn."
coords:
  ra_deg: 247.653394
  dec_deg: 27.414302
  epoch_mjd: null
identifiers:
  - "SDSS J163036.79+272451.5"
  - "WDJ163036.79+272451.53"
  - "GALEX J163036.8+272452"
  - "LAMOST J163036.80+272451.5"
  - "Gaia DR4 1304733106575117056"
  - "Gaia DR3 1304733106575117056"
  - "Gaia DR4 3225510887289102976"
  - "Gaia DR4 6259118890581848320"
  - "Gaia DR4 5637481099576026624"
  - "Gaia DR3 5637481099576026624"
  - "Gaia DR4 431738019645116416"
  - "Gaia DR4 1811050274070745856"
  - "ZTF J204426.21+161022.9"
  - "Gaia DR4 101721906654414592"
  - "Gaia DR3 101721906654414592"
  - "Gaia DR4 2167679271424582912"
  - "CSO 572"
  - "SDSS J151542.16+325751.8"
  - "WDJ151542.17+325751.71"
  - "Gaia DR3 1278242882164814208"
  - "WDJ183850.84-411333.59"
  - "Gaia DR4 6722639595190126208"
  - "Gaia DR3 6722639595190126208"
  - "TIC 1697348546"
summary_rows:
  - label: SDSS J1630+2724
    value: "H-alpha 50 to 70 Å, then none"
    dim: "14.8545-hour turn; SDSS 2003, BOSS 2011, SDSS-V 2023; DESI 2022: 10.5 ± 1.9 Å"
  - label: J0452-0228
    value: "one hump of light at 4292 Å"
    dim: "5.8752 hours in ZTF and Gaia; spectrum from SDSS-V; red dwarf companion"
  - label: Six more pairs
    value: "candidates, no spectra"
    dim: "2.24 to 4.16 hours; pulses in one or two colours only, more so than a hot spot alone could give"
  - label: CSO 572
    value: "two different line patterns"
    dim: "BOSS 2011 and DESI 2021; turn of 2.9016 hours known before"
  - label: WD J1838-4113
    value: "38.568 minutes, steady for 11.7 years"
    dim: "Listed in Gaia DR4; TESS finds it in three sectors"
reproduce:
  command: "python3 findings/code/magnetic-white-dwarfs-that-change-as-they-turn/verify.py"
  files:
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/README.md
      label: "What each file is, how the numbers come about, acknowledgements"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/exposures.csv
      label: "Single exposures of SDSS J1630+2724 and CSO 572"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/spectra_j1630.csv
      label: "Spectra of SDSS J1630+2724, 5950 to 7600 Å"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/spectra_cso572.csv
      label: "Spectra of CSO 572, 5900 to 7600 Å"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/spectrum_j0452.csv
      label: "SDSS-V spectrum of J0452-0228"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/pairs.csv
      label: "The seven pairs: positions, distances, periods, swings"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/ztf_points_two_stars.csv
      label: "ZTF measurements of SDSS J1630+2724 and CSO 572"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/ztf_points_pairs.csv
      label: "ZTF measurements of the seven pairs"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/gaia_points.csv
      label: "Gaia DR4 measurements of eight stars"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/tess_j1838_sectors.csv
      label: "WD J1838-4113 in TESS: period found in each sector"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/tess_j1838_folded.csv
      label: "WD J1838-4113 in TESS: the folded wave"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/results.json
      label: "Numbers that verify.py does not recompute"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/build_tables.py
      label: "From the public files to the tables"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/tess_j1838.py
      label: "From the TESS light curves to the two tables"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/verify_tools.py
      label: "Line strengths for the figure"
    - path: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "SDSS, BOSS and SDSS-V spectra (DR17, DR20); DESI DR1 spectra; ZTF light curves (SNAD copy, IRSA); Gaia DR4 epoch photometry; TESS two-minute light curves, sectors 66, 93 and 104 (MAST)"
credit:
  observed_by: "Sloan Digital Sky Survey; Dark Energy Spectroscopic Instrument; Zwicky Transient Facility; ESA Gaia; NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Turn and field of SDSS J1630+2724: Amorim et al. 2023, Jewett et al. 2024, Moss et al. 2025. Turn of CSO 572: VSX; its field: Kilic et al. 2026. Period of WD J1838-4113 and of the seven pairs: Gaia DR4. The changes reported here: Josh Ludan, with AI agents (Claude)"
data:
  survey: "SDSS; DESI; ZTF; Gaia; TESS"
  release: "SDSS DR17 and DR20; DESI DR1; public ZTF light curves; Gaia DR4; TESS sectors 66, 93 and 104"
  usage_rules: "Credit SDSS, DESI (CC BY 4.0), ZTF, ESA/Gaia/DPAC and NASA/TESS/MAST. Acknowledgements are in the README"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "SIMBAD", "VSX and VizieR", "Gaia DR4", "arXiv", "Transient Name Server (stored lists, 2000 to 2026)", "Skydex"]
  result: "SDSS J1630+2724: magnetic (arXiv:2407.04827), turning in 14.86 hours (arXiv:2507.06102); fits to one spectrum each in arXiv:2301.08862 and arXiv:2609.31565; none of them, nor arXiv:2501.05649 on double-faced white dwarfs, reports changing lines. CSO 572: turn in VSX, field in arXiv:2602.07246 and arXiv:2609.31565. WD J1838-4113: period in Gaia DR4 (37.336525 per day); arXiv:2612.07689 on fast massive white dwarfs does not name it, but mentions 49 unnamed variables. Seven pairs: periods in Gaia DR4; VSX has J0915-2747 as VAR with this period, J0223+2329 as an eclipsing star with another period and J2044+1610 as a contact pair with twice the period (from 2020ApJS..249...18C, which also suspects J0000+6418 with this period); none is in PolarCat (arXiv:2505.10337), arXiv:2412.15153 or the DESI lists of cataclysmic variables (arXiv:2607.22836, 2026ApJS..282...26H). SDSS-V observed J0452-0228 as a possible compact binary, so its team may know more. On Skydex, white-dwarfs-opposite-colours lists SDSS J1630+2724 and CSO 572 as comparison stars. NASA ADS, all ten stars by name: nothing on these changes. Full log: findings/code/magnetic-white-dwarfs-that-change-as-they-turn/searches.json."
reported_to: "not yet"
---

## Plain-language summary

White dwarfs are the cores left when stars like the Sun die; many carry strong magnetic fields. The ten here change as they turn: on one the marks of hydrogen vanish and return, and seven probably glow in one or two colours only, where gas from a small red star falls onto them.

## Introduction

A strong magnetic field splits a white dwarf's lines and can make its surface patchy. Seven "double-faced" stars, where hydrogen gives way to helium, are known (Moss et al. 2025, arXiv:2501.05649), and a few magnetic ones change their lines, such as SDSS J0304-0025 (Amorim et al. 2023, arXiv:2301.08862). Where a red dwarf's wind feeds a magnetic white dwarf, the gas glows at a few wavelengths only (cyclotron light); over 30 such pairs are known (Schwope 2025, arXiv:2505.10337).

## Methods

We compared single spectra from SDSS (with BOSS and SDSS-V) and DESI, and searched ZTF, Gaia DR4 and TESS for periods. For the pairs we asked for a pulse more one-coloured than a hot spot alone can give: of 2,211 Gaia variables, 21 pass, 11 of them known magnetic systems and none an ordinary red dwarf.

## Results

| Star (RA, Dec) | What changes | Seen by | Turn or orbit |
|---|---|---|---|
| SDSS J1630+2724 (247.65339, +27.41430) | H-alpha: 50 to 70 Å, then none | SDSS, DESI | 14.8545 h |
| J0452-0228 (73.24206, −2.47589) | light: g ±19%, r ±3% | ZTF, Gaia; SDSS-V spectrum | 5.8752 h |
| J1518-1646 (229.61334, −16.77421) | r ±66%, i ±4% | ZTF, Gaia | 2.6900 h |
| J0915-2747 (138.92344, −27.78461) | g ±34%, r ±2% | ZTF, Gaia | 3.1983 h |
| J0000+6418 (0.03541, +64.30615) | g ±25%, r ±2% | ZTF, Gaia | 4.1597 h |
| J2044+1610 (311.10926, +16.17300) | g ±31%, r ±3% | ZTF, Gaia | 3.6555 h |
| J0223+2329 (35.95641, +23.49613) | g ±25%, i ±7%, r ±1% | ZTF, Gaia | 3.7758 h |
| J2038+4756 (309.71595, +47.93823) | i ±14%, r ±3% | ZTF, Gaia | 2.2395 h |
| CSO 572 (228.92551, +32.96448) | dip at 7083 Å: 9.3 ± 0.7 Å, or none | SDSS, DESI | 2.9016 h |
| WD J1838-4113 (279.71183, −41.22622) | light ±4.8% | Gaia, TESS | 38.568 min |

**SDSS J1630+2724.** Its 14.86-hour turn is known (Moss et al. 2025, arXiv:2507.06102). On 7 July 2011 H-alpha was missing; a night later, through the same fibre, it was 53 to 70 Å strong. ZTF's clock sorts all twelve exposures: strong lines from 0.18 to 0.60 of a turn, none from 0.88 to 0.98. DESI caught them nearly gone (10.5 ± 1.9 Å) at 0.79. Nothing here needs the 2023 exposure, from a field flagged as poor.

**Seven pairs.** Gaia and ZTF each find the seven periods unaided. J0452-0228's spectrum, filed as a quasar, is one broad hump at 4292 Å. As cyclotron light it means 83, 125 or 250 million gauss, depending on the harmonic. The red dwarf seems too small to spill gas, so its wind would feed the glow. J0223+2329 pulses in g and i but not in r, as two humps would.

**CSO 572.** Its turn (VSX) and field, 134 million gauss (Kilic et al. 2026, arXiv:2602.07246), are known. In BOSS, DESI's dip at 7083 Å is absent and dips near 6800 and 7400 Å shift by about 40 Å in 49 minutes.

**WD J1838-4113.** Gaia DR4 lists the period; TESS finds it in three sectors, in step over 11.7 years.

## Discussion

**Why lines vanish.** Published fits of SDSS J1630+2724 give 35 million gauss (Amorim et al. 2023; Jewett et al. 2024, arXiv:2407.04827) and, from DESI's spectrum, 47 (Moss et al. 2026, arXiv:2609.31565). A stronger field on the dark side, where a weak dip at 7455 Å stays, may smear the lines out; helium is another possibility.

**Limits.** Six nights sample SDSS J1630+2724; no turn was followed through. The single colour of the pairs rests on ZTF, with weaker support from Gaia's colours. The six without a spectrum are candidates: polarization confirmed at least four of nine similar suspects (Hakala et al. 2026, arXiv:2608.25439). J1518-1646 may be an ordinary polar; J0000+6418, the weakest, could be a hot spot plus a 2 percent star spot. WD J1838-4113 has no spectrum: rotation fits best, any field is unknown.

**What would settle it:** polarized spectra through one 14.85-hour turn, and one of each candidate.
