---
id: 2010-wd81-catalina-orbit
name: 2010 WD81 (TESS TNO-2)
short_description: "Eight Catalina sightings tighten the orbit of a large, distant world that may be a bit smaller than thought"
claim: "2010 WD81 (TESS TNO-2, discovered by Han et al. 2026) is recovered on eight nights of archival Catalina G96 images from 2020 to 2026. With the published astrometry they give a = 62.638 +/- 0.003 au, e = 0.45097 and i = 16.4004 deg (barycentric), and Pan-STARRS1 stack photometry gives H_V of about 3.9, fainter than the 3.6 first reported."
claim_type: recovery
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Orbit determination
moving: true
discoverer: "Ella Puerto (@eagnespuerto), Pixel Hodgson"
discovered_date: "2026-11-29"
viewer: solar-orbit
images:
  cutout_label: "Catalina G96, one night per frame, stacked on the object's motion (N up, E left)"
  fov_arcsec: 36.5
  scale_label: "36.5 arcsec wide"
  cutouts:
    - src: findings/assets/2010-wd81-catalina-orbit/css_2020-10-22.webp
      label: "2020-10-22 · 4 × 30 s · S/N 11.1"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2021-11-04.webp
      label: "2021-11-04 · 4 × 30 s · S/N 6.4"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2023-03-04.webp
      label: "2023-03-04 · 4 × 30 s · S/N 5.9"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2023-10-21.webp
      label: "2023-10-21 · 4 × 30 s · S/N 11.5"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2024-10-26.webp
      label: "2024-10-26 · 4 × 30 s · S/N 6.0"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2025-01-05.webp
      label: "2025-01-05 · 4 × 30 s · S/N 7.5"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2025-01-21.webp
      label: "2025-01-21 · 4 × 30 s · S/N 5.3"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2010-wd81-catalina-orbit/css_2026-02-07.webp
      label: "2026-02-07 · 4 × 30 s · S/N 10.6"
      crosshair: [0.5, 0.5]
coords:
  ra_deg: 84.211317
  dec_deg: 38.568336
  epoch_mjd: 61078.10058
identifiers:
  - "2010 WD81"
  - "TESS TNO-2"
  - "K10W81D"
summary_rows:
  - label: orbit
    value: "a 62.638 au · e 0.45097 · i 16.4004°"
    dim: "barycentric, JD 2460000.5; ±0.003 au, ±0.00003, ±0.00003°"
  - label: orbit shift
    value: "a −0.003 au (0.7σ); 0.2″ on the sky"
    dim: "adding Catalina to the 31 published observations"
  - label: H_V
    value: "≈ 3.9 (3.7 from single detections)"
    dim: "Han et al. 3.6 ± 0.24 · JPL 3.62 ± 0.30 · MPC 3.46"
  - label: diameter
    value: "about 780 km (440–1100 km)"
    dim: "assumed albedo 0.08 (0.25–0.04); not measured"
viewer_data:
  el:
    a: 63.191072
    e: 0.452305
    i: 16.38446
    node: 332.369558
    peri: 214.822417
    M0: 310.926299
    n: 0.0019620971
    epoch: 2461200.5
  obs_jd:
    - 2459144.87603
    - 2459522.85389
    - 2460007.65872
    - 2460238.82197
    - 2460609.84830
    - 2460680.84518
    - 2460696.73221
    - 2461078.60058
reproduce:
  command: python3 findings/code/2010-wd81-catalina-orbit/refit.py de440s.bsp
  files:
    - path: findings/code/2010-wd81-catalina-orbit/refit.py
      label: Orbit fits, held-out test and H_V
    - path: findings/code/2010-wd81-catalina-orbit/results.json
      label: All fitted elements, residuals and magnitudes
    - path: findings/code/2010-wd81-catalina-orbit/2010WD81_CSS_G96_MPC.psv
      label: ADES file submitted to the MPC
    - path: findings/code/2010-wd81-catalina-orbit/mpc_published_2026-12-24.csv
      label: The 31 published observations used
    - path: findings/code/2010-wd81-catalina-orbit/restack.py
      label: Restacks the Catalina frames and remeasures the positions
    - path: findings/code/2010-wd81-catalina-orbit/frames.json
      label: The 32 Catalina frames
    - path: findings/code/2010-wd81-catalina-orbit/star_check.py
      label: Background-star check in Pan-STARRS1 stacks
  repo: "https://github.com/eagnespuerto/astrometry-projects/tree/main/tno2-recovery"
  data_inputs: "Catalina frames via CATCH (PSI/SBN), Pan-STARRS1 stacks (STScI), MPC observations API, JPL DE440s"
credit:
  observed_by: "Catalina Sky Survey, Mt. Lemmon (D. Rankin, G. J. Leonard, J. K. Hogan, K. W. Wierzchos)"
  measured_by: "E. Puerto, P. Hodgson"
  found_by: "Object discovered by T. Han, J. Audenaert, A. Shporer, D. Muthukrishna and G. R. Ricker (arXiv:2611.18452). Catalina recovery by E. Puerto and P. Hodgson in November 2026, with AI assistance, in the Claude Opus 5.5 era; orbit refit and checks on 2026-12-24."
data:
  survey: "Catalina Sky Survey (G96)"
  release: "Public PDS archive via CATCH"
  usage_rules: "Public archival data"
known_check:
  date: "2026-12-24"
  sources:
    - "MPC observations, orbit and submission-status services"
    - "JPL Small-Body Database"
    - "Skydex findings and follow-ups"
  result: "Known object. The MPC lists 31 observations and none from G96; no Skydex entry covers this object."
reported_to: "Minor Planet Center, 2026-12-15, submission 2026-12-15T08:32:40.880_0000CPpx; in the processing queue, not yet published (checked 2026-12-24)"
---

## Plain-language summary
2010 WD81 is a large icy body almost twice as far away as Neptune, found by the TESS space telescope team. We spotted it on eight more nights in older Catalina Sky Survey images, which sharpens its path, and measured it as somewhat fainter, so probably somewhat smaller, than first reported.

## Introduction
[Han et al. (2026)](https://arxiv.org/abs/2611.18452) discovered the object as TESS TNO-2. Precise ground-based positions covered 2010–2014 and December 2026, with only coarse TESS positions between them.

## Methods
We stacked four 30 s frames per night along the predicted motion and fitted all positions with an N-body model (Sun, eight planets, DE440). A fresh restack reproduces every submitted position within 0.04″, and Pan-STARRS1 stacks from 2010–2014 show nothing above 3σ at any of the eight places. H_V comes from Pan-STARRS1 stacks (r = 21.48, g − r = 0.56, so V = 21.75), corrected for distance and a phase slope of 0.14 mag/deg.

## Results
**Orbit.** Catalina refines the orbit without changing its character. Its positions average 0.27″ west and 0.12″ south of the orbit fitted to the published data, so the fit moves that way by about 0.2″.

| Barycentric, JD 2460000.5 | Published (31) | + Catalina (39) |
|---|---|---|
| a (au) | 62.6406 ± 0.0037 | 62.6380 ± 0.0032 |
| e | 0.45097 ± 0.00003 | 0.45097 ± 0.00003 |
| i (deg) | 16.40034 ± 0.00004 | 16.40037 ± 0.00003 |
| q (au) | 34.3919 ± 0.0024 | 34.3903 ± 0.0020 |

The gain is clearest without the December 2026 positions: Catalina cuts the uncertainty in a from 0.018 to 0.003 au, and the predicted December uncertainty from 2.2″ to 0.14″. The two held-out positions then fall within 0.7″. The MPC's a = 63.19 au is the same orbit in heliocentric form at a later date, not a disagreement; ours is 63.191 au in that form.

**Brightness.** The stacks give H_V = 3.91, against 3.6 ± 0.24 (Han et al.), 3.62 ± 0.30 (JPL) and 3.46 (MPC). For an assumed albedo of 0.08, the diameter falls from about 900 to 780 km.

## Discussion
The change to H_V ≈ 3.9 is our estimate, not an MPC value, and the Catalina positions carry no magnitudes. The 19 catalogued Pan-STARRS1 detections average H_V = 3.74; single detections near the survey limit tend to be biased bright, so we prefer the stacks, but 0.1–0.2 mag remains uncertain. The held-out December positions miss by more than the formal errors, so those are probably too small. We submitted only nights above S/N 5; three star-free December nights (2021, and two in 2024) unexpectedly showed nothing. Calibrated V photometry over several nights would settle both the brightness and those misses.
