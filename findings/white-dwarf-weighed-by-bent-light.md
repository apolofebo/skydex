---
id: white-dwarf-weighed-by-bent-light
name: White dwarf PM J08503-5848
short_description: "A heavy white dwarf weighed by how it bends the light of a star behind it: 1.14 Suns, from Gaia's own raw images"
claim: "The nearby white dwarf PM J08503-5848 passed 0.9 arcseconds from a background star in 2017 and shifted its image. Gaia DR4 shows the shift, and it gives a mass of 1.14 ± 0.26 Suns, the first direct test of the 1.15 Suns inferred from its colour and brightness."
claim_type: new measurement
kind: white-dwarf-mass
uat:
- White dwarf stars
- Gravitational microlensing
- Stellar masses
- Astrometry
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: '2026-12-25'
viewer: figure
images:
  cutouts:
  - src: findings/assets/white-dwarf-weighed-by-bent-light/sky-1979.webp
    label: "1979 · UK Schmidt (white dwarf in the crosshair)"
    crosshair: [0.223, 0.780]
  - src: findings/assets/white-dwarf-weighed-by-bent-light/sky-1994.webp
    label: "1994 · UK Schmidt"
    crosshair: [0.327, 0.667]
  - src: findings/assets/white-dwarf-weighed-by-bent-light/sky-2018.webp
    label: "2018 · Dark Energy Camera, beside the star it passed"
    crosshair: [0.495, 0.482]
  - src: findings/assets/white-dwarf-weighed-by-bent-light/sky-2019.webp
    label: "2019 · Dark Energy Camera, moving on"
    crosshair: [0.501, 0.475]
  fov_arcsec: 60
  figure: findings/assets/white-dwarf-weighed-by-bent-light/weighing.webp
  figure_caption: "Left: the pass, with the star's shift drawn 1,500 times larger. Right: the mass as Gaia's visits add up."
coords:
  ra_deg: 132.584836
  dec_deg: -58.799493
  epoch_mjd: null
identifiers:
- PM J08503-5848
- Gaia DR4 5302618648583292800
- background star Gaia DR4 5302618648591015808
summary_rows:
- label: mass from bent light
  value: "1.14 ± 0.26 Suns"
  dim: "4.4 sigma"
- label: mass from colour
  value: "1.149 ± 0.010 Suns"
  dim: "Gentile Fusillo et al. 2021"
- label: closest pass
  value: "0.90 arcseconds, March 2017"
- label: largest shift
  value: "0.44 thousandths of an arcsecond"
- label: distance
  value: "23.3 parsecs (76 light-years)"
viewer_data: {}
reproduce:
  command: python3 findings/code/white-dwarf-weighed-by-bent-light/check.py
  files:
  - path: findings/code/white-dwarf-weighed-by-bent-light/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/white-dwarf-weighed-by-bent-light/check.py
    label: Every mass and test quoted here, from the table of visits
  - path: findings/code/white-dwarf-weighed-by-bent-light/check_output.txt
    label: What check.py prints
  - path: findings/code/white-dwarf-weighed-by-bent-light/visits.csv
    label: The 73 Gaia visits, before and after the correction
  - path: findings/code/white-dwarf-weighed-by-bent-light/weigh.py
    label: From Gaia's raw images to the mass
  - path: findings/code/white-dwarf-weighed-by-bent-light/faint_lens_masses.csv
    label: All 31 pairs with a faint star in front
  - path: findings/code/white-dwarf-weighed-by-bent-light/glare.py
    label: The glare test and the bright nearby stars
  - path: findings/code/white-dwarf-weighed-by-bent-light/glare_pairs.csv
    label: Star pairs used by glare.py
  - path: findings/code/white-dwarf-weighed-by-bent-light/glare_controls.csv
    label: The 27 test stars that cannot be shifted by gravity
  - path: findings/code/white-dwarf-weighed-by-bent-light/bright_star_masses.csv
    label: 14 bright nearby stars, before and after the correction
  repo: null
  data_inputs: Gaia DR4 epoch images and epoch astrometry from the ESA archive (downloaded by the scripts), and the line-spread library of Marquart (2026), doi:10.5281/zenodo.25374000.
credit:
  observed_by: ESA Gaia. Pictures from the UK Schmidt Telescope (Digitized Sky Survey, STScI) and the Dark Energy Camera (NOIRLab).
  measured_by: "Gaia DPAC. Light removal and mass by Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). The pass was forecast by Klüter et al. (2020)."
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. Acknowledgement for ESA/Gaia/DPAC.
known_check:
  date: '2026-12-25'
  sources:
  - OpenAlex full-text search for the star's name and Gaia number
  - Zenodo, records on astrometric microlensing and Gaia DR4 up to 25 December 2026
  - Web search for white dwarfs weighed by bent light
  - Skydex, all entries of 2026-12-25, by name, Gaia number and topic
  result: "Not weighed before. Klüter et al. (2020) forecast this pass and that Gaia could weigh the star. Kadlec (Zenodo 25597522) tried 16 other passes with Gaia DR4 and got a combined result below zero."
reported_to: not yet
---

## Plain-language summary

Heavy stars bend passing light, so a star can be weighed by watching it cross in front of another one. In 2017 the white dwarf PM J08503-5848, a burnt-out star 76 light-years away, did that, and Gaia's raw images show it holds about as much matter as our Sun and a bit more, packed into a ball smaller than the Earth.

## Introduction

Most white dwarf masses are inferred from colour and brightness with the help of models. To our knowledge only two known white dwarfs have been weighed by bent light: Stein 2051 B at 0.68 Suns ([Sahu et al. 2017](https://doi.org/10.1126/science.aal2879)) and LAWD 37 at 0.56 ([McGill et al. 2023](https://arxiv.org/abs/2206.01814)). Both are ordinary. PM J08503-5848 should be nearly twice as heavy, at 1.15 Suns ([O'Brien et al. 2024](https://arxiv.org/abs/2312.02735)). [Klüter et al. (2020)](https://doi.org/10.1051/0004-6361/201937061) forecast that Gaia would see its pass. A first try at such weighings with Gaia DR4 gave impossible negative masses for other stars ([Kadlec 2026](https://doi.org/10.5281/zenodo.25597522)).

## Methods

We found where the negative masses come from. Gaia mostly measures a star's position assuming a flat background, but the light of a neighbour is sloped, and it drags the position toward the neighbour, against the push of gravity. We computed this drag from Gaia's raw images and removed it. For a faint neighbour like this white dwarf, we subtracted its own image. The test was 27 stars beside bright stars too distant to bend light measurably: their positions are dragged as computed (0.85 ± 0.09 times), and nothing is left after the correction (-0.05 ± 0.09). We then fitted the star behind PM J08503-5848 with its own motion plus the bending, over 73 visits.

## Results

![Left: how far the star behind moved against how far a mass of 1.15 Suns should move it. Each point averages 10 or 11 visits, with the star's own motion taken out. Right: the mass from different parts of the data.](findings/assets/white-dwarf-weighed-by-bent-light/evidence.webp)

- **The mass is 1.14 ± 0.26 Suns.** That matches the 1.15 from colour and is 2.1 sigma above an ordinary white dwarf of 0.6.
- **It does not rest on the correction.** In the 53 visits that need almost none, Gaia's own positions give 0.94 ± 0.30. All of Gaia's positions, uncorrected, give 0.77 ± 0.28.
- **It is not one lucky visit.** Leaving out any eighth of the data gives 1.07 to 1.37, and Gaia's two telescopes give 1.02 ± 0.39 and 1.33 ± 0.38. Of 10,000 shuffled copies of the data, none was as strong.

![The test on stars that gravity cannot shift: Gaia's positions as published follow the computed drag, and the corrected ones stay at zero.](findings/assets/white-dwarf-weighed-by-bent-light/glare-test.webp)

The same correction removes the impossible values of bright nearby stars. Taken together, 14 of them go from -1.0 ± 0.3 times their known masses to 0.4 ± 0.4. None is precise enough to count as weighed. Proxima Centauri goes from -0.29 ± 0.12 to -0.03 ± 0.08 Suns, while its true mass is 0.12.

## Discussion

The shift is tiny and rests on one background star. If that star had an unseen companion, its path would curve, and a curved path without bent light fits only slightly worse (chi-squared 66.1 with two extra numbers, against 59.8 with one). That such a curve would mimic the expected mass by chance is unlikely but not excluded. We added this white dwarf to our list after the recipe was fixed, from the 2020 forecast, and changed nothing for it. A second white dwarf, Gaia DR4 5389590533737966208, gives 0.61 ± 0.26 Suns, too weak to count. Two red dwarfs came out too heavy, and we do not know why. The deciding test is Gaia's full data, which should cut the error to about 0.18 Suns, or one Hubble position of the background star good to 0.1 thousandths of an arcsecond, which would do the same now.
