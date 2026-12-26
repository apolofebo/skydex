---
id: red-supergiant-fadings-harvard-plates
name: "Strong fadings of 197 red supergiants on a century of Harvard plates"
short_description: "Harvard plates of 197 red supergiants show strong fadings only about once per 1,000 to 2,000 years"
claim: "Harvard plates of 197 Galactic red supergiants from 1889 to 1989 show 3 to 5 fadings of at least 0.7 mag in blue light that are not explained by an eclipse. Corrected for missed events of about 1 mag and 300 days, this is 0.06 to 0.09 per 100 years for each star, with a 95 % upper limit of 0.21."
claim_type: measurement
kind: rate of strong fadings in red supergiants
hunt: episodic-mass-ejections-massive-stars
uat:
  - Red supergiant stars
  - Stellar mass loss
  - Photographic photometry
moving: false
discoverer: "SputnikKaputtnik (@SputnikKaputtnik)"
discovered_date: "2026-12-25"
viewer: data-plot
coords:
  ra_deg: 307.21077
  dec_deg: 39.98176
  epoch_mjd: null
identifiers:
  - "RW Cyg"
  - "TZ Cas"
  - "V648 Cas"
  - "V397 Cen"
summary_rows:
  - label: Stars searched
    value: "197 red supergiants of the Milky Way"
    dim: "bolometric magnitude brighter than −5; plates from 1889 to 1989"
  - label: Fadings of at least 0.7 mag
    value: "5 in four stars"
    dim: "RW Cyg 1952, TZ Cas 1948, V648 Cas 1982, V397 Cen 1926 and 1938; without the eclipse candidate CD-61 3575"
  - label: Brightenings of at least 0.7 mag
    value: "none"
    dim: "same search with the sign reversed; three between 0.5 and 0.7 mag"
  - label: Artificial fadings found
    value: "31 % (1 mag, 300 days)"
    dim: "15 % to 43 % for other depths and lengths; gaps in the plates included"
  - label: Rate per 100 years and star
    value: "0.09 (0.03–0.21) for all five"
    dim: "0.06 (0.01–0.16) without V397 Cen, a known semiregular variable; ranges are 95 %"
  - label: False alarms
    value: "2 in 636 comparison stars"
    dim: "about 0.6 expected among the supergiants"
viewer_data:
  plot:
    mode: scatter
    title: "Fadings and brightenings of at least 0.5 mag"
    x_label: "Year"
    y_label: "Change in blue light (mag, fainter is down)"
    invert_y: true
    y_ref: 0
    series:
      - label: "Fadings: RW Cyg, TZ Cas, V648 Cas, HD 98817"
        points: [[1952.6, 1.16], [1948.7, 0.75], [1982.8, 0.79], [1910.4, 0.53]]
      - label: "V397 Cen, a semiregular variable"
        points: [[1926.5, 1.17], [1938.4, 1.12]]
      - label: "CD-61 3575, probably an eclipse"
        points: [[1931.4, 0.81], [1932.2, 0.91]]
      - label: "Brightenings: XX Per, IRC-20152, HD 85025"
        points: [[1903.1, -0.69], [1943.4, -0.69], [1908.4, -0.54]]
reproduce:
  command: "python findings/code/red-supergiant-fadings-harvard-plates/analyze.py"
  files:
    - path: findings/code/red-supergiant-fadings-harvard-plates/analyze.py
      label: "Recounts the fadings and recomputes the rates"
    - path: findings/code/red-supergiant-fadings-harvard-plates/stars.csv
      label: "The 197 supergiants with the fraction of artificial fadings found"
    - path: findings/code/red-supergiant-fadings-harvard-plates/brightness_60d_a.csv
      label: "60-day brightness of the supergiants, part 1"
    - path: findings/code/red-supergiant-fadings-harvard-plates/brightness_60d_b.csv
      label: "60-day brightness of the supergiants, part 2"
    - path: findings/code/red-supergiant-fadings-harvard-plates/comparison_stars.csv
      label: "Search result for 636 comparison stars"
  data_inputs: "DASCH DR7 light curves from the public StarGlass service (APASS calibration); star list from Messineo & Brown (2019), VizieR J/AJ/158/20"
credit:
  observed_by: "Harvard College Observatory (DASCH)"
  measured_by: "SputnikKaputtnik using Python with Anthropic Claude assistance"
  found_by: "SputnikKaputtnik"
data:
  survey: "DASCH"
  release: "DASCH DR7"
  usage_rules: "Public archive data; credit DASCH."
known_check:
  date: "2026-12-25"
  sources: ["ADS search", "arXiv", "VSX", "Skydex"]
  result: "All four stars with strong fadings are known variables in VSX. We found no published rate of strong fadings of red supergiants from photographic plates; the ADS result lists were read only in part. Sheridan (2022, AAS meeting abstract) studied periods of 21 red supergiants with old data that include Harvard plates. Rates for 2014-2025 exist on Skydex. SIMBAD and NED were not reachable."
reported_to: "not yet"
---

## Plain-language summary

Betelgeuse suddenly became much fainter in 2019–20. We searched photographic plates from a whole century for similar events in 197 other red supergiants. They are rare: on average, a single star shows such a strong fading only about once in 1,000 to 2,000 years. The number is uncertain, because we found only a few cases.

## Introduction

The Great Dimming of Betelgeuse was traced to a mass ejection from its surface ([Dupree et al. 2022](https://arxiv.org/abs/2208.01676)). How often red supergiants do this is poorly known. Earlier Skydex searches used data from about 2014 to 2025. Plates cover a much longer time.

## Methods

We took 313 luminous red supergiants from [Messineo & Brown (2019)](https://arxiv.org/abs/1905.03744) and read their light curves from the digitised Harvard plates ([DASCH](https://arxiv.org/abs/1211.1051)). For 197 stars there were enough good plates. We removed plates with quality warnings, subtracted the median of each plate series and averaged over 60 days.

A fading had to be at least 0.5 mag and 3.5 times the normal scatter of the star, and to rest on several plates and nights. We compared every case with neighbouring stars on the same plates. The same search with reversed sign gave the brightenings, and 636 comparison stars gave the false alarms. To see how many events we miss, we added artificial fadings to the real data at random times, 24 for each star and each type.

## Results

**Counts.** We found eight fadings in six stars. In all of them the neighbouring stars stayed normal. Two belong to one long event of [CD-61 3575](https://skydex.org/gaia-dr3-6055427493901807104-two-long-eclipses), probably an eclipse. Of the other six, five reach 0.7 mag. RW Cyg in 1952 is the safest case, with 1.16 mag seen by three telescopes.

**Pulsation.** Ordinary pulsation should make stars brighter as well as fainter. No brightening reached 0.7 mag. V397 Cen faded twice and is a known semiregular variable, so its events may still be pulsation.

**Rate.** We find 31 % of artificial fadings of 1 mag and 300 days, which equals about 5,400 star-years without gaps. This gives 0.09 fadings per 100 years and star for all five events, 0.06 without V397 Cen and 0.02 (below 0.10) for RW Cyg alone. The rates depend on the assumed event: they would be about twice as high for fadings of 0.8 mag and 150 days, and about 30 % lower for 1.5 mag and 500 days.

**False alarms.** Three comparison stars faded. EO Per is a known variable. In the other two the telescopes disagree, so we count them as errors. This suggests about 0.6 false alarms among the supergiants.

## Discussion

Strong fadings are rare. A search of 411 red supergiants in dwarf galaxies found [no event of about 1 mag](https://skydex.org/rsg-dwarf-irregulars-dimming-null) and a limit of 0.34 per 100 years. Our limit of 0.21 for similar events agrees with this, but it applies to blue light and to the Milky Way.

There are four limits. We measured brightness, not ejected mass. We chose which events to set aside after seeing them, so we give several counts. Most fadings appear in only one 60-day average, so their length is unknown. Stars with strong normal variation need deeper fadings to be noticed.
