---
parent: gaia-dr4-5622490972222910080
id: eight-sectors-small-star-less-likely
title: "Fluff-1: 11 new transits confirm the planet candidate, and a small red star fits less well"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "Eleven new TESS transits match the old ones in depth and time. Gaia rules out the neighbour 4 arcsec away. A red dwarf of this size should show a second eclipse and a stronger pull, and neither is seen. It is less likely, not excluded."
reproduce:
  command: cd findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely && python3 tess.py && python3 fit.py && python3 second.py && python3 rv.py
  files:
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/tess.py
      label: "Downloads and measures the TESS cutouts"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/lc.py
      label: "Trend removal and transit model"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/fit.py
      label: "Transit fit, depth and time of each transit"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/fit.json
      label: "Fit results"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/second.py
      label: "Search for a second eclipse, with controls and added test signals"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/second_psf_1.2.json
      label: "Second eclipse, main version"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/second_psf_0.8.json
      label: "Second eclipse, shorter trend window"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/second_psf_2.0.json
      label: "Second eclipse, longer trend window"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/second_ap1.0_1.2.json
      label: "Second eclipse, small aperture"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/second_ap1.6_1.2.json
      label: "Second eclipse, wider aperture"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/gep.py
      label: "Downloads the Gaia passes"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/gaia_epoch.csv
      label: "Gaia passes of the star and 31 neighbours"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/gcol.py
      label: "Depth in Gaia G, BP and RP and check of neighbours"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/gcol.json
      label: "Results of the Gaia check"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/ids.py
      label: "Gaia neighbours"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/gq.py
      label: "Gaia archive query helper"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/getall.py
      label: "Downloads Gaia visit velocities"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/near.csv
      label: "Gaia DR4 sources nearby"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/rv.csv
      label: "39 Gaia visit velocities"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/rv.py
      label: "Pull of the companion"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/rv.json
      label: "Results of the velocity fit"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/mdwarf.py
      label: "Expected second eclipse of a red dwarf"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/mdwarf.json
      label: "Expected depths"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/ages.py
      label: "Planet against small star at each age"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/ages.json
      label: "Results by age"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/bhac.csv
      label: "BHAC15 models of small stars at 1 Gyr"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/host.py
      label: "Size and mass of the star"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/host.json
      label: "Results for the star"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/fold_old.json
      label: "Folded curve, sectors 62 and 89"
    - path: findings/followups/gaia-dr4-5622490972222910080/code/eight-sectors-small-star-less-likely/fold_new.json
      label: "Folded curve, sectors 109 to 111"
  data_inputs: "TESS full-frame cutouts (TESScut), sectors 8, 9, 35, 62, 89, 109, 110 and 111; Gaia DR4 passes, visit velocities and catalogue; 2MASS; MIST and BHAC15 models (the BHAC15_iso.GAIA file must be saved as bhac_tess.dat for ages.py)"
plot:
  mode: scatter
  x_label: "Hours from mid-transit"
  y_label: "Change in light (parts per thousand)"
  series:
    - label: "Sectors 62 and 89 (used by the entry)"
      color: "#6b7280"
      style: points
      points:
        - [-5.75, 0.05]
        - [-5.25, 0.07]
        - [-4.75, 0.27]
        - [-4.25, 1.02]
        - [-3.75, -0.58]
        - [-3.25, -0.69]
        - [-2.75, -0.72]
        - [-2.25, -3.68]
        - [-1.75, -10.11]
        - [-1.25, -12.77]
        - [-0.75, -12.56]
        - [-0.25, -12.27]
        - [0.25, -12.04]
        - [0.75, -13.15]
        - [1.25, -11.61]
        - [1.75, -10.39]
        - [2.25, -3.21]
        - [2.75, 0.03]
        - [3.25, -0.31]
        - [3.75, 0.9]
        - [4.25, 1.26]
        - [4.75, 0.63]
        - [5.25, 0.3]
        - [5.75, 0.15]
    - label: "Sectors 109 to 111 (new)"
      color: "#2563eb"
      style: points
      points:
        - [-5.75, 0.29]
        - [-5.25, 0.24]
        - [-4.75, 0.32]
        - [-4.25, -0.65]
        - [-3.75, 0.12]
        - [-3.25, -0.3]
        - [-2.75, 0.24]
        - [-2.25, -3.45]
        - [-1.75, -10.59]
        - [-1.25, -11.27]
        - [-0.75, -12.03]
        - [-0.25, -12.64]
        - [0.25, -12.8]
        - [0.75, -12.36]
        - [1.25, -11.61]
        - [1.75, -11.17]
        - [2.25, -3.87]
        - [2.75, 0.09]
        - [3.25, -0.57]
        - [3.75, -0.12]
        - [4.25, -0.34]
        - [4.75, 0.1]
        - [5.25, -0.28]
        - [5.75, 0.16]
evidence:
  - label: "New transits"
    value: "11 from TESS sectors 109 to 111: 12.4 +- 0.2 ppt deep, against 12.9 +- 0.2 in the 11 older ones"
  - label: "Period"
    value: "6.326535 +- 0.000003 days over 22 transits; mid-transit BJD 2458519.4738 +- 0.0011"
  - label: "Neighbour at 4.1 arcsec"
    value: "it would have to lose more than all its light; Gaia sees no change in it during transits, to within 1.3%"
  - label: "Second eclipse"
    value: "8 +- 125 parts per million half an orbit later; a red dwarf of this size should give 245 to 370"
  - label: "Pull on the star"
    value: "K = -2 +- 6 km/s; a red dwarf of this size should give 10.8"
  - label: "Size"
    value: "1.65 +- 0.03 Jupiter radii for a star of 1.58 +- 0.03 solar radii"
---

The entry finds a 1.1% dip every 6.33 days in an A-type star and calls it a hot-Jupiter candidate. It leaves two ordinary explanations open: a very small star of the same size, and a hidden background pair. It used four TESS sectors. I measured the images again, added three newer sectors, and tested both explanations further.

## Findings

**The transits keep coming, unchanged.** TESS has pointed at this star in eight sectors. Sectors 109 to 111 were taken with other cameras than the earlier ones. They hold 11 more transits.

| Set | Transits | Mean depth at the centre |
|---|---|---|
| Sectors 8, 62, 89 | 11 | 12.9 +- 0.2 ppt |
| Sectors 109, 110, 111 | 11 | 12.4 +- 0.2 ppt |
| Odd transits | 12 | 12.5 +- 0.2 ppt |
| Even transits | 10 | 12.9 +- 0.2 ppt |

Single depths scatter a little more than their errors (chi-square 37 for 22 transits), so the true errors are about 1.3 times larger. With that, old against new and odd against even both differ by less than 2 sigma. All 22 arrive on time (chi-square 22). The dip has a flat floor and lasts 4.9 hours, as in the entry.

**A sharper timetable.** The period is 6.326535 +- 0.000003 days, with mid-transit at BJD 2458519.4738 +- 0.0011. That is 5 minutes later than the start time in the entry. In early 2027 the time of a transit is known to about 1 minute. One falls on 2027-01-17 at 20:28 UTC and one on 2027-01-24 at 04:18 UTC (times at the centre of the solar system).

**Not the neighbour.** A star of G = 17.4 sits 4.1 arcsec away, and TESS cannot separate the two. To make this dip it would have to lose 107% of its light. Gaia also measured it on its own five times during four transits, and its light stayed the same to within 1.3%.

**The dip has no strong colour.** Gaia passes during transit give 11.7 +- 0.7 ppt in G, 13.4 +- 2.1 in blue and 13.9 +- 3.5 in red. The errors come from wrong transit times used as controls.

**The star fits.** Its brightness, colours and distance give 1.59 +- 0.05 solar radii and a density of 0.58 g/cm3 (0.49 to 0.68). The length of the transit alone gives 0.61 (0.59 to 0.62). The two are independent, and they agree. A transit of some other star would match only by luck. With both together the star has 1.58 +- 0.03 solar radii and 1.70 +- 0.09 solar masses, and the companion has 1.65 +- 0.03 Jupiter radii.

**A small red star fits less well.** In models, a red dwarf of this size has 0.14 solar masses and about 3,090 K. Two things should then be seen.

| Test | Red dwarf | Planet | Measured |
|---|---|---|---|
| Second eclipse, half an orbit later | 245 to 370 ppm | under 30 ppm | 8 +- 125 ppm |
| Pull on the star (K) | 10.8 km/s | under 2 km/s | -2 +- 6 km/s |

Neither is seen. Each test alone is weak, at about 2 sigma. Together they favour a planet by about 50 to 1 in the main version of the light curve, with the red dwarf's heating left out. The result depends on how the TESS light is measured. Across five versions it runs from 10 to 1 up to about 115 to 1. So a red dwarf is less likely, but not excluded.

**Age matters.** Young small bodies are larger, so a lighter one could have this size.

| Age (million years) | Body of this size | Planet favoured by |
|---|---|---|
| 50 | brown dwarf, 0.05 suns | 2 to 1 (no real test) |
| 100 | 0.08 suns, at the edge of being a star | 5 to 1 |
| 200 | red dwarf, 0.12 suns | 21 to 1 |
| 500 and more | red dwarf, 0.14 suns | about 47 to 1 |

A brown dwarf shrinks as it ages. In these models it is this large only when younger than about 80 million years. The star is most likely 0.2 to 0.7 billion years old, with a 95% range of 0.07 to 1.0. An ordinary brown dwarf is therefore unlikely. The models do not include heating by the hot star, which can swell a body somewhat.

## Controls

- **Added signals.** A second eclipse of 300 ppm put into the images' light curves came back as 298 +- 3.
- **Other phases.** The same search at 115 other points of the orbit gives 3 ppm on average with a spread of 125. I used that spread as the error. The deepest dip found anywhere is 312 ppm, near phase 0.21, which is normal for so many tries.
- **Other versions.** Two other trend lengths and two apertures give -65 to +96 ppm at phase 0.5, with errors of 127 to 165.
- **Neighbours in Gaia.** None of the 31 other stars checked dims during the transits.
- **Velocities.** My fit to the 39 Gaia velocities agrees with the entry (-1.7 +- 6.1 km/s). The companion is below 0.14 solar masses at 95%.

## Limits

- The second eclipse was expected half an orbit after the first, which holds for a round orbit. The matching densities support one, but do not prove it.
- Two of the eight sectors are of no use. In sector 35 the star falls outside the usable part of the detector. In sector 9 it sits less than two pixels from the edge, which explains why the entry found that sector unstable.
- Expected eclipse depths use simple black bodies. A real red dwarf can differ by tens of percent.
- A background pair closer than about 0.1 arcsec is not tested directly. The matching density argues against it.
- The "planet favoured by" numbers compare only these two tests. They leave out how common planets and small stars are.

## Next steps

A few precise velocities would settle it. A red dwarf moves the star by 10.8 km/s each way and a brown dwarf by several, both within reach of an ordinary spectrograph if the star does not spin too fast. Two spectra near phases 0.25 and 0.75 are enough for that test. A mass for a true planet needs far better precision.
