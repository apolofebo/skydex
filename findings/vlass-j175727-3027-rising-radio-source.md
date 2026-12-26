---
id: vlass-j175727-3027-rising-radio-source
name: "VLASS J175727.70−302751.6"
short_description: "A compact radio source toward the Galactic bulge, absent in 2018, has risen steadily in VLASS and ASKAP since 2020."
claim: >-
  VLASS J175727.70−302751.6 is a compact radio source toward the Galactic bulge (l = 0.00°, b = −2.99°), listed
  in the RACS-high and RACS-low3 catalogues, whose rise has not been reported before. At 3 GHz, VLASS did not detect it in February 2018 (< 0.42 mJy/beam, 3σ),
  then measured 0.89 mJy/beam in November 2020, 4.65 in June 2023 and 8.52 in February 2026.
  ASKAP independently shows the rise at the same position. On the same RACS tile at 1367.5 MHz it went from
  −0.02 ± 0.21 mJy/beam (December 2020) to 3.50 ± 0.21 (October 2024), an 11.8σ increase. At 887.5 MHz it rose
  smoothly from about 0.7 to 2.6 mJy/beam between 2022 and 2026, with no flares or period at 1-day to 1-month cadence.
  The spectrum is inverted (α ≈ +1 to +1.6 between 0.9 and 3 GHz) and appears to flatten with time (about 3σ).
  The source is unresolved (≲ 1″) with |V|/I < 16% (3σ). ATLAS saw no optical outburst. The nearest Gaia DR3 star,
  1.42″ away, is excluded as the radio source at ≥ 5σ; a fainter DECaPS2 star (i = 21.4), 0.42″ away, is not. No X-ray source is catalogued at the position, and no
  public X-ray pointing or survey data follow the onset.
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
discovered_date: "2026-12-17"
viewer: data-plot
images:
  cutout: null
  survey: legacy
  fov_arcsec: 36
coords:
  ra_deg: 269.36542495
  dec_deg: -30.46432785
  epoch_mjd: null
identifiers:
  - "VLASS J175727.70-302751.6"
  - "RACS_1800-32_2082"
  - "RACS_1800-32_5432"
summary_rows:
  - label: "VLASS · 3 GHz"
    value: "−0.06 ± 0.14 to 8.52 ± 0.16 mJy/beam"
    dim: "February 2018 to February 2026, with 0.89 (November 2020) and 4.65 (June 2023). Fixed-position beam fits."
  - label: "ASKAP RACS · 1367.5 MHz, same tile"
    value: "−0.02 ± 0.21 to 3.50 ± 0.21 mJy/beam"
    dim: "December 2020 to October 2024, +11.8σ (map noise)"
  - label: "ASKAP VAST and Baade's Window · 887.5 MHz"
    value: "0.70 ± 0.08 to 2.58 ± 0.10 mJy/beam"
    dim: "54 images, November 2022 to February 2026. Smooth rise; no flares or period."
  - label: "Spectral index, 0.9–3 GHz"
    value: "+1.45 to +0.98"
    dim: "June 2023 to February 2026. Change −0.48 ± 0.13, or ± 0.21 with scintillation."
  - label: "Nearest Gaia DR3 star"
    value: "Gaia DR3 4056199382432656384, 1.42″"
    dim: "Excluded as the radio position at ≥ 5σ (VLASS systematic 0.21″ per axis); a DECaPS2 star 0.42″ away (i = 21.4) is not excluded"
viewer_data:
  export_pill: "A compact radio source toward the Galactic bulge, absent in 2018, rose to 8.5 mJy at 3 GHz by 2026. ASKAP shows the same rise (11.8σ at 1367.5 MHz)."
  plot:
    mode: timeseries
    title: "Radio brightness at the fixed position by telescope and band"
    x_label: "Observation start (MJD, UTC)"
    y_label: "Value at the position (mJy/beam)"
    y_ref: 0
    y_min: -0.6
    y_max: 9.2
    series:
      - label: "VLASS 3 GHz"
        color: "#2963b9"
        style: points
        points:
          - [58164.607, -0.058, 0.139]
          - [59154.897, 0.887, 0.144]
          - [60110.310, 4.648, 0.128]
          - [61074.644, 8.523, 0.160]
      - label: "RACS 1367.5 MHz, tile RACS_1800-32"
        color: "#d5741c"
        style: points
        points:
          - [59211.188, -0.023, 0.212]
          - [60613.348, 3.497, 0.210]
      - label: "RACS 1655.5 MHz, tile RACS_1800-32"
        color: "#be502c"
        style: points
        points:
          - [59609.037, 1.047, 0.259]
      - label: "RACS 943.5 MHz, tile RACS_1800-32"
        color: "#8a6d1f"
        style: points
        points:
          - [60307.185, 1.436, 0.273]
      - label: "RACS 887.5 MHz"
        color: "#6854a1"
        style: points
        points:
          - [58795.140, -0.151, 0.260]
          - [59677.886, 0.357, 0.188]
          - [59721.726, 0.566, 0.213]
      - label: "VAST and Baade's Window 887.5 MHz"
        color: "#008575"
        style: points
        points:
          - [59897.320, 0.642, 0.236]
          - [59902.279, 0.624, 0.233]
          - [59921.150, 0.924, 0.254]
          - [59950.151, 0.430, 0.265]
          - [59965.073, 0.837, 0.240]
          - [59979.091, 0.810, 0.218]
          - [59980.092, 0.494, 0.232]
          - [59994.943, 0.808, 0.313]
          - [59998.057, 0.780, 0.244]
          - [60009.915, 0.434, 0.248]
          - [60025.874, 0.686, 0.229]
          - [60040.841, 0.728, 0.304]
          - [60055.788, 0.763, 0.225]
          - [60070.752, 0.739, 0.265]
          - [60085.713, 0.804, 0.193]
          - [60097.673, 1.015, 0.230]
          - [60107.674, 0.667, 0.230]
          - [60116.627, 0.755, 0.209]
          - [60117.680, 0.481, 0.215]
          - [60129.602, 1.073, 0.245]
          - [60146.559, 1.171, 0.209]
          - [60167.584, 1.087, 0.257]
          - [60184.521, 0.719, 0.256]
          - [60199.380, 0.835, 0.238]
          - [60219.434, 0.795, 0.237]
          - [60235.296, 0.659, 0.268]
          - [60249.331, 1.026, 0.244]
          - [60266.284, 0.883, 0.230]
          - [60404.900, 1.341, 0.260]
          - [60419.876, 1.863, 0.235]
          - [60435.827, 1.706, 0.271]
          - [60450.802, 1.432, 0.248]
          - [60474.664, 1.431, 0.316]
          - [60489.707, 1.656, 0.212]
          - [60504.632, 1.895, 0.233]
          - [60523.604, 1.971, 0.090]
          - [60526.599, 1.826, 0.091]
          - [60527.607, 1.778, 0.085]
          - [60529.530, 1.840, 0.080]
          - [60534.560, 1.769, 0.091]
          - [60535.368, 1.780, 0.094]
          - [60535.561, 1.805, 0.241]
          - [60536.547, 1.788, 0.085]
          - [60538.479, 1.720, 0.089]
          - [60539.490, 1.679, 0.080]
          - [60540.357, 1.859, 0.081]
          - [60557.436, 1.600, 0.295]
          - [60573.459, 2.159, 0.256]
          - [60605.327, 1.789, 0.247]
          - [61076.139, 2.455, 0.220]
          - [61077.118, 2.699, 0.203]
          - [61078.061, 2.214, 0.213]
          - [61079.032, 2.883, 0.226]
          - [61080.058, 2.650, 0.208]
reproduce:
  command: "python3 -I -B findings/code/vlass-j175727-3027-rising-radio-source/verify.py"
  files:
    - path: findings/code/vlass-j175727-3027-rising-radio-source/verify.py
      label: "Standard-library verifier: selected arithmetic checks (significances, 887.5 MHz series statistics, spectral indices, astrometric offset, polarisation limit, model unit checks, plot points)"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/measurements.json
      label: "VLASS per-epoch values, field sources, VLBI calibrator offsets, Gaia star row, list of access-denied ASKAP products"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/askap_stokes_i.csv
      label: "102 ASKAP Stokes I measurements: product, CASDA cube ID, date, band, value, local rms"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/askap_polarisation.csv
      label: "26 ASKAP Stokes V, Q and U measurements"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/models.json
      label: "Reported SED fit statistics, model physics and scintillation estimates (not refitted)"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/archive.json
      label: "Archive retrieval steps (CADC, CASDA) and ancillary results"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/searches.json
      label: "Novelty search records"
    - path: findings/code/vlass-j175727-3027-rising-radio-source/manifest.json
      label: "SHA-256 digests of the six bundled data files"
  data_inputs: >-
    VLASS Quick Look Stokes I tile T03t27.J175828-303000, epochs 1.1–4.1, from CADC caom2ops/sync
    (ID = product URI, CIRCLE = 269.36542495 −30.46432785 0.3); product URIs are in archive.json. RFC 2025a calibrator
    cutouts from the same service (radius 0.02°). ASKAP images from CASDA: ObsCore query
    1=CONTAINS(POINT('ICRS',269.36542495,−30.46432785), s_region), then Casda.cutout per image (radius 90″ for RACS,
    100″ for VAST, Baade's Window and other projects), selected by obs_publisher_did = cube ID in the two CSV files.
    No image pixels are bundled.
credit:
  observed_by: "VLA Sky Survey (VLASS, NRAO) and CSIRO ASKAP (RACS, VAST, Baade's Window and other project teams)"
  measured_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
  found_by: "Josh Ludan (@JMRLudan), with AI agents (Claude, Codex)"
data:
  survey: "VLASS and ASKAP (RACS, VAST, Baade's Window)"
  release: "VLASS Quick Look epochs 1.1–4.1 via CADC. RACS-low1, low2, low3, mid, mid2 and high, VAST, Baade's Window, SMARTIE, LTR and B45 continuum images via CASDA."
  usage_rules: >-
    Only derived measurements and code are attached; no image pixels are redistributed. Obtain the original
    images from the archives under their survey terms. The National Radio Astronomy Observatory is a facility
    of the National Science Foundation operated under cooperative agreement by Associated Universities, Inc.
    We used the Canadian Astronomy Data Centre and the CSIRO ASKAP Science Data Archive. ASKAP is part of the
    Australia Telescope National Facility. This work uses data from Inyarrimanha Ilgari Bundara, the CSIRO
    Murchison Radio-astronomy Observatory. We acknowledge the Wajarri Yamaji People as Traditional Owners and
    native title holders of the Observatory site. Ancillary checks use ATLAS forced photometry, Gaia DR3,
    VVV/VIRAC2, VPHAS+, GLIMPSE, the RFC VLBI catalogue, NVSS (SkyView) and HEASARC.
known_check:
  date: "2026-12-17"
  sources:
    - >-
      All times UTC on 2026-12-17; full records in searches.json. Skydex: all 15,842 text files under findings in a
      local clone of main (commit f8aa46ed) plus local unpublished drafts were scanned for J175727, J1757-30,
      J1757.4-30, 17:57:27, 17 57 27, 17h57m27, 302751.6, G359.99, the Gaia DR3 and VIRAC2 IDs, and every decimal
      RA/Dec pair within 60″ (10:30). No match; two J175727 strings belong to unrelated objects at Dec +65° and −46°.
      The same scan at VLASS J213155.48−104842.8 found that entry (positive control). The public llms.txt index and
      the member lists of the three multi-object VLASS entries had no match (10:0x).
    - >-
      TNS: a 60″ cone at 10:13:45 returned 0 objects, bracketed by AT 2021jve controls at 10:12:42 and 10:14:47 that
      both returned it. A 300″ cone (10:15:49) also returned 0, but the following control returned only a header, so
      that null is not certified.
    - >-
      SIMBAD: CDS hosts returned HTTP 404; the CfA mirror (10:10, Sgr A* control returned) has nothing within 22″
      (nearest OGLE BLG-ECL-208761 at 22.4″). NED (1′, 10:01): 2MASS/WISE sources and 2CXO J175731.3−302735 at
      49.8″ only. VSX (B/vsx, 08:2x): nearest variable 8.3″; rechecked at the IDIA mirror (14:40 UTC): 8.32″.
      ATNF pulsar catalogue: none within 5′ (J1745−2900 control returned).
    - >-
      NASA ADS full text (10:20): full:"J175727" returned three records, two about PSR J1757−27 (Dec −27°) and an
      ASAS-SN red-giant period study (2019JAVSO..47..202P; screened through VSX, table not read). full:"J1757-30"
      returned two Euclid ultracool-dwarf papers (WISEA J175730.71+674138.4) and the same ASAS-SN study. J1757-3027,
      J1757-302, J175727.7-302751, J1757.4-3027, 1757-3027, 175727-302751, "VAST J1757" and the Gaia DR3 ID returned
      zero. Earlier coordinate-string and ATel searches (08:48–08:52) found no relevant record.
    - >-
      Zenodo (09:58–10:00): J175727, 175727.7-302751 and J175727.70-302751.6 returned zero; J1757-3027 gave HTTP 504.
      arXiv API metadata (10:01): J175727, J1757-3027 and J1757-302 returned zero. Published samples checked by
      position, none within 2.7°: the VAST Galactic Centre pilot, VAST Galactic radio transients (2026), ASKAP
      J173608.2−321635, three GCRTs, two 2026 VLASS transients, MWA GPM named sources and GLEAM-X DR1/DR2. The
      2026 VAST extreme-scattering-event sample (arXiv 2610.37464, 10:40) uses extragalactic VAST fields; its listed
      sources lie at Dec 0° to +10°, the nearest 30.9° away.
    - >-
      Skydex checker, online run 10:36: no internal duplicate; no Gaia DR4 black-hole candidate, DR3/DR4 NSS orbit or
      DR4 planet within 15–20″, no confirmed exoplanet within 30″ and no ALeRCE/ZTF object within 15″. Gaia DR3
      listed bright field stars (G 17.7–17.8 at 11.6–13.3″) in this crowded bulge field. SIMBAD and VSX returned
      HTTP 404 and NED timed out.
  result: >-
    The Gaia/VVV star, the OGLE variables at ≥ 22″ and the Chandra source at 49.8″ were known. The radio source
    is listed in RACS-high (RACS_1800-32_2082) and RACS-low3 (RACS_1800-32_5432); no previous report of its rise was
    found in the searches listed. Indexing is incomplete, so priority is provisional;
    refresh these checks if posting later.
reported_to: "not yet"
---

## Evidence

**VLASS (3 GHz).** Fixed-position beam fits give −0.06 ± 0.14 mJy/beam on 2018-02-15 (3σ limit 0.42), 0.89 ± 0.14 on 2020-11-01 (6.1σ), 4.65 ± 0.13 on 2023-06-15 and 8.52 ± 0.16 on 2026-02-03. Six isolated field sources give per-epoch zero points within 1–2% of unity (5–8% for an earlier set of five).

**ASKAP RACS (1367.5 MHz, same tile RACS_1800-32).** It went from −0.02 ± 0.21 mJy/beam (2020-12) to 3.50 ± 0.21 (2024-10), a change of +3.52 ± 0.30 (**11.8σ**, map noise). The same-epoch RACS-mid1 mosaic gives 0.26 ± 0.18 (change 11.7σ); adjacent 2021-01 mosaics give 0.25–0.30 ± 0.18 (tiles 0.76 ± 0.39, 1.28 ± 0.60).

**ASKAP 887.5 MHz series.** In 54 VAST and Baade's Window images (rms < 0.4 mJy/beam), epoch means rise from 0.70 ± 0.08 (2022-11 to 2023-02) to 2.58 ± 0.10 mJy/beam (2026-02). A line (0.71 mJy/beam per year) fits with χ²/dof 1.09 (constant: 10.1). No adjacent pair differs by > 2.15σ, and residuals show no period.

**Position and size.** Corrected with VLBI calibrator J1758−3029, the 2023 and 2026 positions agree at RA 269.365372°, Dec −30.464311° (± 0.2″). Five RFC calibrators give a VLASS systematic of 0.21″ rms per axis. Its fitted size matches J1758−3029 to ≤ 0.2″: unresolved (≲ 1″). Relative to field sources it moved ≲ 0.1″ per year.

**Nearest stars.** Gaia DR3 4056199382432656384 (G 18.97, propagated to 2024.8): the radio position is 1.42″ away (1.41″ east and 0.24″ north of the star), 6.7σ with the measured systematic, so the star is not the source. Two fainter stars are closer. Gaia DR4 4056199382577584000 (G 20.78) lies 0.7–0.9″ away, 3.4σ. A blended DECaPS2 star (i = 21.4) lies 0.42″ away, only 2.0σ, and may be a counterpart; an unrelated star this bright falls that close in 15–20% of cases.

## Measured

Other RACS values (mJy/beam):

| Date | Survey, MHz | Product | Value |
|---|---|---|---:|
| 2019-11-08 | low1, 887.5 | SB10469 | −0.15 ± 0.26 |
| 2022-01-30 | high, 1655.5 | SB36711 | 1.05 ± 0.26 |
| 2023-12-29 | low3, 943.5 | SB56228 | 1.44 ± 0.27 |

**Spectral index.** Against the mean of 887.5 MHz images within ± 30 days, α = +1.45 (2023-06) and +0.98 (2026-02). The change is −0.48 ± 0.13 with map noise and 6% (ASKAP) and 5% (VLASS) calibration terms (3.5σ), or ± 0.21 (2.3σ) with refractive-scintillation terms of 6% and 12%.

**Polarisation.** At 887.5 MHz on 2024-08-01 (I = 1.97 mJy/beam), |V|/I < 16% (3σ); linear polarisation is not detected (Q = +0.12 ± 0.07, U = −0.08 ± 0.06 mJy/beam; P < 0.34, ≲ 17%, 3σ).

## Inferred

Three models remain open.

- **Extragalactic synchrotron behind the bulge**: a self-absorbed blast wave (supernova- or TDE-like) or a young radio AGN switching on. An earlier 56-point p = 3 self-absorbed fit (turnover 1.77 GHz and 9.7 mJy in 2026-02, onset late 2019) gives, at 100 Mpc, an equipartition radius of 2.6 × 10¹⁷ cm, a mean speed of 13,400 km/s and 4 × 10⁴⁹ erg. The turnover drifts slowly (ν_p ∝ t^−0.3, not t^−1); no fit finds a steep optically thin tail.
- **Galactic non-expanding synchrotron**: a compact jet from an X-ray binary or microquasar in the bulge, with a flat-to-inverted spectrum; no public X-ray data cover the rise.
- **Galactic thermal (free-free) emission**: at about 8 kpc, a uniform ionised sphere (T_e = 10⁴–10⁵ K) with radius 0.13–0.40″, speeds of 770–2,400 km/s and 2.5–9 × 10⁻³ M☉ of ionised gas, 10–100 times classical-nova ejecta, with continuing mass supply. At extragalactic distances it would have to expand faster than light.

The thermal model beats p = 3 synchrotron (ΔBIC ≈ 41) but ties synchrotron with a free electron index (|ΔBIC| ≤ 2.5). That free-index fit runs to unphysical parameters (onset 2014); an earlier data selection gave ΔBIC 12.6 against it.

## Confidence

- **Independence.** VLASS and ASKAP are independent instruments. Re-measuring the same CASDA images is reanalysis, not new data.
- **Flux estimators.** VLASS values depend on the estimator by 15–20% (nearest pixel / beam fit / free-Gaussian integrated: 3.51 / 4.65 / 5.77 in 2023; 7.23 / 8.52 / 9.91 in 2026). Errors are map noise otherwise. The ASKAP 6% calibration term is a literature value; the cutouts hold no bright ASKAP control source.
- **Spectral change.** Δα ranges from −0.38 (nearest pixel) to −0.66 (± 10-day window). Only two epochs have a simultaneous lower band, with at most three bands per spectrum. ASKAP beams (11–22″) far exceed VLASS beams (about 2.5″); smoothing VLASS to 13″ leaves Δα at −0.48 but moves α by about ± 0.2. Scintillation may contribute to the index change.
- **Scintillation.** NE2001 gives refractive modulation of about 6% at 0.89 GHz and 12% at 3 GHz for a point source at ≥ 8 kpc; it cannot produce the rise. A source of the thermal model's size would not scintillate. NE2001 is uncertain by a factor of a few here.
- **Astrometry.** Calibrators lie 0.2–1.2° away; one sets the correction. A pessimistic 0.30″ systematic gives 4.7σ for the offset of the Gaia DR3 star.
- **Optical.** ATLAS (2015–2026) has no 30-day bin at |z| ≥ 5, and its PSF blends the star with neighbours. The 2019-07 to 2020-04 o-band excess (2.1σ) is not a detection; an excess above about 15 μJy lasting 30 days is excluded. The solar-conjunction gap (November–January) overlaps the fitted onset, so a fast December 2019 outburst is only partly constrained. The Gaia DR3 star is a normal reddened K star (giant or dwarf; no Hα or infrared excess; quiet in Ks, 2010–2017).
- **887.5 MHz timing.** A step between 2023-11 and 2024-04 falls in a run of inaccessible images, so its timing is unresolved. 12-minute snapshots do not test shorter pulses.
- **Alternatives.** Artefacts and confusion are excluded (no neighbour above 4σ within 30″; smoothed VLASS flux equals integrated flux). A radio star, long-period transient, magnetar and nova are disfavoured; an X-ray binary is not excluded. NVSS (1993–96) gives < 1.3 mJy/beam (3σ).

## Left out

- **Unreachable after logged routes.** CASDA refused 19 ASKAP Stokes I products from 2023-12 to 2026-12 on both routes; ObsCore gives no release date. The Gaia alerts host timed out eight times; Gaia alerts also go to TNS (empty bracketed cone).
- **No data.** No public X-ray pointing or survey data follow the onset (eROSITA's 2019–22 scans here are non-public): no Swift pointing within 10′ and no XMM-Newton, Chandra or NuSTAR pointing within 15′. Chandra imaged the field before onset (ObsIDs 13620, 2013; 6573, 2007; nothing within 15″). MeerKAT SMGPS and Galactic Centre surveys stop short of b = −3°. ZTF, VVV/VVVX and WISE give no usable 2019–20 coverage.
- **Excluded rows.** `askap_stokes_i.csv` keeps 41 rows outside the series, with reasons (high-rms 2026-06/07 VAST epochs averaging 2.83 ± 0.17 mJy/beam, B45, SMARTIE, mosaics, duplicates). FLIX and RapidXMM were unreachable; SUMSS, TGSS, GLEAM, RASS, MAXI and BAT limits are shallow; OGLE EWS 2020–21 and KMTNet 2015 lists do not exist.
- **Analyses not done.** Common-beam ASKAP re-imaging, per-epoch VVV photometry, YMW16 scattering, HI/CO velocities, and SED refits in the verifier.

## Open questions

What is the spectral slope above 3 GHz? A simultaneous VLA, ATCA or MeerKAT 2–18 GHz spectrum with polarisation would test the models: −0.5 to −1 with linear polarisation means an optically thin blast wave; a flat slope fits thermal emission or a compact jet, which X-ray and VLBI imaging would separate. No archive answers this.

## Reproduce

`verify.py` checks data-file digests and recomputes selected arithmetic (significances, 887.5 MHz statistics, spectral indices, star offset, polarisation limits). Stored SED fits, ATLAS and scintillation results are read, not recomputed.

References: Lacy et al. (2020), McConnell et al. (2020), Murphy et al. (2021), Chevalier (1998), Chevalier & Fransson (2006), Cordes & Lazio (2002).

## Corrections

- **2026-12-26:** the RACS-high and RACS-low3 catalogues list the source, so only its rise is new. Two fainter stars closer than the nearest Gaia DR3 star are given; one of them is not excluded as the counterpart.
