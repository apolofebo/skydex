---
parent: mpc-itf-stripe82-ra-reflection
id: four-earlier-outer-orbits
title: Archival images could add 4.7 to 9.3 years to four outer Solar System observation arcs
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-24'
summary: Sloan images support three early identifications. Gaia-calibrated CFHT images support two of those and a fourth object. The earliest observation of 2014 TK115 moves from November 2013 to July 2004 if accepted.
evidence:
- label: Corrected tracklets
  value: 36 positions in 18 groups agree with predictions to within 0.59 arcsec.
- label: Additional Sloan imaging
  value: The three passing stacks use 30, 42 and 26 nights. Each beats all 1,023 offset controls.
- label: Independent telescope
  value: 20 MegaCam measurements in 16 exposures agree within 0.30 arcsec. Four exposures each contain two targets.
images:
  figure: findings/followups/mpc-itf-stripe82-ra-reflection/assets/four-earlier-outer-orbits/tk115-track.webp
  figure_caption: "Four CFHT exposures of the 2014 TK115 candidate. Brackets and open circles mark predictions. Gold dots show measured positions."
reproduce:
  command: python3 findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/verify.py
  data_inputs: MPC ITF, MPCORB and OBS80 records, JPL SBDB and DE440s, SDSS Stripe 82, CFHT MegaCam and Gaia DR3.
  files:
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/presentation.py
    label: "Replay the four MegaCam exposures and draw the orbital overview"
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2010PP81.jpl
    label: 2010PP81.jpl
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2010PP81.mpc
    label: 2010PP81.mpc
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2010PP81_night.csv
    label: 2010PP81_night.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2010VE253.jpl
    label: 2010VE253.jpl
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2010VE253.mpc
    label: 2010VE253.mpc
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2010VE253_night.csv
    label: 2010VE253_night.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2014OL394.jpl
    label: 2014OL394.jpl
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2014OL394.mpc
    label: 2014OL394.mpc
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2014OL394_night.csv
    label: 2014OL394_night.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2014TK115.jpl
    label: 2014TK115.jpl
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2014TK115.mpc
    label: 2014TK115.mpc
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/2014TK115_night.csv
    label: 2014TK115_night.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/CFHT_PLAN.md
    label: CFHT_PLAN.md
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/MPCORB.csv
    label: MPCORB.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/README.md
    label: README.md
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/assess.py
    label: assess.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/calibrate.py
    label: calibrate.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/catalog.py
    label: catalog.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/cfht.py
    label: cfht.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/cfimages.csv
    label: cfimages.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/cfmanifest.csv
    label: cfmanifest.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/checks.md
    label: checks.md
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/compare.py
    label: compare.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/control.csv
    label: control.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/cutouts.py
    label: cutouts.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/derived.py
    label: derived.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/direct.py
    label: direct.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/earlyfields.csv
    label: earlyfields.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/exposures.csv
    label: exposures.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/fields.csv
    label: fields.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/figure.py
    label: figure.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/further.py
    label: further.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/geometry.py
    label: geometry.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/grab.py
    label: grab.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/hits.csv
    label: hits.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/inverse.py
    label: inverse.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/itf-near.csv
    label: itf-near.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/leverage.csv
    label: leverage.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/leverage.py
    label: leverage.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/matched.csv
    label: matched.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/megacam.csv
    label: megacam.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/megacontrols.csv
    label: megacontrols.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/obscodes
    label: obscodes
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/offsets.csv
    label: offsets.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/original.obs
    label: original.obs
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/parse.cpp
    label: parse.cpp
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/parse.py
    label: parse.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/photo.py
    label: photo.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/pixels.py
    label: pixels.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/plate.py
    label: plate.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/refmanifest.csv
    label: refmanifest.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/requirements.txt
    label: requirements.txt
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/rerun.py
    label: rerun.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/restored.mpc
    label: restored.mpc
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/result.csv
    label: result.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/screen.py
    label: screen.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/selection.py
    label: selection.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/stamps.csv
    label: stamps.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/states.csv
    label: states.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/stripe82_run_census.csv
    label: stripe82_run_census.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/summary.csv
    label: summary.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/targets.txt
    label: targets.txt
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/trajectory.py
    label: trajectory.py
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/transforms.csv
    label: transforms.csv
  - path: findings/followups/mpc-itf-stripe82-ra-reflection/code/four-earlier-outer-orbits/verify.py
    label: verify.py
---

For 2014 TK115, the published observations in the [Minor Planet Center](https://minorplanetcenter.net/) file begin in November 2013. On 12 September 2004, an object at the predicted position moved 7.8 arcsec in 115 minutes across four Canada–France–Hawaii Telescope (CFHT) exposures. The same track reaches back to July 2004.

The animation holds the sky fixed while the point of light moves. The brackets follow the position predicted from later measurements. On the right, the gold dot with a halo shows the position measured in the current exposure. The two views use different angular scales.

## Earlier observations

I applied [David Jiménez Alba’s coordinate correction](https://doi.org/10.5281/zenodo.25183747) to Sloan Digital Sky Survey records. Comparing 136,875 groups of observations with 8,833 known orbits yielded repeated matches for 15 bodies. Across 2,000 displaced trials, only one trial had any repeated match. I followed up four potential extensions of at least four calendar years, excluding [2013 RE124](https://skydex.org/mpc-itf-stripe82-ra-reflection#followup-2013-re124-sdss-precovery).

| Object | First published date in MPC file | Proposed first date | Span in years |
|---|---|---|---|
| 2014 TK115 | 2013-11-22 | 2004-07-18 | 12.08 → 21.43 |
| (529823) 2010 PP81 | 2010-07-12 | 2003-06-04 | 15.33 → 22.43 |
| (543734) 2014 OL394 | 2010-06-15 | 2005-09-26 | 11.41 → 16.13 |
| 2010 VE253 | 2009-09-15 | 2004-07-18 | 16.49 → 21.65 |

![Four model orbits seen from above the ecliptic alongside the proposed increase in years of observations.](findings/followups/mpc-itf-stripe82-ra-reflection/assets/four-earlier-outer-orbits/four-orbits.webp)

The dots show model positions every two years from 2004 to 2026, using fixed orbital elements from MPCORB. The bars compare the published and proposed spans. The model gives an overview. The test below makes its predictions independently of the early images.

## Testing predictions on other nights

I fitted each orbit using only later observations from the MPC. I stacked Sloan images along the predicted path after excluding the matched nights. For the first three objects the central signal exceeded every local control, including in separate seasons. Only one other night covered 2010 VE253, which failed this test.

I then checked every pre-2005 MegaCam footprint returned by [CADC](https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/en/ssois/). Positions calibrated with Gaia stars independently support 2014 TK115, 2010 PP81 and 2010 VE253 on multiple nights each. All eight possible exposures of 2014 OL394 missed the detector.

![Sloan stacks excluding the matched nights above, and independent CFHT images from 2003 and 2004 below. Markers show the predictions.](findings/followups/mpc-itf-stripe82-ra-reflection/assets/four-earlier-outer-orbits/earlier.webp)

## What the extra years buy

Giving every night the same weight, the formal semimajor-axis uncertainty shrinks by a factor of 2.63 for 2010 VE253 and 1.45 for 2014 TK115. Giving the early positions larger errors reduces those factors to 1.83 and 1.12. Gains for the other two are small. Shared calibration errors could reduce them further.

These are proposed earlier observations of known bodies. I found no earlier report of the same links in the sources checked. Priority remains uncertain. No measurements have been submitted to the MPC.

Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-24 — Added the 2014 TK115 image sequence and four-orbit comparison, retained the original stacks and updated the AI acknowledgment. The measurements and conclusions are unchanged.

2026-12-26 — Qualified the four proposed extensions and specified that the times measure added observation coverage.
