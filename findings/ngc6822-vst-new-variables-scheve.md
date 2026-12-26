---
id: ngc6822-vst-new-variables-scheve
name: 'NGC 6822: 4 new variable-star candidates (VST)'
batch_count: 4
short_description: 'Archival VST: 4 NGC 6822 stars vary in r and i over weeks-months; 1 passes a purity gate, 3 are candidates'
claim: Four stars in NGC 6822 vary together in public VST r and i frames over 861 days with no published variability claim found; one (e7-7222, 180 d) passes a periodic-stage purity gate, three are tier 2 candidates; none is flagged by the Gaia DR4 classifier or listed in Gaia DR3 qso_candidates.
claim_type: new discovery
kind: variable star candidates
uat:
- Variable stars
- Dwarf irregular galaxies
- Long period variable stars
moving: false
discoverer: Bradley Scheve (@bradleyscheve)
discovered_date: '2026-12-24'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 296.243609
  dec_deg: -14.77067
  epoch_mjd: 60080.3
identifiers:
- VST6822-e7-7222 (flagship)
- VST6822-e8-5397
- VST6822-e6-3023
- VST6822-e6-4699
summary_rows:
- label: stars
  value: 4 candidate variables
  dim: 1 tier 1 (purity-gated), 3 tier 2
- label: flagship
  value: e7-7222, r = 19.38, P = 180.4 d
  dim: A_r = 0.17 mag; not flagged by Gaia DR4; catalogued carbon-star candidate
- label: Gaia DR4 / DR3 gates
  value: 0 of 4 candidates flagged
  dim: 1 of the 4 (e8-5397) has no Gaia source (not testable)
viewer_data:
  export_pill: NGC 6822 · 4 new variable candidates · VST r + i, 861 d
  plot:
    mode: timeseries
    title: 'VST6822-e7-7222 (tier 1, P = 180.4 d): VST nightly-mean r and i'
    x_label: MJD - 60000
    y_label: magnitude (r, i)
    invert_y: true
    series:
    - label: VST r (nightly mean)
      color: '#dc2626'
      style: points
      points:
      - - 80.3151
        - 19.359
        - 0.014
      - - 96.2901
        - 19.241
        - 0.014
      - - 108.2672
        - 19.133
        - 0.014
      - - 117.2966
        - 19.132
        - 0.014
      - - 117.3037
        - 19.124
        - 0.014
      - - 123.1966
        - 19.154
        - 0.015
      - - 159.1323
        - 19.319
        - 0.014
      - - 160.264
        - 19.253
        - 0.015
      - - 166.1482
        - 19.256
        - 0.021
      - - 180.043
        - 19.383
        - 0.014
      - - 188.0525
        - 19.384
        - 0.014
      - - 215.1271
        - 19.465
        - 0.016
      - - 450.3637
        - 19.289
        - 0.014
      - - 464.3446
        - 19.314
        - 0.014
      - - 478.25
        - 19.336
        - 0.014
      - - 491.2315
        - 19.351
        - 0.014
      - - 520.0994
        - 19.452
        - 0.014
      - - 527.1668
        - 19.51
        - 0.014
      - - 534.0319
        - 19.551
        - 0.014
      - - 547.0381
        - 19.596
        - 0.014
      - - 556.0338
        - 19.573
        - 0.021
      - - 577.0255
        - 19.67
        - 0.015
      - - 770.3742
        - 19.521
        - 0.014
      - - 778.3203
        - 19.543
        - 0.015
      - - 789.3176
        - 19.515
        - 0.014
      - - 798.2631
        - 19.48
        - 0.014
      - - 818.2576
        - 19.449
        - 0.014
      - - 828.2745
        - 19.353
        - 0.022
      - - 843.1542
        - 19.338
        - 0.014
      - - 859.2957
        - 19.347
        - 0.013
      - - 859.3022
        - 19.333
        - 0.014
      - - 873.1868
        - 19.353
        - 0.014
      - - 880.2308
        - 19.393
        - 0.014
      - - 889.2111
        - 19.372
        - 0.022
      - - 899.0961
        - 19.464
        - 0.014
      - - 927.133
        - 19.581
        - 0.017
      - - 931.105
        - 19.634
        - 0.014
      - - 941.1226
        - 19.653
        - 0.014
    - label: VST i (nightly mean)
      color: '#1e3a8a'
      style: points
      points:
      - - 80.3299
        - 18.067
        - 0.012
      - - 96.3046
        - 17.953
        - 0.015
      - - 108.2815
        - 17.87
        - 0.014
      - - 159.1448
        - 17.997
        - 0.027
      - - 180.0563
        - 18.08
        - 0.012
      - - 188.0658
        - 18.075
        - 0.012
      - - 215.1404
        - 18.148
        - 0.013
      - - 450.3783
        - 18.021
        - 0.011
      - - 478.2634
        - 18.05
        - 0.013
      - - 534.0448
        - 18.227
        - 0.015
      - - 547.0515
        - 18.292
        - 0.013
      - - 577.0428
        - 18.375
        - 0.012
      - - 770.3899
        - 18.231
        - 0.012
      - - 778.3338
        - 18.239
        - 0.011
      - - 798.2767
        - 18.202
        - 0.012
      - - 828.2866
        - 18.106
        - 0.014
      - - 843.1687
        - 18.086
        - 0.012
      - - 859.3119
        - 18.072
        - 0.012
      - - 873.2001
        - 18.076
        - 0.012
      - - 889.2205
        - 18.126
        - 0.012
      - - 899.1094
        - 18.178
        - 0.013
      - - 927.1464
        - 18.276
        - 0.014
      - - 931.1184
        - 18.317
        - 0.011
reproduce:
  command: python -I -X utf8 findings/code/ngc6822-vst-new-variables-scheve/analyze.py OUTDIR
  files:
  - path: findings/code/ngc6822-vst-new-variables-scheve/analyze.py
    label: Light-curve figures and per-star statistics from the shipped tables
  - path: findings/code/ngc6822-vst-new-variables-scheve/catalog.csv
    label: 'The 4 candidate stars: position, magnitudes, class, period, amplitude, tier, Gaia gate, SIMBAD/NED'
  - path: findings/code/ngc6822-vst-new-variables-scheve/lightcurves.csv
    label: Nightly-mean r and i photometry
  - path: findings/code/ngc6822-vst-new-variables-scheve/gaia_gate.csv
    label: Gaia DR4 vari_classifier_result/vari_summary and DR3 vari gate for every star
  - path: findings/code/ngc6822-vst-new-variables-scheve/revision_tests.csv
    label: Pre-registered i-band coherence test for e3-13876 (fails) and e7-7222 (passes)
  - path: findings/code/ngc6822-vst-new-variables-scheve/overview.png
    label: Overview of the 4 candidate light curves
  - path: findings/code/ngc6822-vst-new-variables-scheve/receipts.json
    label: sha256 of every file, checker commit, known-object check dates
  repo: null
  data_inputs: ESO Science Archive public VST/OmegaCAM frames (programs 110.25A9.001, 112.266U.001, 113.26YU.001, 114.27U1.001); Gaia DR3/DR4 TAP; SIMBAD (IDIA mirror), NED. The forced-photometry pipeline ran on local copies of the archive images and is not re-run by analyze.py.
credit:
  observed_by: 'ESO VLT Survey Telescope / OmegaCAM (Paranal): SEEING programs 110.25A9.001, 112.266U.001, 113.26YU.001, 114.27U1.001 (PI Izzo)'
  measured_by: Forced PSF photometry, period and amplitude measurement by Bradley Scheve with an AI assistant (Hermes Agent, Claude)
  found_by: 'Bradley Scheve (@bradleyscheve) with an AI assistant (Hermes Agent, Claude): reduction, search, confirmation and prior-claim checks.'
data:
  survey: ESO VST/OmegaCAM public archive (NGC 6822, SEEING programs); Gaia DR3/DR4; SIMBAD; NED
  release: ESO archive frames as downloaded 2026-12; Gaia DR4 TAP queried 2026-12-24; SIMBAD IDIA mirror data date 2026-04-22
  usage_rules: Public ESO archival data (ESO Science Archive Facility policy); only derived values (positions, magnitudes, light curves) are published here. Acknowledgement text below is required.
  acknowledgements: Based on observations collected at the European Southern Observatory under ESO programmes 110.25A9.001, 112.266U.001, 113.26YU.001 and 114.27U1.001 (SEEING, PI Izzo), obtained with the VLT Survey Telescope (VST) and OmegaCAM. Data were retrieved from the ESO Science Archive Facility.
known_check:
  date: '2026-12-24'
  sources:
  - 'Gaia DR4 TAP gaiadr4.gaia_source + vari_classifier_result + vari_summary and Gaia DR3 gaia_source + the 11 vari_* tables, 3 arcsec cone, matches recorded at 1.5 arcsec, for the 4 candidates and the 5 rejected variables (run 2026-12-24). Result: none of the 4 candidates is flagged; e8-5397 has no DR4 source within 1.5 arcsec; 4 of the 5 rejected variables are FLAGGED by the DR4 classifier (probability >= 0.5; e7-3585, e2-347, e6-12999, e3-14448); no star is in a DR3 vari_* table'
  - 'Gaia DR3 gaiadr3.qso_candidates (I/356), queried 2026-12-24 by source_id for the 10 stars with a DR3 id: members are e3-14448 and e6-12999 (rejected, not claimed) and e7-10451 and e7-11843 (dropped); none of the 4 candidates is in it (e8-5397 has no Gaia source and could not be tested)'
  - 'SIMBAD via the IDIA mirror (data date 2026-04-22; CDS and CfA mirrors down), 10 arcsec cone on every target (2026-12-24): 8 of the 9 checked stars (4 candidates + 5 rejected) have an object within 3 arcsec (C*? [LDB2002]/[M98a], AB? [SRC2012], RG* [KCG2013]); none of the 4 candidates is typed as variable; only e6-12999 has none'
  - 'NED 10 arcsec summary on every target (2026-12-24): 2MASS, WISE, Spitzer SSTSL2 and one [KCG2013] row; no variability claim'
  - 'AAVSO VSX local dump (2026-12-11), slice -15_-10: 80 entries in the field (all Gaia DR3 imports), none within 3 arcsec of a candidate'
  - 'VizieR / catalogue position matches (2026-12-23/24): Pietrzynski 2004, Baldacci 2005, Whitelock 2013, Kacharov 2012, Massey 2007, Gaia DR3 LPV and vari_classifier; Mennickent 2006 re-matched with a (-1.37, +0.63) arcsec offset (nearest star 9.9-90.8 arcsec from the 12)'
  - OpenAlex citer lists of Whitelock 2013 and Mennickent 2006, CrossRef/web search for the Iranian INT LPV survey (no part on NGC 6822 found, not exhaustive), a 2026 LPV star-formation-history paper (no new variability list)
  - 'Positional context for e7-7222 (2026-12-24): NED object 2MASS J19445846-1446144 at 0.0 arcsec has NED type IrS (infrared source; no redshift; 16 photometry points) and WISEA J194458.37-144614.1 lies at 1.4 arcsec (IrS); "Extragalactic" printed by check_finding.py is its default label for an empty NED type. ALeRCE/ZTF object ZTF23aaovagq (stellar, 2 r detections, MJD 60109.4 and 60114.4, r = 19.10/19.07) is 0.3 arcsec away; the pair agrees with VST but cannot test a 180 d period. The Skydex dedup shared only the host name NGC 6822 with two existing null-result entries (that identifier was dropped). None of this is a variability claim'
  result: 'NO PRIOR CLAIM OF VARIABILITY FOUND for the 4 candidate stars in the sources checked; each is a catalogued object (carbon-star candidates or AB?) without a variability type, so the claim concerns variability only. Gaps (unchecked, not "no match"): A&A journal tables returned HTTP 403 and were not retried; journal MRT tables and arXiv source tarballs were not parsed; round-2 VizieR re-cone searches timed out; Semantic Scholar returned HTTP 429 and ADS was not queried; SIMBAD reachable only through the IDIA mirror. Absence from the lists is not proof of novelty.'
reported_to: not yet
---

## Summary
Public VST survey frames of the dwarf irregular NGC 6822 (861 days) show four stars (r 19.4-22.0) that change brightness in r and i together, with no published variability claim that we could find. Only e7-7222 (180-day period, r = 19.4) passed a purity gate; the other three are tier 2 candidates, purity not demonstrated. Five more stars that also vary are not claimed (Gaia already classes four of them; one failed our own test); they are described in the Results text only.

## Introduction
NGC 6822 has Cepheid, long-period-variable and carbon-star catalogues (Pietrzynski et al. 2004; Baldacci et al. 2005; Mennickent et al. 2006; Whitelock et al. 2013); none lists these positions as variable. All four candidates coincide within 3 arcsec with catalogued objects that have no variability type in SIMBAD (carbon-star candidates, one AB? star), so the claim concerns variability only.

## Methods
VST/OmegaCAM forced-PSF nightly means: 179 r and 112 i frames per CCD on 40 r and 25 i nights (median gap 9-11 d in r), CCDs ext 7, 8, 3, 6 (ext 2, 4 added with the same frozen scripts). A pre-registered rule searched 32,313 stars (FAP <= 1.888e-5). A shuffled null showed that the aperiodic gate passes 0.1-0.4% of shuffled stars (more than one false positive overall), so only tier 1 (periodic stage that beats its own shuffles, not a one-day alias) is purity-gated; tiers 2 and 3 are not. Controls: 3 of 28 Pietrzynski Cepheids recovered with the right period and none passed the full gate; injected eclipsing binaries get a period 1% of the time; 150-d LPVs are recovered 85/50/27% (r 19-20/20-21/21-22). Grades A/B/C were assigned once by one AI reader, no blind regrade.

Selection of this revised list (written before it was applied): keep a star as a candidate only if (1) the Gaia DR4 classifier gives no class other than "other" at probability >= 0.5, (2) it is not in the Gaia DR3 `qso_candidates` table (I/356), and (3) its r and i curves vary together by eye. Stars with no Gaia source within 1.5 arcsec (e8-5397) cannot be tested against (1) and (2); that is stated, not counted as a pass. e3-13876 was kept only if its i-band curve alone passed a test fixed before it was run: chi2 against a constant with p <= 1.888e-5, intrinsic scatter >= 0.06 mag, and a von Neumann ratio below the 1st percentile of 20,000 shuffles of the 23 nightly i means. It failed the last one (eta = 1.37 against 1.06, permutation p = 0.063; chi2 and scatter passed, 0.21 mag), so it is not claimed. The same test passes e7-7222 in r and i.

## Results
New discovery (candidate):

|id|RA|Dec|r|r-i|class|A_r|P|tier|Gaia DR4 classifier (class:prob)|
|---|---|---|---|---|---|---|---|---|---|
|e7-7222|296.2436|-14.7707|19.38|1.27|LPV-like|0.17|180.4d|1|not flagged (blazar:0.06)|
|e8-5397|296.4027|-14.7980|21.97|1.82|SR-like|0.57|-|2|no DR4 source|
|e6-3023|296.1176|-14.8052|21.63|1.76|long-term|0.53|-|2|not flagged (Cep:0.23)|
|e6-4699|296.1002|-14.7866|21.78|1.74|SR-like|0.28|-|2|not flagged (dCep:0.02)|

A_r = semi-amplitude of the fitted sinusoid in r (smaller than half the observed range; e7-7222 spans r 19.12-19.67); P = highest GLS peak; the tier 2 stars have no reliable period. Class labels are candidates from amplitude and colour; "LPV-like" does not mean Mira. Gaia column: FLAG = DR4 classifier probability >= 0.5 for a non-"other" class.

e7-7222: SIMBAD lists the carbon-star candidate [M98a] NGC 6822b-1035 at 0.04 arcsec, so the star is known as an object, not as a variable. NED's own type for 2MASS J19445846-1446144 is IrS (an infrared source; 16 photometry points, no redshift). The "Extragalactic" label printed by the Skydex checker is its default when NED gives no type, and is not a NED classification. ZTF23aaovagq (ALeRCE) has two detections only (MJD 60109.4 and 60114.4, r = 19.10 and 19.07, 0.3 arcsec from e7-7222). They agree with the VST r level at that epoch (19.13) but a five-day pair says nothing about a 180-day period, so ZTF gives no independent confirmation.

e6-12999: Gaia DR4 classes it as blazar (0.98) and AGN (0.97), and Gaia DR3 lists it in `qso_candidates`. Our 0.537 d is likely an alias of stochastic variability. No claim. e3-14448 (AGN 1.00, also in `qso_candidates`) and e3-13876 (failed test above) are likewise not claimed. e7-3585 and e2-347 are classified by Gaia DR4 as Cepheids (0.99, 0.83); our periods (127.1 d, 211.5 d) are from a few cycles and uncertain. Dropped from the first draft: e7-10451, e7-11566 and e7-11843, flat (A_r <= 0.05 mag) YSG/RSG irregulars; two of them are classed AGN by Gaia DR4 and in `qso_candidates`.

## Discussion
A 10-day cadence cannot sample periods below about 20 d, and 861 days give only a few cycles of the 127-211 d periods. Class labels are candidates. Of the four candidates only e7-7222 is purity-gated; the others rest on a one-reader by-eye grade and a gate that passes 0.1-0.4% of shuffled stars. "No prior claim found" is not proof: VizieR re-checks timed out, A&A tables were unreadable, ADS was not queried.
