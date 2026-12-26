---
id: omega-cen-nsc-dr2-variables-vetted-32
name: "171097_14937 + 31 Vetted NSC DR2 Variable Candidates in Omega Centauri"
batch_count: 32
short_description: "32 NSC DR2 variables near omega Cen vetted: 1 likely real (P=0.472 d), 3 unclear, 28 blends or aliases"
claim: "Light-curve, alias, and blend vetting of 32 high-amplitude NSC DR2 variables in the omega Centauri field that had no match in 16 variable-star catalogues or Gaia DR3 finds that the measured brightness of all 32 changes (median peak-to-peak amplitude 1.32 mag) but classifies only 1 as REAL-LIKELY (171097_14937, G=19.81, P=0.47156 d, Baluev FAP 4.0e-10) and 3 as UNCLEAR; 12 are blended and 16 are aliases or systematics. Five of the 32 (one UNCLEAR, four BLEND/ALIAS) now appear in the Gaia DR4 variability summary."
claim_type: audit
kind: variable-star-batch
uat:
  - "Variable stars"
  - "Periodic variable stars"
  - "Light curves"
  - "Globular star clusters"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-10-12"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 60
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 201.666874   # lead 171097_14937 = Gaia DR3 6083502733038669056 (DR3 epoch 2016.0)
  dec_deg: -47.831597
identifiers:
  - "Lead: NSC DR2 171097_14937 (Gaia DR3 6083502733038669056)"
  - "Unclear: 170643_45353 (Gaia DR3 6083719027608069376)"
  - "Unclear: 171096_35657 (Gaia DR3 6083676352783211264)"
  - "Unclear: 170643_122764 (Gaia DR3 6083713633124673536)"
  - "OCS HUNT-1 / D24 (branch hunt-lcvet-1)"
summary_rows:
  - label: REAL-LIKELY
    value: "1 / 32"
    dim: "171097_14937, P=0.47156 d"
  - label: UNCLEAR
    value: "3 / 32"
    dim: "secondary follow-up targets"
  - label: BLEND / ALIAS
    value: "12 / 16"
    dim: "22/32 have Gaia neighbour < 3 arcsec"
  - label: Median amp.
    value: "1.32 mag"
    dim: "range 0.83-5.38 mag"
viewer_data:
  plot:
    mode: scatter
    x_label: "Recomputed top Lomb-Scargle period (d)"
    y_label: "Maximum peak-to-peak amplitude (mag)"
    x_log: true
    series:
      - label: "All 32 vetted NSC DR2 survivors"
        color: "#2563eb"
        style: points
        points: [[0.8639, 1.486], [0.5171, 1.643], [0.4716, 1.363], [2.3964, 1.838], [0.9959, 1.094], [0.6561, 1.263], [9.1603, 0.879], [200.0, 0.992], [94.1176, 1.277], [0.1345, 5.376], [2.6359, 1.028], [0.1663, 1.023], [9.1603, 1.455], [1.1964, 1.241], [0.2461, 1.917], [0.1923, 4.367], [0.2608, 1.136], [0.2882, 1.073], [0.1166, 1.456], [0.2488, 1.294], [126.3158, 1.451], [0.6073, 1.436], [0.4133, 1.249], [0.4603, 1.508], [0.8253, 1.368], [0.2869, 1.245], [0.8974, 1.357], [0.3406, 1.14], [0.4975, 1.275], [184.6154, 0.827], [37.2093, 1.351], [0.1169, 1.521]]
reproduce:
  command: "python3 -c \"import csv; r=list(csv.DictReader(open('findings/code/omega-cen-nsc-dr2-variables-vetted-32/verdicts.csv'))); print(len(r), 'rows')\""
  files:
    - path: findings/code/omega-cen-nsc-dr2-variables-vetted-32/verdicts.csv
      label: Full 32-star vetting verdicts, FAPs, alias ratios, and blend metrics
    - path: findings/code/omega-cen-nsc-dr2-variables-vetted-32/report_table.csv
      label: Compact summary report table for all 32 targets
  repo: null
  data_inputs: "NOIRLab Data Lab NSC DR2 (nsc_dr2.meas joined to nsc_dr2.exposure), Gaia DR3 cone searches (6 arcsec), Legacy Survey DR10 cutouts."
credit:
  observed_by: "DECam / NOIRLab NSC DR2, ESA Gaia DR3, Legacy Survey DR10"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed in source report"
data:
  survey: "NOIRLab NSC DR2 x Gaia DR3"
  release: "OCS HUNT-1 / D24 (ocs-internal branch hunt-lcvet-1 @128a601a, run date 2026-10-12; no public paper or DOI, the attached tables are the public record)"
  usage_rules: "Open public archive data; no proprietary observations."
known_check:
  date: "2026-12-18"
  sources:
    - "Skydex index (llms.txt and macrogrants/skydex main 5e781cbf, 1,517 findings, 2026-12-18)"
    - "16 variable-star catalogues (D21: Clement, Kaluzny 2004, Weldrake 2007, Braga 2016, Navarrete 2017, Cohen 2012, Samus 2009, VSX, ASAS-SN)"
    - "Gaia DR3 variability table"
    - "ADS (0 hits on Gaia IDs)"
    - "Gaia DR4 dr3_neighbourhood + vari_summary + vari_classifier_result (ESA TAP, re-queried 2026-12-18)"
    - "arXiv / OpenAlex / Zenodo (2026-12-14 to 2026-12-18)"
  result: "All 32 survivors have no match within 3 arcsec in the 16 catalogues checked in D21 (Oct 2026) and are absent from Gaia DR3 variables. Gaia DR4 (all 32 have a probable dr3_neighbourhood match; 31 keep the same source_id, 170185_33544 maps to a different DR4 source_id and is not in vari_summary): 5 are in vari_summary (170643_122764 UNCLEAR; 170643_201928, 171097_88005, 171097_15465 BLEND; 170185_76184 ALIAS-OR-SYSTEMATIC), none with a DR4 classifier best class; the lead 171097_14937 is not in DR4 variability tables. No new arXiv/OpenAlex/Zenodo work on omega Cen variables since 2026-12-14 (only arXiv:2612.24079, JWST NIRISS stellar populations). ADS was not queried (no API token in this session)."
reported_to: "not yet"
---

## Plain-language summary
An automated search of the NOIRLab Source Catalog found 32 stars around Omega Centauri that change brightness strongly but were missing from published variable-star lists. Checking each light curve shows that the measured brightness of all 32 changes, though for blended stars a neighbour may be the cause. Only one has a clean, trustworthy period; most of the rest are blended with neighbours or carry periods set by the observing schedule.

## Introduction
Omega Centauri is one of the most crowded fields in the sky, so automated period searches in survey catalogues are prone to blends and aliases. These 32 candidates survived a literature check against 16 variable-star catalogues (Clement, Kaluzny 2004, Weldrake 2007, Braga 2016, Navarrete 2017, VSX, ASAS-SN and others) with no match within 3 arcsec.

## Methods
We re-fetched 10,277 NSC DR2 measurements, recomputed Lomb-Scargle periodograms per band, tested each period against daily, sidereal, annual and window-function aliases, and measured blending from Gaia DR3 neighbours (flux fraction in a 2 arcsec aperture). Verdicts follow fixed rules on period agreement between bands, alias power ratio and neighbour flux.

## Results
The measured brightness of all 32 changes by more than 0.2 mag in all four bands (median peak-to-peak 1.32 mag, range 0.83-5.38). Nine sit on system periods (1 d, 0.5 d, 1/3 d, sidereal, 9.16 d or the 200 d grid edge), and 22 have a Gaia neighbour within 3 arcsec contributing more than 10% of the flux. Verdicts: 1 REAL-LIKELY, 3 UNCLEAR, 12 BLEND, 16 ALIAS-OR-SYSTEMATIC. In four stars (170643_26127, 171547_21137, 171096_11818, 170185_57642) the catalogue period is not the top peak of its own periodogram; the plot shows recomputed periods. The lead, 171097_14937 (Gaia DR3 6083502733038669056, G = 19.81), has P = 0.47156 d at Baluev FAP 4.0e-10, with power above half the per-band maximum in 3 of 4 bands.

## Discussion
For the 12 BLEND stars the variability may belong to a neighbour, and for the 16 ALIAS stars the catalogue period is not usable. A seed-dependence defect in the pipeline's null-shuffle statistic (lsr) was found and fixed after this run; it does not affect periods, verdicts or the survivor list. Five of the 32 now appear in Gaia DR4 variability tables without a class. High-cadence photometry of 171097_14937 and the three UNCLEAR stars is the decisive next check. Full light curves and cutouts (about 11 MB) are not attached.

*AI assistance: archive queries, coding, citation checks and drafting were done with substantial help from large language models (Claude, Anthropic; Gemini, Google; DeepSeek) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 2026-12-18: first posted.
- 2026-12-24: wording only. The first version said that all 32 stars vary. The entry now says that their measured brightness changes, because 22 of the 32 have a neighbour that adds more than 10% to the measured flux. No number or verdict changes.
