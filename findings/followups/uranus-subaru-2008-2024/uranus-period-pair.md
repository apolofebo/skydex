---
parent: uranus-subaru-2008-2024
id: uranus-period-pair
title: Similar orbital periods for Uranus’s moon S/2023 U 1 and candidate moon u24112b
kind: follow-up
author: Wentao Li (@VictorLiwentao)
date: '2026-12-25'
summary: Both fitted orbits take about 681 days. In a simulation that neglects their mutual gravity, their mean periods differ by 2.57 hours. One gains a full turn on the other in about 11,800 years.
images:
  cutout: findings/followups/uranus-subaru-2008-2024/assets/uranus-period-pair/phase.webp
  cutout_label: Subaru response maps from two different fields and dates, each with its own scale and contrast. The dial tracks the simulated change in relative mean
    longitude from 2008. The maps stay fixed.
  figure: findings/followups/uranus-subaru-2008-2024/assets/uranus-period-pair/drift.webp
  figure_caption: Relative drift in the model with negligible satellite masses. The amber points mark the first full turn in each direction from the reference date.
    The horizontal labels give thousands of years from 2008.
  crosshair: false
evidence:
- label: Mean longitude periods
  value: 680.959 and 680.853 days in the forward run
- label: With two provisional CFHT positions
  value: 2.52 hours difference
- label: 20,000 years in each direction
  value: 607° forward and 605° backward in magnitude
- label: Largest trial masses
  value: The backward model no longer completes a full turn
reproduce:
  command: python3 -B findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/replay.py
  data_inputs: Bundled orbit fits and measurements from James Mifflin. Python with NumPy and pandas, plus a C++17 compiler. See README for full regeneration.
  files:
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/GM.csv
    label: Planetary gravitational parameters in au and days
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/README.md
    label: Sources, units, integration, model assumptions and regeneration
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/basis.csv
    label: Two candidate fits, U1 state and local uncertainty directions
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/dyn.cpp
    label: Runge Kutta integrator with optional mutual and quadrupole forces
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/ensemble.py
    label: Integrate nominal and displaced trajectories, reduce the output
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/extra.csv
    label: Periods and angular spans with 2004 CFHT positions
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/extra.py
    label: Repeat the calculation with tentative 2004 observations
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/geom.py
    label: Subaru and CFHT station geometry from public DE440s states
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/heavy.csv
    label: Half-day check for the highest assumed masses
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/jac.py
    label: Estimate and propagate local orbital uncertainties
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/mass.csv
    label: Equal-mass sensitivity including times to first full turn
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/masses.py
    label: Vary assumed masses and time step
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/moon.py
    label: Short-arc propagation and light-time corrected residuals
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/obscodes.txt
    label: MPC coordinates for T09 and T14
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/planets.csv
    label: Starting planetary masses and state vectors
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/plates.py
    label: Render the motion dial, response maps and drift chart
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/quad.csv
    label: Changes with a trial quadrupole
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/quad.py
    label: Test departures from a central point mass
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/replay.py
    label: Check periods, short integration, perturbations and control runs
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run.py
    label: Compile the integration code and calculate retrograde longitudes
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_-0.5.csv
    label: Periods and mean elements with a 0.5 day step, backward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_-0.5_series.csv
    label: Relative longitude with a 0.5 day step, backward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_-1.csv
    label: Periods and mean elements with a 1.0 day step, backward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_-2.csv
    label: Periods and mean elements with a 2.0 day step, backward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_0.5.csv
    label: Periods and mean elements with a 0.5 day step, forward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_0.5_series.csv
    label: Relative longitude with a 0.5 day step, forward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_1.csv
    label: Periods and mean elements with a 1.0 day step, forward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/run_2.csv
    label: Periods and mean elements with a 2.0 day step, forward
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/sources/astrometry.csv
    label: Twelve candidate positions from the parent study
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/sources/catalog.csv
    label: Published orbit for the R3 linkage
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/sources/response_grids.csv
    label: Subaru moving and reversed filter responses for the candidate
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/start.py
    label: Load candidate and U1 states at their own epochs
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/u1/orbit.json
    label: James Mifflin’s 20-position fit and covariance for S/2023 U 1
  - path: findings/followups/uranus-subaru-2008-2024/code/uranus-period-pair/u1/stack_grids.csv
    label: Three measured Subaru stack maps for S/2023 U 1
---

## How close is the match?

James Mifflin linked six 2008 positions of R3 to four 2024 positions of u24112b. His period of about 681 days caught my eye because [S/2023 U 1](https://skydex.org/s2023-u1-subaru-2008), discovered by Scott S. Sheppard, takes nearly the same time to circle Uranus. Both fitted orbits run backwards relative to Uranus’s orbit around the Sun.

I brought Mifflin’s two solutions to the same instant in September 2008. Their instantaneous Keplerian periods were 681.119 and 680.227 days. Planetary perturbations change those values over time. To test whether the two objects would keep pace, I followed the two fitted orbits for 20,000 years in each direction under the gravity of the giant planets and the Sun with the inner planets folded into it.

## A slow drift

I counted turns of the retrograde mean longitude, the ascending node minus the argument of periapsis minus the mean anomaly. This includes the slow rotation of each orbit. In the forward calculation the effective periods differ by **2.57 hours**. The time-averaged semimajor axes differ by about 876 km out of nearly eight million km. That describes the sizes of the orbits. The objects can be very far apart in space.

In the model that ignores their mutual attraction, the relative longitude gains 360° in about 11,800 years. Going back in time gives a full turn in about 11,900 years. These orbits can have nearly equal periods without staying at a fixed relative longitude.

## What changes the answer?

Including two tentative 2004 CFHT positions gives a gap of 2.52 hours. Perturbing both fits along their local uncertainty directions gives a formal sensitivity of 0.83 hours without those positions and 0.28 hours with them. Those numbers assume the identifications are right and ignore correlated errors in the candidate positions.

Halving the integration step from one day to half a day changes the forward gap by less than a minute. Two trial corrections for the shape of Uranus and the influence of its inner moons also leave a gap above 2.5 hours.

Mutual gravity matters more. Assigning each object a mass of 10¹⁵ or 10¹⁶ kg still gives a full turn each way. At 10¹⁷ kg each, the backward integration never reaches a full turn during the test and ends only 52° from its starting angle. The masses are hypothetical. The result leaves open whether a different allowed orbit or mass could keep the pair in a 1:1 resonance.

## What remains uncertain?

I chose the comparison after seeing the published periods. I have no population estimate for how often such a match occurs. Another season of astrometry for u24112b would help establish the linkage before drawing conclusions about the pair’s history. This analysis confirms neither a new moon nor a shared origin. Searches for u24112b on arXiv, OpenAlex and Zenodo found no additional records on 25 December 2026. Other names may exist.

The measurements and response maps are from James Mifflin’s two Skydex studies. Credit to the Subaru Telescope, NAOJ, SMOKA, STARS, CADC, CFHT, the Minor Planet Center, D. Jewitt, R. Stevenson, S. S. Sheppard and collaborators. The candidate response map from 2007 illustrates the signal and contributes no positions to this fit.

Follow-up by Wentao Li (@VictorLiwentao), with AI assistance from GPT-6.3 Astra (OpenAI).

## Corrections

2026-12-26 — Identified the candidate and known moon and distinguished the orbital periods from the simulated drift time.
