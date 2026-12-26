---
id: five-binaries-with-turning-orbits
name: "Five eclipsing binaries whose oval orbits are turning (Gaia DR3 2005611845916644480, ZTF J200905, J193719, J220228, J193906)"
batch_count: 5
short_description: "ZTF and TESS independently detected the two eclipses of five star pairs drifting closer in time: their orbits turn."
claim: "ZTF and TESS each show, in all five known eclipsing binaries, the second eclipse coming 10 to 23 minutes sooner after the main one with every year since 2018-2019, at rates that agree; Gaia alone shows the same drift in four of them. A wrong period or a delay by a third star would shift both eclipses alike, so the oval orbits themselves are turning (apsidal motion); whether only the two stars turn them or an unseen third one helps is open."
claim_type: measurement
kind: eccentric eclipsing binaries
uat:
  - Eclipsing binary stars
  - Apsidal motion
  - Close binary stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/five-binaries-with-turning-orbits/figure.webp"
  figure_caption: "Top: the two eclipses of Gaia DR3 2005611845916644480 in ZTF red light, 2018 and 2023-24, on one fixed clock. Below: how the time from the main to the second eclipse changed in all five stars. Most error bars are smaller than the symbols."
coords:
  ra_deg: 330.351440
  dec_deg: 54.546100
  epoch_mjd: null
identifiers:
  - "Gaia DR3 2005611845916644480"
  - "Gaia DR4 2005611845916644480"
  - "TIC 353626641"
  - "2MASS J22012434+5432459"
  - "ZTF J220124.34+543246.0"
  - "ZTF J200905.57+361313.8"
  - "Gaia DR4 2059161807412329216"
  - "Gaia DR3 2059161807412329216"
  - "TIC 42253580"
  - "2MASS J20090557+3613138"
  - "ZTF J193719.08+172522.4"
  - "Gaia DR4 4322227663924254848"
  - "Gaia DR3 4322227663924254848"
  - "TIC 95532902"
  - "2MASS J19371909+1725224"
  - "ZTF J220228.46+542411.0"
  - "Gaia DR4 2005594833535797120"
  - "Gaia DR3 2005594833535797120"
  - "TIC 469959285"
  - "2MASS J22022845+5424111"
  - "AllWISE J220228.48+542411.3"
  - "ZTF J193906.01+274047.3"
  - "Gaia DR4 2025193151621249408"
  - "Gaia DR3 2025193151621249408"
  - "TIC 214809256"
  - "2MASS J19390601+2740473"
  - "AllWISE J193905.99+274047.2"
summary_rows:
  - label: Gaia DR3 2005611845916644480
    value: "22.6 ± 0.3 min per year (ZTF), 22.3 ± 0.5 (TESS)"
    dim: "The time from the main to the second eclipse fell from 29.7 to 27.5 hours between 2018 and 2024"
  - label: ZTF J200905.57+361313.8
    value: "11.1 ± 0.4 (ZTF), 10.9 ± 0.5 (TESS)"
    dim: "Gaia alone: 10.3 ± 1.1"
  - label: ZTF J193719.08+172522.4
    value: "13.3 ± 1.0 (ZTF), 13.1 ± 0.8 (TESS)"
    dim: "Gaia alone: 12.2 ± 0.9"
  - label: ZTF J220228.46+542411.0
    value: "11.1 ± 0.4 (ZTF), 11.1 ± 0.6 (TESS)"
    dim: "Gaia caught too few eclipses to tell"
  - label: ZTF J193906.01+274047.3
    value: "10.7 ± 0.4 (ZTF), 10.2 ± 0.3 (TESS)"
    dim: "The brightest, G 13.6: the best one for spectra"
  - label: Cause
    value: "not settled"
    dim: "The two stars themselves turn such orbits; an unseen third star could help"
viewer_data:
  export_pill: "Five eclipsing binaries whose orbits turn"
reproduce:
  command: "python3 findings/code/five-binaries-with-turning-orbits/verify.py"
  files:
    - path: findings/code/five-binaries-with-turning-orbits/verify.py
      label: "Measures every eclipse time again from the photometry, repeats the fits and compares them with this text (standard library, seconds)"
    - path: findings/code/five-binaries-with-turning-orbits/stars.csv
      label: "The five stars: positions, names, brightness, catalogue periods"
    - path: findings/code/five-binaries-with-turning-orbits/eclipse_times.csv
      label: "Shift of both eclipses and the time between them, per ZTF year, TESS sector and for Gaia"
    - path: findings/code/five-binaries-with-turning-orbits/results.csv
      label: "Yearly change per survey, with the tests against a shift of both eclipses together"
    - path: findings/code/five-binaries-with-turning-orbits/eclipse_photometry.csv
      label: "ZTF points near the eclipses and all Gaia points"
    - path: findings/code/five-binaries-with-turning-orbits/tess_eclipses.csv
      label: "Both eclipses in every TESS sector, in 10-minute steps"
    - path: findings/code/five-binaries-with-turning-orbits/shapes.csv
      label: "Periods and eclipse shapes used"
    - path: findings/code/five-binaries-with-turning-orbits/comparison_stars.csv
      label: "The same measurement for ordinary binaries whose eclipses lie half a period apart"
    - path: findings/code/five-binaries-with-turning-orbits/comparison_times.csv
      label: "Their eclipse intervals, year by year"
    - path: findings/code/five-binaries-with-turning-orbits/turning.py
      label: "The measuring functions"
    - path: findings/code/five-binaries-with-turning-orbits/measure.py
      label: "Writes the two tables of results"
    - path: findings/code/five-binaries-with-turning-orbits/tess_photometry.py
      label: "Makes the TESS eclipse table from TESScut images"
    - path: findings/code/five-binaries-with-turning-orbits/make_figure.py
      label: "Draws the figure"
    - path: findings/code/five-binaries-with-turning-orbits/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/five-binaries-with-turning-orbits/README.md
      label: "Data, methods and limits in more detail"
  data_inputs: "ZTF DR23 light curves; TESS full-frame images (TESScut); Gaia DR4 epoch photometry"
credit:
  observed_by: "ZTF; NASA TESS; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data"
  found_by: "Binaries: ZTF catalogue of periodic variables, Gaia DR3, VSX. Drift of the eclipses: Josh Ludan, with AI agents (Claude)"
data:
  survey: "ZTF; TESS; Gaia"
  release: "ZTF DR23 (2018 to 2024); TESS sectors 14 to 84 (2019 to 2024); Gaia DR4 (2014 to 2020)"
  usage_rules: "Public data; credit ZTF, NASA/MAST, AAVSO VSX and ESA/Gaia/DPAC"
known_check:
  date: "2026-12-23"
  sources: ["VSX (VizieR copy)", "VizieR", "SIMBAD", "Gaia DR3", "Gaia DR4", "NASA ADS", "arXiv", "Zenodo", "Transient lists 2000-2026", "Skydex"]
  result: "All five are known eclipsing binaries in VSX. The ZTF catalogue of periodic variables (J/ApJS/249/18) lists four with today's period and Gaia DR3 2005611845916644480 as a suspected variable with half of it; Gaia DR3 lists all but ZTF J220228.46+542411.0 as eclipsing binaries, Gaia DR4 all five. For Gaia DR3 2005611845916644480, VSX gives 8.3544 days, four times the period used here, which Gaia DR4 also finds. None of these lists says that an orbit is oval or turns. None of the five is in the lists of oval or turning orbits J/MNRAS/378/179, J/ApJS/235/41 and J/A+A/619/A85 or in the TESS lists of eclipsing binaries J/ApJS/279/50, J/ApJS/258/16 and J/A+A/652/A120; a search of all VizieR tables at the five positions gave general catalogues only. SIMBAD links one to three catalogue papers to each star. NASA ADS full text: no paper under any of the names. arXiv, Zenodo and the web: nothing under the names. Yearly lists of transients 2000 to 2026: nothing within 60 arcseconds. No Skydex entry has any of the positions. Not covered: closed or unpublished lists. Full log: findings/code/five-binaries-with-turning-orbits/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In each of these five star pairs the two stars hide each other in turn, and the second eclipse follows the main one a little sooner every year. The reason is that their oval orbits slowly turn, like a hula hoop.

## Introduction

In a close pair the stars pull each other slightly out of shape, and this makes an oval orbit turn. The speed tells how matter is packed inside the stars and even tests theories of gravity (arXiv:2103.03140), so every measurable case is useful.

## Methods

We found the five while comparing ZTF light curves of about 4,500 known eclipsing binaries; the search was not complete. For every ZTF year and every TESS sector we measured the times of both eclipses, with one fixed eclipse shape per star. TESS uses the shape and period from ZTF, but its times are its own. As a check, ten ordinary binaries with eclipses half a period apart went through the same ZTF steps: their intervals change by at most 1.9 minutes per year, always within twice the error.

## Results

**ZTF and TESS each see the interval shrink, at the same rate.** Change of the time from the main to the second eclipse, in minutes per year:

| Star (G magnitude, period in days) | ZTF, 2018 to 2024 | TESS, 2019 to 2024 | Gaia alone, 2014 to 2020 |
|---|---|---|---|
| Gaia DR3 2005611845916644480 (16.1, 2.0886) | −22.6 ± 0.3 | −22.3 ± 0.5 | −20.5 ± 1.2 |
| ZTF J200905.57+361313.8 (16.1, 1.8893) | −11.1 ± 0.4 | −10.9 ± 0.5 | −10.3 ± 1.1 |
| ZTF J193719.08+172522.4 (16.8, 1.8372) | −13.3 ± 1.0 | −13.1 ± 0.8 | −12.2 ± 0.9 |
| ZTF J220228.46+542411.0 (17.0, 2.1833) | −11.1 ± 0.4 | −11.1 ± 0.6 | too few visits |
| ZTF J193906.01+274047.3 (13.6, 2.3144) | −10.7 ± 0.4 | −10.2 ± 0.3 | −10.4 ± 1.1 |

In the first star the interval fell from 29.7 to 27.5 hours. Gaia saw too few eclipses of ZTF J220228 to measure a drift.

**Not a wrong period.** A wrong period shifts both eclipses alike and leaves the interval unchanged. Here no single period fits both: the main eclipses repeat 3 to 8 seconds more slowly than the second ones.

**Not a delay by a third star.** If a third star swung the pair back and forth, both eclipses would come early or late together. Within ZTF the interval changed by 56 to 135 minutes, while both eclipses together stray from a steady clock by at most 2 minutes. Only ZTF J193719 strays more (6 in ZTF, 3 in TESS), so a small extra delay is possible there.

**The direction fits.** In all five stars the deeper eclipse is also the shorter one, as expected when it happens near the closest approach. An orbit that turns the way the stars run must then shorten exactly this interval.

## Discussion

The orbits turn; what turns them is open. The two stars alone can do it, but an unseen third star could add to it. ZTF J193906 has a poor position fit in Gaia (RUWE 3.5), which may hint at such a companion.

**Limits.** Six years cover only a small part of a turn, so we give no turning period. One TESS pixel holds several stars; this makes the eclipses shallower but does not move them, and in red ZTF light, which separates the stars, they are 0.35 to 0.63 magnitudes deep. The binaries, their eclipses and periods were known before; none of the catalogues mentions the drift.

The decisive step is spectroscopy of ZTF J193906, the brightest: the speeds of both stars give their masses and the expected turning rate. A clearly faster turn would reveal a third star.
