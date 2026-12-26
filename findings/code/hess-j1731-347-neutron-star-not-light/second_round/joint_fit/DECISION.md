# DECISION, written 2026-12-25 12:00:55 UTC, before any mass of these runs
Not blind: I have read the masses of the earlier rounds (1.42, 0.71, 1.12). Follows PLAN2.md (last block).
Everything not named here is as in global/DECISION.md (14 free numbers, priors, images / 3.5, 20" circles, 8 spectra of 2007-2013, 1-5 keV, camera errors with one free inflation).

## MAIN NUMBER
Median, 68%, 95% of the mass: repaired pn responses (camera_test/rmf_wing/*_r20_wing.rmf, old arf) with extra pn errors, distance prior = flat 1.4-4 kpc x likelihood of absorption_map's weakest main version (CO-guided, DECaPS stars, own N_H = route B, shape only; lnL_D.txt), equal mixture of carbatm and nsx.
Each atmosphere is also given alone. Reported whatever it is; also P(<1.0), P(<1.17).
## Extra pn errors (camera_test, "Advice")
One free factor per band for all full-frame pn data together (own set for 2014): 17.5% at 0.7-0.95, 10% at 0.95-1.2, 5% at 1.2-1.5 keV; below 0.7 keV 20% (mine). They are NOT multiplied by the inflation number (so the fit cannot shrink them) and come on top of the usual camera errors.
## Runs (carbatm and nsx each)
a main. b same, distance 2.50 +0.14 -0.12. 
c published recipe: 50" circle, 0.4-8 keV, one sheet x = 0.88 with scattering column = N_H (xscat table), counting errors only, parallax 0.41 +- 0.04 mas, no images; (c0) old pn responses, (c1) repaired pn responses, nothing else changed = the number asked for, (c2) c1 + extra pn errors,
  (c3, c4, c5) = c0, c1, c2 with the image-based dust layout (images in the likelihood) instead of the sheet, distance prior the same parallax.
d a + 2014 pn (repaired, extra errors), 1.5-5 keV and 1-5 keV. e a with radius 12.2 +- 0.8 km.
## Numbers that do not depend on prior edges
Penalised profile likelihood for a and b: lowest -2 ln P at each fixed mass, everything else free (nuisance priors and distance term kept as constraints; flat edges only as bounds). 68% = rise of 1.0, 95% = 3.84. Ratio L(0.77)/L(1.4). carbatm has no table below 0.6 Suns, so its curve starts at 0.6.
Coverage: at least 8 fakes each of 0.77 Suns/10.4 km and 1.4 Suns/12 km at 2.5 kpc (made with global's recipe plus the extra pn errors; neighbour's distance drawn anew for b; absorption_map likelihood kept). If the 68% range holds the truth in clearly fewer than 68%, I widen the quoted limit by the rise that does cover and say so.
A ratio is called "favours" only if it exceeds 8 to 1, "excludes" above 90 to 1.
## Forecast
Noise-free fakes (0.77 and 1.4 Suns at 2.5 kpc), half width of the 68% range of the mass: today; distance +-5%; + Chandra 200 ks (CY29 aim-point response, 2" circle, own calibration errors of the usual size); + XMM on axis 200 ks without calibration errors; both; each with and without the 5% distance.
## Attempts to break it
Other seed and start; other star curves for the dust (Gaia XP 6', DECaPS 12'); 1.2-5 keV and 0.7-5 keV.
Nothing here is changed after seeing masses; repairs are noted below with time.

## Notes
- (12:02 UTC, before any mass) Atmosphere tables extended to 0.30-0.55 Suns from the 0.60 plane (same surface gravity, energies moved by the redshift ratio, area R^2): checked by making the 0.70 plane from the 0.60 plane: nsx rms 0.0002, carbatm typically 0.001-0.004 in ln flux at 1-5 keV. So both profile curves can start at 0.5. The posterior runs a, b, d, e keep the 0.6 floor; the published recipe (c) uses a floor of 0.3, as the 2022 set-up had none at 0.6.
- (12:02) For 0.7-5 keV the camera wiggles get one more knot: 10% at 0.75 keV.
- (12:13, after the first masses of a, b, c) No choice changed. Bug repaired in the star-curve variant only (the image emulator must be trained with the curve its layouts were computed with).
- (12:13) Fakes use the same tables; the profile of each fake is taken on seven masses 0.5-1.9 plus the true one.
- (12:29, after seeing a-e, breaks and first fakes) Added for information: profiles of c0, c1, c5; profiles with more starts; a and b with the inflation fixed at 1 (a1, b1), because the fakes have inflation 1 and the star asks for 0.56; six fakes with errors x 0.56; forecast variants "perfect calibration of today's data", "Chandra with perfect calibration", "new XMM with today's calibration errors".
