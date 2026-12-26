---
id: five-dwarf-novae-tess-outbursts
name: "Five dwarf novae seen by TESS and by Gaia or ZTF, three with superhumps (Gaia J0856-7423, ZTF20aavtfxl, J114358, AT 2022iwn, ZTF19actnsda)"
batch_count: 5
short_description: "TESS and, independently, Gaia or ZTF detected outbursts of five faint stars: dwarf novae, three with superhumps."
claim: "TESS and, independently, a second telescope detected outbursts of five faint stars, all dwarf novae: Gaia saw other outbursts than TESS in Gaia J0856-7423, AT 2022iwn and J114358, while ZTF saw the same one in ZTF19actnsda (December 2020) and the same three in ZTF20aavtfxl. TESS alone shows superhumps in the long outbursts of three of them, every 2.132 hours (Gaia J0856-7423), 89.0 and 89.5 minutes (ZTF20aavtfxl) and 92.6 minutes (J114358), which marks the last two as SU UMa stars and the first as a probable one; no spectra were found, and the orbits are only estimated."
claim_type: measurement
kind: dwarf novae
uat:
  - Dwarf novae
  - SU Ursae Majoris stars
  - Cataclysmic variable stars
  - Stellar accretion disks
moving: false
discoverer: "Josh Ludan (@JMRLudan), with AI agents (Claude)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  fov_arcsec: 60
  survey: dss2
  figure: "findings/assets/five-dwarf-novae-tess-outbursts/figure.webp"
  figure_caption: "Top: the superhumps of three stars, seen by TESS alone. All waves of an outburst are laid on top of each other, averaged and shown twice; bars are 1 standard error, and for J114358 they are smaller than the symbols. Its wave is folded with the slow drift of the period taken out. Bottom: every outburst we know of; marks above each other are one outburst seen by two telescopes, and 'two' stands for two outbursts nine days apart. Many more went unseen: Gaia's published data end in January 2020, ZTF does not reach the three southernmost stars, and TESS watches a place for about a month at a time."
coords:
  ra_deg: 134.206734
  dec_deg: -74.386688
  epoch_mjd: null
identifiers:
  - "Gaia DR4 5216957931043790336"
  - "Gaia DR3 5216957931043790336"
  - "Gaia DR2 5216957931043790336"
  - "TIC 804953196"
  - "ZTF20aavtfxl"
  - "AT 2017fpa"
  - "ATLAS17ivx"
  - "ZTF J172958.54+693952.4"
  - "DESI J262.4939+69.6646"
  - "Gaia DR4 5234187759307526912"
  - "Gaia DR3 5234187759307526912"
  - "TIC 906852709"
  - "2SXPS J114358.8-690700"
  - "1eRASS J114359.4-690703"
  - "AT 2022iwn"
  - "ATLAS22net"
  - "SMSS J164932.75-890712.8"
  - "Gaia DR4 5764660132090980480"
  - "Gaia DR3 5764660132090980480"
  - "ZTF19actnsda"
  - "Gaia DR4 2914491002348601216"
  - "Gaia DR3 2914491002348601216"
  - "TIC 706667206"
  - "1eRASS J055323.3-250957"
summary_rows:
  - label: Gaia J0856-7423
    value: "superhumps every 2.132 ± 0.005 h, 0.26 mag from top to bottom"
    dim: "TESS alone, June 2025; ten outbursts 2014 to 2025, six in Gaia, four in TESS"
  - label: ZTF20aavtfxl
    value: "superhumps every 89.0 ± 0.2 min (2020) and 89.5 ± 0.3 min (2024)"
    dim: "TESS alone; nine outbursts since 2017: one in ATLAS alone, eight in ZTF, three of them also in TESS"
  - label: J114358
    value: "superhumps every 92.6 min on average (0.0643 d)"
    dim: "TESS alone, 2023 and 2026, with the same drift; outbursts: two in Gaia, three in TESS"
  - label: AT 2022iwn
    value: "nine outbursts, 2015 to 2023"
    dim: "Gaia, SkyMapper, ATLAS and TESS; 0.9° from the south celestial pole"
  - label: ZTF19actnsda
    value: "six outbursts, 2017 to 2026"
    dim: "Gaia, ZTF and TESS; the one of December 2020 in both TESS and ZTF"
  - label: Orbits
    value: "about 2.05 h, 87 min and 90.5 min (estimates)"
    dim: "From the superhumps, in the order above, each within about 2 min; not measured"
  - label: Spectra
    value: "none found"
    dim: "One spectrum per star would confirm the class"
viewer_data:
  export_pill: "Five dwarf novae from TESS, Gaia and ZTF, three with superhumps"
reproduce:
  command: "python3 findings/code/five-dwarf-novae-tess-outbursts/verify.py"
  files:
    - path: findings/code/five-dwarf-novae-tess-outbursts/verify.py
      label: "Recomputes the quoted numbers from the tables here (standard library, seconds)"
    - path: findings/code/five-dwarf-novae-tess-outbursts/README.md
      label: "Data, method, limits and credits in more detail, star by star"
    - path: findings/code/five-dwarf-novae-tess-outbursts/stars.csv
      label: "The five stars: positions, names, quiet brightness, Gaia classes"
    - path: findings/code/five-dwarf-novae-tess-outbursts/outbursts.csv
      label: "All 39 known outbursts: date, telescope, magnitude"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_j0856_tess_sector93.csv
      label: "Gaia J0856-7423: the long outburst with superhumps, every 200 seconds"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_j0856_superhump_measurements.csv
      label: "Gaia J0856-7423: three separate measurements of the superhumps"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_tess_light.csv
      label: "ZTF20aavtfxl: TESS light of the star and of four empty places"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_ztf_images.csv
      label: "ZTF20aavtfxl: the star measured in 675 ZTF images"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_outbursts.csv
      label: "ZTF20aavtfxl: length and kind of the nine outbursts"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_tess_sectors.csv
      label: "ZTF20aavtfxl: the 42 TESS sectors and what they show"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf20aavtfxl_quiet_stretches.csv
      label: "ZTF20aavtfxl: the same period search in 186 quiet stretches"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_tess_humps.csv
      label: "J114358: TESS light every 200 seconds during both long outbursts"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_tess_hourly.csv
      label: "J114358: TESS light hour by hour, May 2019, May 2023 and January 2026"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_hump_times.csv
      label: "J114358: how early or late the humps come, and their size"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_local_periods.csv
      label: "J114358: the period in short stretches"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_controls.csv
      label: "J114358: the same search at 32 empty places"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_gaia_epochs.csv
      label: "J114358: Gaia DR4 brightness, pass by pass"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_extract_tess.py
      label: "J114358: measures the star in public TESS cutouts (needs numpy, scipy, astropy)"
    - path: findings/code/five-dwarf-novae-tess-outbursts/j114358_leftover_signal.py
      label: "J114358: what remains once the humps are removed (needs numpy)"
    - path: findings/code/five-dwarf-novae-tess-outbursts/tess_light_curves.csv
      label: "TESS light curves of eight outbursts of Gaia J0856-7423, AT 2022iwn and ZTF19actnsda"
    - path: findings/code/five-dwarf-novae-tess-outbursts/tess_checked_days.csv
      label: "Days on which TESS would have shown an outburst of these three, by sector"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_dr4_passes.csv
      label: "Gaia DR4 brightness of these three, pass by pass"
    - path: findings/code/five-dwarf-novae-tess-outbursts/gaia_visits.csv
      label: "All times at which Gaia looked at Gaia J0856-7423 and AT 2022iwn"
    - path: findings/code/five-dwarf-novae-tess-outbursts/ztf19actnsda_ztf_points.csv
      label: "ZTF measurements of ZTF19actnsda"
    - path: findings/code/five-dwarf-novae-tess-outbursts/make_figure.py
      label: "Draws the figure from these tables"
    - path: findings/code/five-dwarf-novae-tess-outbursts/searches.json
      label: "Log of the catalogue and literature searches"
  data_inputs: "TESS full-frame images, sectors 6 to 110 (MAST TESScut); Gaia DR4 epoch photometry, on-board detections, astrometry and classifier (ESA Gaia archive); ZTF light curves and public images (IRSA) and alerts (ALeRCE); SkyMapper DR4; NOIRLab Source Catalog DR2; Legacy Surveys DR9; Pan-STARRS1 (brightness scale of 21 ZTF images); eRASS1; Gaia DR3 dust estimates of neighbouring stars"
credit:
  observed_by: "NASA TESS; ESA Gaia; Zwicky Transient Facility; SkyMapper; ATLAS; Legacy Surveys; SRG/eROSITA; Swift"
  measured_by: "Josh Ludan, with AI agents (Claude), from public data; Gaia magnitudes: Gaia DPAC"
  found_by: "Gaia J0856-7423: listed as variable by Mowlavi et al. 2021 and in Gaia DR4, without a class. ZTF20aavtfxl: seen by ATLAS on 2017-07-21 and reported as AT 2017fpa, without a class; public ZTF alerts since April 2020. J114358: X-ray source of Swift, cataclysmic variable candidate in Wang and Takata 2025 and by Gaia DR4's classifier. AT 2022iwn: reported by ATLAS on 2022-04-28, without a class. ZTF19actnsda: public ZTF alerts since 2019; class cataclysmic variable from Gaia DR4's automatic classifier. Outburst histories and superhumps: Josh Ludan, with AI agents (Claude)"
data:
  survey: "TESS; Gaia; ZTF; SkyMapper; Legacy Surveys"
  release: "TESS sectors 6 to 110; Gaia DR4; ZTF public light curves to 2025 and public images to February 2026; SkyMapper DR4; Legacy Surveys DR9"
  usage_rules: "Public data; credit NASA/MIT/TESS and MAST, ESA/Gaia/DPAC, ZTF and IRSA, the ALeRCE broker, SkyMapper, the DESI Legacy Imaging Surveys, Pan-STARRS1 and eROSITA (see README)"
known_check:
  date: "2026-12-23"
  sources: ["Gaia DR4", "Gaia DR3", "VSX", "VizieR", "Open CV Catalog", "Ritter & Kolb", "Downes et al.", "GCVS", "more than 20 lists of cataclysmic variables", "ALeRCE", "eRASS1", "Swift 2SXPS", "Latest Supernovae lists with TNS names, 2000 to 2024", "vsnet-alert", "MAST", "arXiv", "NASA ADS", "Zenodo", "Skydex", "web search"]
  result: "Gaia J0856-7423 is in a list of large-amplitude Gaia variables (Mowlavi et al. 2021, A&A 648, A44) and flagged variable in Gaia DR4, without a class. ZTF20aavtfxl was reported once, by ATLAS on 21 July 2017 at magnitude 18.3 (AT 2017fpa), type unknown, and has public ZTF alerts since 2020; ALeRCE's main classifiers lean towards a supernova, two newer ones put 'CV/Nova' first (90% and 20%). J114358 is an X-ray source (Swift 2SXPS, eRASS1), a cataclysmic variable candidate without a period in Wang and Takata 2025 (A&A 698, A321), and CV in Gaia DR4 (0.9998). AT 2022iwn was reported once, by ATLAS on 28 April 2022 at magnitude 18.8, type unknown; Gaia DR4 flags it as variable without a class and lists it as a quasar candidate (0.89). ZTF19actnsda is CV in Gaia DR4 (0.99995), without a clear class at ALeRCE. We found no earlier report of repeated outbursts, superhumps or a period for any of the five. Apart from the lists named above, none is in VSX (VizieR copy; for ZTF20aavtfxl also the live page), Ritter & Kolb, Downes et al., the further lists of variable stars checked for each star, or Skydex, and arXiv and Zenodo give nothing under any of their names. The catalogue of TESS periods of 2,544 cataclysmic variables (arXiv:2603.03539) uses only two-minute targets, and none of the five was one. NASA ADS full text (23 December 2026): no earlier report of this result under any of their names; AT 2017fpa stands only in ATLAS's own alert report. Not reached: SIMBAD (no mirror answered; its name service does not know ZTF20aavtfxl), ASAS-SN photometry, the live Transient Name Server, the vsnet archive beyond subject lines, and the full table of arXiv:2603.03539. Full log: findings/code/five-dwarf-novae-tess-outbursts/searches.json."
reported_to: "not yet"
---

## Plain-language summary

Five faint stars flare up again and again: dwarf novae, white dwarfs that take gas from a close companion. In three of them the light also pulses during long outbursts.

## Introduction

The gas gathers in a disc that lights up now and then. In SU UMa stars some outbursts last longer; the disc turns lopsided, and a hump of light returns slightly slower than the orbit: superhumps.

All five were known: Gaia J0856−7423 as a variable star (Mowlavi et al. 2021, A&A 648, A44), ZTF20aavtfxl as an unexplained flash (ATLAS, 2017: AT 2017fpa) and in ZTF alerts since 2020, J114358 (2SXPS J114358.8−690700) as an X-ray source and cataclysmic variable candidate (Wang and Takata 2025, A&A 698, A321), AT 2022iwn as another unexplained flash (ATLAS, 2022), and ZTF19actnsda as a cataclysmic variable from Gaia DR4's automatic classifier. We found no earlier report of repeated outbursts or superhumps for any of them.

## Methods

The stars turned up in a search of TESS images for new sources. We checked Gaia DR4 (2014 to 2020), ZTF and SkyMapper and searched the TESS outbursts for periods, with quiet stretches, neighbouring places and shuffled data as controls.

## Results

**TESS and, independently, Gaia or ZTF saw every star erupt.** ZTF caught the same outburst as TESS in ZTF19actnsda and the same three in ZTF20aavtfxl; in the others Gaia caught different ones. This entry's coordinates belong to the first row; rows two to five hold the other stars.

| Star (RA, Dec in °) | Quiet, brightest | Outbursts in TESS | Outbursts elsewhere | Superhumps (TESS alone) |
|---|---|---|---|---|
| Gaia J0856−7423 (134.2067, −74.3867) | g 22.0, G 16.7 | 2019 Apr 2, 2023 Apr 8 and 2023 Jun 6, 2 to 3 days each; **2025 Jun 23, 5 days or more** | Gaia 2014 Aug 25, 2015 Apr 7, 2015 Nov 22, 2017 May 4, 2018 Nov 19, 2019 Jul 3 | 2.132 ± 0.005 h |
| ZTF20aavtfxl (262.4939, +69.6646) | g 23.4, g 17.3 | **2020 Apr 22, 16 days**; 2022 Feb 18, 3.5 days; **2024 Apr 19, 15 days** | ZTF: the same three; 2018 Nov 21, 14 days or more; 2021 Mar 24, 4 days at most; 2021 Apr 2, 11 to 13 days; 2023 Mar 17; 2025 Jan 18, under 4 days; ATLAS 2017 Jul 21, length unknown | 89.0 ± 0.2 min (2020), 89.5 ± 0.3 min (2024) |
| J114358 (175.9947, −69.1170) | G 19.7, T 15.0 | 2019 May 11, 3 days; **2023 May 16, 14.5 days**; **2026 Jan 5 (already fading) to 15 or later** | Gaia 2014 Nov 27, 2015 Aug 18 | 92.6 min on average (0.0643 days) |
| AT 2022iwn (252.3861, −89.1203) | g 22.3, G 17.3 | 2020 Jul 5 (end of a long one, 5 days or more); 2023 Jun 4, 2 days | Gaia 2015 May 5, 2015 Dec 13, 2016 Dec 6, 2018 Apr 10, 2018 Nov 21, 2019 Apr 22 with SkyMapper 2019 Apr 18 (counted as one); ATLAS 2022 Apr 28 | none found, but ordinary ones would have escaped us |
| ZTF19actnsda (88.3459, −25.1661) | g 21.0, g 16.3 | 2020 Dec 6, 5 days; 2026 Oct 19, 3 days | ZTF 2020 Dec 10 (the same), 2019 Nov 18, 2022 Dec 23, 2024 Mar 19; Gaia 2017 Jan 10 | none found |

**Superhumps (outbursts in bold) come from TESS alone.**

- **Gaia J0856−7423:** a wave appeared two days after the rise began and grew to 0.26 magnitudes from top to bottom.
- **ZTF20aavtfxl:** the humps swing by about 6% either way; in both years they roughly double within two days.
- **J114358:** the humps swing by 11 to 13% either way near the top. Their period drifts: in 2023 it was 0.0648 days at first, 0.0640 two days later, 0.0645 within a week and 0.0640 at the end; 2026 repeats the last three steps. Superhumps usually drift like this (Kato et al. 2009, PASJ 61, S395); an orbit keeps time.

## Discussion

**Class.** Superhumps make ZTF20aavtfxl and J114358 SU UMa stars, and Gaia J0856−7423 probably one. We found no spectra; AT 2022iwn and ZTF19actnsda could still be AM CVn stars, whose gas is helium. Gaia DR4 lists AT 2022iwn as a quasar candidate, but quasars do not erupt like this.

**Orbits are estimates.** The usual link with superhumps (Gänsicke et al. 2009, MNRAS 397, 2170) gives about 2.05 hours, 87 minutes and 90.5 minutes, in table order.

**J114358 looks faint for its class.** At about 1,800 light-years (Gaia parallax), it reached absolute magnitude 6.3 in 2023, or 5.9 allowing for dust; about 4.6 is usual (Patterson 2011, MNRAS 411, 2695). A steeply tilted disc could explain this.

**ZTF20aavtfxl is far away:** 10,000 to 12,000 light-years if its peaks are as bright as usual (within 20%), and some 6,000 above our galaxy's disc.

**X-rays.** 1eRASS J055323.3−250957 (Merloni et al. 2024, A&A 682, A34) lies 3.8 arcsec from ZTF19actnsda; the chance of a random match so close is about 1 in 1,000.

One spectrum per star would settle the class: hydrogen lines, or helium alone.
