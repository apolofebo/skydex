# Superflares on Sun-like stars: test plan

Written 2026-12-25 05:24 UTC. Target: Vasilyev et al. 2024 (Science, doi 10.1126/science.adl5441), "Sun-like stars produce superflares roughly once per century": 2,889 flares on 2,527 of 56,450 stars (their Data S1 and S2).

## Already looked at before this plan was written
- Pixel test of all 2,889 flares, the fading after the two bright readings, repeats per star, the change with time. These results are not blind. Thresholds were set on planted flares and placebo pairs, not on the published flares.

## Fixed before looking: hidden companions
**Flaring stars (F):** stars with at least one published flare that looks like the star: p >= 0.25 against 12 planted flares on the same star, and star shape fits better than one lit pixel per reading (file pf_star05).
**F3:** stars in F with three or more such flares.
**Comparison stars (C):** stars of the paper's own list without any published flare, 20 per flaring star, nearest in Gaia G, BP-RP and parallax (standardised), no reuse.
**Signs of a companion, each yes or no:**
1. Gaia DR4 RUWE above 1.4 (the paper already removed DR3 RUWE above 1.4)
2. listed in a Gaia DR4 non-single-star table (orbit, acceleration, velocity trend)
3. a second Gaia DR4 source within 2 arcsec
4. double image: ipd_frac_multi_peak of 10 or more, or more than one component in the DR4 environment table
5. velocity changes: DR4 velocity variability p-value below 0.001 (stars with a DR4 velocity time series)
6. infrared excess: G-Ks redder by more than 0.10 mag than stars of the same BP-RP
**Main number:** share of F with any of 1 to 6 against the share of C, Fisher exact test. Also each sign alone, and F3.

## Fixed before looking: how many real flares should come from red dwarf companions
- Same light-curve search on Kepler's own cool dwarfs (19,346 stars, list cool.txt). Each flare keeps its real light output in Kepler's band (star's Gaia distance and brightness).
- Each flare is put next to each Sun-like star (random draw): seen if both readings pass 5 sigma of that star's light curve.
- Companions: field binary statistics (Raghavan et al. 2010: 44% of Sun-like stars have a companion, flat mass ratio), those that the RUWE cut or Gaia's resolution would remove taken out as a range.
- Result: predicted number of companion flares against the number of real flares.

## Rate that is left
- Real flares counted in two independent ways: pixels only (planted flares and placebo pairs fix the leak in both directions) and light curve only (fading tail).
- Given for: all stars; 5500 to 6000 K with variability below 0.3%; the same with rotation 20 to 30 days. Same star-years as the paper. With and without the few stars that flare three or more times.

## What would prove the main claim wrong
- Planted flares failing the pixel test as often as the published ones.
- The events called false showing a fading tail.
- Chance pairs of cosmic-ray hits being far too rare to make the false events.
- An independent repeat with separate code giving a different share.
