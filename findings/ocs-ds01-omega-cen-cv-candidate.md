---
id: ocs-ds01-omega-cen-cv-candidate
name: "OCS-DS-01 (Gaia DR3 6083772968079356544)"
short_description: "Possible CV near omega Cen that has faded 3-4 times by 0.9-2.2 mag; Gaia DR4 confirms one fade"
claim: "Gaia DR3 6083772968079356544 (OCS-DS-01), already catalogued as a CV-type variable (AAVSO VSX, from the Gaia DR3 classifier), is characterised here and tested for membership: located 27.8 arcmin (44 pc projected) from NGC 5139's centre, it is an archival cataclysmic-variable candidate whose Gaia DR4 proper motion is consistent with the cluster (offset 0.57 mas/yr, chi2=4.59/2, p=0.10), with three to four low states of 0.9-2.2 mag across Gaia/DECam/ATLAS and an FUV excess (>= 1.6 mag 95% lower bound). Membership is unconfirmed, pending optical spectroscopy."
claim_type: archival-candidate
kind: cataclysmic-variable-candidate
uat:
  - "Cataclysmic variable stars"
  - "Nova-like variable stars"
  - "Globular star clusters"
moving: false
discoverer: "Tim Swanson (@collectrix)"
discovered_date: "2026-10-12"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 36
  survey: auto
  blink_surveys: ["dss2", "legacy", "unwise"]
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: 201.418492
  dec_deg: -47.057149
identifiers:
  - "Gaia DR3 6083772968079356544"
  - "OCS-DS-01"
  - "4FGL J1325.4-4706 (inconclusive, not localized to DS-01)"
  - "OCS Paper K v1.2 (last revised 2026-12-23), doi:10.5281/zenodo.25580832"
  - "OCS K research note, doi:10.5281/zenodo.25385977"
  - "OCS Gaia DR4 research note, doi:10.5281/zenodo.25539852"
  - "AAVSO VSX: Gaia DR3 6083772968079356544, type CV (Gaia collaboration)"
summary_rows:
  - label: Gaia G
    value: "18.98 mag"
    dim: "27.8 arcmin from NGC 5139"
  - label: PM membership
    value: "p = 0.10 (Gaia DR4)"
    dim: "chi2 = 4.59 / 2, 0.57 mas/yr; unconfirmed"
  - label: Low states
    value: "3 to 4 events"
    dim: "0.9-2.2 mag (Gaia/DECam/ATLAS)"
  - label: Fermi-LAT
    value: "Inconclusive"
    dim: "4FGL J1325.4-4706 unlocalized"
viewer_data:
  plot:
    mode: timeseries
    x_label: "MJD"
    y_label: "Magnitude (DECam r, raw; Gaia DR4 G)"
    invert_y: true
    series:
      - label: "OCS-DS-01, DECam r per exposure (Paper K Fig. lc input)"
        color: "#2563eb"
        style: points
        points: [[56289.3489, 18.928, 0.011], [56344.186, 19.102, 0.013], [56403.048, 19.133, 0.011], [56403.0495, 19.104, 0.011], [56403.051, 19.038, 0.011], [56671.312, 19.033, 0.01], [56671.3135, 19.033, 0.01], [56713.2237, 19.195, 0.027], [56713.2251, 19.165, 0.027], [56713.2283, 19.066, 0.013], [56713.2358, 18.974, 0.013], [56713.2396, 19.022, 0.013], [56713.2415, 19.059, 0.025], [56713.2427, 19.053, 0.026], [56753.0719, 20.31, 0.078], [56753.0776, 20.169, 0.054], [56753.0831, 20.057, 0.048], [56753.0943, 20.17, 0.05], [56753.0952, 20.103, 0.047], [56753.0956, 20.095, 0.046], [56753.0961, 20.089, 0.048], [56753.0965, 20.18, 0.053], [56753.097, 20.208, 0.054], [56822.9667, 20.547, 0.099], [56822.9671, 20.593, 0.13], [56822.9675, 20.874, 0.127], [56826.9739, 20.136, 0.072], [56826.9743, 20.191, 0.079], [57069.2363, 18.998, 0.007], [57069.2383, 18.996, 0.007], [57161.1371, 19.106, 0.015], [57192.1439, 19.026, 0.01], [57235.9862, 19.033, 0.015], [57407.3026, 19.005, 0.011], [57407.3036, 18.963, 0.011], [57407.3045, 18.95, 0.011], [57407.3054, 18.953, 0.011], [57442.2981, 19.07, 0.021], [57443.2518, 19.067, 0.017], [57443.2527, 19.05, 0.017], [57443.2537, 19.027, 0.017], [57443.2546, 19.064, 0.018], [57443.2555, 19.043, 0.036], [57443.2559, 19.064, 0.036], [57443.2564, 18.989, 0.035], [57443.2568, 19.055, 0.036], [57443.301, 19.026, 0.017], [57443.3019, 19.064, 0.017], [57443.3028, 19.109, 0.017], [57443.3037, 19.115, 0.017], [57443.3047, 19.05, 0.034], [57443.3051, 19.05, 0.035], [57443.3056, 19.039, 0.034], [57443.306, 19.1, 0.035], [57451.2282, 19.012, 0.021], [57451.2356, 19.025, 0.02], [57451.2393, 18.954, 0.018], [57452.3054, 19.093, 0.009], [57452.3067, 19.119, 0.01], [57452.308, 19.149, 0.01], [57454.2702, 19.019, 0.025], [57454.2712, 19.064, 0.025], [57454.2721, 19.074, 0.025], [57454.274, 19.11, 0.028], [57454.2749, 19.116, 0.027], [57454.2767, 19.016, 0.024], [57454.2777, 19.057, 0.026], [57454.2786, 19.056, 0.027], [57454.2795, 19.018, 0.025], [57454.2805, 18.976, 0.025], [57454.2814, 19.02, 0.025], [57454.2823, 18.975, 0.025], [57454.2832, 18.999, 0.026], [57454.2842, 19.021, 0.026], [57454.2851, 19.003, 0.025], [57454.286, 19.012, 0.026], [57454.287, 18.978, 0.027], [57454.2879, 19.041, 0.028], [57454.2888, 19.009, 0.027], [57454.2897, 19.066, 0.027], [57454.2907, 19.027, 0.026], [57454.2916, 19.02, 0.027], [57454.2934, 18.985, 0.026], [57454.2944, 19.022, 0.025], [57454.2953, 19.072, 0.026], [57454.2962, 19.098, 0.027], [57454.2971, 19.049, 0.027], [57454.299, 19.051, 0.025], [57454.3, 19.087, 0.026], [57454.3009, 19.065, 0.027], [57454.3018, 19.064, 0.027], [57454.3027, 19.065, 0.027], [57454.3037, 19.065, 0.027], [57454.3046, 19.039, 0.026], [57454.3055, 19.011, 0.027], [57454.3064, 19.037, 0.028], [57454.3074, 19.087, 0.027], [57454.3083, 19.069, 0.026], [57454.3092, 19.081, 0.027], [57454.3102, 19.012, 0.026], [57454.3111, 19.08, 0.028], [57454.312, 19.049, 0.026], [57454.3129, 19.041, 0.026], [57454.3139, 19.078, 0.026], [57454.3148, 19.041, 0.027], [57454.3157, 19.013, 0.027], [57454.3167, 19.063, 0.027], [57454.3176, 19.042, 0.026], [57454.3186, 19.073, 0.027], [57454.3195, 19.055, 0.027], [57504.976, 19.437, 0.122], [57504.9767, 19.543, 0.09], [57504.9774, 19.484, 0.087], [57529.0348, 19.216, 0.029], [57534.2159, 19.323, 0.086], [57534.2162, 19.163, 0.083], [57534.2169, 19.229, 0.084], [57534.2173, 19.009, 0.073], [57534.2176, 19.301, 0.097], [57534.218, 19.071, 0.086], [57534.2183, 19.084, 0.076], [57827.3754, 19.619, 0.031], [57855.1748, 20.558, 0.074], [58205.1564, 19.173, 0.02], [58238.2512, 19.149, 0.065], [58238.3089, 19.192, 0.078], [58240.1968, 19.033, 0.064], [58240.218, 19.278, 0.061], [58240.255, 19.227, 0.066], [58240.2764, 19.359, 0.078], [58240.3041, 19.087, 0.066], [58240.3251, 19.414, 0.076], [58241.232, 19.13, 0.049], [58241.3075, 19.175, 0.072], [58241.3285, 19.175, 0.071], [58242.3104, 19.165, 0.053], [58243.1964, 18.968, 0.038], [58243.2442, 19.144, 0.045], [58680.0741, 19.146, 0.021]]
      - label: "OCS-DS-01, Gaia DR4 G per transit"
        color: "#ea580c"
        style: points
        points: [[56897.5317, 18.738, 0.016], [57024.6901, 18.791, 0.017], [57076.9264, 18.858, 0.026], [57199.172, 18.879, 0.013], [57199.246, 18.857, 0.067], [57226.9161, 18.89, 0.018], [57226.9901, 18.887, 0.012], [57255.1548, 18.904, 0.013], [57399.9865, 18.896, 0.023], [57452.7999, 18.898, 0.018], [57575.7943, 18.892, 0.01], [57606.9554, 18.872, 0.027], [57607.0294, 18.863, 0.015], [57727.8164, 18.859, 0.018], [57727.8904, 18.961, 0.018], [57736.8212, 18.994, 0.012], [57736.8952, 19.023, 0.014], [57775.534, 19.088, 0.018], [57806.8282, 19.619, 0.016], [57806.9022, 19.339, 0.017], [57828.4064, 19.922, 0.023], [57828.5826, 19.782, 0.031], [57828.6566, 19.825, 0.04], [57952.3256, 19.114, 0.017], [57952.3996, 19.109, 0.015], [57986.8013, 19.104, 0.021], [58006.3009, 18.985, 0.014], [58006.3749, 18.983, 0.017], [58101.4877, 19.011, 0.013], [58101.6639, 19.059, 0.015], [58115.9182, 19.034, 0.015], [58115.9922, 18.965, 0.016], [58151.2137, 19.228, 0.017], [58188.1234, 18.981, 0.012], [58188.1975, 19.112, 0.017], [58203.2049, 18.96, 0.022], [58203.3811, 19.058, 0.013], [58203.6313, 19.03, 0.021], [58273.6372, 18.967, 0.029], [58273.7113, 18.94, 0.014], [58273.8874, 19.005, 0.015], [58273.9614, 18.94, 0.012], [58290.3936, 19.101, 0.017], [58290.4676, 18.932, 0.015], [58290.6437, 19.075, 0.033], [58328.8732, 18.982, 0.016], [58328.9472, 18.927, 0.01], [58366.4135, 18.8, 0.014], [58381.0927, 18.951, 0.019], [58381.1667, 18.868, 0.026], [58475.9567, 19.043, 0.015], [58476.0307, 18.816, 0.02], [58494.9581, 18.84, 0.02], [58527.1887, 18.878, 0.016], [58649.1852, 18.639, 0.012], [58649.2592, 18.728, 0.009], [58672.4369, 18.943, 0.022], [58672.5109, 18.794, 0.014], [58713.0517, 18.823, 0.018], [58713.1257, 18.753, 0.016], [58833.7892, 18.843, 0.016], [58833.9654, 18.793, 0.017], [58855.9942, 18.835, 0.011], [58856.0682, 18.788, 0.012]]
reproduce:
  command: "python3 -c \"import csv; r=[x for x in csv.DictReader(open('findings/code/ocs-ds01-omega-cen-cv-candidate/fig_lc_data.csv')) if x['band']=='r' and x['survey']=='DECam']; v=[float(x['value']) for x in r]; print(len(r), 'r epochs', min(v), max(v))\""
  files:
    - path: findings/code/ocs-ds01-omega-cen-cv-candidate/fig_lc_data.csv
      label: DECam (NSC DR2) and SkyMapper DR4 photometry of DS-01 behind Paper K Fig. lc (511 DECam exposures + 3 SkyMapper DR4 points, raw mag_auto)
    - path: findings/code/ocs-ds01-omega-cen-cv-candidate/dr4_epoch_g.csv
      label: Gaia DR4 G-band epoch photometry of DS-01 (64 transits, renormalised errors)
    - path: findings/code/ocs-ds01-omega-cen-cv-candidate/lc_j1325.json
      label: Fermi-LAT annual light curve of the unassociated source 4FGL J1325.4-4706 (not localised to DS-01)
  repo: "https://github.com/PostOakLabs/OCS"
  data_inputs: "Gaia DR3 and DR4, NOIRLab NSC DR2 (DECam), SkyMapper DR4, ATLAS, GALEX, Swift 2SXPS, eROSITA, Fermi-LAT 4FGL-DR4."
credit:
  observed_by: "ESA Gaia, CTIO DECam/NSC, ATLAS, GALEX, Swift, eROSITA, Fermi-LAT"
  measured_by: "Tim Swanson (The Omega Centauri Society)"
  found_by: "Tim Swanson (@collectrix), with AI assistance disclosed in source manuscript"
data:
  survey: "Multi-wavelength public archives (Gaia DR3 and DR4 / DECam / ATLAS / GALEX / X-ray / Fermi-LAT)"
  release: "OCS Paper K v1.2 (last revised 2026-12-23), Zenodo doi:10.5281/zenodo.25580832 (2026-12-24); K research note doi:10.5281/zenodo.25385977 (2026-12-18); Gaia DR4 note doi:10.5281/zenodo.25539852 (2026-12-24)"
  usage_rules: "Open public archive data; no proprietary observations."
known_check:
  date: "2026-12-24"
  sources:
    - "Skydex index (llms.txt and macrogrants/skydex main 5e781cbf, 1,517 findings, 2026-12-18; main fce0d87, 2026-12-24)"
    - "Gaia DR3 variability classifier"
    - "Gaia DR4 vari_summary / vari_classifier_result (ESA TAP, 2026-12-18)"
    - "AAVSO VSX cone search (2026-12-18)"
    - "arXiv / OpenAlex / Zenodo (2026-12-18, repeated 2026-12-24)"
    - "SIMBAD / VizieR / ADS (checked in Paper K)"
  result: "No prior Skydex entry for Gaia DR3 6083772968079356544 / OCS-DS-01. Classed as CV in the Gaia DR3 variability pipeline with a weak score (0.129); no optical spectrum or RV exists. 2026-12-18: arXiv, OpenAlex and Zenodo return no hits on the Gaia ID or on 4FGL J1325.4-4706; on 2026-12-24 the only omega Centauri records on this source are the author's own Zenodo deposits. Gaia DR4 (same source_id) lists it in vari_summary, and its vari_classifier_result row carries no best class. AAVSO VSX (re-queried 2026-12-18) lists the Gaia DR3 source as type CV, discovered by the Gaia collaboration (the DR3 classifier label), so the object is a catalogued variable; this entry's contribution is the multi-wavelength characterisation and the membership test, not first identification. Chen et al. (arXiv:2610.30604) classify the cluster's Chandra sources within about 10 arcmin of the centre; DS-01 at 27.8 arcmin lies outside that coverage. NED lists the co-located GALEX source GALEXASC J132540.45-470326.1 (0.5 arcsec) with a default extragalactic class."
reported_to: "Zenodo deposits doi:10.5281/zenodo.25580832 (Paper K v1.2, 2026-12-24; v1.0 is doi:10.5281/zenodo.25385975) and doi:10.5281/zenodo.25385977 (K research note), 2026-12-18; doi:10.5281/zenodo.25539852 (Gaia DR4 note), 2026-12-24; no journal submission yet"
---

## Plain-language summary
A faint star in the outer halo of the globular cluster Omega Centauri flickers and has dropped in brightness three or four times by about 1 to 2 magnitudes, and it shines strongly in far-ultraviolet light. That behaviour fits a white dwarf feeding on a companion star (a cataclysmic variable), but no spectrum exists yet to confirm it.

## Introduction
Gaia DR3 6083772968079356544 (OCS-DS-01) lies 27.8 arcmin (44 pc projected, 10.8 core radii) from the centre of NGC 5139, and the Gaia DR3 variability classifier labels it a cataclysmic variable (CV) with a weak score, so it is already listed in AAVSO VSX as a CV. The new content here is its characterisation and membership. If it is a member and a CV, it is an accreting white dwarf in the cluster's outer halo, where crowding is low enough for archival light curves.

## Methods
We combined archival Gaia DR3 and DR4 astrometry, Gaia DR4 epoch photometry, DECam (NSC DR2), SkyMapper, ATLAS and GALEX photometry, Swift 2SXPS and eROSITA X-ray rows, and a pre-registered Fermi-LAT test of the nearby unassociated source 4FGL J1325.4-4706. DECam faint nights were certified with a comparison-star zero-point check, and the eROSITA association was tested against a rotation control.

## Results
The Gaia DR4 proper motion differs from the local cluster mean by 0.57 mas/yr (chi2 = 4.59 for 2 dof, p = 0.10 at the measured local dispersion); the less precise DR3 value gave chi2 = 2.46, p = 0.29. Vasiliev & Baumgardt (2021) list a membership probability of 0.9989 from earlier Gaia data. Gaia, DECam and ATLAS record three to four low states of 0.9-2.2 mag: two of the DECam windows are 70 d apart and may be one long event. DR4 epoch photometry reproduces one fade, to G = 19.92, and shows no new one. DR4 assigns the source no variability class. A far-ultraviolet excess is required (95% lower bound 1.6 mag, subject to the GALEX catalogue extraction). Swift 2SXPS has a row with a 2.9 arcsec (90%) error radius; the eROSITA match is not independently significant after the rotation control. The Fermi-LAT test is inconclusive: TS = 108.848 in model M1, but localisation failed and the gamma-ray source is not localised to DS-01. The graph shows the raw DECam r-band exposures, with no zero-point correction, and the Gaia DR4 G transits.

## Discussion
DS-01 is an archival candidate (astrometric member pending spectrum): the light curve resembles a VY Scl-type nova-like or a polar in a low state, and a transitional millisecond pulsar in its disc state is not excluded. Cluster membership is unconfirmed: it rests on proper motion, and the agreement is weaker in DR4 than in DR3. An optical spectrum covering Balmer and He II lines, with a radial velocity, would settle both the CV classification and membership. Chen et al. (arXiv:2610.30604) classify Chandra sources only within about 10 arcmin, so DS-01 is outside their coverage.

*AI assistance: archive queries, coding, citation checks and drafting were done with substantial help from large language models (Claude, Anthropic; Gemini, Google) under the author's direction; the author takes responsibility for all claims.*

## Corrections

- 2026-12-18: first posted.
- 2026-12-24: updated with Gaia DR4. Proper-motion test changed from p = 0.29 (DR3) to p = 0.10 (DR4), and membership is now stated as unconfirmed. "Four low states" changed to "three to four", because two DECam windows may be one event. Added the DR4 G-band photometry, which reproduces one fade. DR4 gives no variability class. Details: doi:10.5281/zenodo.25539852. The entry now cites Paper K v1.2.
