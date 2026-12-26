# DECISION (written 2026-12-25 05:36:39 UTC, before any neutron-star mass or radius was fitted)

What I had looked at by then: xcal.log (cameras against each other with a flexible spline spectrum x absorption) and circ.log (circles against each other, same method).
No carbatm / nsx fit to data had been made. (Models had only been tabulated.)

## What the camera test showed (star, 20" circle, ratio to full-frame pn)
- 0.8-1.0 keV: MOS1 0.72 +- 0.08, MOS2 0.77 +- 0.08, i.e. pn has 25-30% more counts than MOS; same sign in 0311792001 (0.95, 0.78 +- 0.07) and 0830400101 (0.96, 0.89 +- 0.03);
  not a pure area error, since the unabsorbed 0654650301 gives 0.97, 0.85 +- 0.05. pn 2014 small window is another 25% above full-frame pn there, pn 50" circle 18% above 20".
  Below 1 keV the counts of an absorbed star are mostly photons registered at too low an energy. -> not used.
- 1.0-5 keV: MOS1/pn 0.99, 0.99, 1.05, 1.04, 1.07, 1.07; MOS2/pn 0.94, 0.99, 0.98, 1.04, 1.00, 1.05 : a 5-8% tilt. Comparison stars: same size of differences (0.92-1.02), not the same shape.
- 5-8 keV: MOS1/pn 1.34 +- 0.12, MOS2/pn 1.22 +- 0.10, background dominated -> not used.
- Chandra CC / pn 1.07, 1.06, 1.11, 1.23, 1.20, 1.29: 7% up at 1 keV and 20-29% up above 2 keV. Not reconcilable with any of the three XMM cameras; no comparison star to check it. -> not in the main fit.
- pn small window 2014 / pn full frame 0.99, 0.92 +- 0.016, 0.98, 1.04, 1.045 +- 0.015, 1.00: shape differs by 10% between 1.3 and 3 keV. -> variant only.
- Circles agree within 1-3% from 1 to 3.5 keV once blur, dust and neighbour are put in.

## Main fit
- Data: 0405680201 (pn, MOS1, MOS2), 0694030101 (pn, MOS1, MOS2), 0722090101 (pn, MOS2), 20" circle (tag r20): no neighbour light, least background. 8 spectra.
- Energy range: 1.0-5.0 keV, the same in every camera.
- Binning: at least 30 counts and at least 1/3 of the energy resolution per bin.
- Model: absorption TBabs (abundances wilm, cross sections as in TBabs) x dust scattering (xscat, MRN) x carbatm, whole surface (norm = (10 kpc/D)^2), one temperature, same star in all observations.
- Dust: layout "three sheets" (Xpos .92/.78/.30, strengths .16/.23/.52), circle radius 20"; halo light falling in the background region also taken out.
  Overall strength is a free parameter with a split-normal prior: peak 0.90, -0.10 / +0.15 (so 0.7 to 1.2 is the 2-sigma range); not tied to the absorption.
- Priors: flat in M 0.6-2.8 Suns, R 6-20 km, with R > 2.9 GM/c^2 and log g inside the carbatm table (13.7-14.9); flat in T 1.0-3.6 MK; flat in NH 0.5-4e22; D = 2.50 +- 0.12 kpc (normal).
- Statistic: normal likelihood on background-subtracted counts with the variance from the MODEL (not from the data) plus the background variance, including the ln(det C) term, and calibration errors as extra covariance (marginalised exactly, linear):
  per camera: overall level 4%; smooth wiggles at knots 1.0 (6%), 1.25, 1.6, 2.1, 2.8, 3.7, 5.0 keV (3% each); energy-scale shift 5 eV; background level 4% per spectrum;
  common to all three cameras: level 5%, tilt 4% per factor e in energy.
- Sampler: emcee.
- MAIN RESULT = median, central 68% and 95% ranges of M and R of this fit at D = 2.50 +- 0.12 kpc; P(M<1.0), P(M<1.17) from the same chain (they depend on the lower edge 0.6 Suns of the prior).
- Goodness of fit: r^T C^-1 r at the best point against (bins - 4), and the plain chi-square without calibration errors.

## Variants planned
circles r40 and a (neighbour's apec kT 0.6, norm 1.45e-4 x 0.75 / 0.9 inside, NH 2.5e22), ESA spectra; pn, MOS1, MOS2, Chandra alone; 0.5-8 keV in all cameras (and 1.0-8); dust strength fixed 0.7, 1.2; even dust; two sheets;
nsx carbon; 2014 pn small window; everything together with Chandra; D 1.8, 2.0, 3.2 kpc (same 4.8% relative error); no calibration errors; fixed 1.4 Suns, 12 km star.

(05:44 UTC, numerical only: atmosphere table refined to steps of 0.05 Suns and 0.25 km; the choices above are unchanged.)
