#!/usr/bin/env python3
"""Every mass quoted for PM J08503-5848, from the 73 Gaia visits in visits.csv (which weigh.py makes from the raw data).

python3 check.py        needs numpy only, runs in seconds
"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
V = list(csv.DictReader(open(os.path.join(HERE, 'visits.csv'))))
col = lambda k: np.array([float(r[k]) for r in V])
t, psi, pf, pe, pn = col('year') - 2017.5, np.radians(col('scan_angle_deg')), col('parallax_factor'), col('parallax_east'), col('parallax_north')
gaia, clean, err, err_gaia = col('position_gaia_mas'), col('position_corrected_mas'), col('error_mas'), col('error_gaia_mas')
s, c = np.sin(psi), np.cos(psi)

# Gaia DR4, epoch 2017.5: ra, dec (deg), motion east, north (mas/yr), parallax (mas)
DWARF = (132.5848360529244, -58.799493459154405, -418.6115, 458.7913, 42.8840)
STAR = (132.5845314821561, -58.799706643008214, -5.7376, 1.0556, 0.4191)
K = 8.1440      # theta_E^2 [mas^2] = K * mass [Suns] * parallax difference [mas]
cosd = np.cos(np.radians(STAR[1]))
east = (STAR[0] - DWARF[0]) * 3.6e6 * cosd + (STAR[2] - DWARF[2]) * t + (STAR[4] - DWARF[4]) * pe
north = (STAR[1] - DWARF[1]) * 3.6e6 + (STAR[3] - DWARF[3]) * t + (STAR[4] - DWARF[4]) * pn
bend = K * (DWARF[4] - STAR[4]) * (east * s + north * c) / (east**2 + north**2)        # shift along the scan for one Sun
path = np.array([s, c, s * t, c * t, pf])                                               # place, motion and parallax of the star


def fit(w, e, use, extra=()):
    """least squares; returns the last parameters (mass first), their errors and chi2"""
    A = np.vstack([path, *extra]).T[use] / e[use, None]
    C = np.linalg.inv(A.T @ A)
    p = C @ (A.T @ (w / e)[use])
    r = (w / e)[use] - A @ p
    return p[5:], np.sqrt(np.diag(C))[5:], r @ r


def mass(label, w, e, use):
    """adds noise until chi2 per degree of freedom is 1, and drops visits beyond 4.5 sigma"""
    use = use.copy()
    while True:
        x = 0.
        for x in np.arange(0, 1, .002):
            m, em, chi2 = fit(w, np.hypot(e, x), use, [bend])
            if chi2 <= use.sum() - 6:
                break
        E = np.hypot(e, x)
        A = np.vstack([path, bend]).T / E[:, None]
        r = abs(w / E - A @ np.linalg.lstsq(A[use], (w / E)[use], rcond=None)[0]) * use
        if r.max() < 4.5:
            break
        use[r.argmax()] = False
    print(f'{label:52s} {m[0]:5.2f} +- {em[0]:.2f} Suns   {use.sum()} visits')


every, quiet, two = np.ones(len(t), bool), abs(clean - gaia) < .05, col('gaia_fitted_two_stars') == 1
print(f'closest: {np.hypot(east, north).min():.0f} mas')
mass("white dwarf's light removed (final value)", clean, err, every)
mass("Gaia's positions as published", gaia, err_gaia, every)
mass('visits corrected by less than 0.05 mas', clean, err, quiet)
mass('  the same visits as published', gaia, err_gaia, quiet)
mass('telescope 1', clean, err, col('telescope') == 1)
mass('telescope 2', clean, err, col('telescope') == 2)
mass('without the visits where Gaia fitted two stars', clean, err, ~two)
for i in range(8):
    a, b = np.quantile(t, [i / 8, (i + 1) / 8])
    mass(f'without {a + 2017.5:.2f} to {b + 2017.5:.2f}', clean, err, ~((t >= a) & (t <= b)))

m, e, chi = fit(gaia, err, every, [bend, gaia - clean])
print(f'\nmass and strength of the light pull fitted together: {m[0]:.2f} +- {e[0]:.2f} Suns, {m[1]:.2f} +- {e[1]:.2f} of the computed pull')
print(f'chi2, straight motion only                {fit(clean, err, every)[2]:.1f}')
print(f'chi2, straight motion and bent light      {fit(clean, err, every, [bend])[2]:.1f}   (1 more number)')
print(f'chi2, curved motion, no bent light        {fit(clean, err, every, [s * t * t, c * t * t])[2]:.1f}   (2 more numbers)')
m, e, chi = fit(clean, err, every, [bend, s * t * t, c * t * t])
print(f'chi2, curved motion and bent light        {chi:.1f}   mass {m[0]:.2f} +- {e[0]:.2f}')

# shuffle test: what is left after the straight motion is dealt out again at random
Q = np.linalg.qr((path / err).T)[0]
y, g = clean / err, bend / err
y, g = y - Q @ (Q.T @ y), g - Q @ (Q.T @ g)
z, rng = g @ y / np.sqrt(g @ g), np.random.default_rng(1)
fake = np.array([g @ (rng.permutation(y) * rng.choice([-1, 1], len(y))) for _ in range(10000)]) / np.sqrt(g @ g)
print(f'\nsignal {z:.1f} sigma; strongest of 10,000 shuffled copies {abs(fake).max():.1f}')
