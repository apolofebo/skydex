# Second round, fixed 25 December 2026, 11:06 UTC, before any of these tests was run
State before: 1.42 Suns (68% 1.14-1.60) at 2.5 kpc with corrected dust and no light below 1 keV; 0.71 with the 2022 set-up. Open: distance, dust, soft X-ray calibration.

## Test 1. XMM's grating spectrometer (RGS) as umpire for the soft light
RGS has never been used for this star (as far as we found). It spreads light by wavelength, so the detector's energy response cannot move hard photons to soft energies.
Data: 0722190201 (Feb 2014, 128 ks, star in the centre, simultaneous with pn) and 0673930101 (Mar 2012, 24 ks).
Quantity: S = counts seen / counts predicted in 0.9-1.15 keV, after one free level fixed at 1.35-1.9 keV, for two smooth models: P fitted to pn over its full range and M fitted to MOS over its full range.
- If S against M is 1 within 2 sigma and P is more than 3 sigma off: the pn soft light is not from the star. And the other way round: then the light is real, our cut is wrong, and the mass goes down again. Between: undecided. All three will be reported.
- Control: the same pipeline on a bright source of similar absorption must give RGS/MOS equal within 10%.

## Test 2. Distance from the remnant's own absorption, spot by spot
The remnant shines in plain synchrotron light, so its soft X-ray absorption can be mapped. For each trial distance D, compare the map with the dust in front of D from stars with Gaia DR4 distances. The true D is where the match in shape stops getting better and where one gas-to-dust ratio fits all spots.
- Calls 1.8 or 2.5 kpc excluded only if worse by more than 3 sigma, with errors tested on simulated maps. If simulations cannot tell 1.8 from 2.5 kpc, that is the result.

## Test 3. Why does pn see more?
Split pn events of the same star into singles and doubles, detector regions, and years; compare with a redistribution origin (excess scales with light at 1.5-3 keV) and a gain origin (excess follows the slope of the spectrum).

## Test 4. One mass with everything free
Free together: mass, radius, temperature, absorption, distance, place and amount of dust, grain size, camera errors. X-ray images and spectra in one likelihood. Two atmosphere models. Distance prior three ways: flat 1.4-4 kpc, tied to the massive neighbour (2.50 +0.14 -0.12), tied to the cloud of Liu et al. 2026 (1.81 +0.18 -0.14).
Reported whatever it is: median, 68% and 95%, P(<1.0), P(<1.17), and the same for an ordinary radius prior. No cut is chosen after seeing masses.

# Results of round 2 (12:00 UTC) and what follows
1 undecided. 2 D > 2.0 kpc (95%). 3 pn response lacks a wing (14% of 1.49 keV photons, about -75 eV). 4 mass 1.12 (0.66-1.93, 95%) with all free, follows the distance.
Fixed before the next fits: final mass = test 4 repeated with (a) pn responses with the wing, extra errors as the camera_test report gives them, (b) distance likelihood of test 2 (weakest main version, CO-guided with own N_H) multiplied into the flat 1.4-4 kpc prior,
(c) the same with the neighbour's distance. Same energy range 1-5 keV, same data. Both atmospheres.
