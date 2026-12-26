---
parent: ay-muscae-eclipses-are-back
id: third-star-lights-and-clock
title: "AY Muscae: about half of the light comes from a hidden third star, and the eclipses return every 110 to 145 years"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-26
summary: "The two stars of AY Muscae should stretch each other four times more than TESS sees. About half of the light must come from a third star. A steady swing of 110 to 145 years fits all eclipses since 1896. Eclipses should reach about 0.1 mag by 2030."
reproduce:
  command: cd findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock && python3 fetch.py && python3 lc3.py && python3 wave.py && python3 known.py && python3 mc.py && python3 ctrl.py && python3 trip3.py && python3 search.py && python3 sig.py && python3 plot.py
  files:
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/fetch.py
      label: "Downloads the Gaia data"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/getall.py
      label: "Helper for the Gaia files"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/ast.csv
      label: "Gaia DR4 positions, single passages"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/rv.csv
      label: "Gaia DR4 velocities"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/ecl.py
      label: "Light lost in an eclipse"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/lc.py
      label: "Fit of the TESS eclipses of 2026"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/lc3.py
      label: "The same with light of a third star"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/lc3.json
      label: "Results for this"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/wave.py
      label: "Wave of the pair in each TESS sector"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/wave.json
      label: "Results for this"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/known.py
      label: "The same wave in known pairs"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/known.json
      label: "Results for these"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/cone.py
      label: "Swinging orbit: depth at any date"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/mc.py
      label: "Fit of the swing to the depth history"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/mc.json
      label: "Results for this"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/ctrl.py
      label: "Parts left out, made-up histories"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/ctrl.json
      label: "Results for these"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/trip3.py
      label: "Three stars under gravity against the eclipse times"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/trip3.json
      label: "Results for this"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/data.py
      label: "Own reduction of the Gaia positions"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/search.py
      label: "Search for the third star in Gaia data"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/sig.py
      label: "Shuffles and planted orbits"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/plot.py
      label: "Plot data"
    - path: findings/followups/ay-muscae-eclipses-are-back/code/third-star-lights-and-clock/plot.json
      label: "Plot data"
  data_inputs: "Tables of the parent entry (TESS light curve, eclipse times, depths since 1889); TESS full-frame cutouts of known pairs (TESScut); Gaia DR4 epoch astrometry and velocities"
plot:
  mode: scatter
  x_label: "Year"
  y_label: "Mean depth of both eclipses (mag)"
  series:
    - label: "Harvard plates"
      color: "#2563eb"
      style: points
      points:
        - [1896.2, 0.241]
        - [1904.3, 0.291]
        - [1912.6, 0.171]
        - [1920.4, 0.221]
        - [1926.6, 0.27]
        - [1933.4, 0.231]
        - [1938.2, 0.194]
        - [1939.9, 0.198]
        - [1941.5, 0.142]
        - [1944.4, 0.031]
        - [1947.5, 0.046]
        - [1951.0, 0.023]
        - [1984.5, -0.021]
    - label: "TESS and SPHEREx"
      color: "#111827"
      style: points
      points:
        - [2019.3, 0]
        - [2021.3, 0]
        - [2023.35, 0]
        - [2026.06, 0.0274]
        - [2026.13, 0.0304]
        - [2026.54, 0.049]
    - label: "Swing with light of a third star"
      color: "#dc2626"
      style: line
      points:
        - [1895.0, 0.1565]
        - [1897.5, 0.222]
        - [1900.0, 0.2851]
        - [1902.5, 0.3389]
        - [1905.0, 0.2895]
        - [1907.5, 0.2479]
        - [1910.0, 0.2152]
        - [1912.5, 0.1933]
        - [1915.0, 0.1802]
        - [1917.5, 0.1765]
        - [1920.0, 0.1814]
        - [1922.5, 0.1957]
        - [1925.0, 0.2194]
        - [1927.5, 0.2526]
        - [1930.0, 0.2962]
        - [1932.5, 0.3349]
        - [1935.0, 0.2785]
        - [1937.5, 0.2121]
        - [1940.0, 0.1472]
        - [1942.5, 0.0867]
        - [1945.0, 0.0362]
        - [1947.5, 0.0034]
        - [1955.0, 0.0]
        - [1965.0, 0.0]
        - [1975.0, 0.0]
        - [1985.0, 0.0]
        - [1995.0, 0.0]
        - [2005.0, 0.0]
        - [2015.0, 0.0]
        - [2020.0, 0.0]
        - [2022.0, 0.0]
        - [2024.0, 0.0034]
        - [2026.0, 0.0279]
        - [2028.0, 0.0649]
        - [2030.0, 0.11]
        - [2032.0, 0.16]
        - [2034.0, 0.2121]
        - [2036.0, 0.2646]
        - [2038.0, 0.3131]
        - [2040.0, 0.3261]
        - [2042.0, 0.2865]
        - [2044.0, 0.2526]
        - [2046.0, 0.2266]
        - [2048.0, 0.2047]
        - [2050.0, 0.1897]
        - [2052.0, 0.1797]
        - [2054.0, 0.1765]
        - [2056.0, 0.1787]
        - [2058.0, 0.1879]
    - label: "Swing without it"
      color: "#9ca3af"
      style: line
      points:
        - [1895.0, 0.0]
        - [1897.5, 0.0]
        - [1900.0, 0.0]
        - [1902.5, 0.0]
        - [1905.0, 0.0]
        - [1907.5, 0.0011]
        - [1910.0, 0.0287]
        - [1912.5, 0.0728]
        - [1915.0, 0.124]
        - [1917.5, 0.1762]
        - [1920.0, 0.2245]
        - [1922.5, 0.2646]
        - [1925.0, 0.2925]
        - [1927.5, 0.307]
        - [1930.0, 0.3055]
        - [1932.5, 0.2885]
        - [1935.0, 0.258]
        - [1937.5, 0.2161]
        - [1940.0, 0.1668]
        - [1942.5, 0.1143]
        - [1945.0, 0.0639]
        - [1947.5, 0.022]
        - [1955.0, 0.0]
        - [1965.0, 0.0]
        - [1975.0, 0.0]
        - [1985.0, 0.0]
        - [1995.0, 0.0]
        - [2005.0, 0.0]
        - [2015.0, 0.0]
        - [2020.0, 0.0]
        - [2022.0, 0.0]
        - [2024.0, 0.0039]
        - [2026.0, 0.0277]
        - [2028.0, 0.0619]
        - [2030.0, 0.1016]
        - [2032.0, 0.1436]
        - [2034.0, 0.185]
        - [2036.0, 0.2233]
        - [2038.0, 0.2564]
        - [2040.0, 0.2826]
        - [2042.0, 0.2995]
        - [2044.0, 0.3079]
        - [2046.0, 0.3058]
        - [2048.0, 0.2933]
        - [2050.0, 0.2725]
        - [2052.0, 0.2435]
        - [2054.0, 0.208]
        - [2056.0, 0.1682]
        - [2058.0, 0.1262]
evidence:
  - label: "Wave of the pair in TESS"
    value: "0.92 mmag; 4.3 expected without a third star, from the shape of the eclipses"
  - label: "Same test on known pairs"
    value: "seven of seven show 0.6 to 1.2 of the expected wave; AY Muscae shows 0.2"
  - label: "Light of the third star"
    value: "47 to 62% from the wave, 35 to 49% from the history of the depths"
  - label: "Cycle of the swing"
    value: "132 to 142 years; 108 to 124 if the plates before 1924 are ignored"
  - label: "Speed today"
    value: "about 1.1 degrees per year (1.0 to 1.3)"
  - label: "Period of the third star"
    value: "about 130 to 280 days, from the swing and the straight eclipse times of 2026"
  - label: "Next"
    value: "mean depth about 0.05 mag in early 2027, 0.10 to 0.14 mag in 2030"
---

The entry shows that the eclipses of AY Muscae came back. It leaves two things open: what tips the orbit, and how long the cycle lasts. I used the entry's own tables, plus new checks on known stars and Gaia DR4 data.

## Findings

**About half of the light belongs to a third star.** Two close stars stretch each other. This makes a wave that repeats twice per orbit. How strong it is depends on the size of the stars, and the eclipses tell the size.

| Light of the third star | Both radii together (share of the distance) | Expected wave (mmag) |
|---|---|---|
| none | 0.313 | 4.3 |
| 20% | 0.295 | 2.9 |
| 40% | 0.274 | 1.8 |
| 50% | 0.261 | 1.3 |
| 60% | 0.247 | 0.9 |

The wave in TESS is only 0.92 mmag (mean of eight sectors). So the pair looks far too calm. Light from another star, which does not take part in the wave, explains this. It also makes the true eclipses deeper than they look, and so the stars smaller. Together this needs 47 to 62% extra light. The star's neighbours on the sky give less than 1%.

**The history of the depths says the same.** I fitted a steady swing of the orbit to all depths from 1896 to 2026. The wave was not used here.

| Model | Chi-square | Light of the third star | Cycle (years) |
|---|---|---|---|
| Third star's light free | 9.0 | 35 to 49% | 133 to 142 |
| No light of a third star | 57.7 | 0 | 111 to 124 |

Without the extra light, a swing that fits today's fast return begins its eclipses only around 1908. But the plates show them already in 1896 to 1904.

**What comes next.** The orbit now tips by about 1.1 degrees per year. The table gives the mean depth of both eclipses, in magnitudes (95% range). Eclipse 1 is about 15% deeper than the mean.

| Date | With third light | Without |
|---|---|---|
| early 2027 | 0.044 to 0.053 | 0.042 to 0.053 |
| 2030 | 0.10 to 0.14 | 0.10 to 0.13 |
| 2035 | 0.23 to 0.32 | 0.19 to 0.28 |

So the forecast up to 2030 hardly depends on the model. In the better model the eclipses then last until about 2085.

**The third star is close.** Such a fast swing needs a heavy third star on a short orbit. But a close third star also shifts the eclipse times. The 27 good eclipse times of 2026 lie on a straight line (chi-square 19 for 24 degrees of freedom). I drew 12,000 possible third stars and computed the motion of all three stars for each one that can drive the swing. Those that keep the times straight, with 1 to 6 suns, have periods of 128 to 284 days (95%). The angle between the two orbits is then 29 to 76 degrees. No star with a period above 360 days and less than 12 suns can do it (orbits with eccentricity up to 0.6 tried). So the slow curve in Gaia's positions, which needs years, must come from another body, as the entry suspected.

## Controls

- **Known pairs.** I measured the wave in seven well-studied pairs with the same formula: AR Aur, chi2 Hya, IQ Per, V624 Her, HD 23642, EE Peg and WW Aur. They show 0.63 to 1.18 of the expected wave. AY Muscae would show 0.21 without a third star. WW Aur has stars of the same relative size and shows 4.4 mmag. RX Her and V451 Oph were left out because their only TESS sector was unusable.
- **Made-up histories.** In five histories made without a third star's light, the fit gives 18 to 39% with a wide range, always reaching down to 3% or less. In five made with it, the lower limit is 21 to 37% in four cases and 5% in one. In the real data it is 35%. So this test alone is good but not certain.
- **Parts left out.** Without the plates of 1936 to 1942, or without those after 1942, the result stays the same. **Without the plates before 1924 it does not:** then the light of the third star is open (3 to 62%) and the cycle is 108 to 124 years.
- **Plate scale.** Letting all plate depths be wrong by a common 15% changes nothing (30 to 51%).
- **Gaia velocities.** The 24 velocities seem to follow a 110-day orbit. But 27% of shuffled sets do as well, so this is chance.

## Limits

- The third star is not seen directly. Its light follows from two indirect tests.
- The two tests give 47 to 62% and 35 to 49%. They overlap only in part. I would say 40 to 60%.
- **A hint in Gaia's positions needs care.** They show a wave of 0.05 mas with 178 days, inside the range above. Only 0.3% of shuffled sets do as well between 130 and 350 days. But 178 days is close to half a year, and waves at 63, 46 and 31 days are nearly as strong. That smells of the scanning pattern. I do not count it.
- A wobble above 0.08 mas would have been seen in 9 of 10 cases. About two thirds of the allowed third stars should wobble more. The rest hide because their share of light is close to their share of mass.
- A tilt above 39 degrees would slowly stretch the pair's orbit, which is round today. Tilts of 29 to 39 degrees are therefore more natural. The model also assumes a steady swing.
- The model has round stars of equal size. Radii that differ by 30% change the expected wave by up to a quarter.

## Next steps

- One good spectrum should show the lines of the third star between those of the pair. It should move by some tens of km/s within months. Ten spectra over one season would give its orbit.
- Measure an eclipse in early 2027 and one in 2030. Mean depths of 0.05 and 0.12 mag are expected.
- Older plates from before 1900 would fix the length of the cycle.
