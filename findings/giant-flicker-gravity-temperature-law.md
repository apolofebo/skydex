---
id: giant-flicker-gravity-temperature-law
name: "One-Constant Law for the Flicker of Red Giants"
short_description: "A red giant's flicker times the square root of its gravity times its temperature to the fourth power is nearly constant"
claim: "The flicker s of a red giant, computed from its Gaia DR4 catalogue entry, follows s × √g × Teff⁴ = constant (g surface gravity, Teff temperature, both from other surveys) for oscillation frequencies of 1–12 µHz. The constant, 2.405 ± 0.011 thousandths of a magnitude at log g 1.5 and 4400 K, was fitted to 1,628 Kepler giants. It predicts 135 K2, 23,756 SDSS DR20 and 29,162 APOGEE DR17 giants to 4–7% in the median, with a typical scatter of about 25%. The temperature term is not new: with their own powers and a refitted constant, the relations of Corsaro et al. (2013, dwarfs and giants together) for oscillations and Tayar et al. (2019, stated for log g above 2.5) for 8-hour flicker do equally well (within about 5%). Relations without temperature do 6–35% worse. New are Gaia's catalogue as the source and the check on 53,000 giants, mostly larger than those behind the earlier relations. Below 1 µHz giants flicker more than the law says, and giants in the Magellanic Clouds are about 25% above it."
claim_type: confirmation
kind: astrophysical-scaling-law
uat:
  - Red giant stars
  - Stellar granulation
  - Asteroseismology
  - Scaling relations
moving: false
hunt: symbolic-regression-laws
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
equation:
  latex: 's\,\sqrt{g}\;T_{\mathrm{eff}}^{4} = \mathrm{constant},\qquad s = s_{0}\left(\frac{g}{10^{1.5}}\right)^{-1/2}\left(\frac{T_{\mathrm{eff}}}{4400\ \mathrm{K}}\right)^{-4}'
  params: 's₀ = 2.405 ± 0.011 mmag · s = flicker in the Gaia G band after removing the instrument noise, g in cm/s² · log g 0.9–1.95 (numax 1–12 µHz), 3500–5000 K, [Fe/H] above −1.5'
  baseline: 'Unseen giants, rms error of published forms relative to the law, constants refitted. With temperature: Corsaro+ 2013 −1 to +2% (their giants-only powers +30 to +59%), Tayar+ 2019 −2 to +5%. Without: numax and [Fe/H] (Corsaro+ 2017 without its mass term, powers refitted) +7 to +11%, numax with a free power +9 to +35%, numax only (Kallinger+ 2014) +17 to +32%, gravity only +24 to +31%'
images:
  figure: "findings/assets/giant-flicker-gravity-temperature-law/flicker.svg"
  figure_caption: "Animated: five Kepler giants, sizes to scale for 1.1 solar masses, brightening and fading as Gaia measured them. Brightness changes are enlarged for the eye, and discs are joined smoothly between measurements. The largest star lies outside the range of the law and flickers more than it says."
  figures:
    - src: "findings/assets/giant-flicker-gravity-temperature-law/law.webp"
      caption: "Left: flicker against gravity for three temperatures, with one constant for all lines. Points are medians within 100 K; some lie up to 20% off their line. Right: law against measurement for about 53,000 giants not used in the fit; symbols are medians."
    - src: "findings/assets/giant-flicker-gravity-temperature-law/rivals.webp"
      caption: "Left: error of each rival relative to the law, with its number of fitted constants. Two published relations with a strong temperature term do as well as the law; the giants-only version of the first does not. Forms that need a mass can only be tested in K2. Right: below 1 µHz giants flicker more than the law says. Magellanic Cloud gravities come from the known distances."
    - src: "findings/assets/giant-flicker-gravity-temperature-law/checks.webp"
      caption: "Median departure from the law against mass and metal content, and the PySR error against formula length. Most of the masses are good to only 24%, which hides part of the trend; the blue line shows the stars with precise masses."
summary_rows:
  - label: constant
    value: "2.405 ± 0.011 mmag at log g 1.5 and 4400 K"
    dim: "1,628 Kepler giants with seismic gravity. Statistical error only: a noise floor 10% off would move it by 6–7% and could raise the DR20 error to 0.145 dex"
  - label: free powers
    value: "gravity −0.490 ± 0.011, temperature −4.21 ± 0.17"
    dim: "final 1,628 Kepler giants; the fit frozen before the tests, on 1,574, gave −0.497 and −4.10. A noise floor 10% off would move them by up to 0.06 and 0.4"
  - label: K2 giants
    value: "135: median +0.031 dex, rms 0.122 dex (0.149 uncapped)"
    dim: "passed the frozen rule (0.04 dex). 112 of them are also in the DR17 sample"
  - label: new SDSS DR20 giants
    value: "23,756: median −0.018 dex, rms 0.115 dex (0.126 uncapped)"
    dim: "scored after the 1 µHz limit was set. Corsaro+ 2013 0.116, Tayar+ 2019 0.113, gravity only 0.142, numax only 0.140, no formula 0.220"
  - label: APOGEE DR17 giants
    value: "29,162: median −0.016 dex, rms 0.112 dex (0.120 uncapped)"
    dim: "scored after the 1 µHz limit and the gravity scale were set. Corsaro+ 2013 0.113, Tayar+ 2019 0.115, gravity only 0.147, numax only 0.148"
  - label: mass
    value: "power −0.15 ± 0.04 where masses are good to 4%"
    dim: "455 Kepler giants; −0.065 ± 0.017 for all 1,628, most with masses good to only 24%"
  - label: where it fails
    value: "numax below 1 µHz, Magellanic Clouds, [Fe/H] below −1.5"
    dim: "Two frozen rules for the Clouds and one for the free power of gravity failed"
reproduce:
  command: "python3 findings/code/giant-flicker-gravity-temperature-law/reproduce.py"
  files:
    - path: findings/code/giant-flicker-gravity-temperature-law/reproduce.py
      label: Fit, every rival, test samples, controls and the two-constant version (seconds)
    - path: findings/code/giant-flicker-gravity-temperature-law/recheck.py
      label: Recheck of 25 December, all other numbers of the text (one minute)
    - path: findings/code/giant-flicker-gravity-temperature-law/flicker_law.py
      label: The law as functions of Gaia catalogue columns
    - path: findings/code/giant-flicker-gravity-temperature-law/results.json
      label: Output of reproduce.py for the complete samples
    - path: findings/code/giant-flicker-gravity-temperature-law/recheck.txt
      label: Output of recheck.py for the complete samples
    - path: findings/code/giant-flicker-gravity-temperature-law/test_outcomes.csv
      label: Every test with its rule and result, failures included
    - path: findings/code/giant-flicker-gravity-temperature-law/preregistration.md
      label: The plans, frozen before each data set was opened
    - path: findings/code/giant-flicker-gravity-temperature-law/frozen_constants.json
      label: Noise floor and all constants as frozen
    - path: findings/code/giant-flicker-gravity-temperature-law/pysr_search.py
      label: The PySR search (one minute)
    - path: findings/code/giant-flicker-gravity-temperature-law/pysr_front.csv
      label: Error against formula length
    - path: findings/code/giant-flicker-gravity-temperature-law/kepler.csv
      label: 2,369 Kepler giants (training, and the range below 1 µHz), with mass errors and SDSS gravities
    - path: findings/code/giant-flicker-gravity-temperature-law/k2.csv
      label: 140 K2 giants
    - path: findings/code/giant-flicker-gravity-temperature-law/sdss_dr20_part.csv
      label: 7,500 of the SDSS DR20 giants, chosen at random
    - path: findings/code/giant-flicker-gravity-temperature-law/apogee_dr17_part.csv
      label: 6,829 of the APOGEE DR17 giants
    - path: findings/code/giant-flicker-gravity-temperature-law/clouds.csv
      label: 4,973 giants in the Magellanic Clouds, gravity from distance
    - path: findings/code/giant-flicker-gravity-temperature-law/kepler_amplitudes.csv
      label: Published Kepler light-curve amplitudes of 9,795 giants (Yu et al. 2018) with APOKASC-3 values
    - path: findings/code/giant-flicker-gravity-temperature-law/three_bands.csv
      label: Scatter of 7,707 bright giants in Gaia's G, blue and red bands
    - path: findings/code/giant-flicker-gravity-temperature-law/select_stars.py
      label: Cross-match, cuts and flicker, from the catalogues to these tables
    - path: findings/code/giant-flicker-gravity-temperature-law/light_curves.csv
      label: Gaia light curves of the five stars in the animation
    - path: findings/code/giant-flicker-gravity-temperature-law/make_motion.py
      label: Animation
    - path: findings/code/giant-flicker-gravity-temperature-law/make_figures.py
      label: Figures
  data_inputs: "Gaia DR4 (GaiaSourceWithRv, epoch photometry); APOKASC-3; APO-K2; SDSS DR17 and DR20 APOGEE (ASPCAP); Kepler amplitudes of Yu et al. 2018 (J/ApJS/236/42)"
credit:
  observed_by: "ESA Gaia; NASA Kepler and K2; SDSS APOGEE and Milky Way Mapper"
  measured_by: "Gravities and temperatures: APOKASC-3, APO-K2 and SDSS ASPCAP. Kepler amplitudes: Yu et al. (2018). Flicker and fits: Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Relations with gravity and temperature: Corsaro et al. (2013), Tayar et al. (2019). This form and its test with Gaia: Wentao Li, with Claude Opus 5.6 (Anthropic)"
data:
  survey: "Gaia, Kepler/K2, SDSS APOGEE"
  release: "Gaia DR4; SDSS DR17 and DR20; APOKASC-3; APO-K2"
  usage_rules: "All inputs are public. The attached tables hold the columns used for the stars used."
known_check:
  date: "2026-12-25"
  sources:
    - "Skydex llms.txt and the earlier entries of this hunt"
    - "arXiv, OpenAlex and web searches: granulation, flicker or oscillation amplitude with gravity, temperature, mass and metallicity; Gaia photometric scatter of giants"
    - "Relations with gravity and temperature: Corsaro et al. (2013, arXiv:1212.1156), Tayar et al. (2019, arXiv:1812.04010)"
    - "Little or no temperature term, or the opposite sign: Kallinger et al. (2014, arXiv:1408.0817), Yu et al. (2018, at equal gravity and mass), Samadi et al. (2013, arXiv:1309.1488), Mallick et al. (2026, arXiv:2610.30805)"
    - "Light-curve scatter against gravity or numax: Hekker et al. (2012, arXiv:1207.0615), Bastien et al. (2013, 2016), Corsaro et al. (2017), Yu et al. (2018, 2020), Rodríguez Díaz et al. (2022)"
    - "Variability from Gaia's flux errors: Belokurov et al. (2017, arXiv:1611.04614), Mowlavi et al. (2021, arXiv:2009.07746), Guidry et al. (2021, arXiv:2012.00035), Barber & Mann (2023, arXiv:2302.09084), Maíz Apellániz et al. (2023, arXiv:2304.14249)"
    - "Amplitude, period and luminosity of the largest giants: Hey et al. (2023, arXiv:2305.19319)"
  result: "The kind of law is known. Corsaro et al. (2013, Eq. 7) give oscillation amplitudes as numax^−0.52 Teff^−3.7 for dwarfs and giants together (giants alone: numax^−0.55 Teff^−7.8) and Tayar et al. (2019, Eq. 2) give 8-hour flicker as g^−0.27 Teff^−5.1 with a small metal term for log g above 2.5, both without mass; the square root of gravity is in Kallinger et al. (2014). For Kepler light at log g 1.5, 4400 K and 1.2 solar masses, Hekker et al. (2012) and Kallinger et al. imply 2.3 and 2.45 mmag, close to our constant. No earlier relation built on Gaia's catalogue brightness scatter of giants was found."
reported_to: "not yet"
---

## Plain-language summary

Red giants boil. Hot gas rises and sinks and pulsations shake the star, so its light flickers by a few parts in a thousand. Multiply the flicker by the square root of the star's surface gravity and by its temperature to the fourth power, and two giants in three give the same number to within about 25%. Similar rules for Kepler stars appeared in 2013 and 2019. Ours reads the flicker from Gaia's catalogue, takes gravity and temperature from other surveys, and was checked on 53,000 giants, mostly larger ones.

## Introduction

Kepler showed that flicker follows gravity (Bastien et al. 2013; Kallinger et al. 2014) and the oscillation frequency numax (Hekker et al. 2012). Corsaro et al. (2013), for oscillations, and Tayar et al. (2019), for 8-hour flicker, published relations with temperature and no mass, though both papers do better with mass. But beside gravity and mass Kallinger et al. found hardly any temperature term: a power of 0.05 ± 0.09 for light of all wavelengths, which means −0.75 in the Kepler band. Mallick et al. (2026) find none for granulation.

## Methods

Gaia's error of a star's mean brightness and the number of measurements give the scatter of single ones, long used to find variable stars (Belokurov et al. 2017). We subtracted the scatter of constant stars of equal brightness; the rest is the flicker s.

PySR searched for log s from numax, temperature, mass and [Fe/H] of Kepler giants. Its best short formula was numax^−0.47 Teff^−4.7. Refitted with gravity, the powers were 0.497 ± 0.013 and 4.10 ± 0.20. We rounded them to 1/2 and 4 and froze law, rivals and pass rules before opening the test samples. Every rival's constants were refitted on the same Kepler stars; those of 2013 and 2019 were added after the tests. The 2013 powers describe dwarfs and giants together; its fit to giants alone does 30–59% worse here.

## Results

|rms error in log s, unseen stars, capped at 0.4 dex|K2 (135)|DR20 (23,756)|DR17 (29,162)|
|---|---:|---:|---:|
|**This law (1; powers set on the same Kepler stars)**|**0.122**|**0.115**|**0.112**|
|Corsaro+ 2013, dwarfs and giants, numax^−0.52 Teff^−3.7 (1)|0.121|0.116|0.113|
|Corsaro+ 2013, giants alone, numax^−0.55 Teff^−7.8 (1)|0.194|0.158|0.145|
|Tayar+ 2019, g^−0.27 Teff^−5.1, [M/H] (1)|0.128|0.113|0.115|
|2nd-degree polynomial (10)|0.122|0.116|0.109|
|Corsaro 2017 form: numax, mass, [Fe/H] (4)|0.129|–|–|
|The same without mass (3)|0.131|0.127|0.121|
|numax, free power (2)|0.133|0.140|0.151|
|Kallinger+ 2014, numax^−0.609 (1)|0.142|0.140|0.148|
|Kallinger+ 2014 in the Kepler band, g^−0.56 M^−0.24 Teff^−0.75 (1)|0.147|–|–|
|Gravity only, g^−1/2 (1)|0.155|0.142|0.147|
|Temperature only (2)|0.148|0.156|0.169|
|This law, not capped|0.149|0.126|0.120|

Uncapped, forms without temperature stay worse in DR20 and DR17; K2 cannot decide.

Refitted on the test stars, the powers are −0.41 and −4.2 (DR20) and −0.46 and −4.0 (DR17). SDSS gravity errors explain part of the gap to −1/2.

Mass keeps a small power, −0.15 ± 0.04 in 455 giants with precise masses. Metal content adds little above log g 1.5. For larger giants (numax 1–2.5 µHz) Kepler, DR20 and DR17 prefer a metal term (−0.16 to −0.35) and a steeper temperature power (−8 to −11).

Giants near the Milky Way's plane (below 10°) flicker 7–8% less than the law, those above 30° 2–5% more.

Published Kepler amplitudes of 445 giants in our range (Yu et al. 2018), refitted with APOGEE temperatures, also fall with temperature: power −3.3 ± 0.3 for oscillations, −2.2 ± 0.2 for granulation. Older temperatures weaken it, and clump stars shrink the granulation power to −0.7.

## Discussion

Why the power is near four is open. Granulation models expect hotter giants to flicker more (Samadi et al. 2013), and the power depends on colour: −5.3 to −6.9 in Gaia's blue band, −3.4 to −3.5 in the red.

The law is no gravity meter. Turned round, it gives log g to 0.16–0.22 dex (68% of giants) if a star is known to be in range; temperature and metal content give 0.11–0.19.

**Failures.** A first formula, for luminosity, failed in the Magellanic Clouds and was dropped. The present law passed its frozen rules on offset and error in K2 and DR17, but failed the one on the gravity power (0.68) and, by 0.22 dex, those in the Clouds. Most Cloud giants have numax below 1 µHz, where no training star lay and flicker climbs, in Kepler stars to 2.7 times the law. The limit of 1 µHz was set after seeing this; above it Cloud giants still lie about 25% high. DR17 gravities were rescaled after the first test; the new DR20 stars were reserved for a two-constant version, which passed. Below [Fe/H] = −1.5 the law is 0.05–0.12 dex too high.

## Corrections

**2026-12-25, after a recheck.** Superseded statements:

- "The temperature term, which replaces mass, and the single constant are new." Corsaro et al. (2013) and Tayar et al. (2019) had published such terms; we had missed them, and the contrary results. The claim type is now confirmation.
- "Turns flicker into a surface gravity good to about 0.2 dex", and the reading as surface brightness: withdrawn.
- "Every giant gives the same number" and "needs neither the star's mass nor its chemistry": too strong.
- "Published relations … do 17–42% worse": 42% was unfair to Kallinger et al. (2014), whose relation is for light of all wavelengths. In the Kepler band it is 20%.
- The rms errors were capped at 0.4 dex without saying so.
- PySR did not return the powers 1/2 and 4; our refit and rounding did.
