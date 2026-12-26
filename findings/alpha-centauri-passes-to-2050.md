---
id: alpha-centauri-passes-to-2050
name: Alpha Centauri's next 16 star passes
short_description: "Every known star that Alpha Centauri will pass until 2050. The first, in May 2028, will be shifted by 0.03 arcseconds"
claim: "With Gaia DR4 stars and a new path for the pair, Alpha Centauri A will pass the star S5 on 1 May 2028 at 0.190 arcseconds (68% range 0.178 to 0.203), outside its Einstein ring, and shift it by 0.030. Fifteen known stars come within 1 arcsecond of A or B between 2028 and 2050. A table adds 953 passes of other nearby stars that are in none of eight earlier lists."
claim_type: prediction
kind: predicted-lensing-events
uat:
- Gravitational microlensing
- Astrometry
- Binary stars
- Stellar masses
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: '2026-12-25'
viewer: figure
images:
  cutout: findings/assets/alpha-centauri-passes-to-2050/alpha-cen-2000.webp
  cutout_label: "Alpha Centauri A and B in 2000 · 2MASS, infrared"
  crosshair: false
  fov_arcsec: 480
  figure: findings/assets/alpha-centauri-passes-to-2050/s5-2028.webp
  figure_caption: "The pass of May 2028, to scale. The star seems to circle its true place as Alpha Centauri A goes by."
coords:
  ra_deg: 219.8398
  dec_deg: -60.8314
  epoch_mjd: null
identifiers:
- Alpha Centauri
- HD 128620
- HD 128621
- S5 = Gaia DR4 5878475837752100352
summary_rows:
- label: next pass
  value: "1 May 2028"
  dim: "± 0.4 days, Alpha Centauri A and the star S5"
- label: closest distance
  value: "0.190 arcseconds"
  dim: "68% range 0.178 to 0.203, Einstein ring 0.081"
- label: shift of the star
  value: "0.030 arcseconds"
- label: stars within 1 arcsecond
  value: "15 from 2028 to 2050"
- label: other new passes
  value: "953 until 2046"
  dim: "525 of them well secured"
viewer_data: {}
reproduce:
  command: python3 findings/code/alpha-centauri-passes-to-2050/alpha_cen_passes.py
  files:
  - path: findings/code/alpha-centauri-passes-to-2050/README.md
    label: What each file is, and what to read before use
  - path: findings/code/alpha-centauri-passes-to-2050/alpha_cen_passes.csv
    label: All passes of Alpha Centauri A and B
  - path: findings/code/alpha-centauri-passes-to-2050/alpha_cen_passes.py
    label: Makes the list of passes
  - path: findings/code/alpha-centauri-passes-to-2050/alpha_cen_path.json
    label: Path of the pair with errors, and Gaia's visits of S5
  - path: findings/code/alpha-centauri-passes-to-2050/bright_stars_passes.csv
    label: The same search for 114 other very bright or fast stars
  - path: findings/code/alpha-centauri-passes-to-2050/other_passes.csv
    label: 953 passes of other nearby stars
  - path: findings/code/alpha-centauri-passes-to-2050/predict_passes.py
    label: Repeats any single pass
  repo: null
  data_inputs: Gaia DR4 from the ESA archive (downloaded by the scripts), radio positions and orbit data of Alpha Centauri from Akeson et al. (2021) and Beichman et al. (2025).
credit:
  observed_by: ESA Gaia, ALMA, Hipparcos, and the infrared images behind Kervella et al. (2016) and Aryg (2026). Picture from 2MASS.
  measured_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). The pass of S5 was first forecast by Kervella et al. (2016)."
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. Acknowledgement for ESA/Gaia/DPAC.
known_check:
  date: '2026-12-25'
  sources:
  - "Eight forecast lists: Proft 2011, Klüter 2018 and 2022, Bramich 2018, Bramich & Nielsen 2018, Nielsen & Bramich 2018, McGill 2020, Badul 2026"
  - Kervella et al. (2016) and Aryg (2026) for Alpha Centauri
  - OpenAlex and Zenodo searches, December 2026
  - Skydex, all entries of 2026-12-25, by name and topic
  result: "Kervella et al. (2016) listed passes of Alpha Centauri until 2050 with older positions, and Aryg (Zenodo 22225922) already gave 0.187 ± 0.016 arcseconds for S5. This entry adds Gaia DR4 stars, new distances and dates, and passes missing from both."
reported_to: not yet
---

## Plain-language summary

As Alpha Centauri, our nearest neighbour, moves across the sky, it passes in front of distant stars and bends their light. We worked out every pass that can be foreseen until 2050. The bending weighs Alpha Centauri directly, and the first good chance comes on 1 May 2028.

## Introduction

[Kervella et al. (2016)](https://arxiv.org/abs/1610.06079) forecast that the star S5 could end up almost behind Alpha Centauri A in 2028 and light up as an Einstein ring, but the distance was uncertain by 0.135 arcseconds. [Aryg (2026)](https://doi.org/10.5281/zenodo.22225922) used newer infrared images and found 0.187 ± 0.016, too far for a ring. Gaia DR4 now lists many of these background stars, S5 among them.

## Methods

We fitted the path of the pair to radio positions from ALMA, old separations, velocities and Hipparcos, and doubled its errors. We combined it with Gaia DR4 stars, eight Gaia visits of S5, and corrected infrared places for stars Gaia does not see. As a check, separate code gives 0.164 to 0.203 arcseconds for S5, depending on which measurement of its motion is used. For all other nearby stars we ran the same kind of search and compared it with the published Gaia DR4 forecast of [Badul (2026)](https://doi.org/10.5281/zenodo.25296125): all 11 of its verified passes come out the same, within 0.06 days in the median.

## Results

![Paths of Alpha Centauri A (blue) and B (orange) past known stars. The loops come from the Earth's yearly motion. The map also shows the past passes of 2021 and 2026, and leaves out the faint neighbours of S12 and N5.](findings/assets/alpha-centauri-passes-to-2050/map.webp)

- **May 2028.** S5 misses the ring: its closest distance is 0.190 arcseconds (68% range 0.178 to 0.203) and the ring has a radius of 0.081. The shift is 0.030 arcseconds. Measured to 0.0001 arcseconds, it would weigh Alpha Centauri A to 0.2%.
- **After that.** The best are S6 with B on 21 May 2031 (0.36 arcseconds, shift 0.015) and S7 with B on 6 April 2035 (0.35, shift 0.015).
- **Possible rings.** N6 with A in April 2046 has an even chance of ending inside the ring, and S18 with B in January 2050 probably will. Both depend on a better path.

![Predictions for S5 from 2016 to now, and the shift around the closest day.](findings/assets/alpha-centauri-passes-to-2050/s5-forecast.webp)

Among the other stars, the brown dwarf Luhman 16 B passes a faint star in mid 2036 at 0.03 to 0.05 arcseconds, depending on which published orbit is right, and a white dwarf (Gaia DR4 5864097386801139456) shifts its background star by 0.001 arcseconds in December 2034.

![Passes of other nearby stars that are in none of eight earlier lists. Only those of high or medium certainty are drawn.](findings/assets/alpha-centauri-passes-to-2050/other-passes.webp)

## Discussion

S5 is almost 5,000 times fainter than Alpha Centauri A in the infrared and close beside it, so only an instrument that blocks the bright star's light can see it. The Webb telescope can point there from 13 February to 4 May 2028. After 2034 the path of the pair sets the limit, and passes could move by 0.05 to 0.1 arcseconds. Seven stars are too close to the glare for Gaia and keep corrected positions from 2016. Stars nobody has seen yet are missing. The masses used for the 953 other passes are guesses from colour and brightness, and 263 of these passes are weak because of poor motions or companions. New radio positions of the pair and one fresh infrared image of S5 would sharpen the 2028 forecast most.
