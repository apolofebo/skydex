---
id: at2021yky-delayed-ghz-radio-rebrightening
name: Delayed GHz radio turn-on of the ambiguous nuclear transient AT 2021yky
short_description: A puzzling nuclear explosion switched on brightly at radio wavelengths three years after its optical light faded.
claim: Coordinated VLASS Epoch 3.2 (4.02–4.22 mJy/beam at 3 GHz, 32σ) and ASKAP RACS (1.84 mJy/beam at 1.37 GHz, +7.46σ) detections reveal an optically thick (α = +1.00 ± 0.12) ~1,000-day delayed synchrotron radio rebrightening from the ambiguous nuclear transient AT 2021yky (z = 0.076, L_3GHz = 5.4 × 10²⁹ erg s⁻¹ Hz⁻¹). Existing sub-mm upper limits at day 30 missed this late turn-on, keeping AT 2021yky a strong candidate TDE outflow or obscured nuclear outburst; the VLASS detection is also in version 2 (22 December 2026) of arXiv:2608.06462, the ASKAP rise is not.
claim_type: new discovery
status: candidate
kind: radio-transient
uat:
  - Tidal disruption
  - Radio transient sources
  - Active galactic nuclei
moving: false
discoverer: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
discovered_date: "2026-12-18"
viewer: data-plot
images:
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 16.95923933
  dec_deg: 27.31479110
  epoch_mjd: 60515.36637
identifiers:
  - "AT 2021yky"
  - "SN 2021yky"
  - "ZTF21abzciqh"
  - "WISEA J010750.23+271853.2"
  - "Gaia DR3 307183315210129024"
  - "VLASS J010750.22+271853.2"
  - "DESI DR10 0169p272-1654"
summary_rows:
  - label: VLASS 3.2 (3 GHz)
    value: 4.02 ± 0.13 mJy/beam (SE); 4.22 ± 0.13 (QL)
    dim: 2024-07-24 (+1033.5 d)
  - label: ASKAP 1.37 GHz
    value: 1.84 ± 0.16 mJy/beam (+7.46σ rise)
    dim: RACS_0100+28 (2024-11-07)
  - label: Optically thick SED
    value: α = +1.00 ± 0.12 (1.37–3 GHz)
    dim: non-simultaneous 106 d
  - label: 3 GHz luminosity
    value: 5.4 × 10²⁹ erg s⁻¹ Hz⁻¹ (D_L = 346.4 Mpc)
    dim: 13× above day-30 paper limit
  - label: Host offset
    value: 0.061″ (VLASS 3.2 SE vs DR10)
    dim: Brick 0169p272 objid 1654
viewer_data:
  export_pill: Radio light curve & late-time SED inputs (AT 2021yky)
  plot:
    title: AT 2021yky GHz radio turn-on (MJD − 59481.9 peak)
    x_label: Days after optical peak (MJD − 59481.9)
    y_label: Peak flux density (mJy/beam)
    series:
      - label: VLASS 3 GHz (SE iter3)
        points:
          - [-916.2, 0.035]
          - [74.3, 0.131]
          - [1033.5, 4.018]
      - label: ASKAP RACS_0100+28 (0.94–1.66 GHz)
        points:
          - [-269.5, 0.036]
          - [99.6, -0.102]
          - [820.6, 0.652]
          - [1139.7, 1.835]
reproduce:
  command: "python3 -I -B findings/code/at2021yky-delayed-ghz-radio-rebrightening/verify.py"
  files:
    - path: findings/code/at2021yky-delayed-ghz-radio-rebrightening/verify.py
      label: Standard-library verifier checking ASKAP rise, 3 GHz luminosity, spectral index, and plot points
    - path: findings/code/at2021yky-delayed-ghz-radio-rebrightening/radio_photometry.csv
      label: VLASS Single-Epoch/Quick Look cutout measurements and ASKAP RACS native-SB forced photometry
    - path: findings/code/at2021yky-delayed-ghz-radio-rebrightening/measurements.json
      label: Host DR10 parameters, arXiv:2608.06462 literature limits, RFC calibrators, and summary numbers
    - path: findings/code/at2021yky-delayed-ghz-radio-rebrightening/searches.json
      label: External archive searches, positive controls, and ATLAS server gap log
    - path: findings/code/at2021yky-delayed-ghz-radio-rebrightening/archive.json
      label: Public CADC, CASDA, Legacy DR10, and HEASARC dataset identifiers
    - path: findings/code/at2021yky-delayed-ghz-radio-rebrightening/manifest.json
      label: Byte sizes and integrity digests for bundled files
  data_inputs:
    - CADC VLASS1.2, VLASS2.2, VLASS3.2 Quick Look and Single-Epoch iter3 pbcor.tt0 cutouts (T17t02.J010941+273000)
    - CSIRO CASDA ASKAP RACS native scheduling-block forced photometry (9 included SBs)
    - DESI Legacy Imaging Surveys DR10 brick 0169p272 Tractor catalog
    - Pandey et al. (2026), arXiv:2608.06462 (optical peak MJD 59481.9, z = 0.076, D_L = 346.4 Mpc)
credit:
  observed_by: NRAO VLASS, CSIRO ASKAP RACS, DESI Legacy Survey, JCMT/SCUBA-2, ZTF
  measured_by: Josh Ludan, with AI agents (Claude, Gemini)
  found_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
data:
  survey: NRAO VLASS, CSIRO ASKAP RACS, DESI Legacy Survey DR10
  release: VLASS1.2–3.2 (QL & SE iter3), RACS native SB images, Legacy DR10
  usage_rules: Public NRAO, CSIRO CASDA, NOIRLab, and NASA/HEASARC archival releases; cite source surveys.
known_check:
  date: "2026-12-17"
  sources: TNS, NED, SIMBAD, NASA ADS, arXiv:2608.06462, NVSS, FIRST, VLASS QL1, RACS-DR1, HEASARC, Skydex findings
  result: |
    AT 2021yky (ZTF21abzciqh) is published in Pandey et al. (2026, arXiv:2608.06462). Version 1 (6 August 2026)
    has only a day-30 JCMT 353 GHz upper limit (< 5 mJy); version 2 (22 December 2026) also reports the VLASS
    detection, without ASKAP data. No earlier VLASS, ASKAP, NVSS, or Skydex radio entry exists. See findings/code/at2021yky-delayed-ghz-radio-rebrightening/searches.json
    for full query logs and positive controls.
reported_to: not yet
---

## Plain-language summary

An enigmatic explosion at the center of a nearby galaxy turned on brightly at centimeter radio wavelengths nearly three years after its optical light faded, long after early millimeter observations suggested it was radio-quiet. Slow, years-delayed radio rebrightenings are signature tracers of off-axis outflows or expanding shockwaves encountering distant circumnuclear gas, providing a direct probe of the explosion's energy and environment.

## Introduction

Optical transient AT 2021yky (`ZTF21abzciqh`, `z = 0.076`, `D_L = 346.4 Mpc`) evolved from a cool blackbody flare with broad `Hα` emission into a prototype ambiguous nuclear transient in Pandey et al. (2026; `arXiv:2608.06462`), whose first version (6 August 2026) gave only a day-30 JCMT 353 GHz upper limit (`< 5 mJy`); version 2 (22 December 2026) also reports the VLASS detection.

## Methods

We extracted forced peak and 2D Gaussian flux densities across CADC VLASS Epochs 1.2–3.2 (Single-Epoch `iter3` and Quick Look 3 GHz cutouts) and homogeneous native scheduling-block CSIRO ASKAP RACS images (`0.89–1.66 GHz`, `2020–2024`), referenced to Legacy DR10 brick `0169p272` and `arXiv:2608.06462`. As calibration controls, we tracked nearby calibrators `RFC J0108+2700` (`0.32°`) and `RFC J0111+2720` (`0.72°`) across all VLASS epochs and restricted the ASKAP significance measurement to identical native tile `RACS_0100+28` and frequency (`1367.5 MHz`).

## Results

Independent ASKAP `RACS_0100+28` forced photometry at `1367.5 MHz` establishes a `+7.46σ` radio turn-on, climbing from `0.036 ± 0.183 mJy/beam` (`2020-12-29`) through marginal `943.5 MHz` emission (`0.652 ± 0.179 mJy/beam`, `2023-12-24`) to `1.835 ± 0.157 mJy/beam` (`11.7σ`, `2024-11-07`). In VLASS 3 GHz imaging, AT 2021yky remains quiet through `+74.3 d` (`3σ < 0.33 mJy/beam`) before brightening at `+1033.5 d` (`2024-07-24`) to `4.018 ± 0.126 mJy/beam` (`4.355 mJy` integrated, `32.0σ`, SE `iter3`; `4.221 mJy/beam` in QL) `0.061″` from the DR10 nucleus, yielding `L_3GHz = 5.36 × 10²⁹ erg s⁻¹ Hz⁻¹` and an inverted late-time spectrum `α = +1.00 ± 0.12` (`1.37–3 GHz`) while calibrators hold steady within `~10–25%` peak-to-trough.

| Epoch / Band | Survey / Tile | Offset (d) | Peak Flux (mJy/beam) | S/N |
|---|---|---:|---:|---:|
| VLASS 2.2 SE (3 GHz) | `T17t02.J010941+273000` | `+74.3` | `0.131 ± 0.111` | `1.2σ` |
| ASKAP mid-1 (1.37 GHz) | `RACS_0100+28` | `−269.5` | `0.036 ± 0.183` | `0.2σ` |
| VLASS 3.2 SE (3 GHz) | `T17t02.J010941+273000` | `+1033.5` | `4.018 ± 0.126` | `32.0σ` |
| ASKAP mid-2 (1.37 GHz) | `RACS_0100+28` | `+1139.7` | `1.835 ± 0.157` | `11.7σ` |

## Discussion

This three-year self-absorbed radio rise matches late-time synchrotron rebrightenings seen in roughly 40% of tidal disruption events as a delayed outflow or wide-angle shock sweeps up dense circumnuclear gas, though an obscured AGN outburst cannot yet be ruled out. Guillochon ([Skydex follow-up, 23 December 2026](https://skydex.org/at2021yky-delayed-ghz-radio-rebrightening#followup-inband-spectrum-archives)) finds a slope of `+1.6 ± 0.25` inside the VLASS band on `2024-07-24` alone, so the inverted spectrum does not depend on combining dates, and an outflow of about `0.05c` launched at the flare would suffice: the late detection does not prove a late launch. Key caveats are the `106 d` separation between the VLASS 3.2 and late ASKAP epochs (making `α = +1.00` non-simultaneous), our omission of `12` mosaic coadd or off-edge `NaN` ASKAP cutouts, and an upstream server timeout on new local ATLAS forced photometry (already published through MJD 61209 in Pandey et al. 2026). Simultaneous multi-band VLA imaging across `1–22 GHz` (`L` through `K` bands) will measure the instantaneous synchrotron self-absorption turnover frequency and peak flux, cleanly separating an expanding TDE blastwave from weak AGN variability.

## Corrections

- **2026-12-26:** version 2 of arXiv:2608.06462 (22 December 2026) also reports the VLASS detection; only the ASKAP rise and the 1.37–3 GHz slope are new here.
