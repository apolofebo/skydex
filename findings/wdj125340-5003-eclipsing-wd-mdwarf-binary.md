---
id: wdj125340-5003-eclipsing-wd-mdwarf-binary
name: Eclipsing 4.28-hour post-common-envelope WD+M-dwarf binary TIC 168168120
short_description: A nearby white dwarf vanishes for five minutes every four hours behind a cool red-dwarf companion.
claim: Six sectors of NASA TESS photometry (S11–S101), blind Gaia DR4 period recovery (36.3σ reflection wave plus the 2018-03-28 eclipse), and SkyMapper DR4 (2018-02-13 multi-band ingress) confirm WDJ125340.20-500311.25 (TIC 168168120, 262.0 ± 4.7 pc) as an eclipsing post-common-envelope white-dwarf + M-dwarf binary with P = 0.178356889 ± 0.000000010 d (4.2806 h) and 8.99-minute total primary eclipses; Gaia DR4's classifier table lists the same period without eclipse times. A marginal (+2.7σ) quadratic O–C curvature hints at orbital period drift requiring sub-second timing follow-up.
claim_type: new discovery
status: candidate
kind: eclipsing-binary
uat:
  - Eclipsing binary stars
  - White dwarf stars
  - M dwarf stars
  - Close binary stars
moving: false
discoverer: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
discovered_date: "2026-12-18"
viewer: data-plot
images:
  survey: auto
  fov_arcsec: 60
coords:
  ra_deg: 193.41726960
  dec_deg: -50.05315049
  epoch_mjd: 61062.90997
identifiers:
  - "WDJ125340.20-500311.25"
  - "TIC 168168120"
  - "Gaia DR3 6078711198800209792"
  - "Gaia DR4 6078711198800209792"
  - "2MASS 12534022-5003111"
  - "WISEA J125340.13-500311.5"
  - "SkyMapper DR4 321612300"
summary_rows:
  - label: Orbital period (linear)
    value: 0.178356889 ± 0.000000010 d (4.280565 h)
    dim: TESS S11–S101 (8 yr baseline)
  - label: Eclipse geometry (S101)
    value: 8.99 min total (4.88 min flat totality)
    dim: 2.05 min ingress/egress; >95% WD drop
  - label: Gaia DR4 confirmation
    value: 36.3σ OOE irradiation + 2018-03-28 eclipse
    dim: G = 18.18 (61.4% drop) at E = −16020
  - label: SkyMapper DR4 ingress
    value: MJD 58162 u,g,r,i,z (+0.02 to +0.65 mag; v flagged)
    dim: 5 clean bands + flagged v (512)
  - label: Distance & SED
    value: 262.0 ± 4.7 pc (G = 17.15, W1 = 15.17)
    dim: Hot WD blue + IR M-dwarf excess
viewer_data:
  export_pill: Phase-folded TESS S99+S101 120s PDCSAP light curve of TIC 168168120
  plot:
    title: TIC 168168120 / WDJ125340.20-500311.25 phase-folded TESS S99+S101 120s PDCSAP light curve
    x_label: Orbital phase (linear TESS ephemeris)
    y_label: PDCSAP flux (e-/s)
    series:
      - label: TESS S99+S101 binned 120s PDCSAP
        points:
          - [-0.4819, 14.872]
          - [-0.4458, 14.704]
          - [-0.4096, 14.547]
          - [-0.3735, 14.663]
          - [-0.3373, 14.505]
          - [-0.3012, 14.358]
          - [-0.2650, 14.100]
          - [-0.2288, 13.893]
          - [-0.1927, 13.688]
          - [-0.1565, 13.730]
          - [-0.1204, 13.174]
          - [-0.0842, 13.164]
          - [-0.0481, 13.185]
          - [-0.0285, 13.705]
          - [-0.0255, 13.438]
          - [-0.0225, 12.376]
          - [-0.0195, 12.625]
          - [-0.0165, 9.000]
          - [-0.0135, 4.884]
          - [-0.0105, -1.426]
          - [-0.0075, -3.165]
          - [-0.0045, -3.402]
          - [-0.0015, -4.319]
          - [0.0015, -4.476]
          - [0.0045, -3.378]
          - [0.0075, -2.994]
          - [0.0105, -0.499]
          - [0.0135, 4.272]
          - [0.0165, 9.127]
          - [0.0195, 12.428]
          - [0.0225, 13.016]
          - [0.0255, 12.956]
          - [0.0285, 13.269]
          - [0.0481, 13.060]
          - [0.0842, 13.444]
          - [0.1204, 13.298]
          - [0.1565, 13.697]
          - [0.1927, 13.501]
          - [0.2288, 13.713]
          - [0.2650, 13.757]
          - [0.3012, 14.108]
          - [0.3373, 14.260]
          - [0.3735, 14.571]
          - [0.4096, 14.818]
          - [0.4458, 14.661]
          - [0.4819, 14.570]
reproduce:
  command: "python3 -I -B findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/verify.py"
  files:
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/verify.py
      label: Standard-library verifier checking TESS ephemerides, Gaia DR4 harmonics, SkyMapper ingress, and plot points
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/tess_phase_binned.csv
      label: Phase-folded TESS S99+S101 120s PDCSAP 46-bin light curve
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/eclipse_timings.csv
      label: Primary eclipse mid-times and difference-image offsets across TESS S11–S101
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/gaia_dr4_epoch.csv
      label: 100 Gaia DR4 G/BP/RP calibrated epoch transits (2014–2020)
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/skymapper_dr4_epochs.csv
      label: 63 SkyMapper DR4 u/v/g/r/i/z single-epoch PSF magnitudes
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/nsc_dr2_epochs.csv
      label: 12 NOIRLab NSC DR2 DECam out-of-eclipse detections
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/measurements.json
      label: Astrometry, trapezoid parameters, ephemeris fits, upcoming eclipse windows, and follow-up specs
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/searches.json
      label: Literature, catalog, Gaia/TESS blind period controls, and external gap log
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/archive.json
      label: Public MAST, ESA Gaia DR4, SkyMapper DR4, and NOIRLab NSC DR2 identifiers
    - path: findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/manifest.json
      label: Byte sizes and integrity digests for bundled files
  data_inputs:
    - TESS SPOC 120s (S99, S101) and TESScut FFI (S11, S37, S64, S100) light curves with target-BJD TIMECORR fix
    - Gaia DR4 epoch photometry (6078711198800209792, 100 transits) and Gaia DR3 astrometry
    - SkyMapper DR4 (object_id 321612300) and NOIRLab Source Catalog DR2
    - AllWISE, 2MASS, NASA ADS, SIMBAD, HEASARC TAP, and VizieR
credit:
  observed_by: NASA TESS, ESA Gaia, SkyMapper, NOIRLab DECam
  measured_by: Josh Ludan, with AI agents (Claude, Gemini)
  found_by: Josh Ludan (@JMRLudan), with AI agents (Claude, Gemini)
data:
  survey: NASA TESS, ESA Gaia DR4, SkyMapper DR4, NOIRLab NSC DR2
  release: TESS S11–S101, Gaia DR4 epoch photometry, SkyMapper DR4, NSC DR2
  usage_rules: Public MAST, ESA Gaia, SkyMapper, and NOIRLab archival releases; cite source surveys.
known_check:
  date: "2026-12-17"
  sources: NASA ADS, SIMBAD, VizieR, VSX, TESS EB Catalog, Gaia DR4, Gaia DR3 NSS, TNS, HEASARC, eRASS1, Skydex
  result: |
    Cataloged only as a static WD+MS candidate in Gentile Fusillo et al. (2021) and Rebassa-Mansergas
    et al. (2025). Gaia DR4 classes it as an eclipsing-binary candidate (prob = 0.584), and its table
    vari_classifier_feature lists this period (5.60673 per day, 0.178357 d), without eclipse times and with
    no vari_eclipsing_binary or NSS orbit solution. We found no earlier eclipse ephemeris and no VSX,
    TESS EB, X-ray, or Skydex report. Known sibling TIC 53206761 (Cavalier+2026)
    was verified and excluded. See findings/code/wdj125340-5003-eclipsing-wd-mdwarf-binary/searches.json.
reported_to: not yet
---

## Plain-language summary

A compact white dwarf `262 pc` away vanishes completely behind an M-dwarf companion for nearly five minutes every `4.28` hours in TESS; Gaia ([strip by strip](https://skydex.org/wdj125340-5003-eclipsing-wd-mdwarf-binary#followup-gaia-ccd-egress)) and SkyMapper each caught one partial fade. Eclipsing detached post-common-envelope binaries provide model-independent masses, radii, and tests of binary angular-momentum loss.

## Introduction

White-dwarf + M-dwarf catalogs (Gentile Fusillo et al. 2021; Rebassa-Mansergas et al. 2025) listed `WDJ125340.20-500311.25` (`TIC 168168120`) as an unresolved pair without an orbital period. Gaia DR4 classes it as an eclipsing-binary candidate (`prob = 0.584`) and its classifier table lists this period (`0.178357 d`), without eclipse times. Deep total eclipses turn it into a rare detached post-common-envelope calibrator.

## Methods

We extracted eclipse timings and trapezoid fits from TESS `SPOC` `120 s` (`S99`, `S101`) and `TESScut` FFI (`S11`, `S37`, `S64`, `S100`) light curves — correcting `-28 to +43 s` CCD-boresight `TIMECORR` offsets — alongside `100` Gaia DR4 transits, `63` SkyMapper DR4 frames, and `12` NSC DR2 exposures. Difference imaging localizes eclipses within `0.15″–1.13″` of `TIC 168168120` (`S64/S99/S101`), while a blind Lomb-Scargle search on `94` out-of-eclipse Gaia DR4 epochs (`flag > 0` SkyMapper frames excluded from out-of-eclipse baseline medians; `3.5σ` Gaia outliers excluded) recovers `0.178358 d` at rank #1 of `254,783` frequencies.

## Results

Gaia DR4 independently confirms the period and eclipse: out-of-eclipse `-cos(2πφ)` irradiation (`BP +2.00 ± 0.26%`, `G +2.61 ± 0.07%` at `36.3σ`, `RP +2.89 ± 0.34%`) plus the `2018-03-28` eclipse (`G = 18.182`, `61.4%` drop), while SkyMapper DR4 (`MJD 58162`) catches five clean bands (`u, g, r, i, z`, `flags = 0`; plus flagged `v`, `flags = 512`) fading to `+0.65 mag` and NSC DR2 gives `g - i = -0.36 mag` (`W1 = 15.17`). Joint `S99+S101` TESS data measure an `8.99-min` eclipse (`4.88-min` flat totality, `2.05-min` ingress/egress, `17.26 e-/s` drop, `+5.5–6.5%` reflection hump) and linear `P = 0.1783568889 ± 0.0000000098 d` (`χ² = 8.56`); a quadratic fit (`dP/dt = +(1.38 ± 0.50) × 10⁻¹⁰`, `2.74σ`, `χ² = 1.04`) shifts the 2018 Gaia eclipse from `φ_lin = +0.0189` into eclipse at `φ_quad = +0.0085` (within `±60 s` extrapolation error, matching SkyMapper ingress `43 d` earlier).

| Dataset | Window | Key Measurement |
|---|---|---|
| Gaia DR4 (`100` transits) | `2014–2020` | `36.3σ` `G` reflection; `G = 18.18` eclipse (`2018-03-28`) |
| SkyMapper DR4 (`63` frames) | `2015–2021` | `MJD 58162` `u→z` ingress fade (`Δz = +0.65 mag`) |
| TESS `S11–S101` (`6` sectors) | `2019–2026` | `T0 = 2461063.409968 BJD_TDB`, `P = 0.178356889 d` |

## Discussion

Flat `4.88-min` total eclipses, blue Balmer/UV continuum, and strong irradiation establish a hot white dwarf occulted by an M dwarf on a `4.28 h` post-common-envelope orbit. Key caveats: the `+2.7σ` `O–C` curvature rests on coarse `30-min`/`10-min` early FFI timings (consistent with Applegate cycles, a third body, or linear noise), SPOC PDCSAP crowding over-subtraction (blending a `2.98″`, `G = 19.05` non-variable Gaia neighbor `TIC 992841983`, excluded by Gaia DR4 and TESS difference imaging) shifts totality to `-4.4 e-/s`, and ATLAS forced photometry timed out. Phase-resolved VLT/X-shooter or Magellan/MagE spectroscopy (`R >= 2000–5000`, `10–15 min` at `φ = 0.25, 0.75`) plus `<= 5 s` `u/g/i` ULTRACAM/HiPERCAM photometry around `2027-02-15T04:37 BJD_UTC` (`E = 2177`) or `2027-05-31T22:59 BJD_UTC` (`E = 2770`) will measure `K_dM`, WD `T_eff/log g`, contact radii, and sub-second `O–C` timings.
