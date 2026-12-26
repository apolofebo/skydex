---
id: racs-vlass-j135259-2141-rising-radio-source
name: Off-nuclear radio flare in a faint blue galaxy, no longer rising at 1.37 GHz
short_description: ASKAP and VLASS independently detected an off-center radio source in a blue galaxy, up at least sevenfold by late 2024
claim: ASKAP and VLASS independently show a radio source 1.25″ off the center of a faint blue galaxy; it rose at least sevenfold by late 2024, then stopped rising at 1.37 GHz. It is a candidate off-nuclear synchrotron transient or obscured AGN; a Skydex follow-up (optical-source-2020) found a z = 21.4 point source there in one DECam image of 2020-02-10.
claim_type: new discovery
status: candidate
kind: radio-transient
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Tidal disruption
moving: false
discoverer: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
discovered_date: "2026-12-18"
viewer: data-plot
images:
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 208.24703673
  dec_deg: -21.69317152
  epoch_mjd: 60582.81354
identifiers:
  - "RACS J135259.29-214135.4"
  - "VLASS J135259.29-214135.4"
  - "RACS_1342-23_865"
  - "RACS_1342-23_715"
  - "RACS_1357-18_8108"
  - "RACS-MID J135259.3-214135"
  - "RACS-HIGH J135259-21413"
  - "DESI DR10 2083m217-1135"
summary_rows:
  - label: ASKAP 1.37 GHz
    value: < 0.80 → 9.19 ± 0.33 → 9.62 ± 0.22 mJy
    dim: Feb 2021 (3σ limit, images flagged UNCERTAIN), Nov 2024, Apr 2026
  - label: VLASS 3.0 GHz rise
    value: < 0.46 → 1.85 → 4.10 mJy/beam (27σ)
    dim: 2019–2024, beam fits
  - label: Spectrum
    value: α = −1.03 ± 0.09 (1.37–3 GHz, autumn 2024)
    dim: peak probably between 1.0 and 1.4 GHz in 2025–2026
  - label: Host offset
    value: 1.250″ WNW of r = 20.09 SER center
    dim: W1 = 20.67 AB, W2 undetected
  - label: Optical / X-ray
    value: 0 ZTF alerts, 0 HEASARC, eRASS1 52.4″ N
    dim: quiet in ZTF DR; one DECam z = 21.4 detection (2020-02-10)
viewer_data:
  export_pill: ASKAP and VLASS radio light curves of J135259-2141, 2019 to 2026
  plot:
    mode: timeseries
    title: Radio light curves of J135259.29-214135.4 by band
    x_label: MJD
    y_label: Flux density, beam fits (mJy)
    y_ref: 0
    series:
      - label: "ASKAP 1.37 GHz"
        color: "#d5741c"
        style: points
        points:
          - [59724.5, 3.67, 0.25]
          - [59724.5, 2.57, 0.38]
          - [60635.0, 9.20, 0.42]
          - [60642.1, 9.18, 0.53]
          - [61141.6, 9.65, 0.31]
          - [61155.5, 9.22, 0.32]
      - label: "ASKAP 1.37 GHz, CASDA quality UNCERTAIN"
        color: "#eab98d"
        style: points
        points:
          - [59263.8, 0.36, 0.19]
          - [59264.8, 0.39, 1.20]
          - [59264.8, -0.05, 0.41]
          - [61148.5, 10.00, 0.33]
      - label: "ASKAP 0.86–0.94 GHz"
        color: "#6854a1"
        style: points
        points:
          - [59674.8, 1.95, 0.21]
          - [59675.7, 1.86, 0.39]
          - [60316.0, 6.48, 0.33]
          - [60316.0, 7.01, 0.41]
          - [60329.9, 8.34, 0.68]
          - [60395.7, 7.19, 1.00]
          - [60917.4, 10.14, 0.38]
          - [61030.1, 8.72, 0.36]
      - label: "ASKAP 0.86–0.94 GHz, CASDA quality UNCERTAIN"
        color: "#b5a9d3"
        style: points
        points:
          - [60325.9, 6.50, 0.97]
          - [61367.0, 9.02, 0.83]
          - [61367.1, 9.72, 1.06]
      - label: "ASKAP 1.66 GHz"
        color: "#be502c"
        style: points
        points:
          - [59601.0, 2.13, 0.24]
          - [59604.9, 2.15, 0.51]
      - label: "VLASS 3 GHz"
        color: "#2963b9"
        style: points
        points:
          - [58668.1, -0.06, 0.15]
          - [59622.5, 1.85, 0.13]
          - [60582.8, 4.10, 0.15]
reproduce:
  command: "python3 -I -B findings/code/racs-vlass-j135259-2141-rising-radio-source/verify.py"
  files:
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/verify.py
      label: Standard-library verifier checking the rise, the April 2026 level, the spectral slopes, and the plot and table values
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/radio_photometry.csv
      label: VLASS1.2–3.2 cutout fits and 41 CASDA ASKAP rows with beam fits, field scales, and quality flags
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/measurements.json
      label: Epoch means, spectral slopes, DR10 host Tractor parameters, RFC calibrator scaling, field frame tie, and X-ray/optical summaries
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/searches.json
      label: Archive novelty searches, positive controls, and ATLAS timeout gap log
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/archive.json
      label: Public CADC, CASDA, Legacy DR10, and IRSA dataset identifiers
    - path: findings/code/racs-vlass-j135259-2141-rising-radio-source/manifest.json
      label: Byte sizes and integrity digests for bundled files
  data_inputs:
    - CADC VLASS1.2, VLASS2.2, VLASS3.2 Quick Look pbcor.tt0 cutouts (T05t21.J135208-213000)
    - CSIRO CASDA ASKAP native scheduling-block images from RACS, FLASH, WALLABY, and a sub-arcsecond source pilot (23 included SBs)
    - DESI Legacy Survey DR10 brick 2083m217 Tractor catalog
    - ALeRCE, IRSA ZTF DR, NEOWISE-R, VizieR, NED, SIMBAD, and HEASARC TAP
credit:
  observed_by: CSIRO ASKAP (RACS, FLASH, WALLABY), NRAO VLASS, DESI Legacy Survey, ZTF
  measured_by: Josh Ludan, with AI agents (Claude, Gemini)
  found_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
data:
  survey: CSIRO ASKAP (RACS, FLASH, WALLABY), NRAO VLASS, DESI Legacy Survey DR10
  release: ASKAP native SB images, VLASS1.2–3.2 QL, Legacy DR10
  usage_rules: Public CSIRO CASDA, NRAO CADC, and NOIRLab archival releases; cite source surveys.
known_check:
  date: "2026-12-17"
  sources: TNS, NED, SIMBAD, NASA ADS, Gordon+2025, VAST DR1, CASDA AS110, RFC 2026d, NVSS, FIRST, eRASS1, 2RXS, HEASARC, Skydex
  result: |
    Zero matches in TNS, ADS, Gordon+2025, VAST DR1, NVSS, FIRST, AT20G, or Skydex. The RACS-low2, RACS-mid and
    RACS-high catalogues list the source; we found no earlier report that it varies. Nearest SIMBAD/eRASS1
    source lies 44.8″–52.4″ north (>23σ away). See findings/code/racs-vlass-j135259-2141-rising-radio-source/searches.json.
reported_to: not yet
---

## Plain-language summary

A radio source just off the center of a faint blue galaxy grew at least sevenfold by late 2024, and by April 2026 it had stopped brightening at 1.37 GHz. Because the host shows no active black-hole infrared dust colors, this points to an off-center relativistic explosion, an intermediate-mass black hole tidal disruption event, or a deeply hidden active nucleus.

## Introduction

Slow off-nuclear GHz transients are rare probes of off-axis gamma-ray bursts, wandering or intermediate-mass black holes, and dust-obscured nuclear outbursts. This one lies `1.25″` west-northwest of a WISE-faint disk galaxy's center.

## Methods

We fitted the beam at the source position in three VLASS Quick Look images (`3 GHz`, CADC) and 23 native ASKAP images (`0.86–1.66 GHz`, CASDA). Seven field sources set a common ASKAP flux scale, repeatable to `3%` (included in the errors), within `6%` of RACS-mid. In VLASS, calibrator `RFC J1354-2123` and three field sources (`F1–F3`) hold within `±10%`, all `6–14%` fainter in 2024. CASDA flags the February 2021 images (field sources look normal), `SB57531`, `SB83860`, `SB90184`, and `SB90186` UNCERTAIN.

## Results

ASKAP at `1.37 GHz` rises from `0.29 ± 0.17 mJy` (February 2021, flagged) to `9.19 ± 0.33` (November 2024). April 2026 gives `9.62 ± 0.22 mJy` (`9.44 ± 0.22` without `SB83860`), a change of `+5 ± 4%`; a steady rise would have reached `12.5 mJy`. VLASS independently climbs at `3 GHz` from `< 0.46` (2019-07-04) to `1.85 ± 0.13` (2022-02-12) and `4.10 ± 0.15 mJy/beam` (2024-09-29). The `1.37–3 GHz` slope in autumn 2024 is `α = −1.03 ± 0.09` (about `−0.9` if VLASS is scaled to its four control sources). In-band ASKAP slopes, `+0.47 ± 0.13` at `0.86 GHz` (2025) and `−0.32 ± 0.19` at `1.37 GHz` (April 2026; `−0.11 ± 0.17` without `SB83860`), suggest a spectral peak between `1.0` and `1.4 GHz`. Below `1 GHz` the flux grew from `6.89 ± 0.29` (early 2024) to `10.14 ± 0.38 mJy` (August 2025).

The blue DR10 disk host (`r = 20.093`, `n = 0.686`, `W1 = 20.67 AB`, `W2` `1.2σ`) has no ZTF alerts (`30` quiet DR epochs) and no X-ray detections. Guillochon ([Skydex follow-up, 22 December 2026](https://skydex.org/racs-vlass-j135259-2141-rising-radio-source#followup-optical-source-2020)) first measured the VLASS beam fits and found a new `z = 21.4` point source in one DECam image of `2020-02-10`, `0.12″` from the radio position, at `7.8σ`, absent in 2019 and 2024.

| Survey / Epoch | Frequency (GHz) | MJD | Flux density (mJy) | Quality flag |
|---|---:|---:|---:|---|
| VLASS 1.2 QL | `3.00` | `58668.1` | `-0.06 ± 0.15` | |
| ASKAP `SB23101` | `1.37` | `59263.8` | `0.36 ± 0.19` | UNCERTAIN |
| ASKAP `SB40926` | `1.37` | `59724.5` | `3.67 ± 0.25` | GOOD |
| ASKAP `SB56869` | `0.94` | `60316.0` | `6.48 ± 0.33` | GOOD |
| VLASS 3.2 QL | `3.00` | `60582.8` | `4.10 ± 0.15` | |
| ASKAP `SB68302` | `1.37` | `60635.0` | `9.20 ± 0.42` | GOOD |
| ASKAP `SB68604` | `1.37` | `60642.1` | `9.18 ± 0.53` | GOOD |
| ASKAP `SB76353` | `0.86` | `60917.4` | `10.14 ± 0.38` | GOOD |
| ASKAP `SB80496` | `0.86` | `61030.1` | `8.72 ± 0.36` | GOOD |
| ASKAP `SB83640` | `1.37` | `61141.6` | `9.65 ± 0.31` | GOOD |
| ASKAP `SB83860` | `1.37` | `61148.5` | `10.00 ± 0.33` | UNCERTAIN |
| ASKAP `SB83926` | `1.37` | `61155.5` | `9.22 ± 0.32` | GOOD |
| ASKAP `SB90184` | `0.89` | `61367.0` | `9.02 ± 0.83` | UNCERTAIN |
| ASKAP `SB90186` | `0.89` | `61367.1` | `9.72 ± 1.06` | UNCERTAIN |

## Discussion

A rise that ends with a spectral peak just above `1 GHz` fits an expanding off-nuclear synchrotron source, but a young jet in a heavily obscured nucleus could look the same. Caveats include the unknown redshift, possible disk centroid bias (`shape_r = 2.31″`), VLASS astrometry (`0.50″` residual of `F3` against DR10; offset `1.44″` in E2.2, `1.25″` in E3.2), the four months between the two ASKAP bands, the 17-month gap at `1.37 GHz`, and the single exposure behind the 2020 optical source. The `2.7σ` drop at `0.86 GHz` from August to December 2025 may be a fade or scintillation. An optical spectrum of the host plus VLA A-configuration imaging at `4–12 GHz` will measure the redshift, offset, and broadband spectrum.

## Corrections

- **2026-12-26:**
  - No further rise at `1.37 GHz` in 2026.
  - Rise at least sevenfold, not fifteenfold.
  - Slope `−1.03 ± 0.09`.
  - Fluxes from beam fits.
  - Source listed in RACS catalogues.
