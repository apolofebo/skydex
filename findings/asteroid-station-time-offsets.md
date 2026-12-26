---
id: asteroid-station-time-offsets
name: Time offsets of 135 asteroid-tracking stations, with dates
short_description: Many observatories report asteroid times about half a second early, partly because fractions of seconds are cut off
claim: >-
  Solving 19,767 close asteroid flybys together gives dated time offsets for the stations that observed them. At 135
  station codes the reported times were off by more than 0.25 s in at least one period since 1995, nearly always too
  early. Two separately written programs both show each of these offsets. For 35 codes, data from the past year alone still
  show it. One cause can be measured: time stamps sent without fractions of a second are 0.44 ± 0.07 s earlier than stamps
  with fractions from the same stations, as expected if the fractions are cut off and not rounded.
claim_type: measurement
kind: asteroid astrometry, timing offsets
uat:
  - Near-Earth objects
  - Astrometry
  - Close encounters
  - Asteroids
moving: false
discoverer: "Wentao Li (@VictorLiwentao), Samir Mohammad (@eidolon3), Mithil Salunkhe (@mithils3)"
discovered_date: "2026-12-25"
viewer: figure
images:
  cutout: null
  figure: findings/assets/asteroid-station-time-offsets/clocks.svg
  figure_caption: "The 50 busiest stations of the table, 1998 to 2026. 12 o'clock is on time and each hour mark is one second."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers: []
summary_rows:
  - label: station codes off at some time
    value: "135"
    dim: "by more than 0.25 s and 5 standard errors in both programs, repeated in two halves of the asteroids"
  - label: periods early / late
    value: "182 / 9"
    dim: "median of all 487 measured periods −0.42 s"
  - label: past year alone
    value: "35 codes still off"
    dim: "they sent 23% of the year's flyby positions"
  - label: whole seconds minus fractions
    value: "−0.44 ± 0.07 s"
    dim: "same 23 stations; −0.5 s if the fraction is cut off, 0 if it is rounded"
  - label: against satellite-checked stations
    value: "80 of 80 agree"
    dim: "same sign for every testable period; stations called on time average 0.00 ± 0.01 s"
  - label: error on new flybys
    value: "0.66 to 0.34 s"
    dim: "typical error of a station night at 0.5 to 2 arcsec/s, before and after correction"
  - label: zero point
    value: "± 0.04 s"
    dim: "from 567 flybys tracked by radar"
viewer_data: {}
reproduce:
  command: python3 findings/code/asteroid-station-time-offsets/reproduce.py
  files:
    - path: findings/code/asteroid-station-time-offsets/results/station_offsets.csv
      label: The table, dated offsets by station code, and what each offset applies to
    - path: findings/code/asteroid-station-time-offsets/README.md
      label: How to read and use the table, method, and how to run everything from the raw data
    - path: findings/code/asteroid-station-time-offsets/reproduce.py
      label: Prints the numbers of this entry from the tables
    - path: findings/code/asteroid-station-time-offsets/results/station_history.csv
      label: Half-year means of the same stations
    - path: findings/code/asteroid-station-time-offsets/results/all_periods.csv
      label: Every period of every station from both programs, without codes
    - path: findings/code/asteroid-station-time-offsets/results/satellites.csv
      label: Direct comparison with four stations checked on navigation satellites
    - path: findings/code/asteroid-station-time-offsets/results/whole_seconds_pairs.csv
      label: The 23 stations that have sent whole seconds and fractions
    - path: findings/code/asteroid-station-time-offsets/solve_offsets.py
      label: First program, all stations together, with dates of change
    - path: findings/code/asteroid-station-time-offsets/second_solve.py
      label: Second program, joint solution (orbits in second_fit.py and second_motion.py)
    - path: findings/code/asteroid-station-time-offsets/evidence.py
      label: Rules for calling a station off
    - path: findings/code/asteroid-station-time-offsets/whole_seconds.py
      label: Whole seconds against fractions
    - path: findings/code/asteroid-station-time-offsets/checks.py
      label: Planted offsets, flybys left out, satellites, stations' own notes, impacts, campaigns, JPL orbits, radar and other checks
  repo: null
  data_inputs: >-
    Minor Planet Center observations API (all near-Earth asteroids, read on 25 December 2026); JPL close approaches,
    orbits, DE440 and radar astrometry; star catalogue corrections of Eggl et al. 2020
credit:
  observed_by: "The observers who send astrometry to the IAU Minor Planet Center, and the radar teams at Goldstone and Arecibo"
  measured_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic)"
  found_by: "Wentao Li, Samir Mohammad, Mithil Salunkhe, with Claude Opus 5.6 (Anthropic). That times are early on average, and that cut-off seconds can be a reason, was first reported by Farnocchia et al. 2022"
data:
  survey: IAU Minor Planet Center, JPL Solar System Dynamics
  release: Observations served on 25 December 2026
  usage_rules: Public data. Acknowledge the Minor Planet Center and JPL when reusing.
known_check:
  date: "2026-12-25"
  sources:
    - "Farnocchia et al. 2022, PSJ 3, 156 and Farnocchia et al. 2023, PSJ 4, 203: timing campaigns of the International Asteroid Warning Network on 2019 XS and 2005 LW3, with causes of early times"
    - "arXiv:2612.23675 (2025 FA22): mostly early times again, and a call for a check over many objects"
    - "Minor Planet Circulars since 2000 (for example 40735 and 81565): dated time corrections for single surveys"
    - "Vereš et al. 2017, Icarus 296, 139 (weights of observations) and Eggl et al. 2020, Icarus 339, 113596 (star catalogue corrections)"
    - "Seaman & Gibbs 2018, arXiv:1807.01370: shutter timing in hardware at the Catalina Sky Survey"
    - "birtwhistle.org.uk/MethodsCheckTiming.htm: a station's own tests on navigation satellites"
    - "Impacts timed by meteor cameras: 2022 WJ1 (arXiv:2411.14595), 2023 CX1 (arXiv:2509.12362), 2024 BX1 (arXiv:2403.00634)"
    - "ESA workshop on timing, October 2025 (ESA-S2P-EC-RP-0004), and web, arXiv and OpenAlex searches"
    - "Skydex findings and hunts (nothing on station time offsets)"
  result: "Early times and their possible causes were known from single campaigns, and the Minor Planet Center has printed corrections for single surveys. We found no public table of dated offsets that covers the whole network, and no measurement of the cut-off fractions across it."
reported_to: "not yet"
---

## Plain-language summary
When an asteroid races past Earth, a time stamp that is half a second off puts it kilometres from where it really was. We solved almost 20,000 flybys together and found 135 observing stations whose reported times were off by more than a quarter of a second for some time, nearly always too early. One cause can be measured: the fractions of a second are cut off.

## Introduction
Warnings about incoming asteroids rest on positions and times sent in by hundreds of telescopes. Timing campaigns on two asteroids showed that the times are early on average, but we found no public table for the whole network that says which stations are off, by how much and since when.

## Methods
We fitted an orbit to every approach within 0.1 au since 1995 (1.24 million public positions from 1,378 stations), then solved all orbits, station offsets and dates of change together, with 567 radar-tracked flybys setting the zero. A second program, written separately, measured the same periods from its own orbits. A station counts as off only if at least eight asteroids show it, both programs find more than 0.25 s (95% confidence) at more than five standard errors, two halves of the asteroids agree, and a time offset fits better than a fixed shift on the sky. We tightened these rules after an independent check of our first version. Of 67 detectable offsets that we planted, 64 came back.

## Results

![Asteroid 2025 JA as 30 stations placed it, as reported and corrected](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/asteroid-station-time-offsets/flyby.svg)

- **How many:** 191 dated periods are off, 182 of them early. At 67 stations the offset was above 1 s at some time. Data from the past year alone still show an offset at 35 stations, which sent 23% of that year's flyby positions.
- **Checked against stations with tested times:** four stations are known to test their times on navigation satellites. On the same asteroids within six hours, all 80 periods that can be compared have the sign we found.
- **A telescope's own note:** in November 2022 the Lowell Discovery Telescope (G37) reported that it had added 2.06 s to its times. We find −2.08 ± 0.18 s for 2015 to 2018.
- **Cut-off seconds:** at 23 stations that have sent both kinds of time stamps, whole seconds are 0.44 ± 0.07 s earlier than stamps with fractions. Cutting the fraction off gives 0.5 s, rounding gives 0. In 2026, 68 of 164 stations sent whole seconds only, but just 12% of the positions. This cannot explain all early times. The campaign paper of 2022 names slow shutters as the most common cause.
- **It helps:** on flybys left out of the solution, the typical error of the listed stations falls from 0.66 to 0.34 s.

![Whole seconds against fractions](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/asteroid-station-time-offsets/cause.webp)

| Survey (code) | Reported minus true time, in the archived data |
|---|---|
| Mt. Lemmon (G96) | −1.0 s from 2005, −1.8 s from May 2010, −0.46 ± 0.07 s from November 2011, 0.00 ± 0.05 s since June 2016 |
| Pan-STARRS 1 (F51) | −0.46 ± 0.06 s until September 2022, −0.04 ± 0.07 s since |
| Pan-STARRS 2 (F52) | −0.50 ± 0.07 s until June 2022, −0.01 ± 0.07 s since |
| Catalina (703) | −0.7 s until 2013, except +4.6 ± 0.5 s from September 2008 to March 2009; −0.08 ± 0.05 s since December 2013 |
| LINEAR (704) | +6.1 ± 0.6 s until September 1999, then +0.07 ± 0.10 s until 2005 |
| Spacewatch (691) | −0.67 ± 0.10 s on average, smaller in recent years |

The dates fit what is published: the Catalina Sky Survey, which runs Mt. Lemmon, shows shutter times taken in hardware from 31 May 2016, and the campaigns saw Pan-STARRS 2 at −0.5 s in 2021 and at zero in November 2022.

![Eight stations through the years](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/asteroid-station-time-offsets/histories.webp)

![Four tests](https://raw.githubusercontent.com/macrogrants/skydex/main/findings/assets/asteroid-station-time-offsets/tests.webp)

## Discussion
An offset is not proof of a wrong clock or of a mistake: a slow shutter, the software or a conversion acts the same way. Until about 2020 the usual step of a time stamp was 0.86 s, and 90 of the 191 offsets are no larger. Some codes are shared by many groups, so the table says which programme, rental company or kind of report an offset belongs to. The Minor Planet Center has itself changed some archived times, so an offset describes the archive and not always what a station first sent. The zero is good to about 0.04 s, while JPL's own orbits give offsets 0.10 s less negative. Our corrections hardly improve orbits that radar can check. A station can test its value in one night by imaging navigation satellites, and sending the fraction of the second would win back up to half a second at stations that now drop it. No observatory has been contacted. AI-assisted analysis, not peer reviewed.
