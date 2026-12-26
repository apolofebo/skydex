# Plan, written before any mass fit (2026-12-25 03:01 UTC)

Question: does the neutron star in HESS J1731-347 stay as light as 0.77 Suns when (a) Gaia DR4's distance to its
neighbour star replaces the EDR3 one and (b) the long 2014 XMM-Newton observation, left out of the 2022 paper, is used?

Known before this plan: the neighbour's DR4 distance (0.3993 +/- 0.0171 mas after the official offset), that it is an O star,
that Alford & Halpern (2023) found the 2014 spectrum hard to fit with a uniform carbon atmosphere. No mass fit has been run.

## Set A, reproduction (must pass before anything else counts)
- Spectra: 0405680201 pn, MOS1, MOS2; 0694030101 pn, MOS1, MOS2; 0722090101 pn, MOS2 (MOS1's chip with the source is dead).
- Source circle 50", MOS background annulus 90-200", pn background circle 90" beside the source at the same RAWY.
- pn 0.4-10 keV, MOS 0.2-10 keV, at least one count per bin, W statistic.
- TBabs (wilm) x xscat (MRN, position 0.88, same column, radius 50") x carbatm, whole surface emitting,
  norm tied to a parallax with prior 0.410 +/- 0.040 mas. Flat priors on mass, radius, temperature.
- Pass: median mass within 0.77 (+0.20 -0.17), radius within 10.4 (+0.86 -0.78) km. Suzaku is left out; if A fails, add it.

## Set B: the same spectra with the prior 0.399 +/- 0.020 mas (DR4 error 0.0171 plus 0.010 for the offset's own uncertainty).

## Set C: the 2014 pn small-window spectrum alone (circle 37.5"), prior as in B. Set D: everything together.

## What will be reported whatever comes out
1. Mass and radius for A, B, C, D, and the probability of a mass below 1.0 and below 1.17 Suns.
2. Whether a single-temperature carbon atmosphere fits: chi-square on bins of at least 25 counts, without and with a 2%
   systematic error, and by simulation for the main sets. "Does not fit" means p < 0.01 even with the 2% error.
3. Mass against assumed distance, 1.5 to 4.5 kpc, and the smallest distance at which 1.17 Suns lies inside the 68% and 95% range.
4. Whether A (2007-2013) and C (2014) agree on mass at the same distance, at better than 2 sigma.
5. Rivals fitted to the same spectra: two blackbodies; carbon atmosphere with a hot spot on a 1.4 Sun, 12 km star; the independent
   carbon atmosphere nsx (Ho & Heinke 2009) in place of carbatm.
6. Sensitivity: background position, 40" circle, halo off, free cross-calibration, pn only, MOS only, each year alone.

Changes after this point go to DEVIATIONS.md with the reason.
