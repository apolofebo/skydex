---
parent: gaia-dr4-6131166214195933696-dark-companion
id: ultraviolet-excess-no-eclipses
title: "The star is about ten times too bright in the far ultraviolet, as a hot white dwarf companion would make it; no eclipses in TESS"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "GALEX images from 2007 show the star at magnitude 19.0 in the far ultraviolet. No ordinary star among 130 equally X-ray-active ones of its colour is that bright there. A single white dwarf near 23,000-33,000 K would explain it. TESS shows no eclipses."
reproduce:
  command: cd findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses && python3 get.py && python3 getuv.py && python3 audit.py && python3 uvphot.py && python3 active.py && python3 wd.py
  files:
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/get.py
      label: "Gaia velocities and TESS photometry"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/getuv.py
      label: "Downloads the GALEX images"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/audit.py
      label: "Orbit, brightness wave, eclipse search with controls and injections"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/uvphot.py
      label: "GALEX photometry of the star and of similar stars"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/active.py
      label: "Comparison with X-ray-active stars"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/wd.py
      label: "Position, chance match, white-dwarf temperatures"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/rv.csv
      label: "Gaia DR4 visit velocities"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/results.json
      label: "Orbit and eclipse numbers"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/uv.json
      label: "GALEX measurements"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/active_out.json
      label: "Active-star comparison"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/wd.json
      label: "White-dwarf numbers"
    - path: findings/followups/gaia-dr4-6131166214195933696-dark-companion/code/ultraviolet-excess-no-eclipses/fuv_colours.csv
      label: "Colours (plotted points)"
  data_inputs: "GALEX all-sky survey images (MAST) and catalogue (VizieR II/335), eRASS1 coronal stars (Freund et al. 2024), TESScut, Gaia DR3 and DR4"
plot:
  mode: scatter
  x_label: "Gaia colour BP - RP"
  y_label: "Far-ultraviolet minus G magnitude (lower = more ultraviolet light)"
  series:
    - label: "Active stars, ordinary ultraviolet colour"
      color: "#6b7280"
      style: points
      points:
        - [0.81, 9.25]
        - [0.81, 9.548]
        - [0.73, 8.108]
        - [0.77, 10.604]
        - [0.67, 9.485]
        - [0.81, 9.45]
        - [0.73, 10.599]
        - [0.8, 9.242]
        - [0.78, 9.778]
        - [0.72, 9.489]
        - [0.69, 9.075]
        - [0.72, 9.294]
        - [0.76, 9.965]
        - [0.81, 10.223]
        - [0.79, 9.571]
        - [0.71, 9.598]
        - [0.76, 9.092]
        - [0.76, 9.904]
        - [0.72, 9.996]
        - [0.81, 9.209]
        - [0.78, 9.012]
        - [0.81, 10.426]
        - [0.72, 9.324]
        - [0.81, 10.824]
        - [0.81, 9.938]
        - [0.7, 10.119]
        - [0.81, 9.634]
        - [0.79, 9.183]
        - [0.79, 7.694]
        - [0.79, 10.595]
        - [0.68, 10.205]
        - [0.73, 9.527]
        - [0.72, 9.423]
        - [0.81, 9.875]
        - [0.76, 9.987]
        - [0.77, 10.981]
        - [0.73, 10.166]
        - [0.8, 10.516]
        - [0.7, 8.322]
        - [0.74, 10.016]
        - [0.77, 10.025]
        - [0.76, 9.742]
        - [0.79, 10.841]
        - [0.76, 9.765]
        - [0.69, 9.982]
        - [0.81, 9.597]
        - [0.73, 8.198]
        - [0.8, 9.311]
        - [0.68, 8.606]
        - [0.79, 8.989]
        - [0.74, 9.584]
        - [0.73, 9.815]
        - [0.75, 10.273]
        - [0.71, 9.553]
        - [0.78, 10.077]
        - [0.73, 9.867]
        - [0.76, 9.364]
        - [0.75, 10.291]
        - [0.75, 9.587]
        - [0.7, 9.206]
        - [0.8, 10.234]
        - [0.8, 9.765]
        - [0.8, 9.345]
        - [0.78, 9.61]
        - [0.71, 10.678]
        - [0.72, 8.85]
        - [0.76, 10.27]
        - [0.81, 8.409]
        - [0.78, 10.092]
        - [0.78, 10.29]
        - [0.67, 9.601]
        - [0.73, 10.888]
        - [0.75, 9.363]
        - [0.76, 10.219]
        - [0.78, 10.249]
        - [0.8, 10.421]
        - [0.77, 9.603]
        - [0.8, 10.664]
        - [0.71, 9.238]
        - [0.76, 9.712]
        - [0.7, 9.604]
        - [0.77, 9.701]
        - [0.66, 9.463]
        - [0.75, 9.519]
        - [0.74, 10.584]
        - [0.8, 10.305]
        - [0.7, 9.428]
        - [0.78, 9.405]
        - [0.76, 9.15]
        - [0.69, 9.673]
        - [0.79, 9.459]
        - [0.81, 9.87]
        - [0.76, 10.768]
        - [0.72, 8.956]
        - [0.68, 9.751]
        - [0.81, 10.032]
        - [0.75, 10.767]
        - [0.77, 10.261]
        - [0.81, 9.704]
        - [0.71, 9.921]
        - [0.79, 10.068]
        - [0.77, 9.467]
        - [0.78, 9.778]
        - [0.77, 9.785]
        - [0.72, 10.416]
        - [0.74, 9.117]
        - [0.76, 9.577]
        - [0.74, 9.784]
        - [0.76, 9.859]
        - [0.72, 9.889]
        - [0.79, 10.024]
        - [0.67, 8.728]
        - [0.81, 9.351]
        - [0.78, 10.082]
        - [0.81, 9.664]
        - [0.74, 9.768]
        - [0.69, 10.313]
        - [0.8, 9.862]
        - [0.8, 10.68]
        - [0.8, 9.329]
        - [0.7, 9.936]
        - [0.76, 10.319]
        - [0.76, 9.625]
        - [0.76, 9.214]
        - [0.7, 9.717]
        - [0.77, 9.382]
        - [0.8, 9.529]
        - [0.68, 9.309]
        - [0.78, 10.176]
        - [0.68, 9.679]
    - label: "Active stars, very blue in the ultraviolet"
      color: "#1d4ed8"
      style: points
      points:
        - [0.81, 3.192]
        - [0.68, 5.422]
        - [0.75, 3.194]
        - [0.74, 5.102]
    - label: "This star"
      color: "#b91c1c"
      style: points
      points:
        - [0.738, 7.17]
evidence:
  - label: "Far-ultraviolet brightness"
    value: "19.00 +/- 0.09 (AB), about 173 counts in three GALEX images from one night"
  - label: "Active stars of the same colour"
    value: "130 ordinary ones: median 2.6 mag fainter, brightest 0.5 mag fainter, relative to G"
  - label: "Similar stars in the same images"
    value: "104 stars: far-to-near ultraviolet ratio at most 0.023; this star 0.029; typical 0.003"
  - label: "White dwarf that would fit"
    value: "23,000-33,000 K for one of 1.2-1.3 solar masses (simple glowing body)"
  - label: "Eclipse of the companion"
    value: "-7 +/- 67 parts per million of the TESS light, six sectors, about 126 orbits"
  - label: "Orbit, refitted"
    value: "1.009702 +/- 0.000005 d, 147.0 +/- 1.8 km/s; agrees with the entry"
---

## Findings

**The question.** The parent entry finds an unseen companion of at least 1.23 solar masses on a 1.01-day orbit, and leaves open whether it is a white dwarf or a neutron star. It names far-ultraviolet data as the way to tell them apart. Such data already exist: three GALEX images from 1 February 2007 cover the star near the edge of the field.

**The star is bright in the far ultraviolet.** I measured it at its Gaia position in all three images and got 0.87, 0.90 and 0.75 counts per second, each +/- 0.12. The average is magnitude 19.00 +/- 0.09. The GALEX source lists give 19.08 and 19.22 in two of the images and show no far-ultraviolet match in the third. The light is centred within about 1" of the star on average. About 36 sources this bright fall in each square degree here, so the chance of an unrelated one within 3" is about 1 in 13,000.

**Normal activity does not explain it.** The star spins fast and emits X-rays, which also raises the far-ultraviolet light. I made two comparisons.

- *Stars in the same images:* 104 stars of similar colour and brightness. Their far-to-near ultraviolet ratio is typically 0.003 and at most 0.023. This star has 0.029.
- *Stars that are as active:* I took a random 700 of 3,314 stars with the same colour, similar luminosity and at least half its X-ray strength. GALEX's catalogue covers 268 of them and detects 134 in the far ultraviolet.

Relative to G, 130 of those 134 are fainter than this star, by a median of 2.6 magnitudes. The closest is still 0.5 magnitudes fainter. The other four are brighter, and their ultraviolet colours are very blue, as for stars with a hot companion. I did not look up what those four are.

**A hot white dwarf fits.** I took away the light of a typical active star, about 9% of the total, and treated the rest as a simple glowing body at 357 pc.

| Companion | Temperature | Share of the TESS light |
|---|---|---|
| One white dwarf, 1.2 solar masses | 23,300-28,400 K | 340-450 ppm |
| One white dwarf, 1.3 solar masses | 26,400-33,000 K | 250-340 ppm |
| Two white dwarfs of 0.61 solar masses | 15,000-16,900 K | 1,600-2,000 ppm |

The ranges cover dust reddening from E(B-V) = 0 to 0.1. In the near ultraviolet the companion would add 7-20%, too little to stand out.

**There are no eclipses.** I refitted the orbit, removed the brightness wave from my own TESS photometry, and looked for a dip when the companion is behind the star.

| Companion's position | Depth |
|---|---|
| Behind the star | -7 +/- 67 ppm |
| In front of the star | 62 +/- 67 ppm |
| 32 control phases | scatter 67 ppm, largest 148 ppm |

An artificial 2,000 ppm eclipse added to the data comes back at 87% of its depth. The limit on hidden light is therefore about 230 ppm (3 sigma).

**The two results together.** An eclipse would happen if the orbit is tilted by more than about 78 degrees, where 90 is edge-on. A pair of white dwarfs bright enough to explain the ultraviolet would then have been seen easily. A single white dwarf would just have been seen. So if a white dwarf makes the ultraviolet light, the orbit is probably tilted below about 78 degrees, and the companion is then at least about 1.27 solar masses for a 1.12 solar-mass star.

## Limits

- **This is evidence for a white dwarf, not proof.** A neutron star or white dwarf catching gas could also glow in the ultraviolet.
- All three images were taken within 15 minutes. A strong flare lasting that long would mimic the excess. The comparison stars were also seen in short visits, and none of the 130 was caught that bright.
- The star lies 0.57-0.60 degrees from the centre of each image, where GALEX is less well calibrated. The near-ultraviolet rates differ by about 20% between the images, so the true error of the magnitude is nearer 0.2.
- Half of the comparison stars covered by GALEX have no far-ultraviolet detection. They are fainter than the limit, so leaving them out makes the comparison stricter, not looser. The faintest ones might miss even an excess like this one.
- The temperatures assume simple glowing bodies. Real white-dwarf spectra would shift them by some thousands of degrees, and the tilt limit depends on them.
- The orbital motion should make the star about 1.5 parts per thousand brighter when it approaches. The six sectors average 0.2 +/- 0.5, lower than expected. Changing starspots move this signal by about 1 part per thousand between sectors, so I draw no conclusion from it.

## Next steps

One ultraviolet spectrum with Hubble would show the broad hydrogen line of a white dwarf and measure its temperature and gravity. Swift images in its ultraviolet filters could first check that the excess is still there.
