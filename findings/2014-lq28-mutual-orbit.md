---
id: 2014-lq28-mutual-orbit
name: "Orbit pinned down for 2014 LQ28: one body around the other in 454 days"
short_description: "Orbit pinned down for 2014 LQ28: one body around the other in 454 days"
claim: "The two components of the trans-Neptunian binary (671468) 2014 LQ28, discovered by Sheppard and Thirouin (CBET 4483), orbit each other in 454.0 ± 0.4 days with a semi-major axis of 19,680 ± 370 km and an eccentricity of 0.480 ± 0.005, which gives a system mass of (2.93 ± 0.17) × 10^18 kg."
claim_type: mutual orbit
kind: trans-neptunian-object
uat:
  - Trans-Neptunian objects
  - Classical Kuiper belt objects
moving: true
discoverer: "Gioele Cerati (@gioelecerati)"
discovered_date: "2026-12-24"
viewer: figure
identifiers:
  - "(671468) 2014 LQ28"
images:
  fov_arcsec: 3.4
  scale_label: "3.4″ fields, north up, east left. Sums of 2 exposures each."
  figure: findings/assets/2014-lq28-mutual-orbit/orbit.webp
  figure_caption: "Position of one body relative to the other (black dot). Left: the images of 2014 to 2017 and the orbit they give. Right: the same orbit as seen in 2025, with the places predicted for the two Gemini nights before I opened the images. On seven of the thirteen dates I cannot tell which body is the brighter one, and the points are drawn on the side of the orbit. The weak CFHT night of 2015 is not drawn."
  cutouts:
    - src: findings/assets/2014-lq28-mutual-orbit/subaru_2014-09-17.webp
      label: "Subaru HSC i · 2014-09-17 · 0.61″ apart"
      crosshair: [0.5, 0.5]
    - src: findings/assets/2014-lq28-mutual-orbit/gemini_2025-06-30.webp
      label: "Gemini North GMOS r · 2025-06-30 · 0.85″ apart"
      crosshair: [0.5, 0.5]
summary_rows:
  - label: period
    value: "454.0 ± 0.4 days"
    dim: "13 dates, 2014 to 2025"
  - label: mutual orbit
    value: "a 19,680 ± 370 km, e 0.480 ± 0.005"
    dim: "from 10,200 to 29,100 km apart"
  - label: system mass
    value: "(2.93 ± 0.17) × 10¹⁸ kg"
    dim: "no density: the size has not been measured"
  - label: test
    value: "2025 predicted from 2014 to 2017"
    dim: "two Gemini nights, both within 0.03″"
  - label: discovery of the companion
    value: "S. S. Sheppard and A. Thirouin, CBET 4483"
    dim: "Magellan, 2016 September 28"
credit:
  observed_by: "Subaru Hyper Suprime-Cam: HSC-SSP (PDR3) and the Hyper Suprime-Cam Legacy Archive (HSCLA2020). Gemini North GMOS: programme GN-2025A-Q-234, PI Wesley Fraser. CFHT MegaCam, CADC archive. Magellan position: S. S. Sheppard and A. Thirouin, from W. Grundy's page on this binary"
  measured_by: "Gioele Cerati (Subaru, Gemini and CFHT)"
  found_by: "The companion was discovered by S. S. Sheppard and A. Thirouin (CBET 4483). Bernardinelli et al. (2023) published the first mutual orbit, from DECam images. K Ly and Sam Deen pointed me to wide pairs without a good orbit. Mine is only this orbit."
data:
  survey: "Subaru HSC, Gemini North GMOS, CFHT MegaCam"
  release: "Public archives: HSC-SSP PDR3, HSCLA2020, CADC (Gemini and CFHT)"
  usage_rules: "Public archival data. Based in part on data collected at the Subaru Telescope and retrieved from the HSC data archive system, operated by the Subaru Telescope and the Astronomy Data Center at NAOJ; on observations obtained at the international Gemini Observatory; and on observations obtained with MegaPrime/MegaCam at the Canada-France-Hawaii Telescope. Star positions from Gaia DR3, neighbour checks with the Legacy Surveys DR10, distances from JPL Horizons."
known_check:
  date: "2026-12-25"
  sources:
    - "CBET 4483 (2018 February 4): discovery of the companion, two Magellan positions."
    - "Bernardinelli et al. 2023, arXiv:2304.03017: mutual orbit from DECam, 1470 (+390, -230) days."
    - "Johnston's archive (page of 2024 April 5): lists the 2023 orbit."
    - "arXiv, web search and Skydex: no later orbit found."
  result: "One published orbit, with a period about three times longer. The team of the 2025 Gemini programme, which was aimed at this object, may have an orbit in preparation."
reproduce:
  command: null
  files: []
  repo: null
  data_inputs: "HSC visits 6084 and 6108 (HSCLA2020); 85678, 86138, 118890, 121034, 124590, 124620, 128444, 130060, 130318 and 130340 (PDR3); Gemini exposures N20250630S0232 to S0238 and N20250801S0083 to S0089; CFHT MegaCam exposures 1832252 to 1832254 (CADC); Magellan position of 2016 September 28 from W. Grundy's page"
reported_to: null
---

## Plain-language summary
2014 LQ28 is a pair of small icy bodies beyond Neptune, a little under 20,000 km apart on average. The second body was found in 2016 by Scott Sheppard and Audrey Thirouin. In archive images from the Subaru telescope the two can be told apart on nine nights, and from those I worked out how they move: one full turn takes 454 days. Two nights from the Gemini North telescope, eight years later, show the pair where this orbit said it would be. The motion also gives the mass of the two together, about 1/25,000 of the mass of the Moon.

## Introduction
2014 LQ28 is a cold classical object, on a nearly circular and nearly flat orbit 43.7 au from the Sun. Sheppard and Thirouin (CBET 4483) found the companion in Magellan images of 2016 September 28, 0.86 arcsec away and about 0.4 mag fainter. Bernardinelli et al. (2023) measured the pair in DECam images of the Dark Energy Survey and gave a first orbit with large errors: 1470 (+390, -230) days and 32,900 (+7,100, -3,500) km.

The mutual orbit is the direct way to weigh bodies this far away, and a wide pair like this one is easy to break. How many of them survive says something about what the Kuiper belt went through.

## Methods
On each night I fitted two copies of the star profile measured on the same detector, with the same separation in all exposures of that night. Artificial pairs added to the same images gave the errors and told me how close a pair can be before it looks like one body. I left out the nights with a catalogued star or galaxy too close to the object.

I wrote the rules before opening the images. For the orbit I tried periods from 30 to 6,000 days and included the changing direction from which we see the pair. The difference in brightness changes from night to night, so I left every angle free by 180 degrees and tried all the combinations.

I fitted the orbit first on the Subaru nights and the Magellan position alone, and wrote down where the two bodies had to be on the CFHT and Gemini dates. Only then did I open those images.

## Results
| date (UT) | telescope | separation | position angle |
|---|---|---|---|
| 2014-09-17 | Subaru, i | 0.612 ± 0.003″ | 110.8 ± 0.3° |
| 2015-09-10 | CFHT, weak | 0.981 ± 0.093″ | 120.6 ± 2.3° |
| 2016-09-06 | Subaru, g | 0.768 ± 0.017″ | 132.1 ± 1.7° |
| 2016-09-07 | Subaru, r2 | 0.789 ± 0.007″ | 312.9 ± 0.7° |
| 2016-09-28 | Magellan (Sheppard and Thirouin) | 0.869″ | 129.8° |
| 2017-06-26 | Subaru, g | 0.423 ± 0.048″ | 291.8 ± 6.7° |
| 2017-07-18 | Subaru, z | 0.334 ± 0.033″ | 277.0 ± 6.6° |
| 2017-07-30 | Subaru, r2 | 0.250 ± 0.010″ | 256.7 ± 2.6° |
| 2017-08-27 | Subaru, g | 0.227 ± 0.031″ | 10.7 ± 8.5° |
| 2017-09-17 | Subaru, i2 | 0.330 ± 0.004″ | 162.8 ± 1.3° |
| 2017-09-18 | Subaru, i2 | 0.328 ± 0.004″ | 165.8 ± 1.4° |
| 2025-06-30 | Gemini North | 0.850 ± 0.005″ | 135.5 ± 0.4° |
| 2025-08-01 | Gemini North | 0.936 ± 0.015″ | 128.8 ± 1.0° |

The angle goes from the brighter to the fainter body of that night, north through east. On six dates it is clear which one is brighter, and those six agree with the orbit. In the fit I added 0.005 arcsec to the Subaru errors and took 0.010 arcsec for the Magellan position.

**Orbit.** All thirteen dates fit one orbit, chi-square 8.8 for 19 degrees of freedom. The errors are 1 sigma and come from the measurement errors only.

| element (ecliptic J2000) | value |
|---|---|
| period | 454.0 ± 0.4 days |
| semi-major axis | 19,680 ± 370 km |
| eccentricity | 0.480 ± 0.005 |
| inclination | 53.9 ± 0.7° |
| ascending node | 156.1 ± 0.8° |
| argument of pericentre | 75.0 ± 3.6° |
| mean anomaly at MJD 58210.859, time at the object | 238.7 ± 3.8° |
| system mass | (2.93 ± 0.17) × 10¹⁸ kg |

The next best period, 507 days, has a chi-square of 233, and the mirror orbit 239. Leaving out any one date moves the period by less than half a day.

**Test.** The 2014 to 2017 dates alone give 453 ± 3 days. With errors twice as large, a period of 982 days and the mirror orbit would also have been possible. The two Gemini nights, more than six turns later, decide between them.

| date | measured | predicted, 453 days | predicted, 982 days |
|---|---|---|---|
| 2025-06-30 | 0.850″ at 135.5° | 0.868 ± 0.049″ at 134 ± 5° | 0.76″ at 96° |
| 2025-08-01 | 0.936″ at 128.8° | 0.936 ± 0.026″ at 128 ± 4° | 0.61″ at 83° |

**Weak points.**
- On 2017 August 16 the orbit wants the two bodies 0.21 arcsec apart, and that image does not separate them. It is a mild disagreement, between 1.3 and 2 sigma. On two other nights of that August the two bodies are too close for those images.
- In the CFHT images of 2015 the stars are trailed in nearly the same direction as the pair, so that night is not a confirmation. Without it the period is the same.
- On 2016 September 7 the other body looks slightly brighter, one day after a difference of 0.4 mag the other way round. One of the two may vary as it rotates.
- The discovery circular gives position angle 144° for 2016 September 28; I used the more detailed position on W. Grundy's page, 129.8°, which agrees with the Subaru images of three weeks before. Without Magellan the period is still 454.0 days.
- I did not use the second Magellan position, 0.36 arcsec at 333° on 2017 October 18, because its error is not published. The orbit gives 0.52 arcsec at 325° on that day. W. Grundy's page has the same position under 2016 October 18, where the orbit would not fit it; I follow the date of the circular.

## Discussion
My dates need a period of 454.0 ± 0.4 days and allow none between 1,100 and 2,200 days. The longer period of Bernardinelli et al. came from images taken in the same months of each year, so it is probably a yearly alias of this one. I have not tested this on their measurements. With the shorter period the pair is closer and about twice as heavy as in their solution; the two masses differ by a little more than 2 of their sigma.

I give no density, because nobody has measured the size of the two bodies. With an absolute magnitude of 6.1 this mass would mean about 0.6 g/cm³ if they reflect 12 % of the light, and about 1.4 g/cm³ if they reflect 20 %.

The pair will be easiest to separate from mid-November to the end of December 2027, with 0.8 arcsec seeing on a 4-metre telescope. The hardest test of the orbit is in July and August, when the two are close and the angle turns by more than one degree a day. At 0h UT:

| 2027 | separation | position angle |
|---|---|---|
| July 24 | 0.36″ | 239° |
| August 23 | 0.39″ | 201° |
| September 22 | 0.49″ | 173° |
| October 22 | 0.63″ | 156° |
| November 21 | 0.75″ | 145° |
| December 21 | 0.84″ | 137° |

The angles are free by 180 degrees, because either body can look brighter. The orbit is a plain ellipse; I have not looked for the small deviations that would come from the shape of the bodies or from a third one.

The search, the measurements and the checks were run with AI agents (Claude and Gemini) under my direction.
