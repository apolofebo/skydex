---
id: at-2019njt-late-radio-flare-hendrik
name: 'AT 2019njt: late radio flare in 2MASX J18032493+0252455'
short_description: Radio flare in the centre of a galaxy, about 3.5 years after an unexplained optical outburst
claim: A radio source at the nucleus of 2MASX J18032493+0252455 (RA 270.85386, Dec +2.87922), undetected at 3 GHz in September 2017 (< 0.51 mJy), reached 7.54 mJy in March 2023, a rise by a factor of at least 15, and had faded to 2.29 mJy by September 2025. The unclassified blue optical transient AT 2019njt occurred at the same nucleus in July-September 2019. A tidal disruption event with delayed radio emission is a candidate explanation; an active nucleus or a supernova in dense gas is not excluded. TNS was not checked directly.
claim_type: new discovery
status: candidate
kind: delayed-radio-flare
uat:
- Radio transient sources
- Tidal disruption
- Active galactic nuclei
moving: false
discoverer: Hendrik (@Ginandstocks)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: findings/assets/at-2019njt-late-radio-flare-hendrik/vlass_2017.webp
  cutouts:
  - src: findings/assets/at-2019njt-late-radio-flare-hendrik/vlass_2017.webp
    label: VLASS 3 GHz, 27 Sep 2017, 50 arcsec wide, same scale (N up, E left)
  - src: findings/assets/at-2019njt-late-radio-flare-hendrik/vlass_2020.webp
    label: VLASS 3 GHz, 7 Aug 2020, 50 arcsec wide, same scale (N up, E left)
  - src: findings/assets/at-2019njt-late-radio-flare-hendrik/vlass_2023.webp
    label: VLASS 3 GHz, 10 Mar 2023, 50 arcsec wide, same scale (N up, E left)
  - src: findings/assets/at-2019njt-late-radio-flare-hendrik/vlass_2025.webp
    label: VLASS 3 GHz, 16 Sep 2025, 50 arcsec wide, same scale (N up, E left)
  cutout_label: VLASS 3 GHz, 27 Sep 2017, 50 arcsec wide, same scale (N up, E left)
  crosshair: true
  fov_arcsec: 50
  survey: auto
coords:
  ra_deg: 270.85386
  dec_deg: 2.87922
  epoch_mjd: null
identifiers:
- AT 2019njt
- ZTF19abiaxpi
- Gaia19dog
- 2MASX J18032493+0252455
- WISEA J180324.93+025246.0
summary_rows:
- label: 3 GHz (VLASS)
  value: < 0.51, 1.00, 7.54, 2.29 mJy
  dim: 27 Sep 2017, 7 Aug 2020, 10 Mar 2023, 16 Sep 2025
- label: 888 MHz (RACS, VAST)
  value: 1.18 mJy (2020) to 4.87 mJy (2025)
  dim: rises later than 3 GHz
- label: position
  value: 0.07 arcsec from the galaxy nucleus
  dim: ''
- label: optical event
  value: AT 2019njt, Jul-Sep 2019, blue, unclassified
  dim: about 60 days
- label: redshift
  value: about 0.08 (photometric)
  dim: no spectrum
- label: not done
  value: TNS not checked directly; no spectrum
  dim: ''
viewer_data:
  export_pill: AT 2019njt · radio flare 2023, at least x15 at 3 GHz
  plot:
    mode: timeseries
    x_label: Year
    y_label: Flux density (mJy)
    highlight_x: 2019.6
    series:
    - label: VLASS 3 GHz
      color: '#c8432b'
      style: points
      points:
      - - 2020.6
        - 1.0
        - 0.2
      - - 2023.186
        - 7.54
        - 0.77
      - - 2025.706
        - 2.29
        - 0.27
    - label: ASKAP 888 MHz (RACS, VAST)
      color: '#2b6cc8'
      style: points
      points:
      - - 2020.33
        - 1.18
        - 0.23
      - - 2022.3
        - 2.34
        - 0.3
      - - 2023.47
        - 2.99
        - 0.31
      - - 2023.5
        - 2.7
        - 0.31
      - - 2023.66
        - 2.79
        - 0.31
      - - 2023.82
        - 2.95
        - 0.33
      - - 2024.43
        - 2.4
        - 0.35
      - - 2024.62
        - 2.74
        - 0.31
      - - 2024.81
        - 4.38
        - 0.36
      - - 2024.97
        - 4.47
        - 0.38
      - - 2025.14
        - 4.87
        - 0.43
      - - 2025.3
        - 4.56
        - 0.39
    - label: RACS 1.37 GHz
      color: '#2f8f5b'
      style: points
      points:
      - - 2021.07
        - 1.28
        - 0.22
    - label: RACS 1.66 GHz
      color: '#b7791f'
      style: points
      points:
      - - 2022.05
        - 2.25
        - 0.31
    - label: VLASS 3 GHz 3-sigma limit (2017)
      color: '#555555'
      style: points
      points:
      - - 2017.736
        - 0.51
reproduce:
  command: python3 findings/code/at-2019njt-late-radio-flare-hendrik/analyze.py
  files:
  - path: findings/code/at-2019njt-late-radio-flare-hendrik/analyze.py
    label: Per-object summary of all measurements
  - path: findings/code/at-2019njt-late-radio-flare-hendrik/photometry.csv
    label: All measurements used, with limits and sources
  - path: findings/code/at-2019njt-late-radio-flare-hendrik/catalog.csv
    label: Machine-readable list of the objects
  - path: findings/code/at-2019njt-late-radio-flare-hendrik/README.md
    label: Column meanings and origin of each number
  repo: null
  data_inputs: VLASS quick-look images (epochs 2017, 2020, 2023, 2025); RACS-low, RACS-mid and RACS-high catalogues; VAST 888 MHz source tables 2023-2025.
credit:
  observed_by: VLASS (NRAO), RACS and VAST (CSIRO ASKAP), ZTF and Gaia teams
  measured_by: Hendrik (@Ginandstocks) with Claude, from public archival data
  found_by: Hendrik (@Ginandstocks) with Claude (radio flare); ZTF and Gaia Alerts (optical transient)
data:
  survey: VLASS; RACS; VAST
  release: public products as of 24 December 2026
  usage_rules: public archive data; derived measurements and small cutouts only
known_check:
  date: '2026-12-25'
  sources:
  - Skydex main and all pull-request heads (position, AT/ZTF/Gaia names)
  - NED
  - AAVSO VSX
  - SIMBAD
  - Milliquas
  - ATNF pulsar catalogue
  - 27 papers with lists of radio transients, including Gordon et al. (arXiv 2508.00976)
  - arXiv and web search
  result: The optical transient and the galaxy are known. No report of the radio flare was found. TNS refused access (403) and was not checked directly, so later classifications there may be missing.
reported_to: not yet
---

## Evidence
- **Two telescopes.** VLASS (VLA, 3 GHz) and ASKAP (888 MHz to 1.66 GHz) both show the source rising from 2020 onwards.
- **Constant neighbours.** In the same VLASS images, two brighter neighbours stay within about 16% (near 19 and 5 mJy), while a third varies between 4.1 and 6.0 mJy. The candidate changes by a factor of at least 15.
- **Position.** The radio source lies 0.07 arcsec from the galaxy nucleus.
- **Chance alignment.** The search matched 11 ASKAP sources with known optical transients; 0.0 matches are expected at shifted positions.
- **Known events recovered:** AT 2018hyz, ASASSN-15oi, SN 2021bmf, AT 2023cmt and AT 2023bwp.

## Measured
| Date | Band | Flux density (mJy) |
|---|---|---|
| 2017-09-27 | 3 GHz | < 0.51 (3 sigma; 0.23 ± 0.17 at the position) |
| 2020-08-07 | 3 GHz | 1.00 ± 0.20 |
| 2023-03-10 | 3 GHz | 7.54 ± 0.76 |
| 2025-09-16 | 3 GHz | 2.29 ± 0.27 |
| 2020.33 | 888 MHz | 1.18 ± 0.23 |
| 2022.30 | 888 MHz | 2.34 ± 0.30 |
| 2023.5-2024.6 | 888 MHz | 2.4 to 3.0 |
| 2024.8-2025.3 | 888 MHz | 4.4 to 4.9 |

- All 18 measurements are in `photometry.csv`. The 3 GHz errors combine the image noise with 10% for the flux scale.

## Inferred
- **Time order.** The 3 GHz flux was highest about 3.5 years after the optical event, among only four epochs. The 888 MHz flux rose later, as expected when emitting material expands.
- **Nature.** A star torn apart by the central black hole, with radio emission that started late, fits the data. This is a candidate explanation only.

## Confidence
Judgment calls, not computed probabilities.
- **The radio flare is real:** high.
- **It belongs to AT 2019njt:** probable, from the shared nucleus and the timing.
- **It is a tidal disruption:** open.

## Left out
- Five weaker radio sources in galaxies from the same search.

## Open questions
- A spectrum of the galaxy would give the redshift and show whether the nucleus was already active.
- Later ASKAP images would show whether 888 MHz has peaked.
- The TNS page of AT 2019njt still has to be checked.

## Reproduce
- `python3 findings/code/at-2019njt-late-radio-flare-hendrik/analyze.py` prints the range per band and the limit from `photometry.csv`.

## Corrections
- None yet.
