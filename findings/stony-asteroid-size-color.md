---
id: stony-asteroid-size-color
name: Stony asteroid size-color trend
short_description: "Small stony asteroids are less red than big ones, while carbon-rich ones barely change"
claim: In 11 stony main-belt families, r-i color changes with size by 8.1 ± 0.8 mmag per magnitude of H more than in 8 carbon-rich families measured the same way with Rubin, in the sense that small stony asteroids are less red
claim_type: confirmation
kind: asteroid population study
uat: [Asteroids, Main belt asteroids, Asteroid surfaces]
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutouts:
    - {src: "findings/assets/stony-asteroid-size-color/belt1.webp", label: "Asteroid belt, computed positions, Apr 2025"}
    - {src: "findings/assets/stony-asteroid-size-color/belt2.webp", label: "Asteroid belt, computed positions, Sep 2025"}
    - {src: "findings/assets/stony-asteroid-size-color/belt3.webp", label: "Asteroid belt, computed positions, Mar 2026"}
    - {src: "findings/assets/stony-asteroid-size-color/belt4.webp", label: "Asteroid belt, computed positions, Sep 2026"}
    - {src: "findings/assets/stony-asteroid-size-color/belt5.webp", label: "Asteroid belt, computed positions, Mar 2027"}
    - {src: "findings/assets/stony-asteroid-size-color/belt6.webp", label: "Asteroid belt, computed positions, Sep 2027"}
    - {src: "findings/assets/stony-asteroid-size-color/belt7.webp", label: "Asteroid belt, computed positions, Apr 2028"}
    - {src: "findings/assets/stony-asteroid-size-color/belt8.webp", label: "Asteroid belt, computed positions, Nov 2028"}
  crosshair: false
  figure: findings/assets/stony-asteroid-size-color/figure.webp
  figure_caption: "r-i color against diameter in stony (left) and carbon-rich (right) families, from Rubin DP2 and SDSS."
coords: {ra_deg: null, dec_deg: null, epoch_mjd: null}
summary_rows:
  - {label: stony families, value: "-5.7 mmag per mag of H", dim: "± 0.8 (random), about 3 (between surveys)"}
  - {label: carbon-rich families, value: "+2.4 mmag per mag of H", dim: "± 0.8 (random), about 3 (between surveys)"}
  - {label: SDSS check, value: "-6.5 stony, -1.2 carbon-rich", dim: "± 0.2 and ± 0.7, asteroids absent from the Rubin sample"}
  - {label: sample, value: "20,464 asteroids in 19 families"}
reproduce: {command: null, files: [], repo: null, data_inputs: "Rubin DP2 (data rights holders); SDSS"}
credit:
  observed_by: "NSF-DOE Vera C. Rubin Observatory; Sloan Digital Sky Survey"
  measured_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
data: {survey: Rubin Observatory, release: DP2, usage_rules: "Proprietary to data rights holders; aggregate results only"}
known_check:
  date: "2026-12-24"
  sources: ["arXiv", "Graves et al. 2018, Icarus 304, 162", "Thomas et al. 2012, Icarus (Koronis family)", "arXiv:2101.08822 (carbon-rich families)"]
  result: "The trend itself is known from SDSS. No Rubin DP2 study of it was found."
reported_to: "not yet"
---

## Plain-language summary
Sunlight and tiny impacts slowly redden the surface of a stony asteroid, so a less red one probably has a fresher surface. New Rubin data show that smaller stony asteroids are less red, while carbon-rich asteroids measured in the same way barely change.

## Introduction
SDSS already showed that small stony asteroids are less red (Thomas et al. 2012 for one family, Graves et al. 2018 for the inner solar system). We test this with Rubin inside collisional families, whose members started as one body, and use carbon-rich families as a control.

## Methods
We compared the colors of known asteroids in Rubin DP2 with their sizes, family by family, and checked the result against SDSS. The analysis accounts for the easier detection of bright asteroids, stray asteroids inside families and viewing angle. Detailed methods and code are withheld from this entry while the work continues.

## Results
The slope in r-i is -5.7 ± 0.8 mmag per magnitude of H in 11 stony families and +2.4 ± 0.8 in 8 carbon-rich families, a difference of -8.1 ± 0.8. SDSS family members that are not in the Rubin sample give -6.5 ± 0.2 and -1.2 ± 0.7. The stony trend does not depend on any single family.

## Discussion
The color scales of the two surveys drift apart slightly with asteroid size, by about 3 mmag per magnitude of H, so the difference between stony and carbon-rich families is firmer than either slope alone. Below about 1 km the trend is not established. The i-z color disagrees between the surveys, so nothing is claimed from it. Fresher surfaces are the usual explanation, but colors alone do not prove it; spectra of sub-kilometer family members would test it.
