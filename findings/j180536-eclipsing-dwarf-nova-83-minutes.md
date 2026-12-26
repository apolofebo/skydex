---
id: j180536-eclipsing-dwarf-nova-83-minutes
name: "J180536.45+620510.5: a faint blue star that is an eclipsing dwarf nova with an 83-minute orbit"
short_description: "TESS and ATLAS independently caught a faint star's 2024 outburst; TESS shows it eclipsed every 83 minutes"
claim: "TESS recorded a faint blue star flaring up by about 6 magnitudes in February 2024; ATLAS independently saw it fading, clearly on 15 February and weakly on two later nights. In TESS alone, the star is eclipsed every 83.344 ± 0.007 minutes: a dwarf nova, in which a white dwarf feeds from a small companion that passes in front of it. The rare WZ Sge type is likely, not certain, and no spectrum exists."
claim_type: new discovery
kind: eclipsing dwarf nova
uat:
  - Dwarf novae
  - WZ Sagittae stars
  - Eclipsing binary stars
  - White dwarf stars
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 45
  survey: legacy
  figure: "findings/assets/j180536-eclipsing-dwarf-nova-83-minutes/figure.webp"
  figure_caption: "Top: the outburst in TESS (three-hour medians) and ATLAS (nightly means, scaled for a blue disc). Inset: the star years before, contrast raised (Legacy Surveys, CC BY 4.0). Bottom: TESS light folded on the 83.344-minute orbit. At first the eclipse sits in the trough between two humps; in the last week it stands alone. Grey: the range of 24 empty places measured the same way. Bars: 1 standard error."
coords:
  ra_deg: 271.40189
  dec_deg: 62.08626
  epoch_mjd: null
identifiers:
  - "LS DR9 J180536.45+620510.5"
  - "Legacy Surveys DR9 ls_id 9907740125170261"
summary_rows:
  - label: Orbit
    value: "83.344 ± 0.007 minutes (0.057878 d)"
    dim: "From eclipses in TESS, 4 to 26 February 2024"
  - label: Outburst
    value: "about 6 magnitudes"
    dim: "Peak near magnitude 17 on 4 February 2024 (TESS); ATLAS on 15, 19 and 23 February"
  - label: Eclipse
    value: "about 6 minutes wide"
    dim: "Late in the outburst it takes away more than half of the light that is left"
  - label: Companion
    value: "perhaps 5 to 10% of the white dwarf's mass"
    dim: "Estimate from a tentative second rhythm of 84.95 minutes"
  - label: Distance
    value: "roughly 1 to 2.5 kiloparsecs"
    dim: "Estimate from the usual brightness of such outbursts"
reproduce:
  command: "python3 findings/code/j180536-eclipsing-dwarf-nova-83-minutes/verify.py"
  files:
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/README.md
      label: "Data, method, tests and limits in more detail"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/tess_s75.csv
      label: "Light of the star in every TESS image of Sector 75"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/tess_3h.csv
      label: "The same, three-hour medians"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/folded.csv
      label: "Light through the orbit, early and late, with empty places"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/control_places.csv
      label: "The same dip measured at 10 nearby stars and 24 empty places"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/atlas.csv
      label: "ATLAS brightness, image by image"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/atlas_nights.csv
      label: "ATLAS brightness on 826 nights, 2017 to 2026"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/tess_photometry.py
      label: "How the TESS light curve was measured"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/atlas_photometry.py
      label: "How the ATLAS images were measured"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, Sectors 74, 75 and 76 (MAST TESScut); ATLAS images from Haleakala and Mauna Loa (NASA PDS Small Bodies Node, CATCH); Legacy Surveys DR9; Gaia DR3 and DR4; Pan-STARRS1 (brightness scale of the nightly ATLAS table)"
credit:
  observed_by: "NASA TESS; ATLAS (University of Hawaii); DESI Legacy Imaging Surveys; ESA Gaia"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images; quiet magnitudes: Legacy Surveys DR9"
  found_by: "Josh Ludan, with AI agents (Claude), in a search of TESS images for new sources"
data:
  survey: "TESS; ATLAS; Legacy Surveys; Gaia"
  release: "TESS Sectors 74 to 76; ATLAS images in the NASA PDS, 2017 to 2026; Legacy Surveys DR9; Gaia DR4"
  usage_rules: "Public data. Credit NASA/MIT/TESS and MAST, ATLAS and the NASA PDS Small Bodies Node, ESA/Gaia/DPAC, Pan-STARRS1, and Legacy Surveys / D. Lang (Perimeter Institute) for the picture (CC BY 4.0)"
known_check:
  date: "2026-12-23"
  sources: ["SIMBAD", "VSX (VizieR copy)", "VizieR", "NED", "Gaia DR4", "ALeRCE", "arXiv", "Zenodo", "Skydex"]
  result: "The star stands in the Legacy Surveys as a faint blue point; we found no earlier report of an outburst or of eclipses. SIMBAD has no object within 3 arcminutes. Nothing at its place in VSX, Ritter and Kolb, Downes, GCVS, the ZTF periodic variables (J/ApJS/249/18), the ASAS-SN variable stars (II/366), the ATLAS and CRTS variable lists, ALeRCE, Gaia Alerts, the ASAS-SN transient list, stored Transient Name Server lists, vsnet-alert subject lines (2023 to 2026) or Skydex. It is not in Gaia DR3 or DR4, and Gaia DR4 has no eclipsing binary within 2 arcminutes. arXiv and Zenodo: no hit for its name or position. NED has nothing within 5 arcseconds; a search of all tables in the VizieR copy finds only a Legacy Surveys list at its place. The TESS period catalogue of cataclysmic variables (arXiv:2603.03539) uses only 2-minute and 20-second targets, and this star was never one. NASA ADS full text (23 December 2026): no earlier report of this result under any of its names. Full log: findings/code/j180536-eclipsing-dwarf-nova-83-minutes/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Until now this star was only a faint blue dot in the catalogue of the Legacy Surveys (Dey et al. 2019, AJ 157, 168). In February 2024 it became some 200 times brighter, and TESS shows what it is: a white dwarf feeding from a small companion that passes in front of it every 83 minutes.

## Introduction

In a dwarf nova, gas gathers in a disc around the white dwarf until the disc flares up; in WZ Sge stars this happens only once in years or decades. Eclipses let astronomers weigh both stars, but Kato (2015, arXiv:1507.07659) counted just four eclipsing systems among nearly 100 WZ Sge stars, and we found few since (such as arXiv:2502.07447).

## Methods

We measured the star in the 200-second images of Sector 75, minus the quiet days before the outburst, and did the same at 24 empty places and 10 nearby stars. We also measured public ATLAS images from 826 nights since 2017.

## Results

**Two telescopes saw the outburst.** TESS caught the rise, the peak near magnitude 17 on 4 February and the slow fading. ATLAS independently shows the star at magnitude 19.3 on 15 February, 0.4 ± 0.4 arcseconds from its catalogued place, weakly on 19 and 23 February, and not at all on 2 March.

**TESS alone shows the eclipses.** In the last week one feature remains: a dip every 83 minutes that removes more than half of the remaining light. A blind search finds it at 7 to 9 sigma; comparison places reach at most 5.3. The clock of the dips after 13 February, run backwards, meets the minima of the first days within 3 minutes. Before the outburst there is no dip, so no steady neighbour causes it.

| Quantity | Value |
|---|---|
| Orbit | 83.344 ± 0.007 minutes |
| Mid-eclipse (BJD, TDB) | 2460355.0350 ± 0.0006 |
| Width at half depth, 20 to 26 February | 6 ± 1.5 minutes |
| Double humps, 4 to 11 February | every 83.27 ± 0.02 minutes |
| Second rhythm, 11 to 16 February (tentative) | 84.95 ± 0.15 minutes |
| Before the outburst (Legacy Surveys) | g 23.06, r 23.09, z 23.21 |

## Discussion

**Dwarf nova and eclipses are firm; the WZ Sge type is likely.** Such stars first show double humps close to the orbital period, then a rhythm about 1 to 3% longer; both seem present here, as in the eclipsing WZ Sge star PNV J00444033+4113068 (Tampo et al. 2022, arXiv:2208.04251). ATLAS shows no other outburst on 823 nights since 2017; about 70% of repeats would have been caught. Against the type: 6 magnitudes is little (median 7.7), though discs seen edge-on look fainter.

**The companion is tiny.** If the second rhythm is the usual slow turning of the disc, the companion has 5 to 10% of the white dwarf's mass (method: arXiv:1307.5588), near the limit between stars and brown dwarfs. Such orbits shrink to about 80 minutes, then widen again; this pair is near that turning point.

**Limits.** While the star was bright, its eclipse cannot be separated from the trough between the humps, so we give no early depth. TESS blends it with neighbours; we removed their light, but the zero level stays uncertain: the late eclipse may hide half to all of the light. The orbit lasts almost exactly 25 TESS images, but a fault on board would also show at the comparison places. After half a year the clock is lost: today's eclipses cannot be predicted.

No current survey can show eclipses of the quiet star at magnitude 23. One night on an 8 to 10-metre telescope could: deep eclipses of the white dwarf would give both masses.
