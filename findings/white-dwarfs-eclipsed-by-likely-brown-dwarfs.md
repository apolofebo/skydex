---
id: white-dwarfs-eclipsed-by-likely-brown-dwarfs
name: "WDJ201349.30-300035 and two others"
short_description: "Three white dwarfs that vanish every 2 to 3 hours behind something the size of Jupiter, probably brown dwarfs"
claim: "Three white dwarfs are totally eclipsed by dark companions about the size of Jupiter: Gaia DR4 6749397344519292672 (every 3.3556 h), 6708812072537951232 (2.9066 h) and 5621623354466444800 (1.8109 h). In the first, infrared light rules out any companion earlier than about type L4, so it should be a brown dwarf. The other two are heated on one side; their dark sides are later than about L0 and L3, which allows brown dwarfs or, for the second, a star at the bottom limit. Old sky images show the first and third white dwarfs missing at the times the orbit predicts. Gaia's 5-second light shows all three white dwarfs fading within a minute. There are no measured masses."
claim_type: new discovery
status: candidate
kind: eclipsing-white-dwarf-brown-dwarf-candidates
uat:
  - White dwarf stars
  - Brown dwarfs
  - Eclipsing binary stars
  - Close binary stars
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-25"

viewer: figure

coords:
  ra_deg: 303.455411
  dec_deg: -30.009786
  epoch_mjd: 60126.2

identifiers:
  - "Gaia DR4 6749397344519292672"
  - "WDJ201349.30-300035"
  - "TIC 1991709858"
  - "Gaia DR4 6708812072537951232"
  - "WDJ184050.25-451304.31"
  - "TIC 1819064526"
  - "Gaia DR4 5621623354466444800"
  - "WDJ085418.22-400206.55"
  - "TIC 826164830"

images:
  cutouts:
    - src: "findings/assets/white-dwarfs-eclipsed-by-likely-brown-dwarfs/before.webp"
      label: "31 Jul 2011, Pan-STARRS1 r: 12 min before mid-eclipse"
    - src: "findings/assets/white-dwarfs-eclipsed-by-likely-brown-dwarfs/eclipse.webp"
      label: "14 min later, in eclipse: the star is gone"
  fov_arcsec: 25
  survey: ps1
  blink_surveys: []
  scale_label: "25 arcsec wide; the dark streak is a gap in the detector"
  figure: "findings/assets/white-dwarfs-eclipsed-by-likely-brown-dwarfs/figure.svg"
  figure_caption: "Animated. Top: real sky images. Middle: the three pairs, all drawn to one scale (the glow and the colours of the hidden bodies are artistic). Bottom: measured light and the fitted eclipse. Time runs slower near each eclipse. TESS points are smeared by its 200-second exposures."

summary_rows:
  - label: period
    value: "3.355584 h, 2.906609 h, 1.810906 h"
    dim: "6749..., 6708..., 5621...; uncertainties below 0.001 s"
  - label: width of the hidden body
    value: "0.76 to 1.18, 0.86 to 1.23, 0.73 to 0.88 Jupiter radii"
    dim: "95% ranges from the eclipse shape"
  - label: type of the hidden body
    value: "later than L4, later than about L0, later than about L3"
    dim: "from its missing or faint light at 0.6 to 2.2 microns; the last two at 2 sigma, for the dark side"
  - label: white dwarf
    value: "about 15,900 K, 33,000 K, 25,000 K"
    dim: "from Gaia DR4 low-resolution spectra, ± 900, 3,000 and 4,000 K"
  - label: distance
    value: "255, 380, 580 parsecs"
    dim: "Gaia DR4 parallaxes 3.92, 2.62, 1.71 mas"
  - label: brightness
    value: "G = 18.3, 17.5, 18.5"
    dim: "Gaia DR4"
  - label: change of the clock
    value: "none: below 9, 6 and 4 parts in 100 billion"
    dim: "95% limits on the rate, from Gaia, TESS and dated images; back to 2011 for 6749..."
  - label: light left in eclipse
    value: "-2.0 ± 1.2 % (SkyMapper g), 0.6 ± 2.2 % (Pan-STARRS1 r)"
    dim: "for 6749..."

reproduce:
  command: "python3 findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/check_eclipses.py"
  files:
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/check_eclipses.py
      label: "Exposures inside the eclipses, companion size, companion light"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/systems.json
      label: "Orbits and best-fit sizes"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/measurements.csv
      label: "Every Gaia, Pan-STARRS1, SkyMapper and DECam measurement used"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/tess_folded.csv
      label: "TESS light around the eclipse, folded"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/companion_light.csv
      label: "Fit quality for each companion type from M6 to T8 (first and third star)"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/other_eclipsing_white_dwarfs.csv
      label: "18 further eclipsing white dwarfs, with earlier reports of six of them"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/full_fit_unfolded_light_curves.py
      label: "The first full fit, for reading (needs the raw light curves)"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/fit_with_5s_light.py
      label: "The present fit with Gaia's 5-second light, for reading"
    - path: findings/code/white-dwarfs-eclipsed-by-likely-brown-dwarfs/companion_light.py
      label: "White dwarf plus companion against the photometry, for reading (needs the model tables)"
  repo: null
  data_inputs: "Gaia DR4 epoch photometry (bulk files), per-detector photometry and mean BP/RP spectra; TESS 200 s full-frame images through TESScut; Pan-STARRS1 single-exposure warps; SkyMapper DR4 images; DECaPS2; VISTA VHS; Montreal white dwarf models; Best et al. 2018 ultracool dwarf photometry (VizieR J/ApJS/234/1)"

credit:
  observed_by: "ESA Gaia (DPAC); NASA TESS; the Pan-STARRS1, SkyMapper, DECaPS and VISTA Hemisphere Survey teams"
  measured_by: "Gaia DR4 light curves; TESS, Pan-STARRS1 and SkyMapper brightness and all fits by Wentao Li, with Claude Opus 5.6 (Anthropic). The periods of 6708... and 5621..., without the eclipses, were listed earlier on Skydex by @joce (white-dwarf-periodic-candidates-gaia-dr4-ztf-tess)"
  found_by: "Wentao Li (@VictorLiwentao), with Claude Opus 5.6 (Anthropic) running the search"

data:
  survey: "Gaia, TESS, Pan-STARRS1, SkyMapper, DECaPS2, VISTA VHS"
  release: "Gaia DR4; TESS sectors with 200 s images; PS1 DR2; SkyMapper DR4; DECaPS2; VHS"
  usage_rules: "All public data. This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). This paper includes data collected by the TESS mission, funded by the NASA Explorer Program, and obtained from MAST at STScI. The Pan-STARRS1 Surveys were made possible by the Institute for Astronomy of the University of Hawaii and the PS1 consortium. The national facility capability for SkyMapper has been funded through ARC LIEF grant LE130100104. Based on observations obtained as part of the VISTA Hemisphere Survey, ESO Program 179.A-2010 (PI: McMahon)."

known_check:
  date: "2026-12-25"
  sources:
    - "OpenAlex and Zenodo by Gaia number and TIC number: no match for any of the three"
    - "VSX by position and SIMBAD references: no eclipses listed"
    - "Skydex: two of the three periods are in white-dwarf-periodic-candidates-gaia-dr4-ztf-tess (@joce), which does not describe eclipses or companions; the third star is not listed"
    - "Gaia DR4 variability tables: the automatic classifier labels 5621... as an eclipsing type (94%) and 6708... as a variable white dwarf; 6749... is not in the variability tables; none is in the eclipsing-binary table, which would give a period"
    - "Lists of known white dwarf plus brown dwarf pairs in arXiv 2609.03017, 2601.12861, 2606.03737 and the ten TESS pairs of arXiv 2606.03850: not included"
    - "Not checked: the ADS full-text search"
  result: "No earlier report of these three as eclipsing white dwarfs with dark companions was found in these sources on this date."

reported_to: "not yet"
---

## Plain-language summary
Three burnt-out stars the size of Earth go completely dark for a few minutes on every lap, because something as wide as Jupiter passes in front of them. In at least one case that something gives off too little light to be a star, so it is most likely a brown dwarf that survived being swallowed when its star swelled into a giant.

## Introduction
About a dozen brown dwarfs are known to circle white dwarfs in a few hours, and only some of those are seen to eclipse. Eclipsing ones matter most, because they allow size and mass to be measured directly. Gaia DR4 (December 2026) released light curves for every star, which makes a search of the whole southern sky possible.

## Methods
We searched the Gaia DR4 light curves of 656,074 white dwarf candidates for sudden dips, and looked for dips that repeat on one clock in TESS images of 864 southern stars. Single Gaia dips prove nothing: 60,586 ordinary stars show them just as often (0.18% against 0.17%). For the three best cases we fitted the eclipse shape, compared the total light with a white dwarf plus each companion type, and looked up old sky images taken during predicted eclipses.

## Results
| Gaia DR4 | Period (h) | Mid-eclipse (barycentric MJD, UTC) | Companion width (Jupiters, 95%) | Companion type |
|---|---|---|---|---|
| 6749397344519292672 | 3.355584 | 60126.17487 | 0.76 to 1.18 | later than L4 |
| 6708812072537951232 | 2.906609 | 60097.22524 | 0.86 to 1.23 | later than about L0 |
| 5621623354466444800 | 1.810906 | 60700.02469 | 0.73 to 0.88 | later than about L3 |

The first star is the strongest case. A clock set only by TESS and Gaia placed a Pan-STARRS1 image from 2011 inside an eclipse. The star is missing there, and present 14 minutes earlier. A SkyMapper image from 2018 also lands in eclipse, and the star is missing again. Its infrared light leaves no room for an L0 dwarf (chi-square worse by 50) or any warmer star.

SkyMapper caught the third star missing on 23 January 2018, and DECam did on 15 March 2016. For the second star no image falls at mid-eclipse, but one from 15 June 2020 catches it at 69% of its light as an eclipse begins. Its light rises and falls by 3.6% as the side of the companion heated to about 3,700 K comes into view.

Gaia crossed the first star while it was going out: 74% of its light was left at the start and 6% at the end, 44 seconds later. The second fell from 88% to 3% in 49 seconds. Eclipses keep to one clock over all data, 15 years for the first star.

The same search gave 18 further eclipsing white dwarfs with periods of 1.7 to 8.2 hours, mostly with ordinary red dwarfs. Gaia's classifier labels 11 of them as eclipsing, without a usable period. We have since found earlier reports of six: one has a published period and eclipses (Gaia DR4 6551297720362574720, arXiv 2505.15895), two are in catalogues of eclipsing or variable stars, and three were listed as white dwarf plus red dwarf pairs. They are in the attached table.

## Discussion
Size cannot separate a brown dwarf from the smallest stars, as both are about as wide as Jupiter. The case rests on the missing light, which depends on model colours of white dwarfs and on typical brown dwarfs of each type. The second and third companions are heated by their stars, and the third has a red neighbour 1 arcsecond away. For the second a star at the bottom limit remains possible. One more candidate pair was dropped because it was at full brightness in an image that should have shown its eclipse.

Spectra on an 8 m telescope over one orbit would give the masses and settle all three.

Corrections of 2026-12-25: the first version gave the second companion as M9 to L5, but its infrared images were taken while the hot side faced us, so only the early limit holds. It also blurred the TESS model by 158 instead of 200 seconds, which made the size ranges wrong, and called all 18 further stars new.
