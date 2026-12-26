---
id: gaia-dr4-substellar-orbits-velocity-test
name: KOI-7151 + 169 Gaia DR4 brown dwarf companions
batch_count: 170
short_description: Star velocities confirm 170 hidden Gaia companions, but most short-period planet candidates are not there
claim: >-
  For a dark companion, a Gaia astrometric orbit fixes the whole velocity curve of the star. Testing 6,585 Gaia DR4
  astrometric orbits of companions below 80 Jupiter masses against Gaia's own single-visit velocities and SDSS APOGEE confirms 183
  companions below 80 Jupiter masses around dwarf stars, 170 of them with no earlier velocity confirmation found, and
  refutes 236 orbits (150 of dwarfs, 86 of giants) whose star does not move as claimed. In Gaia's exoplanet candidate list, 87% (76 to 92%) of the
  testable orbits of 300 to 1,000 days are real, against 0% (below 7%) under 30 days and 11% (7 to 20%) at 30 to 100
  days. A pile-up of orbits at 1,600 to 1,900 days is about half false.
claim_type: confirmation
kind: substellar companions
uat:
  - Brown dwarfs
  - Astrometric binary stars
  - Radial velocity
  - Exoplanet catalogs
moving: false
discoverer: "Wentao Li (@VictorLiwentao)"
discovered_date: "2026-12-24"
viewer: figure
images:
  cutout: null
  survey: auto
  fov_arcsec: 60
  figure: findings/assets/gaia-dr4-substellar-orbits-velocity-test/real_and_false.webp
  figure_caption: >-
    Two stars from Gaia's planet candidate list. Left, KOI-7151: 18 APOGEE visits follow the orbit of a companion of
    28 Jupiter masses. Right, HD 76151: Gaia claims 35 Jupiter masses every 1.6 days, which would swing the star by
    5.7 km/s, but 50 HARPS nights stay constant to 0.006 km/s.
coords:
  ra_deg: 284.3105
  dec_deg: 45.7698
  epoch_mjd: null
identifiers:
  - Gaia DR4 2107203009456314496
  - Gaia-ASOI-03026
  - KOI-7151
  - HD 222451
  - Gaia-ASOI-02324
  - HD 22584
  - Gaia-ASOI-00910
  - BD-08 5676
  - Gaia-ASOI-00922
  - HD 4054
  - HD 58038 B
  - HD 89832 A
  - Gaia DR4 4904638526438763648
summary_rows:
  - label: confirmed
    value: 183 companions below 80 Jupiter masses
    dim: "13 already published; about 7% of passes could be chance"
  - label: refuted
    value: 236 orbits
    dim: "129 with periods under 100 d; 22 in Gaia's planet candidate list"
  - label: real share, 300 to 1,000 d
    value: 87%
    dim: "76 to 92%; Gaia planet candidate list, 100 stars tested"
  - label: real share, under 30 d
    value: 0%
    dim: "below 7%; Gaia planet candidate list, 26 stars tested"
  - label: lowest confirmed mass
    value: 19.1 ± 0.8 Jupiter masses
    dim: "HD 222451, G = 6.2, 44 pc, 805 d"
  - label: refit from raw positions
    value: all 8 lead orbits recovered
    dim: "period search from scratch, no starting value from Gaia's orbit"
  - label: independent check
    value: 9 of 9 verdicts agree
    dim: "HARPS and Keck/HIRES velocities"
viewer_data: {}
reproduce:
  command: python3 findings/code/gaia-dr4-substellar-orbits-velocity-test/velocity_test.py
  files:
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/velocity_test.py
      label: Velocity test for the lead stars; add --shares for the real share by period
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/position_fit.py
      label: Orbits of the lead stars fitted from scratch to Gaia's raw positions
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/lead_positions.csv
      label: Raw positions of the lead stars, one per transit
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/lead_fits.csv
      label: Full fits to raw positions and velocities together
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/confirmed.csv
      label: The 183 confirmed companions
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/refuted.csv
      label: The 236 refuted orbits
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/lead_orbits.csv
      label: Gaia orbits and correlations of the lead stars
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/lead_velocities.csv
      label: Velocities of the lead stars
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/harps_hires_check.csv
      label: Check against HARPS and Keck/HIRES
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/all_orbits_1.csv
      label: Test result of every orbit, shorter periods
    - path: findings/code/gaia-dr4-substellar-orbits-velocity-test/all_orbits_2.csv
      label: Test result of every orbit, longer periods
  repo: null
  data_inputs: >-
    Gaia DR4 nss_two_body_orbit, nss_masses, gaia_exoplanet_candidates, RvsEpochParametersSingle and EPOCH_ASTROMETRY; SDSS DR20 APOGEE
    visit velocities (MADGICS and the standard pipeline); HARPS velocities, VizieR J/A+A/683/A125; Keck/HIRES
    velocities, VizieR J/AJ/153/208
credit:
  observed_by: "ESA Gaia (DPAC), SDSS-IV and SDSS-V APOGEE, ESO HARPS, Keck/HIRES (LCES)"
  measured_by: "Wentao Li, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, with Claude Opus 5.6 (Anthropic). The astrometric orbits and the candidate list are by the Gaia Collaboration."
data:
  survey: Gaia, SDSS APOGEE, HARPS, Keck/HIRES
  release: Gaia DR4 (December 2026), SDSS DR20
  usage_rules: Public data. Cite the Gaia, SDSS, HARPS and HIRES papers when reusing.
known_check:
  date: "2026-12-24"
  sources:
    - "Gaia DR4 exoplanet candidate catalogue, arXiv:2612.15775, and brown dwarf paper, arXiv:2612.06171 (full text searched for every source ID)"
    - "Follow-up of Gaia companions: arXiv:2609.08590, 2606.29001, 2512.04606, 2410.05654, 2310.02758, 2612.37897 (full text searched)"
    - "NASA Exoplanet Archive, by position"
    - "SIMBAD South African mirror, by position (entries found for 120 of the 183 stars; some queries failed)"
    - "OpenAlex full text and Zenodo, by source ID for all 183 stars, and OpenAlex by name for 98"
    - "In all 45 papers on Gaia companions and orbits (LaTeX source searched for every source ID and name)"
    - "Skydex: all 2,397 entries, by source ID; lead stars also by name"
  result: >-
    Thirteen of the 183 were already confirmed: LP 341-28, HD 5433, HD 203771, LHS 1610 (Wolf 227), TYC 3456-251-1,
    StKM 1-1494, WT 766, L 386-14, L 83-26, TIC 155947147, Gaia-15, NLTT 43564 (G 225-72) and LSPM J1604+4009; confirmed.csv
    gives the reference for each. HD 156312 B and L 194-115 were listed before as brown dwarf candidates from Gaia DR3 alone.
    SIMBAD already lists 13 as spectroscopic binaries without a companion mass. Related tests: a census of 425 Gaia brown
    dwarf candidates with archival velocities (github.com/CraigVG/gaia-dr4-bd-archival-rv; 11 confirmed, 1 refuted, none of
    them in our lists); 12,228 binaries with evolved stars checked against APOGEE (arXiv:2612.33854); spectra of planet candidates to find
    twin stars (arXiv:2612.37897), which show HD 222451 as a single star; Skydex entry
    gaia-dr4-bdasoi-00278-00101-refuted; and Zenodo 25101163, which refutes four other planet candidates. We found no velocity test of
    the whole list. ADS full text was not searched.
reported_to: "not yet"
---

## Plain-language summary
Gaia finds hidden companions by watching stars wobble on the sky, and its new catalogue lists thousands that could be planets or brown dwarfs. We checked whether the stars also move toward and away from us as those wobbles demand: 183 do, while most of the listed planet candidates that would circle in under 100 days are not there.

## Introduction
Gaia DR4 gives orbits for thousands of companions too light to be ordinary stars, but only a small number have been checked with velocities. A wobble on the sky fixes the star's velocity curve except for its sign, so existing velocities can test each orbit with no new observations.

## Methods
We fitted each star's velocities with a zero point per telescope plus A times the curve predicted by Gaia, averaging over the published orbit uncertainties. A = 1 means the star moves as claimed and A = 0 means it does not. A star is confirmed when A is within 2 sigma of 1, above 4 sigma, and at least 3,000 times likelier than no motion, and when it still passes with any single visit removed. It is refuted when A is below 0.5 and more than 4 sigma below 1.

As a control, the same velocities were fitted with orbits borrowed from other stars. Two similar stars blended together can imitate a dark companion, so we also required that the spectral lines do not widen in step with the orbit.

For the lead stars we then went back to Gaia's raw positions. We searched for the period from scratch and fitted positions and velocities together.

![Share of real orbits by period, and the pile-up near 1,750 days](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-substellar-orbits-velocity-test/periods.webp)

## Results
The nine lightest confirmed companions have 19 to 36 Jupiter masses. Eight have no earlier confirmation that we found. The ninth, LP 341-28, is a check: our refit gives 26.4 ± 0.9 Jupiter masses and 664.5 ± 0.8 days, and the published values are 25.6 ± 0.6 and 665.3 ± 0.7 (arXiv:2609.08590).

| Star | Companion mass (Jupiter masses) | Period (days) | Eccentricity | A |
|---|---|---|---|---|
| HD 222451 | 19.1 ± 0.8 | 805 ± 4 | 0.21 ± 0.05 | 1.14 ± 0.20 |
| KOI-7151 | 28.3 ± 1.5 | 1,234 ± 14 | 0.42 ± 0.05 | 1.16 ± 0.12 |
| HD 22584 | 29.4 ± 1.3 | 559.3 ± 0.9 | 0.43 ± 0.03 | 1.25 ± 0.28 |
| BD-08 5676 | 29.1 ± 1.1 | 527 ± 2 | 0.35 ± 0.03 | 1.01 ± 0.24 |
| HD 4054 | 30.8 ± 2.2 | 1,426 ± 29 | 0.59 ± 0.07 | 1.35 ± 0.24 |
| HD 58038 B | 32.8 ± 1.7 | 3,600 to 7,300 | 0.81 ± 0.04 | 0.83 ± 0.10 |
| Gaia DR4 4904638526438763648 | 34.3 ± 2.9 | 98.4 ± 0.2 | 0.47 ± 0.09 | 1.29 ± 0.31 |
| HD 89832 A | 35.5 ± 1.4 | 1,958 ± 114 | 0.57 ± 0.02 | 0.84 ± 0.16 |

Masses, periods and eccentricities come from raw positions and velocities together, assume a dark companion, and include 5% uncertainty in the star's mass. A comes from the velocity test against Gaia's published orbit.

![Sky orbits of the eight lead stars from Gaia's raw positions](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-substellar-orbits-velocity-test/sky_orbits.webp)

![Velocity curves of the eight lead stars](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-substellar-orbits-velocity-test/eight_stars.webp)

- **Short periods are often false.** Among all orbits below 80 Jupiter masses around dwarf stars, 26% are real under 30 days, 58% at 30 to 100 days, and 91 to 94% at 100 to 1,000 days.
- **There is a pile-up near 1,750 days.** The catalogue holds about three times more orbits per day of period at 1,600 to 1,900 days than at 1,000 to 1,500 days. In that range only 47% (44 to 50%) of the dwarf stars and 21% (19 to 24%) of the giants move as claimed.
- **Other telescopes agree.** For nine stars with a verdict, HARPS or Keck/HIRES velocities also exist: seven refuted stars do not follow the claimed orbit and two confirmed ones do. Two of the refuted are Gaia planet candidates, HD 76151 (Gaia-ASOI-06876) and HIP 24284 (Gaia-ASOI-06645).
- **Published work agrees.** Thirteen of the 183 already had a published confirmation. None of the twin stars that three recent follow-up papers unmasked (arXiv:2609.08590, 2611.41859, 2612.37897) is among our 183.
- **Raw positions tell the same story.** Adding an orbit cuts the misfit (chi-squared) of HD 22584 from 7,390 to 65 for 76 transits. For the refuted HD 76151 it falls only from 56 to 42, and 41 other periods fit better than the claimed one.
- **Gaia and APOGEE agree with each other.** For the 14 stars where Gaia and APOGEE velocities each detect the motion on their own, the direction matches in all 14.

![Line widening separates twin stars from dark companions](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/gaia-dr4-substellar-orbits-velocity-test/twins.webp)

## Discussion
- **Chance passes.** The borrowed orbits pass about 18 times where the true ones pass 260 times, before the later cuts, so a few of the 183 are probably wrong. The lead stars are safest where several velocity sets agree; HD 222451 rotates fast enough to broaden its lines (24 km/s).
- **KOI-7151 has a crowded history.** Kepler saw 5.6-day eclipses there and SIMBAD calls it an eclipsing binary. Its velocities show no such short-period motion, and a fainter star lies 2.1 arcseconds away, so the eclipses may belong to that star. We have not shown this.
- **The shares apply to orbits that velocities can test.** These are the heavier companions and brighter stars. The real share of lighter planet candidates may differ.
- **Two planet-mass candidates came close.** Gaia-ASOI-00707 (12.8 ± 1.0 Jupiter masses) and Gaia-ASOI-00589 (8.8 ± 0.7) follow their predicted curves and their orbits also come back from the raw positions. Their velocities reach only 3.4 and 3.2 sigma, so they miss our threshold and are not counted.
- **HD 89832 A has a bright neighbour.** A star 1.1 magnitudes fainter lies 3.1 arcseconds away and may leak light into some measurements, so this is the least secure of the eight.
- **HD 58038 B has not completed an orbit.** Gaia watched it for 5.3 years, so its period is loose, but its mass changes little.
- **What was not done.** Only the lead stars were refitted from raw positions, and rotation periods were not checked. A few precise spectra over one orbit of each lead star would settle its mass.
