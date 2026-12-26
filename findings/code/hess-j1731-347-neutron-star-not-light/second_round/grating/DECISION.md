# DECISION, RGS umpire test. Written 2026-12-25 11:23:58 UTC, before any star source spectrum was opened.
Seen until now: event-list background only (CCD9 and the strips more than 75" from the star), background spectra, responses, region sizes, and the control star J1708 (cross-dispersion profile, column layout). rgsproc has produced star spectra on disk; their COUNTS column has not been read (only BACKSCAL, AREASCAL, QUALITY).

## Facts that limit the test
- RGS1 has no first order at 0.90-1.17 keV: its CCD7 is dead (area 0.5 cm2). There it works only in 2nd order. RGS2 2nd order lacks 1.03-1.24 keV (CCD4 dead). The verdict rests mostly on RGS2 1st order.
- The other three XMM observations have the star 8.7-9.4' off axis, outside the RGS slit (cross-dispersion offsets over 2.5'): not usable.

## Models (absorbed 2 blackbodies + power law, dust halo of three sheets, 20" circles, 0.5-8 keV, fitted by scripts/fitPM; fitPM.py)
- P: pn 2014, C/dof 1539/1497. Own-camera S (pn 2014 counts/P, 0.9-1.15 over 1.35-1.9 keV) = 1.03 +- 0.03, so P does describe pn's soft light.
- M: five MOS spectra, C/dof 6132/7484. Own-camera S = 1.01 +- 0.04, so M does describe MOS.
- P/M = 1.47-1.49 in RGS counts at 0.9-1.15 keV after levelling at 1.35-1.9 keV.

## Extraction
- Main ("w70"): SAS 22.1 rgsproc, star at RA 263.01421 Dec -34.75461, cross-dispersion region 70% of the PSF on each side (strip 22-24" wide, i.e. half-width about 11.5"), order (PI) box 90%.
  Reason: chosen on background and the PSF of the control only; the standard 90% strip (87") would give 1.8 sigma of separation, this 2.5.
- Background, main: both strips on the CCD outside 98% of the PSF (about 75" to 144" on each side), scaled with BACKSCAL (0.19). The remnant is diffuse: with a flat surface brightness it is removed by this subtraction.
  Tests: north and south (here: the two sides) separately, SAS blank-field model background, wider strips (90% PSF, which contains 4 times more remnant), and remnant shape from the slit profile.
- Flares: CCD9 rate outside the source strip <= 0.2 counts/s in 100 s bins, in both RGS (best sqrt(time/background rate) at 0.9-1.15 keV). Good time 113.6 ks (2014), 23.6 ks (2012).
- Orders: 1 and 2 of both RGS, each its own data set. Spectra with less than 2 cm2 in the soft band (RGS1 1st order) are used for the level only.

## How the other light enters
- PA_PNT 89.0 (2014) and 90.4 deg (2012): cross-dispersion runs east-west, dispersion north-south. The neighbour is 17" east, 16" south: 17" across and 0.27' along the slit (0.037 A shift). It lies outside the 11.5" half strip, only its wings (about 0.3) enter.
  Neighbour (apec 0.6 keV, norm 1.45e-4, NH 2.5e22) is 1.4-1.9% of the star at 0.9-1.15 keV before that factor: left out of the main fit, added as a test.
- Dust glow: strip minus side strips holds 1.015 (1.0 keV) and 1.008 (1.6 keV) times the 20" circle's light: put into the prediction; four dust layouts agree within 0.4%.
- Light of the halo moved along the dispersion shifts by 0.138 A per arcmin: a smooth spectrum is not changed by this; ignored.

## Statistic
- Bands: soft 0.90-1.15 keV, level 1.35-1.90 keV (wavelength channels whose centre lies inside).
- Poisson likelihood of band totals, source and background region both Poisson (background level per spectrum profiled out). One free level per instrument and observation, one common S. Result S against M and S against P, 68% from delta lnL = 0.5, and sigma from the likelihood ratio to S=1.
- Secondary: (1) lnL(P) - lnL(M) with free levels; (2) the same over all channels 0.80-1.90 keV; (3) split bands 0.90-1.02 and 1.02-1.15; (4) 0.8-1.15 keV.

## Predicted counts in 0.9-1.15 keV (nominal levels) and expected separation
```
obs inst order | soft: area cm2, good fraction, background in strip, its variance, star M, star P | norm: the same six
0722190201 R1 1 0.49 0.02 0.67 0.15 0.10 0.25 22.08 0.96 87.31 23.39 499.82 460.54
0722190201 R1 2 13.83 0.92 59.48 11.74 18.58 24.74 9.81 0.82 88.13 18.77 207.67 190.71
0722190201 R2 1 34.72 0.97 50.10 9.04 44.00 59.30 19.09 0.94 72.67 11.72 426.11 392.49
0722190201 R2 2 8.89 0.58 44.25 9.60 4.76 8.14 11.26 0.96 86.29 15.65 257.13 237.03
0673930101 R1 1 0.48 0.02 0.00 0.00 0.02 0.05 21.39 0.96 16.52 4.02 100.23 92.36
0673930101 R1 2 14.67 0.94 17.16 3.59 4.26 5.63 9.82 0.83 17.53 3.70 43.31 39.77
0673930101 R2 1 35.49 0.97 11.19 2.02 9.31 12.56 19.71 0.96 15.23 2.53 91.20 84.03
0673930101 R2 2 8.99 0.58 7.40 1.66 0.99 1.69 11.45 0.97 16.64 3.05 54.23 49.99
```
both
   raw sum: S/M if P true 1.49 ; sigma(S)|M: soft 0.215 norm 0.028  weighted separation 2.49 sigma
R1
   raw sum: S/M if P true 1.45 ; sigma(S)|M: soft 0.469 norm 0.039  weighted separation 1.00 sigma
R2
   raw sum: S/M if P true 1.50 ; sigma(S)|M: soft 0.236 norm 0.039  weighted separation 2.28 sigma
R2 o1 + R1 o2
   raw sum: S/M if P true 1.46 ; sigma(S)|M: soft 0.204 norm 0.041  weighted separation 2.41 sigma
Total 2014+2012: M 82, P 112 star counts on about 190 background. **Expected distance between P and M: 2.5 sigma** (2014 alone 2.3, 2012 alone 1.05; RGS1 alone 1.0, RGS2 alone 2.3).
So this test cannot, on average, reach the 3 sigma of PLAN2; "undecided" is the most likely formal outcome. I report the likelihood ratio in any case.

## Verdict rule (from PLAN2.md)
S against M = 1 within 2 sigma AND P off by more than 3 sigma: soft light not from the star. The reverse: light is real. Otherwise undecided, with the leaning given by lnL(P)-lnL(M).

## Control
1RXS J170849.0-400910 (0830400101): same strip, same background, same bands; models fitted to MOS and to pn of the same day. Needs RGS/MOS = 1 within 10% for the RGS area and order-2 calibration to be trusted. Second control if time allows. Any deviation measured there is quoted, not applied to the main number.

## Variants fixed now
strip 60%, 80%, 90%; background side A / side B / wide exclusion; blank-field model; flare cut 0.1 and none; order 1 only, order 2 only; PI box 95%; R1 / R2; 2014 / 2012; neighbour added; both models of full-frame pn (Pf) as a third model. Simulation: 1000 fake data sets from M and from P through the same folding.
