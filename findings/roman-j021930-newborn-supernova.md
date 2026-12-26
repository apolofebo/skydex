---
id: roman-j021930-newborn-supernova
name: "Roman J021930.20-040906.8"
short_description: "Probable supernova caught in its first day: not there on 23 December 2026, shining on the 24th, far brighter on the 25th"
claim: "Roman images show a point source 1.0 arcsec from the centre of a galaxy at photometric redshift about 0.17 that was fainter than F087 magnitude 26.6 on 23 December 2026 at 06:22 UTC and at 24.18 +- 0.03 by 24 December 04:22 UTC; Rubin's public alert puts it at i = 22.47 +- 0.08 on 25 December 01:33 UTC. It is probably a supernova whose light first appeared within a 22-hour window."
claim_type: new discovery
kind: supernova candidate
uat:
  - Supernovae
  - Time domain astronomy
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"
viewer: data-plot
images:
  cutouts:
    - src: "findings/assets/roman-j021930-newborn-supernova/before.webp"
      label: "Roman, 23 December 2026 (F087, F146)"
    - src: "findings/assets/roman-j021930-newborn-supernova/now.webp"
      label: "Roman, 24 December 2026 (F087, F146)"
  crosshair: false
  fov_arcsec: 10
  scale_label: "10 arcsec wide, new star at the centre, north up, east left"
coords:
  ra_deg: 34.87583
  dec_deg: -4.15188
  epoch_mjd: 61398.18
identifiers:
  - "Rubin diaObject 171387479750344832"
  - "Roman programme 1400"
summary_rows:
  - label: switched on between
    value: "23 Dec 06:22 and 24 Dec 04:22 UTC"
  - label: F087, 23 Dec
    value: "fainter than 26.6"
    dim: "3 sigma"
  - label: F087, 24 Dec
    value: "24.18 ± 0.03"
  - label: Rubin i, 25 Dec
    value: "22.47 ± 0.08"
    dim: "public alert"
  - label: galaxy redshift
    value: "about 0.17"
    dim: "photometric"
viewer_data:
  plot:
    mode: scatter
    x_label: "Hours after 23 December 2026, 00:00 UTC"
    y_label: "Brightness (nanojansky)"
    series:
      - label: "Roman F087"
        points: [[6.3, 9], [6.4, 25], [28.4, 653], [28.5, 666], [28.9, 709]]
      - label: "Roman F146"
        points: [[14.2, 97], [14.6, 91], [29.8, 503], [29.9, 504], [29.9, 489]]
      - label: "Rubin i (public alert)"
        points: [[49.6, 3727]]
reproduce:
  command: null
  files:
    - path: findings/code/roman-j021930-newborn-supernova/photometry.csv
      label: "Brightness in every Roman exposure and in Rubin's alert"
  repo: null
  data_inputs: "Roman programme 1400 level 2 images from MAST; Rubin public alert 171387479750344832 (ALeRCE, Fink)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope (NASA/STScI), programme 1400; NSF-DOE Vera C. Rubin Observatory (public alert)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic); detected independently by Rubin's alert system"
data:
  survey: "Roman High Latitude Wide Area Survey, deep tier; Rubin public alerts"
  release: "Roman level 2 images on MAST, 24 December 2026"
  usage_rules: "Public data."
known_check:
  date: "2026-12-25"
  sources:
    - Transient Name Server (field list of 06:45 UTC)
    - Rubin public alerts (ALeRCE, Fink)
    - Skydex
  result: "Rubin's public alert of 25 December 01:33 UTC is the only other detection found. The Transient Name Server list for this field, downloaded at 06:45 UTC, had nothing here; a later repeat was refused by the server, so an official name may exist by now."
reported_to: "not yet"
---

## Plain-language summary
Two visits by the Roman telescope less than a day apart caught a new star appearing in a galaxy about two billion light years away. It is probably a supernova seen in its first day, a stage that is rarely photographed.

## Introduction
The first hours of a supernova carry the imprint of the star that exploded and its surroundings, and they fade quickly. Few supernovae have a starting time known to better than a day.

## Methods
We compared the F146 images of Roman's wide-area survey from 23 and 24 December 2026 over 9.7 square degrees, looking for points present in every exposure of one visit and missing in the other. This was the only convincing one; the other 13 were faint spots seen in only two exposures, which chance cosmic-ray hits can explain, and one was the streak of a bright star. We then measured its brightness at a fixed position in every F087 and F146 exposure and looked it up in Rubin's public alerts.

## Results
| UTC | filter | flux (nJy) | AB magnitude |
|---|---|---|---|
| 23 Dec 06:10 to 06:27 | Roman F087 | 18 ± 18 | fainter than 26.6 |
| 23 Dec 14:09 to 14:37 | Roman F146 | 94 ± 14 | 26.4, may be galaxy light |
| 24 Dec 04:22 to 04:56 | Roman F087 | 675 ± 19 | 24.18 |
| 24 Dec 05:43 to 05:59 | Roman F146 | 499 ± 12 | 24.56 |
| 25 Dec 01:33 | Rubin i | 3,727 ± 273 | 22.47 |

It stays at the same place in all six exposures of 24 December, spread over 97 minutes, and Rubin's position a day later agrees within 0.15 arcsec, so it is not a Solar System object. At redshift 0.17 the absolute magnitude is about −15.2 on 24 December and −16.9 on 25 December. If the light grew with the square of time, it began near midday on 23 December.

## Discussion
The type is unknown, and no spectrum exists that we know of. The galaxy's redshift is an estimate from its colours; a compact neighbour 2.4 arcsec away has a measured but not fully secure redshift of 0.178. The brightness jump from Roman to Rubin mixes different filters. The faint F146 signal on 23 December may be the first light of the explosion or a clump in the galaxy. A spectrum in the next few days would settle the type and distance.
