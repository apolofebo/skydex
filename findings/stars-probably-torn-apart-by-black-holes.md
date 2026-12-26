---
id: stars-probably-torn-apart-by-black-holes
name: "AT 2022czy, a star torn apart by a black hole, flares again as its X-rays go out, and three candidates"
batch_count: 4
short_description: "ATLAS and Catalina independently detected a second flare of AT 2022czy, a star torn apart; three more are candidates"
claim: "ATLAS and the Catalina Sky Survey independently detected a second flare of AT 2022czy, a star torn apart by a black hole in 2022, just as its soft X-rays went out between 12 and 26 May 2024 (NICER, Swift); the same star may have lost gas again. Flares in the centres of three other galaxies are candidates for such events, or outbursts of faint active nuclei: AT 2022jai (ZTF, XMM-Newton), 2MASX J13042654-2027357 (Pan-STARRS, WISE, XMM-Newton) and WISEA J061745.68-581822.6 (WISE, XMM-Newton)."
claim_type: new discovery
kind: tidal disruption event with a second flare, and candidates
uat:
  - Tidal disruption
  - Supermassive black holes
  - X-ray transient sources
  - Galaxy nuclei
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/stars-probably-torn-apart-by-black-holes/figure.webp"
  figure_caption: "Top: AT 2022czy from June 2023 to December 2024. The shaded band is the time between the last strong X-ray detection by NICER and its first empty look. X-rays are shown with the background taken off and divided by the level before. Bottom: the three candidates; visible and infrared brightness divided by the quiet level, galaxy included, and X-ray flux from 0.2 to 2 keV on a logarithmic scale. Bars are 1 standard error, arrows 3-sigma limits."
coords:
  ra_deg: 185.50471
  dec_deg: 16.99556
  epoch_mjd: null
identifiers:
  - "AT 2022czy"
  - "ATLAS22gtw"
  - "PS22bvf"
  - "Gaia22cay"
  - "SDSS J122201.13+165943.9"
  - "Gaia DR4 3946468087621428224"
  - "Gaia DR3 3946468087621428224"
  - "AT 2022jai"
  - "ZTF22aaillsm"
  - "WISEA J092612.35+044952.1"
  - "5XMM J092612.4+044950"
  - "eFEDS J092612.1+044947"
  - "2MASX J13042654-2027357"
  - "6dFGS gJ130426.6-202736"
  - "LEDA 170229"
  - "XMMSL3 J130426.7-202732"
  - "3eRASS J130426.5-202737"
  - "Gaia DR4 3505896355351779200"
  - "Gaia DR3 3505896355351318656"
  - "WISEA J061745.68-581822.6"
  - "XMMSL3 J061745.7-581823"
  - "Gaia DR4 5495031087499905664"
  - "Gaia DR3 5495031087499905664"
summary_rows:
  - label: AT 2022czy
    value: "second flare, May to July 2024"
    dim: "ATLAS and Catalina; ultraviolet 6.3 ± 0.7 times the quiet level"
  - label: Its X-rays
    value: "46.0 ± 1.0 → 0.36 ± 0.15 counts per 1000 s"
    dim: "Swift; NICER dates the end to 12 to 26 May 2024"
  - label: AT 2022jai
    value: "candidate, May 2022"
    dim: "ZTF; soft X-rays 46 times above 2019 (XMM-Newton, eROSITA)"
  - label: 2MASX J13042654-2027357
    value: "candidate, 2012 to 2015"
    dim: "Pan-STARRS, WISE, XMM-Newton; an outburst of a faint active nucleus is at least as likely"
  - label: WISEA J061745.68-581822.6
    value: "candidate, 2022 to 2024"
    dim: "WISE, XMM-Newton"
  - label: Open
    value: "active nucleus or star?"
    dim: "No spectrum of the three candidates during or after the flare"
reproduce:
  command: "python3 findings/code/stars-probably-torn-apart-by-black-holes/verify.py"
  files:
    - path: findings/code/stars-probably-torn-apart-by-black-holes/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/objects.csv
      label: "The four objects: positions, redshifts, what flared, instruments, first reports"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/results.json
      label: "Numbers that verify.py does not recompute"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022czy_visible.csv
      label: "AT 2022czy in ATLAS and Catalina images"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022czy_ultraviolet.csv
      label: "AT 2022czy in Swift ultraviolet images"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022czy_xrays.csv
      label: "AT 2022czy in X-rays: Swift visits and NICER intervals"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022czy_radio.csv
      label: "AT 2022czy at 3 GHz (VLASS)"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022jai_visible.csv
      label: "ZTF light curve of AT 2022jai, nightly means"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022jai_infrared.csv
      label: "AT 2022jai and neighbours in WISE stacks to 2020 and to 2024"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/candidates_xrays.csv
      label: "X-rays of the three candidates: XMM-Newton and eROSITA"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/j1304_panstarrs.csv
      label: "2MASX J13042654-2027357 in single Pan-STARRS images"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/j1304_panstarrs_neighbours.csv
      label: "The same change measured for its neighbours"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/j1304_ztf_r_by_year.csv
      label: "2MASX J13042654-2027357 in ZTF, 2018 to 2025"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/wise.csv
      label: "WISE visits of the last two galaxies and four neighbours"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/atlas_catalina_photometry.py
      label: "From the ATLAS and Catalina images to the brightness of AT 2022czy"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/swift_xrays.py
      label: "Swift X-ray counts per visit"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/swift_ultraviolet.py
      label: "Swift ultraviolet brightness, corrected by stars"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/nicer_download.py
      label: "Fetches the public NICER files"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/nicer_xrays.py
      label: "NICER rates per quiet interval"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022jai_ztf.py
      label: "ZTF flare of AT 2022jai"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/at2022jai_xmm_counts.py
      label: "XMM-Newton counts of AT 2022jai by energy"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/unwise_stacks.py
      label: "WISE stacks at AT 2022jai"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/j1304_panstarrs.py
      label: "Pan-STARRS: galaxy centre and neighbours measured alike"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/wise_epochs.py
      label: "WISE medians per visit"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/erosita_counts.py
      label: "eROSITA counts at the last two galaxies"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/stars-probably-torn-apart-by-black-holes/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "ATLAS and Catalina images (NASA PDS Small Bodies Node, CATCH); Swift and NICER event files and Swift images (HEASARC); VLASS quick-look images (CADC); ZTF light curves, WISE and NEOWISE exposures (IRSA); unWISE stacks; Pan-STARRS DR2 detections (MAST); 5XMM-DR15 and XMMSL3 (ESA, HEASARC); eFEDS and DR2 catalogues and eRASS1 event files (eROSITA-DE); SDSS-V DR20 spectrum"
credit:
  observed_by: "ATLAS; Catalina Sky Survey; Swift; NICER; VLASS; ZTF; XMM-Newton; eROSITA; Pan-STARRS; WISE and NEOWISE; SDSS-V"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images, event files and catalogues"
  found_by: "AT 2022czy (first flare): ATLAS. AT 2022jai (visible flare): ZTF. X-ray sources in the last two galaxies: XMM-Newton slew catalogue. The second flare of AT 2022czy, the loss of its X-rays and the links between the flares of the candidates: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ATLAS; Catalina Sky Survey; Swift; NICER; ZTF; Pan-STARRS; WISE; XMM-Newton; eROSITA"
  release: "5XMM-DR15; XMMSL3; eFEDS, eRASS1 and eROSITA DR2; Pan-STARRS DR2; ZTF public data; NEOWISE to 2024"
  usage_rules: "Public data. Cite ATLAS and the Catalina Sky Survey with the NASA PDS Small Bodies Node, NASA HEASARC for Swift and NICER, ZTF, Pan-STARRS, WISE and NEOWISE, ESA XMM-Newton, the eROSITA-DE consortium, SDSS-V, NRAO and CADC"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "arXiv full texts", "TDECat", "OTTER (copy of 22 December 2026)", "SIMBAD", "VizieR", "Gaia DR4", "supernova lists 2000 to 2026", "Skydex"]
  result: "Known: AT 2022czy as a tidal disruption event (TNS 2022; radio rise in Skydex at-2022czy-radio-brightening) and AT 2022jai as an alert without a class. NASA ADS has three papers and six TNS reports that name AT 2022czy, and one TNS report that names AT 2022jai; no title and none of the texts we read speaks of a second flare. ADS has nothing under the names of the two galaxies. None of the three candidates is in TDECat, OTTER, the flare catalogues of WISE (MIRONG, dust echoes) or the transient lists of eROSITA and of the XMM-Newton slews that we could read. The X-ray sources are listed in 5XMM, XMMSL2, XMMSL3, eFEDS and eROSITA DR2. None of the four is among the 265 variable slew sources of arXiv:2204.04953. Full log: findings/code/stars-probably-torn-apart-by-black-holes/searches.json."
reported_to: "not yet"
---

## Plain-language summary

A star that comes too close to a giant black hole is torn apart, and its gas lights up the centre of a galaxy for months. AT 2022czy, such a case from 2022, flared again in 2024 just as its X-rays went out, perhaps because the same star came back and lost more gas; three other galaxies are candidates.

## Introduction

Few galaxies are known to repeat such a flare: a review lists eleven in visible light (Arcavi & Wevers 2026, arXiv:2609.33809), without AT 2022czy. ATLAS found AT 2022czy on 22 February 2022; it was later classified as a star torn apart (Blanchard et al. 2022, TNS).

## Methods

We measured AT 2022czy in public ATLAS, Catalina, Swift and NICER data. The candidates are XMM-Newton sources, far brighter than eROSITA saw them, in galaxies that also flared in ZTF, Pan-STARRS or WISE data. Neighbours measured the same way stay constant.

## Results

| Object (RA, Dec) | Redshift | Visible, ultraviolet or infrared flare (quiet level = 1, galaxy included) | X-rays, 0.2 to 2 keV (erg/s/cm²) | Status |
|---|---|---|---|---|
| AT 2022czy (185.50471, +16.99556) | 0.109 | May to July 2024: ATLAS 1.35 ± 0.03, Catalina 1.52 ± 0.03, Swift (225 nm) 6.3 ± 0.7 | Swift: 46.0 ± 1.0 → 0.36 ± 0.15 counts per 1000 s | known event, second flare |
| AT 2022jai (141.55134, +4.83106) | 0.187 | May 2022: ZTF green 4.9, red 2.9 | 4.8 × 10⁻¹³ (2 December 2022), 46 times 2019 | candidate |
| 2MASX J13042654−2027357 (196.11075, −20.45999) | 0.053 | 2012 to 2013: Pan-STARRS red 2.3; WISE 4.6 µm 2.7 (January 2014), 2.5 (July 2015) | (1.8 ± 0.6) × 10⁻¹² (20 January 2013), about 70 times 2019 to 2021 | candidate; active nucleus at least as likely |
| WISEA J061745.68−581822.6 (94.44037, −58.30630) | about 0.07, from colours | From October 2022: WISE 4.6 µm 1.4 | (2.1 ± 0.7) × 10⁻¹² (14 August 2023), about 85 times the 2020 limit | candidate |

**AT 2022czy.** The flare rose in late May 2024, peaked in the first half of June and was gone by November, within 0.3 arcsec of the galaxy's centre. NICER saw full-strength X-rays on 12 May and none on 26 May; 19 Swift visits up to March 2025 confirm the loss, by more than 50 times. One VLASS observation, on 1 June, shows a 6.3 mJy radio source, absent in November 2021 (Skydex at-2022czy-radio-brightening). X-rays were also absent during the first flare. AT 2022dbl behaves alike: flares in 2022 and 2024, X-rays seen only between them (arXiv:2412.15326). One star that loses gas at each return is the simplest reading.

**AT 2022jai.** The blue flare rose in about a month and peaked near 11 May 2022. Of the later X-ray flux, 96 % lies below 1 keV. An SDSS spectrum from a year before shows only narrow lines.

**2MASX J13042654−2027357.** The centre was bright from January 2012 to June 2013 at least, by 0.9 mag in red light, without fading; ZTF finds it steady since 2018. eROSITA later saw a weak source there, mostly at 1 to 2 keV: an outburst of a faint active nucleus is at least as likely as a torn star.

**WISEA J061745.68−581822.6.** The infrared rise began ten months before the X-ray detection and still held in March 2024.

## Discussion

**Limits.** In AT 2022czy, a second star, a change in the disc or gas covering the X-ray source is not excluded: AT 2022dsb lost its X-rays as its visible flare began (arXiv:2612.28271). We have no spectrum of the second flare. A faint active nucleus could explain each candidate; eROSITA saw AT 2022jai before its flare. The bright X-rays of the last two rest on 8 and 9 counts, so their rise may be only 9 and 24 times.

**Credit.** The first flare of AT 2022czy and the visible flare of AT 2022jai were public alerts; the XMM-Newton slew catalogue pairs its sources with the last two galaxies. TDECat (arXiv:2506.05476) tabulates Swift data of the second flare. Others followed AT 2022czy with NICER (programme 7646, PI Chakraborty), Swift and XMM-Newton.

**What would settle it:** spectra of the three galaxies (broad lines would mean an active nucleus). For AT 2022czy, X-rays on in July 2026 (XMM-Newton, public in January 2027) but off early in 2027 would mark a third return, due near September 2026.
