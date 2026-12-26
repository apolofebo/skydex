---
id: fifteen-outbursting-stars-two-telescopes
name: "KMT-2017-BLG-1653, listed as three microlensing events but in outburst at least five times since 1998, and fourteen more outbursting stars, each seen by two telescopes"
batch_count: 15
short_description: "KMTNet and Gaia independently detected an outburst of a star listed as three microlensing events; 14 more stars"
claim: "KMTNet and Gaia independently detected the 2017 outburst of KMT-2017-BLG-1653, a star listed as three microlensing events that has flared at least five times since 1998 and is most likely a binary with a flaring gas disc. Two telescopes each also saw outbursts of fourteen more stars: five dwarf novae, eight WZ Sagittae star candidates (four with waves that are most likely early superhumps) and the accreting binary candidate CX154."
claim_type: characterization
kind: Outbursting stars (dwarf novae, WZ Sagittae stars and candidates)
uat:
  - Cataclysmic variable stars
  - Dwarf novae
  - WZ Sagittae stars
  - Gravitational microlensing
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
  figure: "findings/assets/fifteen-outbursting-stars-two-telescopes/figure.webp"
  figure_caption: "From the top: KMT-2017-BLG-1653 in 2017, with the best single lens in grey; the same star from 1997 to 2021, in magnitudes above its quiet level (the bands differ, so heights cannot be compared between telescopes); the outburst of J200349.9-713648, a likely WZ Sagittae star, with numbered rebrightenings; the outburst of J023100.5-791320, and its first superhumps in TESS, folded with their period and shown twice. Open triangles are ATLAS nights without the star (3-sigma limits). TESS and ATLAS magnitudes are AB, Gaia G is as published, KMTNet magnitudes are approximate. Bars: 1 standard error."
coords:
  ra_deg: 268.71270
  dec_deg: -30.17221
  epoch_mjd: null
identifiers:
  - "KMT-2017-BLG-1653"
  - "KMT-2021-BLG-2678"
  - "OGLE-II BUL_SC4 193"
  - "Gaia DR4 4056189418262360192"
  - "VIRAC2 13648881004635"
  - "VIVACE 377644"
  - "OGLE-2019-BLG-1231"
  - "KMT-2019-BLG-1896"
  - "CX154"
  - "CXOGBS J173838.7-283539"
  - "2CXO J173838.7-283539"
  - "[JBN2011] 154"
  - "VIRAC2 13497283019443"
  - "NSC DR2 191675_1238"
  - "AT 2019rj"
  - "ZTF19aabaqsq"
  - "AT 2025hop"
  - "GOTO25bxv"
  - "ZTF25aanktst"
  - "AT 2019box"
  - "ATLAS19dtu"
  - "AT 2019sbx"
  - "Gaia19elv"
  - "ZTF19acbsjgg"
  - "AT 2022ttr"
  - "ATLAS22begs"
  - "Gaia DR4 4792243802148929152"
  - "Gaia DR4 5552034821163959936"
  - "Gaia DR3 5552034821163959936"
  - "TIC 737740655"
  - "GALEX J063440.2-481211"
  - "Gaia DR4 4824608029990558208"
  - "NSC DR2 195780_4121"
summary_rows:
  - label: KMT-2017-BLG-1653
    value: "1998, 2012, 2014, 2017, 2021"
    dim: "five outbursts in OGLE-II, VVV, KMTNet and Gaia; on record as three microlensing events"
  - label: CX154
    value: "I 20.07 to 16.32"
    dim: "2019, OGLE and KMTNet; no bright X-ray outburst in Swift (3 counts in 689 s, about 1 expected from the background)"
  - label: Likely WZ Sagittae stars
    value: "83.04, 79.73, 79.60 and 82.65 min"
    dim: "J200349.9-713648, AT 2019rj, AT 2025hop and AT 2019box (or 47.1); most likely early superhumps"
  - label: Four more candidates
    value: "no period"
    dim: "J180613.2-680513, J054133.0+345246, AT 2019sbx (possibly an X-ray binary), J143705.3-415945"
  - label: SU Ursae Majoris stars
    value: "2.399, 1.6347 and 1.7565 h"
    dim: "first superhump periods of J023100.5-791320 (AT 2022ttr), J054712.5-522121 and J063440.4-481213"
  - label: J034712.2-825447
    value: "16 outbursts, 86 to 135 days apart"
    dim: "ATLAS, 2022 to 2026; next one expected about the end of February 2027"
  - label: Type
    value: "from the light alone"
    dim: "No classification spectra known to us except one of CX154 at rest; distances unknown"
reproduce:
  command: "python3 findings/code/fifteen-outbursting-stars-two-telescopes/verify.py"
  files:
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/README.md
      label: "What each file is, how the numbers come about, and the limits"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/fifteen_stars.csv
      label: "The table of the fifteen stars"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/verify.py
      label: "Recomputes the quoted numbers in seconds (standard library)"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/results.json
      label: "Numbers that verify.py does not recompute"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/searches.json
      label: "Log of the catalogue and literature searches"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_stars.csv
      label: "KMT-2017-BLG-1653 and CX154: positions, names, quiet and top brightness"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_outbursts.csv
      label: "Their six outbursts: dates, telescopes, brightness, length"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_kmt1653_ogle2.csv
      label: "KMT-2017-BLG-1653: OGLE-II light curve, 1997 to 2000"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_kmt1653_vvv_ks.csv
      label: "KMT-2017-BLG-1653 and three neighbours: VVV light curves, 2010 to 2018"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_kmt1653_kmtnet_2017.csv
      label: "KMT-2017-BLG-1653: KMTNet nightly light, 2017"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_kmt1653_gaia_dr4.csv
      label: "KMT-2017-BLG-1653: Gaia DR4 light curve"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_kmt1653_kmtnet_2021.csv
      label: "KMT-2021-BLG-2678 (the same star): KMTNet nightly light, 2021"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_cx154_ogle.csv
      label: "CX154: OGLE-IV light curve, 2016 to 2019"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_cx154_kmtnet_2019.csv
      label: "CX154: KMTNet nightly light, 2019"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_cx154_swift.csv
      label: "CX154: Swift X-ray counts by visit"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_lens_test.py
      label: "Fits a single lens to both light curves"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/ml_lens_test.json
      label: "Result of the lens fits"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_stars.csv
      label: "WZ Sagittae stars and candidates: positions, start, top, rise, periods, discoverers"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_j200349.csv
      label: "TESS light curve of J200349.9-713648"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_at2019rj.csv
      label: "TESS light curve of AT 2019rj"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_at2025hop.csv
      label: "TESS light curve of AT 2025hop"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_at2019box.csv
      label: "TESS light curve of AT 2019box"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_j180613.csv
      label: "TESS light curve of J180613.2-680513"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_j054133.csv
      label: "TESS light curve of J054133.0+345246"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_tess_at2019sbx.csv
      label: "TESS light curve of AT 2019sbx"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_atlas_nights.csv
      label: "ATLAS brightness of six WZ Sagittae stars and candidates, nightly means"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_atlas_images_with_tess.csv
      label: "Single ATLAS images of AT 2019rj and AT 2019box taken while TESS watched"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/wz_ztf_alerts.csv
      label: "ZTF alerts of AT 2025hop, AT 2019rj and AT 2019sbx"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_stars.csv
      label: "Dwarf novae and J143705.3-415945: positions, names, tops, rises, superhumps"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_period_search.py
      label: "Superhump periods with errors"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_tess_j143705.csv
      label: "TESS light curve of J143705.3-415945"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_tess_j023100.csv
      label: "TESS light curve of J023100.5-791320"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_tess_j054712.csv
      label: "TESS light curve of J054712.5-522121"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_tess_j063440.csv
      label: "TESS light curve of J063440.4-481213"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_tess_j045733.csv
      label: "TESS light curve of J045733.6-360218 and its neighbour"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_tess_j034712.csv
      label: "TESS light curve of J034712.2-825447"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_atlas_nights.csv
      label: "ATLAS brightness of J143705.3-415945, J023100.5-791320 and J034712.2-825447, nightly means"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_gaia_dr4_brightness.csv
      label: "Gaia DR4 brightness of three stars"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_decam.csv
      label: "DECam brightness of two stars"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_asassn_nights_j045733.csv
      label: "ASAS-SN extra light of J045733.6-360218, 2012 to 2026"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/dn_neowise_j054712.csv
      label: "NEOWISE exposures of J054712.5-522121"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/ml_build_tables.py
      label: "From the public files to these tables"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_tess_photometry.py
      label: "From the TESS images to the light curves of the AT objects and J054133.0+345246"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_wave_tools.py
      label: "Smooth curve and period search"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_same_image_stars.py
      label: "The same search in ordinary stars of the same images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_start_times.py
      label: "Start of the outbursts"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_atlas_photometry.py
      label: "From the ATLAS images to the brightness of the AT objects"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_j200349_tess_photometry.py
      label: "J200349.9-713648: from the TESS images to the light curve"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_j200349_period_search.py
      label: "J200349.9-713648: period search with controls"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_j200349_wave_shape.py
      label: "J200349.9-713648: period, shape and strength of the wave"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/wz_j200349_atlas_photometry.py
      label: "J200349.9-713648: brightness in ATLAS images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j143705_tess_tools.py
      label: "J143705.3-415945: tools for the TESS images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j143705_tess_photometry.py
      label: "J143705.3-415945: TESS light curve and period search"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j143705_atlas_photometry.py
      label: "J143705.3-415945: brightness in ATLAS images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j143705_decam_limits.py
      label: "J143705.3-415945: limits from DECam images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j023100_tess_tools.py
      label: "J023100.5-791320: tools for the TESS images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j023100_tess_position.py
      label: "J023100.5-791320: place of the light in TESS"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j023100_tess_photometry.py
      label: "J023100.5-791320: TESS light curve"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j023100_atlas_photometry.py
      label: "J023100.5-791320: brightness in ATLAS images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j054712_tess_photometry.py
      label: "J054712.5-522121: TESS light curve"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j054712_other_periods.py
      label: "J054712.5-522121: Gaia test of 98, 43 and 23 minutes"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j063440_tess_photometry.py
      label: "J063440.4-481213: TESS light curves"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j063440_tess_sector_87.py
      label: "J063440.4-481213: TESS sector 87"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j063440_tess_scattered_light.py
      label: "J063440.4-481213: scattered light in sector 87, periods"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j063440_decam_photometry.py
      label: "J063440.4-481213: brightness in DECam images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j045733_tess_photometry.py
      label: "J045733.6-360218: TESS light curve"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j045733_pair.py
      label: "J045733.6-360218: motion shared with the neighbour star"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j045733_asassn_nights.py
      label: "J045733.6-360218: ASAS-SN nights and bright runs"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j034712_tess_tools.py
      label: "J034712.2-825447: tools for the TESS images"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j034712_tess_photometry.py
      label: "J034712.2-825447: TESS light curves"
    - path: findings/code/fifteen-outbursting-stars-two-telescopes/measuring_scripts/dn_j034712_atlas_photometry.py
      label: "J034712.2-825447: brightness in ATLAS images"
  data_inputs: "TESS full-frame images, sectors 1 to 106 (MAST, TESScut); ATLAS images (NASA PDS Small Bodies Node, CATCH); OGLE-IV Early Warning System; OGLE-II difference photometry of the bulge; KMTNet event pages 2017, 2019 and 2021; VVV light curves (VIRAC2, ESO); Gaia DR4 and DR3; ZTF alerts (ALeRCE); DECam images and NSC DR2 (NOIRLab Astro Data Archive); ASAS-SN Sky Patrol; NEOWISE (IRSA); Swift XRT event files (HEASARC); Legacy Surveys DR10, DES DR2, KS4 and Pan-STARRS for the quiet stars"
credit:
  observed_by: "KMTNet; OGLE; VISTA (VVV survey); ESA Gaia; NASA TESS; ATLAS; ZTF; DECam; ASAS-SN; NEOWISE; Chandra; Swift"
  measured_by: "KMT-2017-BLG-1653 and CX154: light curves by the OGLE, KMTNet, VVV and Gaia teams; comparison, lens fits and X-ray counts by Josh Ludan, with AI agents (Claude). The other thirteen stars: Josh Ludan, with AI agents (Claude), from public images, alerts and catalogues"
  found_by: "KMT-2017-BLG-1653 and CX154: the OGLE and KMTNet teams, who published the brightenings as events; CX154 as an accreting binary: the Chandra Galactic Bulge Survey team. AT 2025hop: GOTO; AT 2019rj: ZTF; AT 2019box and AT 2022ttr: ATLAS; AT 2019sbx: Gaia (reports without a type). J045733.6-360218: Gaia DR4 (class cataclysmic variable). The other seven stars and the outbursts in TESS: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; ATLAS; KMTNet; OGLE; VVV; Gaia; ZTF; DECam; ASAS-SN; NEOWISE"
  release: "TESS sectors 1 to 106; ATLAS images in the NASA Planetary Data System; KMTNet event pages 2017, 2019, 2021; OGLE-IV EWS 2019; OGLE-II bulge difference photometry 1997 to 2000; VIRAC2; Gaia DR4; ASAS-SN Sky Patrol; NSC DR2; Legacy Surveys DR10"
  usage_rules: "Public data. Cite OGLE (Udalski et al. 2015, Acta Astronomica 65, 1; Wozniak et al. 2001, Acta Astronomica 51, 175), KMTNet (Kim et al. 2016, 2018), VIRAC2 (Smith et al. 2025), ESA/Gaia/DPAC, NASA/MIT/TESS and MAST, ATLAS and the NASA PDS Small Bodies Node, ZTF and ALeRCE, NOIRLab, DECam and the Legacy Surveys, ASAS-SN (Shappee et al. 2014, ApJ 788, 48; Kochanek et al. 2017, PASP 129, 104502), NEOWISE and IRSA, NASA Swift, and the Transient Name Server reports of GOTO, ZTF, ATLAS and Gaia"
known_check:
  date: "2026-12-25"
  sources: ["NASA ADS full text", "SIMBAD (CfA mirror)", "VizieR", "Transient Name Server (stored lists)", "yearly lists of transients 2000 to 2026", "VSX (copy of 18 October 2026)", "OGLE dwarf nova lists", "Ritter & Kolb and other catalogues of cataclysmic variables", "Gaia DR4 classes", "arXiv", "web search", "Skydex"]
  result: "Known before: KMT-2017-BLG-1653 as three microlensing events and, in VIVACE (J/MNRAS/509/2566), as a possible eclipsing binary; CX154 as a microlensing event and as an accreting binary candidate (arXiv:1310.0224 and two catalogues of X-ray binaries); the five AT objects as transients without a type; J045733.6-360218 as a cataclysmic variable in Gaia DR4. NASA ADS has no paper on an outburst of the first two and, of the others, only the discovery reports of the AT objects. SIMBAD has CX154 and none of the other fourteen; VSX has none of the fifteen. J200349.9-713648, J180613.2-680513, J054133.0+345246, J143705.3-415945, J054712.5-522121, J063440.4-481213 and J034712.2-825447 are in none of the transient lists we read, which are not complete. Other stars with superhumps in the period gap: V1006 Cyg (2024CoSka..54b.117P) and Gaia22cax (ATel 18068), among few. Similar on Skydex, with other stars: at-2020acpv-dwarf-nova-82-minute-pulse, five-dwarf-novae-tess-outbursts. A meeting abstract on ASASSN-19si with TESS (2025AAS...24521007M) could be a further star with early superhumps from the start; we have read only its title. Not checked: ASAS-SN light curves (except of J045733.6-360218), MOA alert pages. Full log: findings/code/fifteen-outbursting-stars-two-telescopes/searches.json."
reported_to: "not yet"
---

## Plain-language summary

In some close pairs of stars, gas from one feeds a disc around the other, which now and then flares up. Here are fifteen stars caught flaring by two telescopes each; one stands three times on lists of gravitational lenses.

## Introduction

A lens usually brightens a star once, along a smooth symmetric curve; outbursts come back and have shapes of their own. SU Ursae Majoris stars show superhumps, waves a few percent longer than the orbit. WZ Sagittae stars sleep for years, then rise by 6 magnitudes or more; their early superhumps are double waves at very nearly the orbital period.

## Methods

We compared 64,504 entries of microlensing lists with X-ray catalogues and fitted the events of 2017 and 2019 with a single lens; the light curves are by the OGLE, KMTNet, VVV and Gaia teams. For the other thirteen stars we subtracted quiet images from TESS images, searched blindly for periods, with ordinary stars or empty places as controls, and measured ATLAS and DECam images separately.

## Results

| Star (RA, Dec) | Outburst (UT), rise | Detected by | Period | Type | Grade of the type | Known before |
|---|---|---|---|---|---|---|
| KMT-2017-BLG-1653 (268.71270, −30.17221) | September 1998, July 2012, September 2014, July 2017 (I up 2.9 mag), October 2021 | 2017: KMTNet and Gaia; 1998: OGLE-II; 2012 and 2014: VVV; 2021: KMTNet | not measured | likely a binary with a flaring gas disc (outbursts of 40 to 50 days that come back; quiet star too faint for a luminous giant) | low to middle | three microlensing events (OGLE-II, KMTNet) |
| CX154 (264.66131, −28.59428) | July to October 2019, I up 3.75 mag | OGLE, KMTNet | not measured | accreting binary candidate | low to middle | microlensing event; Chandra source (arXiv:1103.1486), tentatively a cataclysmic variable or quiet X-ray binary (arXiv:1310.0224) |
| J2003 = J200349.9-713648 (300.95788, −71.61337) | from 10 June 2026, 8.7 mag; at least four rebrightenings | TESS; ATLAS on days 13 to 95 | 83.04 ± 0.07 min (TESS alone) | likely WZ Sagittae star | high | – |
| AT 2019rj (86.06599, −23.50139) | from 1 January 2019, 7.0 mag | TESS, ATLAS, ZTF | 79.73 ± 0.03 min (TESS and ATLAS) | likely WZ Sagittae star | high | ZTF, no type |
| AT 2025hop (226.00824, −27.82986) | from 14 April 2025, over 7.5 mag | TESS, ATLAS, ZTF | 79.60 ± 0.10, later 80.95 ± 0.35 min (TESS alone) | likely WZ Sagittae star | high | GOTO, no type |
| AT 2019box (156.48483, −46.63552) | from 4 March 2019, 6 to 7 mag | TESS, ATLAS | 82.65 ± 0.03 min (TESS alone; 47.1 not excluded; double shape only a hint) | likely WZ Sagittae star | middle to high | ATLAS, no type |
| J1806 = J180613.2-680513 (271.55500, −68.08698) | from 19 June 2025, 7.5 mag | TESS, ATLAS, DECam | none | WZ Sagittae star candidate | middle to high | – |
| J0541 = J054133.0+345246 (85.38753, +34.87946) | from 28 November 2021, 6.9 mag | TESS; ATLAS on days 12 to 16 | none | WZ Sagittae star candidate | middle | – |
| AT 2019sbx (328.06883, +53.88361) | from 30 September 2019, over 6 mag | TESS, ZTF, Gaia | none | WZ Sagittae star candidate, possibly an X-ray binary | middle | Gaia, no type |
| J1437 = J143705.3-415945 (219.2722, −41.9958) | top 30 April 2019, over 6.0 mag | TESS; ATLAS on days 2 to 25 (late light in ATLAS alone) | none | WZ Sagittae star candidate | middle | – |
| J0231 = J023100.5-791320 = AT 2022ttr (37.75191, −79.22224) | tops 5 August 2023 and 3 July 2025, 4.5 mag | TESS, ATLAS | 2.399 ± 0.005, then 2.330 ± 0.003 h (TESS alone) | SU Ursae Majoris star | high | ATLAS (2022), no type |
| J0547 = J054712.5-522121 (86.80204, −52.35586) | top 20 December 2018, 5.0 mag | TESS, Gaia | 1.6347 ± 0.0009, then 1.6285 ± 0.0011 h (TESS alone) | SU Ursae Majoris star | high | – |
| J0634 = J063440.4-481213 (98.66841, −48.20368) | tops 5 February 2021 and 3 January 2025, 4.2 mag | TESS, DECam | 1.7565 ± 0.0018, then 1.7495 ± 0.0007 h (TESS; DECam agrees over a quarter cycle) | SU Ursae Majoris star | high | – |
| J0457 = J045733.6-360218 (74.39017, −36.03838) | January 2020; top 4 August 2026, 3.4 mag (TESS alone) | 2020: Gaia, ASAS-SN | none | dwarf nova | high | Gaia DR4: cataclysmic variable |
| J0347 = J034712.2-825447 (56.80103, −82.91309) | top 29 July 2025, 4.0 mag; 16 outbursts in ATLAS since 2022 | TESS, ATLAS | none | dwarf nova | high | – |

**KMT-2017-BLG-1653.** The outbursts of 1998 (sc4 193, Woźniak et al. 2001), 2017 and 2021 (KMT-2021-BLG-2678) are listed as microlensing events. In 2017 KMTNet followed it from I 19.5 to 16.6 and back in about 50 days; Gaia caught the rise. The best single lens misses this curve by typically 0.24 magnitudes, three times the nightly scatter. The light of 1998, 2012 and 2014 came from within 0.2 arcsec of the Gaia star; for 2021 only the nearest catalogue star is published.

**CX154** almost paused for 20 days on its rise. A single lens misses by typically 0.29 magnitudes, against a scatter of 0.05; a double source fits hardly better.

**WZ Sagittae stars.** TESS has the seven from J2003 to AT 2019sbx from quiet days to past the top. Four show waves, most likely early superhumps. At least six stars with such data are in print (arXiv:2008.04314, 2511.04175, 2504.20783). For AT 2019box ATLAS favours 82.65 over 47.1 minutes without proving it. J1437 has no known quiet star; a fast blue transient in a very faint galaxy isn't strictly excluded.

**Dwarf novae.** The superhumps of J0231 lie at the lower edge of the period gap, put at 2.15 (arXiv:astro-ph/0609671) or 2.45 hours (arXiv:2402.02076). For J0547 two Gaia values speak against 43.2 minutes, which TESS can't tell from 1.635 hours. J0347 should flare about the end of February 2027; 9 of 14 intervals lie within two weeks of the mean.

## Discussion

KMT-2017-BLG-1653 is most likely a binary whose gas disc flares, perhaps a dwarf nova with a long orbit or a relative of GK Persei; an X-ray binary is not excluded. CX154 may hold a white dwarf or a neutron star.

**Limits.** We know of no classification spectra except one of CX154 at rest. KMT-2017-BLG-1653 is probably blended; its outburst of 2014 rests on two dates, and the rise of 2021 alone would also fit a lens. CX154 kept its colour, as in a lens; only the shape speaks against one. Lenses of two bodies were not fitted. TESS can't separate J0457 from a star 3.7 arcsec away. Distances are unknown.

**What would settle it:** a spectrum of KMT-2017-BLG-1653 in outburst; for the others, spectra at rest or fast photometry in outburst; for J1437 a very deep image.
