---
id: ztf21aaoeqai-unreported-optical-radio-transient
name: Optically unreported flare ZTF21aaoeqai, a candidate radio-luminous supernova with a +9.5σ GHz turn-on in a faint galaxy
short_description: A month-long optical flare in a faint galaxy, a supernova candidate, was followed by years of bright radio emission.
claim: ASKAP RACS (−0.17 to 2.61 mJy/beam at 1.37 GHz, +9.49σ) and VLASS (< 0.43 to 3.26 mJy/beam at 3 GHz, 23.8σ) reveal a >3.5-year, flat-spectrum (α = +0.29 ± 0.10) radio transient following the unreported 32-day optical flare ZTF21aaoeqai (r_peak = 18.97 ± 0.10, Δr = +3.70 mag, no TNS report). It lies 0.15″ from a compact r = 22.67, W1-undetected galaxy and 2.17″ from the nearest Gaia star; the flare's rapid reddening favours a radio-luminous supernova over a tidal disruption, but an active nucleus or off-axis jet remains possible.
claim_type: new discovery
status: candidate
kind: radio-transient
uat:
  - Radio transient sources
  - Extragalactic radio sources
  - Optical bursts
  - Supernovae
moving: false
discoverer: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
discovered_date: "2026-12-18"
viewer: data-plot
images:
  survey: legacy
  fov_arcsec: 60
coords:
  ra_deg: 168.66905360
  dec_deg: -24.86670824
  epoch_mjd: 60587.67655
identifiers:
  - "ZTF21aaoeqai"
  - "VLASS J111440.57-245200.1"
  - "RACS_1125-23_4660"
  - "RACS_1119-25_8004"
  - "DESI DR10 1685m247-4180"
summary_rows:
  - label: ZTF21aaoeqai (TNS empty)
    value: r_peak = 18.966 ± 0.097 (Δr = +3.70 mag)
    dim: MJD 59278–59310 (g_peak = 19.37)
  - label: ASKAP 1.37 GHz rise
    value: -0.17 → 2.61 mJy/beam (+9.49σ)
    dim: RACS_1125-23 (−55 d to +1331 d from r peak)
  - label: VLASS 3.0 GHz rise
    value: < 0.43 → 2.61 → 3.26 mJy/beam (23.8σ)
    dim: 2019–2024 (4.00 mJy integrated)
  - label: Host galaxy (DR10)
    value: REX r = 22.669, g = 23.151 (shape_r = 0.54″)
    dim: W1 undetected; PS1 absent
  - label: Foreground star offset
    value: 2.170″ from Gaia DR3 3533066554688992128
    dim: ZTF alert sep 0.04″–0.49″
viewer_data:
  export_pill: ASKAP and VLASS radio light curve of ZTF21aaoeqai / J111440-2452
  plot:
    title: ZTF21aaoeqai / VLASS J111440.57-245200.1 multi-epoch radio light curve
    x_label: MJD
    y_label: Peak flux density (mJy/beam)
    series:
      - label: ASKAP RACS_1125-23 / 1102-23 (0.89–1.66 GHz)
        points:
          - [59234.9, -0.173]
          - [59588.9, 2.851]
          - [59674.6, 1.607]
          - [60313.9, 2.762]
          - [60621.0, 2.608]
      - label: VLASS 3 GHz (Quick Look)
        points:
          - [58670.9, 0.064]
          - [59615.4, 2.605]
          - [60587.7, 3.256]
reproduce:
  command: "python3 -I -B findings/code/ztf21aaoeqai-unreported-optical-radio-transient/verify.py"
  files:
    - path: findings/code/ztf21aaoeqai-unreported-optical-radio-transient/verify.py
      label: Standard-library verifier checking ASKAP +9.49 sigma rise, VLASS growth, 2024 SED, delta-r, and plot points
    - path: findings/code/ztf21aaoeqai-unreported-optical-radio-transient/radio_photometry.csv
      label: VLASS1.2–3.2 cutout fits and 21 CASDA ASKAP forced-photometry rows
    - path: findings/code/ztf21aaoeqai-unreported-optical-radio-transient/measurements.json
      label: DR10 host model, ZTF21aaoeqai alerts, Gaia neighbor, and VLASS scale sources
    - path: findings/code/ztf21aaoeqai-unreported-optical-radio-transient/searches.json
      label: External archive searches, Lasair/Sherlock finding, and positive controls
    - path: findings/code/ztf21aaoeqai-unreported-optical-radio-transient/archive.json
      label: Public ALeRCE, CADC, CASDA, Legacy DR10, and Gaia archive identifiers
    - path: findings/code/ztf21aaoeqai-unreported-optical-radio-transient/manifest.json
      label: Byte sizes and integrity digests for bundled files
  data_inputs:
    - ALeRCE public ZTF alert stream (ZTF21aaoeqai) and IRSA ZTF DR light curve
    - CADC VLASS1.2, VLASS2.2, VLASS3.2 Quick Look pbcor.tt0 cutouts (T04t17.J111250-243000)
    - CSIRO CASDA ASKAP RACS native scheduling-block forced photometry (10 included SBs)
    - DESI Legacy Survey DR10 brick 1685m247 Tractor catalog and Gaia DR3
credit:
  observed_by: ZTF, CSIRO ASKAP RACS, NRAO VLASS, DESI Legacy Survey
  measured_by: Josh Ludan, with AI agents (Claude, Gemini)
  found_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
data:
  survey: ZTF, CSIRO ASKAP RACS, NRAO VLASS, DESI Legacy Survey DR10
  release: ZTF alerts, RACS native SBs, VLASS1.2–3.2 QL, Legacy DR10
  usage_rules: Public IRSA/ALeRCE, CASDA, CADC, and NOIRLab archival releases; cite source surveys.
known_check:
  date: "2026-12-17"
  sources: TNS, ALeRCE, Lasair, NED, SIMBAD, NASA ADS, Gordon+2025, VAST DR1, CASDA AS110, NVSS, PS1, eRASS1, HEASARC, Skydex
  result: |
    TNS certified empty; Lasair Sherlock misclassified ZTF21aaoeqai as Variable Star via the 2.17″
    Gaia star. Zero ADS, arXiv, Gordon+2025, NVSS, X-ray, or Skydex matches; 2022 single-epoch RACS
    entries lack variability attribution. See findings/code/ztf21aaoeqai-unreported-optical-radio-transient/searches.json.
reported_to: not yet
---

## Plain-language summary

An uncatalogued month-long optical explosion inside a faint distant galaxy was followed by a bright, long-lived centimeter radio source that remained bright with a flat-to-inverted spectrum for more than three years. A supernova with unusually strong radio emission is the favoured explanation. The optical transient slipped past supernova reporting pipelines because it was misassociated with a nearby foreground Milky Way star.

## Introduction

Connecting faint-host extragalactic optical explosions to delayed GHz radio emission isolates energetic relativistic transients, tidal disruption events, and circumstellar-interacting supernovae. Alert `ZTF21aaoeqai` (`7` detections across `32 d`, `2021 March–April`) never reached TNS because broker cross-matching (`Lasair Sherlock`) linked it to `Gaia DR3 3533066554688992128` (`2.17″` away) and labeled it a `Variable Star`.

## Methods

We combined public ALeRCE ZTF difference-imaging alerts and Legacy DR10 (`brick 1685m247`) Tractor photometry with CADC VLASS Epochs 1.2–3.2 (`3 GHz`) and native scheduling-block CSIRO ASKAP RACS cutouts (`0.89–1.66 GHz`, `2021–2024`). Two steady VLASS field sources (`F1 ≈ 6.1 mJy`, `F2 ≈ 2.2 mJy`) controlled Epoch 1.2–3.2 flux scaling, `ASKAP RACS_1125-23` (`1367.5 MHz`) and paired tile `RACS_1102-23` isolated same-tile turn-on significance, and individual alert astrometry was tested against both the DR10 galaxy and the Gaia star.

## Results

ASKAP native photometry at `1367.5 MHz` confirms a `+9.49σ` same-tile rise (`+8.70σ` on `RACS_1102-23`), from `-0.173 ± 0.197 mJy/beam` (`43.5 d` pre-flare, `2021-01-20`) to `2.608 ± 0.217 mJy/beam` (`12.0σ`, `2024-11-07`) after 2022 and early-2024 detections. VLASS `3 GHz` rises in parallel from `< 0.43` (`2019-07-06`) to `2.605 ± 0.124` (`2022-02-05`) and `3.256 ± 0.137 mJy/beam` (`3.996 mJy` integrated, `23.8σ`, `2024-10-04`), giving a flat-to-inverted 2024 spectrum (`α = +0.29 ± 0.10` peak from the paired-tile `1.37 GHz` weighted mean `2.58 mJy/beam` `33 d` after VLASS 3.2). `ZTF21aaoeqai` (`r_peak = 18.966 ± 0.097`, `Δr = +3.70 mag`, `Δg = +3.78 mag`) sits `0.04″–0.49″` from VLASS (`0.15″` from compact `shape_r = 0.543″`, `W1`-undetected DR10 `REX` galaxy `r = 22.669`), `2.17″` from the foreground star.

| Band / Survey | Epoch (MJD) | Peak Measurement | Offset (″) |
|---|---|---|---:|
| VLASS 1.2 (3 GHz) | `58670.9` | `0.064 ± 0.144 mJy/bm` (`< 3σ`) | `—` |
| ASKAP `SB21675` (1.37 GHz) | `59234.9` | `-0.173 ± 0.197 mJy/bm` (`−43.5 d`) | `—` |
| ZTF21aaoeqai `r` peak | `59290.3` | `18.966 ± 0.097 mag` (`Δr = +3.70`) | `0.15″` |
| VLASS 3.2 (3 GHz) | `60587.7` | `3.256 ± 0.137 mJy/bm` (`23.8σ`) | `0.15″` |
| ASKAP `SB67626` (1.37 GHz) | `60621.0` | `2.608 ± 0.217 mJy/bm` (`12.0σ`; `+9.49σ` rise) | `—` |

## Discussion

Erupting by `~3.7–3.8 mag` in a `W1`-silent `r = 22.7` galaxy and sustaining flat-to-inverted (`α = +0.29 ± 0.10`) GHz emission past `+1300 d` disfavors an unrelated star or bright dust-rich AGN. The rapid reddening favors a radio-luminous supernova over a tidal disruption, which usually stays blue. `g − r` rose from `0.40` to `1.44` in `19 d`, and an SN 1998bw template at `z = 0.1` gives `χ² = 114` for `104` ATLAS and ZTF points (Wolk, [Skydex follow-up, 19 December 2026](https://skydex.org/ztf21aaoeqai-unreported-optical-radio-transient#followup-radio-brightening-2026)). In MOSFiT fits a tidal disruption (`χ² = 172` for `121` points, `155` with wider limits) does worse than four supernova models (`125–136`; Guillochon, [Skydex follow-up, 24 December 2026](https://skydex.org/ztf21aaoeqai-unreported-optical-radio-transient#followup-mosfit-model-comparison)). An off-axis jet or a faint/high-redshift flaring AGN remains possible, the latter given shallow unWISE depth near the `2.17″` star. Caveats include unknown redshift, star blending in unsubtracted IRSA ZTF DR/NEOWISE frames, and `11` dropped mosaic/edge ASKAP rows. Optical spectroscopy of the `r = 22.67` galaxy (`objid 4180`; VLT/FORS2, Magellan/IMACS, or Keck/LRIS) plus simultaneous `1–18 GHz` VLA imaging will measure the redshift and test whether the flat-to-inverted radio spectrum is turning optically thin.

## Corrections

- **2026-12-26:** the flare's reddening favours a supernova over a tidal disruption; name, claim and Discussion now say so.
