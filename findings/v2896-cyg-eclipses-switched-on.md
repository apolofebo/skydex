---
id: v2896-cyg-eclipses-switched-on
name: "V2896 Cygni (HD 227877), a known hot binary whose eclipses appeared after 1953"
short_description: "Old Harvard plates show no eclipses of this hot star pair before 1954; they are clear in the 1980s and fading now."
claim: "Harvard plates show no eclipses of the 1.7066-day eclipsing binary V2896 Cyg (HD 227877) in 1890-1953: on 16 plates of 1896-1952 taken at mid-eclipse the image-level depth is -0.02 ± 0.02 mag, where today's eclipses would give 0.30 mag, while known eclipsing binaries on the same plate series (V1171 Cyg, KR Cyg, V388 Cyg) are recovered. Plates of 1979-1989 show eclipses of 0.25 ± 0.05 mag, and TESS shows both eclipses getting shallower from 2019 to 2024 (main eclipse 0.30 to 0.26 mag). The eclipses began between 1954 and the 1980s; a changing orbital tilt is a candidate explanation, not shown."
claim_type: measurement
kind: eclipsing binary whose eclipses appeared
uat:
  - Eclipsing binary stars
  - Beta Cephei variable stars
  - Photographic photometry
moving: false
discoverer: "Kirill (@KMozhaev)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 120
  survey: auto
  figure: "findings/assets/v2896-cyg-eclipses-switched-on/figure.webp"
  figure_caption: "Top: Harvard plates folded on today's period, 1896-1953 (no dip) and 1979-1989 (dips). Bottom: main-eclipse depth by year, plates and TESS."
coords:
  ra_deg: 302.09613
  dec_deg: 35.45930
  epoch_mjd: null
identifiers:
  - "V2896 Cyg"
  - "HD 227877"
  - "BD+35 3983"
  - "TYC 2679-233-1"
  - "GSC 02679-00233"
  - "TIC 91111448"
  - "Gaia DR3 2059027048518487040"
  - "Gaia DR4 2059027048526862208"
  - "NSVS 8464599"
  - "NSVS 8483996"
  - "ALS 14832"
  - "WDS J20084+3528A"
summary_rows:
  - label: No eclipse seen
    value: "1890-1953"
    dim: "16 Harvard plates at mid-eclipse: -0.02 ± 0.02 mag (today's eclipse: 0.30). Any period or clock near today's: at most 0.04 mag"
  - label: Plates work
    value: "known eclipses recovered"
    dim: "V1171 Cyg, KR Cyg and V388 Cyg on the same plate series, 1890-1953: 54% to 96% of their depth"
  - label: Eclipses present
    value: "0.25 ± 0.05 mag in 1979-1989"
    dim: "Harvard plates, mostly one series (Damon). 1970-1978: 0.12 ± 0.05, weak. NSVS saw both eclipses in 1999"
  - label: TESS
    value: "0.30 mag (2019) to 0.26 mag (2024)"
    dim: "Main eclipse; the second one 0.20 to 0.18. Absolute depths depend on the extraction; the fall does not"
  - label: Cause
    value: "not settled"
    dim: "Perhaps a tipping orbit (an unseen third star); a change of extra light is not excluded"
viewer_data:
  export_pill: "V2896 Cygni: eclipses that appeared after 1953"
  plot:
    mode: timeseries
    title: "Depth of the main eclipse since 1890"
    x_label: "Year"
    y_label: "Depth (mag, bars: 1 standard error)"
    x_min: 1885
    x_max: 2030
    y_min: -0.12
    y_max: 0.45
    legend_pos: top-left
    series:
      - label: "Harvard plates"
        color: "#257de0"
        style: points
        points: [[1933.8, -0.024, 0.018], [1963.1, -0.040, 0.037], [1984.4, 0.252, 0.049]]
      - label: "Harvard plates, 1970s (weak)"
        color: "#e4572e"
        style: points
        points: [[1974.2, 0.121, 0.050]]
      - label: "TESS, main eclipse"
        color: "#191919"
        style: points
        points: [[2019.58, 0.302], [2019.66, 0.294], [2021.60, 0.286], [2022.55, 0.268], [2022.63, 0.275], [2024.12, 0.256], [2024.58, 0.255], [2024.64, 0.255]]
      - label: "TESS, second eclipse"
        color: "#8a8a8a"
        style: points
        points: [[2019.58, 0.204], [2019.66, 0.199], [2021.60, 0.195], [2022.55, 0.182], [2022.63, 0.187], [2024.12, 0.176], [2024.58, 0.175], [2024.64, 0.176]]
reproduce:
  command: "python3 findings/code/v2896-cyg-eclipses-switched-on/check.py"
  files:
    - path: findings/code/v2896-cyg-eclipses-switched-on/check.py
      label: "Recomputes the plate depths per era, the control comparison and the TESS trend from the tables here (standard library)"
    - path: findings/code/v2896-cyg-eclipses-switched-on/figure.py
      label: "Rebuilds the figure (needs matplotlib and Pillow)"
    - path: findings/code/v2896-cyg-eclipses-switched-on/plates.csv
      label: "86 Harvard plates, 1896-1988: dates, phases on two clocks, image-level depth in two apertures, DASCH catalogue value"
    - path: findings/code/v2896-cyg-eclipses-switched-on/controls.csv
      label: "Same-plate control binaries (V1171 Cyg, V388 Cyg, KR Cyg), 1890-1953: measured and known depths"
    - path: findings/code/v2896-cyg-eclipses-switched-on/tess_depths.csv
      label: "Depth of both eclipses in eight TESS sectors, three apertures"
    - path: findings/code/v2896-cyg-eclipses-switched-on/tess_template.csv
      label: "Today's eclipse shape from TESS, used to predict the depth at each plate's phase"
  data_inputs: "DASCH DR7 plate cutouts and light curves (StarGlass API); TESS full-frame images, sectors 14, 15, 41, 54, 55, 75, 81, 82 (TESScut), TESS SPOC and QLP light curves; Gaia DR3 and DR4 positions and magnitudes for comparison stars and the 6-arcsec neighbour."
credit:
  observed_by: "Harvard College Observatory (DASCH); NASA TESS; ESA Gaia"
  measured_by: "Kirill (@KMozhaev), with AI agents, from public data"
  found_by: "Eclipsing binary: first published minima by F. Agerer (Hübscher, IBVS 6157, 2016) and independent identification by David Conner (VSX, 2016). β Cep pulsation: Eze & Handler (2024, ApJS 272, 25). Eclipses absent before 1954: Kirill (@KMozhaev), with AI agents: Anthropic Claude ran the plate measurements, two blind re-measurements and the write-up; OpenAI GPT ran independent prior-report searches and a red-team check."
data:
  survey: "Harvard Plate Stacks, Center for Astrophysics | Harvard & Smithsonian; DASCH (Grindlay et al. 2012). NASA TESS. ESA Gaia."
  release: "DASCH DR7; TESS sectors 14-82; Gaia DR3, DR4"
  usage_rules: "Derived measurements only; plate scans remain with DASCH. Credit ESA/Gaia/DPAC."
known_check:
  date: "2026-12-24"
  sources:
    - "NASA ADS full text: V2896 Cyg, HD 227877, HD227877, BD+35 3983, TYC 2679-233 and 2679-0233, TIC 91111448, Gaia DR3 ID (8 hits, all read or checked)"
    - "IBVS (6157), BAV Journal 63, BAA VSSC 191 and the BAA photometry database, VSNET, AAVSO forums, David Conner's discovery page, the VSX record and its revision history"
    - "Eze & Handler 2024 (arXiv:2403.12281), Thomson-Paressant et al. 2026 HERMES table, IJspeert et al. 2021 and Chen et al. 2022 TESS catalogues, Costado et al. 2017"
    - "arXiv 2024-2026 (names, eclipse-depth change, emerging eclipses, nodal precession, DASCH); Zenodo (all aliases, plus the tables of six changing-eclipse studies)"
    - "GitHub plain-word code search for all aliases, TIC and Gaia IDs and decimal coordinates; full-tree scans of snapss-dev/discoveries, ShrishPremkrishna/harvard-plate-eruptions, StartupBros-com/archive-finds"
    - "Skydex findings, follow-ups and pull requests (open and closed)"
  result: "Known eclipsing binary with a β Cep pulsator. First published minima: F. Agerer (Hübscher, IBVS 6157, 2016, as TYC 2679-0233). David Conner identified it independently and submitted it to VSX in February 2016; his page shows NSVS points in both eclipses in 1999. Later minima: BAA VSSC 191 (2022), BAV Journal 63 (2022). Eze & Handler (2024) give P = 1.70664 d and a 13.2 c/d pulsation and state that eclipse timings and O-C diagrams were not computed; they report no eclipse history. Josh Ludan's Skydex entries report the same kind of change for other stars (V1032 Mon, V0654 Cas, NSVS 1908490, HD 319866, QX Cas); none covers this star. Other papers naming the star (Daflon et al. 2001, abundances; Van Buren et al. 1995, bow shocks; Chen et al. 2022, TESS pulsator list) do not discuss its eclipses. GitHub gives only two catalogue rows (CALNet training list, an old Cygnus star list). No report of eclipses absent before 1954, of their onset, or of a depth change for this star was found. Gaps: unindexed mail lists and figures, and unpublished work."
reported_to: "not yet"
---

## Plain-language summary

V2896 Cygni is a pair of hot, young stars. Today one star passes in front of the other every 1.7 days, and the pair dims by about a quarter. On old Harvard glass plates from 1890 to 1953 these dips are missing. By the 1980s they are there, and since 2019 they are getting smaller again. The orbit may be slowly tipping, but that is not shown yet.

## Introduction

When the orbit of a close pair tips, its eclipses can start and stop, as in V907 Sco (Zasche et al. 2023, arXiv:2302.04613) and HS Hya (Davenport et al. 2021, AJ 162, 189). Josh Ludan has reported such changes on Skydex for [V1032 Mon](https://skydex.org/v1032-mon-eclipses-switched-on), [V0654 Cas](https://skydex.org/v0654-cas-eclipses-switched-on) and [NSVS 1908490](https://skydex.org/nsvs-1908490-eclipses-switched-on). V2896 Cyg (B-type, V ≈ 9.2) was found to eclipse in 2016 (IBVS 6157; D. Conner, VSX); Eze & Handler (2024) found β Cep pulsations in it.

## Methods

We measured the star directly on [DASCH](https://dasch.cfa.harvard.edu/dr7/) DR7 plate cutouts against nearby comparison stars, with zero points from the same series' plates taken away from eclipse. Plates were predicted to be in eclipse from today's TESS period and shape. The same code, run blind on three known eclipsing binaries 2.7-6° away on the same plate series, recovers 54%, 90% and 96% of their depths. A search of the DASCH catalogue photometry over all phases, periods within ±95 s of today's and smooth period drifts found no eclipse deeper than 0.04 mag in 1890-1953. TESS depths come from our own aperture photometry of TESScut pixels in eight sectors.

## Results

| Years | Data | Main-eclipse depth (mag) |
|---|---|---|
| 1896-1953 | Harvard plates, 16 at mid-eclipse | -0.02 ± 0.02 |
| 1954-1969 | Harvard plates, 5 | -0.04 ± 0.04 |
| 1970-1978 | Harvard plates, 9 | 0.12 ± 0.05 (weak) |
| 1979-1989 | Harvard plates, 9 | 0.25 ± 0.05 |
| 2019 | TESS | 0.30 |
| 2024 | TESS | 0.26 |

**Before 1954 there are no eclipses** like today's. Even with the worst control recovery (54%), today's eclipse would show as 0.16 mag on the plates, ten standard errors above the measurement. **In the 1980s the eclipses are clear**, at today's period, with minima about an hour earlier than the TESS clock predicts. **TESS sees both eclipses shrink** by about 0.009 mag a year from 2019 to 2024; two other extractions (SPOC and QLP) show the same fall.

## Discussion

The start is loose: plates are few in 1954-1969, and the 1970s signal depends on the clock used. The 1980s plates come almost all from one series. A star 6″ away (G = 11.05) merges with V2896 Cyg on the plates, but it gives only about 15% of the light and cannot hide a 0.3 mag eclipse. A slowly tipping orbit, driven by an unseen third star, could explain both the onset and the present fading; Gaia shows a poor single-star fit (RUWE 3.0) and a faint source 0.42″ away (G = 13.9), but no companion orbit is detected. A growing share of extra light could also make the TESS eclipses shallower, since both eclipses lose about the same fraction. Tests: shrinking eclipse duration in TESS, timing and radial-velocity changes, and European plates of 1954-1999.
