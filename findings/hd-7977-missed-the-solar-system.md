---
id: hd-7977-missed-the-solar-system
name: HD 7977 did not graze the Solar System
short_description: "The star said to have brushed past the Sun 2.5 million years ago missed by 3 parsecs. A hidden companion fooled Gaia"
claim: "HD 7977 passed the Sun at 3.0 parsecs (95% range 2.7 to 3.4) 2.9 million years ago, not at the 0.01 to 0.06 parsecs published from Gaia DR3. Gaia DR4's own images show its red dwarf companion in motion, on an orbit of about 41 years, and the star's swing around it had cancelled nearly all of its drift across the sky while Gaia was watching. A 2022 spectrum and photographic plates from 1890 to 1951 agree."
claim_type: independent test of a published result
kind: stellar-flyby
uat:
- Close encounters
- Oort Cloud
- Astrometric binary stars
- Long period comets
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: '2026-12-25'
viewer: figure
images:
  cutouts:
  - src: findings/assets/hd-7977-missed-the-solar-system/companion-2015.webp
    label: "2015 · Gaia, star removed (centre)"
    crosshair: [0.776, 0.683]
  - src: findings/assets/hd-7977-missed-the-solar-system/companion-2016.webp
    label: "2016 · Gaia, star removed (centre)"
    crosshair: [0.776, 0.683]
  - src: findings/assets/hd-7977-missed-the-solar-system/companion-2017.webp
    label: "2017 · Gaia, star removed (centre)"
    crosshair: [0.776, 0.683]
  - src: findings/assets/hd-7977-missed-the-solar-system/companion-2018.webp
    label: "2018 · Gaia, star removed (centre)"
    crosshair: [0.776, 0.683]
  - src: findings/assets/hd-7977-missed-the-solar-system/companion-2019.webp
    label: "2019 · Gaia, star removed (centre)"
    crosshair: [0.776, 0.683]
  fov_arcsec: 0.66
  figure: findings/assets/hd-7977-missed-the-solar-system/flyby.webp
  figure_caption: "The flyby as published (orange) and as measured here (blue, with its 95% range). The Sun sits inside its cloud of comets. Left: the companion in Gaia's images, year by year. The crosshair stays at its 2015 place."
coords:
  ra_deg: 20.131652
  dec_deg: 61.882522
  epoch_mjd: null
identifiers:
- HD 7977
- Gaia DR4 510911618569239040
- TYC 4034-1077-1
- BD+61 250
- TIC 444593991
summary_rows:
- label: closest pass
  value: "3.0 parsecs"
  dim: "95% range 2.7 to 3.4 (9.8 light-years)"
- label: when
  value: "2.9 million years ago"
- label: true motion of the pair
  value: "2.6 ± 0.15 mas/yr"
  dim: "Gaia DR3 listed 0.14"
- label: companion
  value: "0.44 ± 0.04 Suns"
  dim: "about 70 times fainter, 233 mas away in 2017"
- label: orbit
  value: "41 ± 1 years"
  dim: "13.5 au, eccentricity 0.44 ± 0.05"
viewer_data: {}
reproduce:
  command: python3 findings/code/hd-7977-missed-the-solar-system/reproduce.py
  files:
  - path: findings/code/hd-7977-missed-the-solar-system/README.md
    label: What each file is, and the choices that matter
  - path: findings/code/hd-7977-missed-the-solar-system/reproduce.py
    label: Orbit, true motion, closest pass and all tests, from the tables below
  - path: findings/code/hd-7977-missed-the-solar-system/image_model.py
    label: Finds the companion in Gaia's images, and plants false ones as a test
  - path: findings/code/hd-7977-missed-the-solar-system/fetch.py
    label: Downloads the raw Gaia files
  - path: findings/code/hd-7977-missed-the-solar-system/results.json
    label: Every number the fit prints
  - path: findings/code/hd-7977-missed-the-solar-system/gaia_positions.csv
    label: Gaia's position of the star at 114 visits
  - path: findings/code/hd-7977-missed-the-solar-system/image_likelihood_a.csv
    label: What the images say about a companion at 109 visits, first table
  - path: findings/code/hd-7977-missed-the-solar-system/image_likelihood_b.csv
    label: The same, second table
  - path: findings/code/hd-7977-missed-the-solar-system/companion_track.csv
    label: Companion position in eight time bins
  - path: findings/code/hd-7977-missed-the-solar-system/orbit_samples.csv
    label: 1,500 orbits drawn from the fit
  - path: findings/code/hd-7977-missed-the-solar-system/planted_companions.csv
    label: 393 planted companions, true and recovered
  - path: findings/code/hd-7977-missed-the-solar-system/real_pairs.csv
    label: Eleven known pairs, measured with the first version of the image model
  - path: findings/code/hd-7977-missed-the-solar-system/reference_stars.csv
    label: The 131 single stars used for calibration
  - path: findings/code/hd-7977-missed-the-solar-system/companion_spectrum.py
    label: Finds the companion's light in the public APOGEE spectrum of 2022, with comparison stars and planted companions
  - path: findings/code/hd-7977-missed-the-solar-system/companion_spectrum.csv
    label: Signal of a red dwarf against its velocity, for the chart
  - path: findings/code/hd-7977-missed-the-solar-system/companion_spectrum_output.txt
    label: What companion_spectrum.py prints
  - path: findings/code/hd-7977-missed-the-solar-system/spectrum_stars.csv
    label: The 400 comparison stars and 15 red dwarfs used with the spectrum
  - path: findings/code/hd-7977-missed-the-solar-system/plates.py
    label: Measures the star on Harvard plates against 57 comparison stars
  - path: findings/code/hd-7977-missed-the-solar-system/plate_epochs.csv
    label: Place of the star on the plates in five periods
  - path: findings/code/hd-7977-missed-the-solar-system/plate_offsets.csv
    label: The same offset for the star and every comparison star
  - path: findings/code/hd-7977-missed-the-solar-system/plates_output.txt
    label: What plates.py prints
  repo: null
  data_inputs: Gaia DR4 epoch images and epoch astrometry from the ESA archive (fetch.py), the line-spread library of Marquart (2026), doi:10.5281/zenodo.25374000, SDSS-V DR19 APOGEE spectra (companion_spectrum.py) and DASCH DR7 plate measurements (plates.py).
credit:
  observed_by: ESA Gaia, Tycho-2 for the 1991 position, SDSS-V APOGEE for the 2022 spectrum, and Harvard plates digitised by DASCH
  measured_by: "Gaia DPAC. Orbit and flyby by Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). The companion was first listed by Marquart (2026), and the GitHub project exploringtheuniverse (Zer0codestuff) was first to correct the flyby for it, on 22 December 2026."
  found_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
data:
  survey: Gaia
  release: Gaia DR4
  usage_rules: Public archive data. Acknowledgements for ESA/Gaia/DPAC, SDSS-V and DASCH.
known_check:
  date: '2026-12-25'
  sources:
  - arXiv search for HD 7977 (8 papers), and full texts of the ones cited here
  - OpenAlex full-text search for HD 7977 and its Gaia number, December 2026
  - Zenodo and general web searches
  - Skydex, all entries of 2026-12-25, searched by name, Gaia number and topic
  - GitHub code and commit search for HD 7977
  result: "Correction of 2026-12-25: an earlier public result exists, which the first version of this entry missed. The GitHub project exploringtheuniverse (Zer0codestuff, not peer reviewed) found the companion in the same Gaia images and gave 2.5 parsecs (90% range 1.9 to 3.4) on 22 December 2026. No paper corrects the flyby for the companion. Taylor (2026) and Vats (Zenodo 24885340) trace back the motion listed in Gaia DR4 and get 0.62 and 0.55 to 0.63 parsecs. Taylor suspects a companion and calls the distance undetermined until the motion of the pair is known. Marquart (2026) lists the companion among 192,970 close pairs, without the flyby."
reported_to: not yet
---

## Plain-language summary

HD 7977 is known as the star that may have grazed the Solar System 2.5 million years ago, close enough to send comets our way and to change Earth's orbit. It did not. The star has a faint companion, its swing around that companion hid its sideways motion from Gaia, and with the swing taken out the star passed almost 10 light-years away.

## Introduction

Traced back from Gaia DR3, HD 7977 came within 0.01 parsecs of the Sun ([Dybczyński et al. 2024](https://arxiv.org/abs/2312.11124), who already suspected a companion) or 0.06 ([Bailer-Jones 2022](https://arxiv.org/abs/2207.06258)). It became a suspect in changes of Earth's orbit ([Kaib & Raymond 2024](https://arxiv.org/abs/2402.08734), disputed by [Zeebe & Hernandez 2025](https://arxiv.org/abs/2506.10158)), in comet impacts at the start of the ice ages ([Cao et al. 2025](https://arxiv.org/abs/2511.11814)) and in a comet shower that would still be going on ([Kaib & Raymond 2026](https://arxiv.org/abs/2606.25069)). Gaia DR4 lists a motion that gives 0.62 parsecs, and [Taylor (2026)](https://doi.org/10.3847/2515-5172/aeccdb) warned that a companion may spoil that number too. A new catalogue of close pairs shows a faint companion ([Marquart 2026](https://arxiv.org/abs/2612.32202)). What decides the flyby is the motion of the pair as a whole. The GitHub project [exploringtheuniverse](https://github.com/Zer0codestuff/exploringtheuniverse/blob/main/nodes/hd7977-no-close-flyby/content.md) measured it first, on 22 December 2026, and got 2.5 parsecs (90% range 1.9 to 3.4). This entry was made without knowing of that result, and adds the spectrum and the plates.

## Methods

We followed the companion through Gaia's own images at 109 visits between 2014 and 2020. It is about 70 times fainter than the star and only 0.23 arcseconds away, so we first learned the exact shape of a star in these images from 131 single stars in the same field. We then fitted one orbit to the companion's track, to Gaia's positions of the star, to its 1991 position from Tycho-2 and to the measured velocities, removed the star's swing, and traced the pair and the Sun back through the Galaxy. As a test we planted 393 companions like this one in the single stars, and their places and motions came back without bias. That test uses our own model of the companion's shape, so it cannot catch an error in that shape. Two checks do not use Gaia's images: a public spectrum of 2022 from SDSS-V, searched for the companion's own light, and 612 Harvard plates from 1890 to 1951. The companion's velocity from the spectrum was first compared with the orbit and then used in the final fit. Without it the pass is still 3.0 parsecs.

## Results

![The star, its companion and the straight path of the pair on the sky from 1990 to 2034, computed from the fitted orbit.](findings/assets/hd-7977-missed-the-solar-system/swing.webp)

![Left: the companion's distance west of the star in eight time bins, with the fitted orbit and its 95% range. The dashed line is the motion a companion of this mass would need for a close pass. Right: where the star passed relative to the Sun.](findings/assets/hd-7977-missed-the-solar-system/evidence.webp)

![Left: signal of a red dwarf in the 2022 spectrum against its velocity relative to the star. The blue band is the velocity the fitted orbit expects, the dashed band that of its mirror image. Right: the star's place on Harvard plates, relative to the straight line of Gaia DR3, against the fitted orbit.](findings/assets/hd-7977-missed-the-solar-system/checks.webp)

| | Gaia DR3 as listed | Gaia DR4 as listed | This work |
|---|---:|---:|---:|
| Motion across the sky (milliarcseconds per year, mas/yr) | 0.14 | 0.47 | 2.6 ± 0.15 |
| Closest pass (parsecs) | 0.01 to 0.06 | 0.62 | 3.0 (2.7 to 3.4) |

- **The argument in short.** Seen from the star, the companion moves west at 6.7 ± 0.3 milliarcseconds per year (mas/yr). It holds 30% of the mass, so the star itself swings east at about 2.0. Gaia DR4 lists the star's light drifting west at 0.4, so the pair as a whole moves west at more than 2 mas/yr. Each mas/yr means about one parsec at the closest pass.
- **Why Gaia was fooled.** While Gaia gathered the DR3 data, the star's swing almost exactly cancelled the drift of the pair. The star seemed to stand still on the sky, as if it were flying straight away from the Sun.
- **The companion's own light.** The 2022 spectrum contains a red dwarf that gives 6% of the infrared light and moves at -6.1 ± 0.7 km/s relative to the star, towards us. The orbit fitted without any velocity expects -6.6 or, for its mirror image, +6.6. So the spectrum supports the orbit and settles which side of it is nearer to us.
- **Old photographic plates.** Around 1926 the star stood 0.25 ± 0.05 arcseconds east of the Gaia DR3 line. The orbit expects 0.22, the published path 0. None of 57 comparison stars is that far off to the east or west.
- **A graze does not fit.** Holding the pair at the slow DR3 motion makes the fit far worse: the misfit, -2 ln L, rises by 634, where 10 would already count against it.
- **What the result rests on.** Dropping the 1991 position, the companion's assumed mass, the velocities or either half of the images gives 2.8 to 3.0 parsecs, and three models of the Galaxy agree to 0.03. The images matter most. Without them the positions and velocities give only 1.7 parsecs, and more than 0.9 with 97.5% confidence.
- **Check of the tracing.** Fed with the DR3 motion and the velocity that Dybczyński et al. adopted (the 29.9 km/s discussed below), our calculation gives 0.010 parsecs, 2.47 million years ago. They published 0.011 and 2.47.

## Discussion

A pass at 3 parsecs is ordinary: about 180 stars come that close every million years, at the rate of [Bailer-Jones et al. (2018)](https://arxiv.org/abs/1805.07581). HD 7977's tug on the comet cloud was roughly a thousand times weaker than in the proposed pass. Kaib & Raymond offer a second explanation for the comet orbits, a comet cloud less crowded towards its centre, and that one remains open.

Gaia's data cover only about 5.4 of the orbit's 41 years. We assume that there is no third body: we looked for one and found no sign, but a hidden one could shift the result. We used 114 visits, 63 of which Gaia left out of its own solution. Of eleven known pairs measured with the first version of our image model, five move somewhat faster than their gravity allows, each by less than two of its errors. Plates and spectrum could each be fooled alone: 3 of 400 similar stars show a red dwarf signal as strong at this velocity, and some may be real pairs. A separate reduction of the plates with other settings gave a larger error, 0.075 arcseconds, and there 3 of 146 stars were as far off. One adaptive-optics image would test the orbit, on which the result rests: in early 2027 the companion should be 191 ± 5 mas from the star at position angle 249 ± 1 degrees (from north through east), and closing in.

## Corrections

**25 December 2026.** The first version gave 2.7 parsecs (2.3 to 3.2) and a companion 80 times fainter that pulled on Gaia's positions 16% too strongly. That mismatch came from two slips in our image model, now fixed: the companion was given the wrong shape, and so was the bright star when we computed the pull. The distance moved mainly because the velocities now decide which side of the orbit is nearer. The first version also tested a velocity of 29.9 km/s from the journal table of Errmann et al. (2020). That is most likely a misprint: the [arXiv version](https://arxiv.org/abs/2006.09899) has 26.93, and the 2022 spectrum supports it. And the first version missed the earlier result of 22 December.
