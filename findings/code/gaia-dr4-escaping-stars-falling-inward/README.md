# Do the 161 "escaping" Gaia DR4 stars move like escaping stars?

    python3 reproduce.py    # about one minute; needs numpy, scipy, galpy
    python3 figure.py       # needs matplotlib

## Data

- `published_161.csv`: columns from the table in the source files of arXiv:2612.25759 (Fu et al. 2026). `parallax_corrected` has the DR4 parallax bias removed by the authors. `vGC50` and `Punb` are theirs.
- `parent_1.csv`, `parent_2.csv`: Gaia DR4 stars from all 84,325,724 with a radial velocity, with a line-of-sight speed above 300 km/s in the Galactic frame, or a nominal total speed above 430 km/s, and
  `ruwe < 1.4`, `rv_nb_transits >= 10`, `rv_expected_sig_to_noise > 5`, `rv_single_outlier_probability < 0.4`, `|radial_velocity| < 500`, `teff` between 3500 and 7500 K or missing, `|b| > 5` deg, and (`parallax` - `tentative_parallax_bias`) > 5 `parallax_error`.
  The limits on the outlier probability and velocity are where the paper's visual check of the spectra ended up.
- `sigma.csv`: G and parallax error for 9,000 random DR4 stars with velocities.

## Model choices

- Sun: 8.178 kpc from the centre, 20.8 pc above the plane, moving at (11.1, 248.5, 8.0) km/s. Our speeds are 3 km/s (median) below the paper's.
- Errors of the 161 stars: 1.2 times the catalogue error plus 0.01 mas in quadrature, as in the paper.
- Escape speed: MWPotential2014 of galpy, as in the paper, and McMillan (2017) as a check.
- Escapers from the centre start at 850 to 1200 km/s, those from the disc at 350 to 900 km/s relative to a rotating disc. Four more disc runs use a compact disc, a wide disc, slower kicks (300 to 600 km/s) and launches in the last 30 million years only. Stars leave at a steady rate over 60 million years, only unbound ones are kept, and they are weighted to the published stars' distances from the centre.
- The line-of-sight share of escapers is 57 to 62% in these runs. The limit uses 50%, the value for random directions.
- Bound halo: density falling as r^-2.7 (steeper beyond 25 kpc), giants down to the turn-off, two velocity ellipsoids, cut by (1 - v^2/v_esc^2)^k so that no star is unbound. The model is matched in distance and brightness to the real stars with line-of-sight speeds above 300 km/s, a cut that needs no distance. Eight versions vary the velocities, k and the size of the errors. The number of false escapers changes by about 20% from run to run with a different random seed.
