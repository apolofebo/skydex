---
id: tess-69-sector-kilonova-search-null
name: "No kilonova in 69 TESS sectors: a blind search for flashes of a few days, and what flashed instead"
batch_count: null
short_description: "No kilonova in 69 TESS sectors, searched blind for flashes of a few days; limits by brightness, and what flashed instead"
claim: "A blind search of 69 TESS sectors for flashes of a few days found no kilonova; of 293 events followed up, 23 stay open and 32 have only a weakly backed cause. Kilonovae as bright as AT 2017gfo are rarer than 1,000,000 per cubic gigaparsec and year (90%, one-sided, open events counted), or 2,500,000 if the weakly backed ones count too: a weak limit, more than 200 times above that of ASAS-SN and more than 1,000 times above that of ZTF."
claim_type: null-result
kind: kilonova search
hunt: kilonovae-in-tess
uat:
  - Transient sources
  - Transient detection
  - Neutron stars
  - Time domain astronomy
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/tess-69-sector-kilonova-search-null/figure.webp"
  figure_caption: "Top: the 69 sectors on the sky (approximate outlines; darker where several overlap) and the 293 events we followed up, by kind (stellar flares counted with the variable stars). Bottom: upper limits on the number of kilonova-like flashes per square degree and year by peak brightness (90 percent, one-sided), near galaxies closer than 150 megaparsecs and elsewhere. Solid lines: open events counted; dotted: events with a weakly backed cause counted too; dashed: none counted; shaded: range of the found share. Where no line stands, too few injected signals were tested. Fainter than magnitude 18.5 the search says nothing."
coords: null
identifiers:
  - "AT 2020eef"
summary_rows:
  - label: Searched
    value: "69 TESS sectors, 1,104 camera chips"
    dim: "limits from 67 of them; 6,729 square degrees times years"
  - label: Result
    value: "no kilonova"
    dim: "1,449 candidates judged blind, 329 of them followed up: 270 events explained (32 of them only weakly backed), 23 open"
  - label: Limit for AT 2017gfo's brightness
    value: "< 1,000,000 per Gpc³ and year; < 2,500,000 with weakly backed events counted too"
    dim: "90%, one-sided, 10 and 29 events counted (750,000 to 2,000,000; 1,800,000 to 4,700,000); < 150,000 if none counts"
  - label: Stricter limits of other surveys
    value: "ASAS-SN < 4,400; ZTF < 900 per Gpc³ and year"
    dim: "about 95%; arXiv:2603.26871, arXiv:2104.06352"
  - label: Limit near galaxies
    value: "< 0.00064 to 0.015 per square degree and year; < 0.0015 to 0.035 with weakly backed events counted too"
    dim: "90%, peak magnitude 15.5 to 18.5"
  - label: Limit elsewhere
    value: "< 0.0026 to 0.0032 per square degree and year"
    dim: "90%, peak magnitude 15.5 to 17.5; the same with weakly backed events counted too"
  - label: Real outbursts found
    value: "49 of 107 detected, 39 on the final list, 9 looked at"
    dim: "dwarf nova outbursts known from ASAS-SN, in 18 of the sectors; known variables rank lower on purpose"
reproduce:
  command: "python3 findings/code/tess-69-sector-kilonova-search-null/verify.py"
  files:
    - path: findings/code/tess-69-sector-kilonova-search-null/README.md
      label: "What each file is, how the search worked, and what each number means"
    - path: findings/code/tess-69-sector-kilonova-search-null/verify.py
      label: "Recomputes the limits and every count in the text (standard library, one second)"
    - path: findings/code/tess-69-sector-kilonova-search-null/LIMITS.md
      label: "The upper limits in words, with 95 percent values"
    - path: findings/code/tess-69-sector-kilonova-search-null/limits.json
      label: "The same limits as numbers, with found shares and exposure"
    - path: findings/code/tess-69-sector-kilonova-search-null/open_events.csv
      label: "The 23 open events"
    - path: findings/code/tess-69-sector-kilonova-search-null/followed_up.csv
      label: "All 329 followed-up candidates: place, time, kind, cause, evidence"
    - path: findings/code/tess-69-sector-kilonova-search-null/recall_injected.csv
      label: "Share of injected signals found, by brightness"
    - path: findings/code/tess-69-sector-kilonova-search-null/real_events_score.csv
      label: "Real outbursts, supernovae and asteroids: how many were found"
    - path: findings/code/tess-69-sector-kilonova-search-null/exposure_by_sector.csv
      label: "Area and time of each of the 69 sectors"
    - path: findings/code/tess-69-sector-kilonova-search-null/earlier_searches.csv
      label: "Limits of earlier TESS searches on Skydex, of ASAS-SN, ZTF and other surveys, and the merger rate from gravitational waves, with what each assumes"
    - path: findings/code/tess-69-sector-kilonova-search-null/sector_outlines.csv
      label: "Outlines of the sectors for the map"
    - path: findings/code/tess-69-sector-kilonova-search-null/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/tess-69-sector-kilonova-search-null/searches.json
      label: "What was looked up, where and when"
  data_inputs: "TESS full-frame images, sectors 1 to 6, 9 to 16, 20 to 32, 40 to 42, 45 to 53, 60, 65 to 70, 72 to 79, 91 to 98, 103 to 109 (MAST); GLADE+ galaxy catalogue (VizieR VII/291)"
credit:
  observed_by: "NASA TESS"
  measured_by: "Josh Ludan, with AI agents (Claude), from public images"
  found_by: "Josh Ludan, with AI agents (Claude); discoverers of the supernovae and other known objects as listed by the Transient Name Server and VSX"
data:
  survey: "TESS full-frame images"
  release: "TESS sectors 1 to 6, 9 to 16, 20 to 32, 40 to 42, 45 to 53, 60, 65 to 70, 72 to 79, 91 to 98, 103 to 109"
  usage_rules: "Public data. Cite NASA/MIT/TESS and MAST, and GLADE+ (VizieR VII/291)"
known_check:
  date: "2026-12-25"
  sources: ["Skydex", "NASA ADS", "arXiv", "web search"]
  result: "Eleven earlier Skydex entries belong to this hunt, one of them ours (tess-ffi-79k-glade-galaxies-kilonova-null, extended here; six of the open events are also among its 659 candidates). Two of the others give lower limits than this entry: tess-northern-equatorial-kilonova-limit (below 19,500 by sky volume and 8,080 weighted by galaxies) and tyche-2026-kilonovae-tess-null (below 155,000); tess-1230-uncovered-galaxies-kilonova-null is level with it at 95 percent (below 1,000,000, against 1,200,000 here). earlier_searches.csv lists all with a limit per volume. Other TESS searches: arXiv:2302.04881, arXiv:2502.16905 and arXiv:2608.17242 (AT 2020afjz, a flash of hours, too short for this search). The newest limit of an optical survey we found is that of ASAS-SN (arXiv:2603.26871); that of ZTF is arXiv:2104.06352. Merger rate: arXiv:2605.27226. Full log: findings/code/tess-69-sector-kilonova-search-null/searches.json."
reported_to: "not yet"
---

## Plain-language summary

When two neutron stars merge, the debris glows for a few days: a kilonova. The space telescope TESS watches one field, a sector, for weeks almost nonstop. In 69 sectors we found no kilonova, but 27 supernovae and outbursts of 28 dwarf novae.

## Introduction

Others searched TESS for light from gravitational-wave events (Mo et al. 2023, arXiv:2302.04881) and for every kind of change (Roxburgh et al. 2025, arXiv:2502.16905). This entry extends our earlier `tess-ffi-79k-glade-galaxies-kilonova-null`, whose 18 sectors are among these 69.

## Methods

A program searched 69 of the 70 planned sectors (1,104 camera chips; one was left out for a technical fault before anything in it was looked at) for light that changes like a kilonova (above half its peak for 1.7 to 4.8 days) or slower, removed known asteroids and ranked the rest in a final list, near a galaxy (within 6 pixels, closer than 150 megaparsecs) or hostless. AI agents judged the top 1,449 (73 slower events) blind, mixed with 147 pages of injected signals. We followed up 329 (293 events).

## Results

**No kilonova:** 270 events have an ordinary cause, 32 of them only weakly backed by our measurements; 23 stay open.

**Real outbursts:** 107 outbursts of 48 dwarf novae known from ASAS-SN, in only 18 of the sectors; 22 lie in Sectors 97 and 98, where recall wasn't measured, outside the limits. The program detected 49; 39 reached the final list, but only 9 the pages looked at, because known variables rank lower. 80 of the 107 were brighter than any injected signal. Of 16 known supernovae 4 were detected and 1 was looked at; of 85 asteroid crossings none was detected, so the asteroid cut is untested.

**Limits,** 90%, one-sided, per square degree and year (last line: cubic gigaparsec); N events counted:

| Sample | Peak magnitude | Share found (range) | Open events counted | Weakly backed ones counted too | None counted |
|---|---|---|---|---|---|
| Near galaxies | 15.5 to 16.5 | 0.536 (0.346 to 0.612) | < 0.00064 (0.00056 to 0.00099), N = 0 | < 0.0015 (0.0013 to 0.0023), N = 2 | < 0.00064 (0.00056 to 0.00099) |
| Near galaxies | 16.5 to 17.5 | 0.363 (0.193 to 0.467) | < 0.0022 (0.0017 to 0.0041), N = 2 | < 0.0028 (0.0022 to 0.0052), N = 3 | < 0.00095 (0.00074 to 0.0018) |
| Near galaxies | 17.5 to 18.5 | 0.136 (0.058 to 0.204) | < 0.015 (0.0095 to 0.034), N = 8 | < 0.035 (0.024 to 0.081), N = 24 | < 0.0026 (0.0017 to 0.0059) |
| Hostless | 15.5 to 16.5 | 0.252 (0.108 to 0.358) | < 0.0026 (0.0018 to 0.0060), N = 1 | < 0.0026 (0.0018 to 0.0060), N = 1 | < 0.0016 (0.0011 to 0.0036) |
| Hostless | 16.5 to 17.5 | 0.122 (0.025 to 0.188) | < 0.0032 (0.0021 to 0.015), N = 0 | < 0.0032 (0.0021 to 0.015), N = 0 | < 0.0032 (0.0021 to 0.015) |
| Like AT 2017gfo (absolute −15.8) | 15.5 to 18.5 | 0.079 (0.041 to 0.106) | < 1,000,000 (750,000 to 2,000,000), N = 10 | < 2,500,000 (1,800,000 to 4,700,000), N = 29 | < 150,000 (120,000 to 290,000) |

Real outbursts of the kind our injected signals cover reached the final list about half as often (8 of 26; 0.54, 90% interval 0.21 to 0.99; a comparison made after the result was known); if that held for kilonovae, the limits would be about 1.9 times weaker.

**The limit per volume is weak:** ASAS-SN's is more than 200 times lower, ZTF's more than 1,000 times. Two earlier TESS entries are lower too. The search is good for showing what flashes in TESS within days.

| Search | Covers | Per cubic gigaparsec and year | Assumes |
|---|---|---|---|
| This entry | 67 sectors, 18 to 72 megaparsecs (share found near a listed galaxy: 52% at 18 to 29, 35% at 29 to 46, 12% at 46 to 72) | < 1,000,000; < 2,500,000 with weakly backed events | 90%; −15.8; injected signals, program and eye; light of galaxies missing from the list allowed for |
| `tess-northern-equatorial-kilonova-limit` | 22 sectors (17 also here), 3 to 150 megaparsecs | < 19,500 by volume, < 8,080 by galaxies (Milky Way equivalents) | 90%; −15.85; 4,000 injected signals through the program's checks, losses in the last look not counted; none open |
| `tyche-2026-kilonovae-tess-null` | 384 galaxies, 10 to 60 megaparsecs | < 155,000 | 90%; −15.9; weighted by the galaxies' stellar mass; 400 injected signals, none found at magnitude 17.5 or fainter; none open |
| `tess-1230-uncovered-galaxies-kilonova-null` | 1,230 galaxies to 60 megaparsecs | < 1,000,000 (its post-hoc variant) | 95% (this entry at 95%: < 1,200,000); like AT 2017gfo; 17,810 injected signals through all checks; none open |
| Six more entries | 25 to 335 galaxies each | < 3.1 to 53 million | 90 or 95%; none open |
| ASAS-SN, Desai et al. 2026, arXiv:2603.26871 | 2014 to 2024, more than 15 degrees from the Milky Way's plane, to about 60 megaparsecs | < 4,400 | 2 sigma (about 95%); early blue light of AT 2017gfo, about −16; none found |
| ATLAS, DES, PTF and KNTraP, as quoted in arXiv:2603.26871 | other optical surveys | < 800 to 99,000 (roughly); KNTraP < 180,000 | 90 to 99.7%; none found |
| ZTF, Andreoni et al. 2021, arXiv:2104.06352 | to almost 200 megaparsecs | < 900 | 95%; like GW170817; none found |
| LIGO, Virgo, KAGRA 2026, arXiv:2605.27226 | mergers of two neutron stars | 5.1 to 154.7, measured | 90% |

**Open events.** An event stays open unless an ordinary cause was backed by evidence from before the limits were first computed. That doesn't make it a suspected kilonova: 15 of the 23 lean to an artefact. "Not confirmed": a second measurement shows no significant light, but could have missed so faint a peak. "Outside": fainter than 18.5, in no limit. Starred: also among the 659 candidates of our earlier entry.

| Place (RA, Dec) | Peak (UT) | Magnitude | Sample, bin | What we know |
|---|---|---|---|---|
| J0312−1030 (48.085, −10.509) | 30 October 2018 | 18.02 | near a galaxy, 17.5 to 18.5 | light after a pause of the instrument, with the image half a pixel off; cause not shown |
| J1303−4222 (195.779, −42.382) | 30 March 2019 | 17.495 | near a galaxy, 16.5 to 17.5 | no light in a second measurement; cause not shown |
| J1042−7309 (160.542, −73.157) | 24 May 2019 | 18.23 | near a galaxy, 17.5 to 18.5 | leans to an artefact: image motion fits better; not confirmed |
| J1919+4131 (289.895, +41.520) | 30 June 2021 | 17.63 | near a galaxy, 17.5 to 18.5 | leans to an artefact: image motion fits better; not confirmed |
| J1416+0715 (214.083, +7.262) | 30 March 2022 | 17.93 | near a galaxy, 17.5 to 18.5 | no light in a second measurement; cause not shown |
| J2152−8035 (328.056, −80.585) | 11 June 2023 | 18.11 | near a galaxy, 17.5 to 18.5 | the giant star of G 14.91 there varies every 47.4 days and was brightening then; counted as open |
| J1153+4327 (178.402, +43.465) | 11 March 2024 | 17.78 | near a galaxy, 17.5 to 18.5 | leans to an artefact: looks like image motion, not measured |
| J0656+7803 (104.186, +78.050) | 25 May 2024 | 18.17 | near a galaxy, 17.5 to 18.5 | leans to an artefact: image motion fits better; not confirmed |
| J1250−1429 (192.717, −14.492) | 10 April 2025 | 17.23 | near a galaxy, 16.5 to 17.5 | leans to an artefact: looks like image motion, not measured |
| J2103−3926 (315.889, −39.446) | 9 July 2026 | 17.74 | near a galaxy, 17.5 to 18.5 | leans to an artefact: follows the pointing of the telescope; not confirmed |
| J1916+6535 (289.069, +65.595) | 15 March 2020 | 15.78 | hostless, 15.5 to 16.5 | burst of a faint blue star, see below |
| J0111−7114* (17.836, −71.248) | 1 August 2018 | 19.61 | near a galaxy, outside | leans to an artefact; not confirmed |
| J0312−7507* (48.116, −75.130) | 14 August 2018 | 19.44 | near a galaxy, outside | not confirmed |
| J0543−6255* (85.928, −62.928) | 27 August 2018 | 19.67 | near a galaxy, outside | leans to an artefact: image motion fits better; not confirmed |
| J0033−5636 (8.329, −56.604) | 28 August 2018 | 18.91 | near a galaxy, outside | leans to an artefact: image motion fits better; not confirmed |
| J0408−5520* (62.052, −55.333) | 24 September 2018 | 19.96 | near a galaxy, outside | leans to an artefact; not confirmed |
| J0555−6337 (88.954, −63.631) | 27 September 2018 | 19.85 | near a galaxy, outside | leans to an artefact; not confirmed |
| J0353−0755 (58.261, −7.925) | 22 November 2018 | 19.58 | near a galaxy, outside | leans to an artefact; not confirmed |
| J0944−3602* (146.037, −36.048) | 8 March 2019 | 19.06 | near a galaxy, outside | not confirmed |
| J0618−7137 (94.654, −71.627) | 11 April 2019 | 18.53 | near a galaxy, outside | scattered light explains a bump two days earlier, not this one |
| J1233−2103 (188.464, −21.062) | 17 April 2019 | 19.07 | near a galaxy, outside | leans to an artefact: mostly image motion; some light stays at the variable nucleus AT 2020eef |
| J0356−6147* (59.147, −61.797) | 31 August 2020 | 18.70 | near a galaxy, outside | leans to an artefact: image motion fits better; not confirmed |
| J0513−6349 (78.403, −63.824) | 8 June 2023 | 19.53 | near a galaxy, outside | leans to an artefact: 8-day bump, not shaped like a star; a patch in Sector 97 too |

J1916+6535 is very probably an accreting white dwarf of our Galaxy (a faint blue star, proper motion 10 sigma), not a kilonova candidate.

**What flashed instead:**

| Kind | Events | Objects, and where they are described |
|---|---|---|
| Artefact | 126 | 19 of them weakly backed |
| Variable star | 66 | 13 of them weakly backed; one at 71.1189, −70.9203 dimmed by 27% for two weeks, probably an eclipse |
| Dwarf nova | 29 | 28 stars; one, J143705.3−415945 (219.2722, −41.9958), only likely; `five-dwarf-novae-tess-outbursts`, `at-2018maf-eclipsing-dwarf-nova-period-gap`, `at-2020acpv-dwarf-nova-82-minute-pulse`, `j065845-dwarf-nova-warm-companion-period-gap`, `j180536-eclipsing-dwarf-nova-83-minutes`, `tic-56130899-hidden-dwarf-nova`, 13 of the 15 stars in `fifteen-outbursting-stars-two-telescopes`; AT 2016isf in `supernovae-that-were-something-else` |
| Supernova | 28 | 27 supernovae; `at-2023ljj-supernova-from-first-light`; AT 2026vfv, AT 2026ymf, SN 2019fmb, AT 2018jgq and AT 2020tgp in `seven-supernovae-rising-in-tess` |
| Active galaxy | 17 | UGC 3660 = SN 2018lkg in `supernovae-that-were-something-else` |
| Stellar flare | 3 | |
| Moving object | 1 | |

## Discussion

The found share comes from nine camera chips; one holds 45% of the recovered hostless signals. The volume limit takes kilonovae to follow galaxy light and counts only galaxies with measured distances (0.91, 0.47 and 0.36 of the expected light, from near to far). Fainter kilonovae are less constrained; slower events get no limit.

Another wide camera's images of those nights would settle the open events.
