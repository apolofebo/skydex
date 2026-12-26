"""How much does a star's own surface shift its light? Gravitational redshift plus convection, by the formula of Chae et al. 2026.

  python3 starlight.py    recompute the columns starlight_kms and star_* of pairs36.csv from the other columns

The study removed this shift from the 15 pairs with APOGEE or HARPS velocities. It left it in the 21 pairs measured with LCO or MAROON-X or by
Scarpa et al., and enlarged their errors instead, expecting the change in the size of the velocity to average out. It does not: in all 21 pairs the
formula shifts the light of the fainter star further to the red, and a shift with a fixed sign adds to the mean square velocity.

Columns made here
  starlight_kms   what has to be added to the velocity along the line of sight (star A minus star B, as in the study) to remove the shift
  star_x ... star_edepth   Gaia DR4 sky motions as in dr4sky_*; along the line of sight
                  21 pairs   the published velocity with starlight_kms added, published error
                  7 APOGEE pairs   the columns shift_*: the study's own correction at 0.21 of its size, as measured in shift_pairs.csv, and
                                   catalogue errors enlarged as repeated APOGEE visits demand (Brown et al. 2020)
                  8 HARPS pairs   as published
"""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, 'pairs36.csv')
CORRECTED = ('APOGEE', 'HARPS')         # instruments whose pairs the study corrected


def temperature(c):
    """K, from the colour BP - RP: 21,702 APOGEE dwarfs within 200 pc, 0.5 < BP - RP < 1.6, scatter 50 K, at [Fe/H] = -0.05"""
    return 5040 / (.53286 + .37904 * c + .13310 * c**2 - .08061 * c**3)


def shift(mass, mg, colour):
    """redshift and convective shift of one star, km/s, positive = away from us"""
    t = temperature(colour)
    d = t - 5772
    bc = .06 + 6.731e-5 * d - 6.647e-8 * d**2 + 2.859e-11 * d**3 - 7.197e-15 * d**4        # Andrae et al. 2018
    radius = np.sqrt(10**(-.4 * (mg + bc - 4.74))) * (5772 / t)**2
    return .636 * mass / radius, -.350 * (.258 * ((np.clip(t, 4094, 5970) - 4400) / 1000)**3 + .233)


def predicted(C):
    """shift of star B minus shift of star A, km/s. Empty where the study's own correction stands or a star is redder than the colour relation reaches."""
    a = sum(shift(C.mass_a, C.abs_mag_g_a, C.bp_rp_a))
    b = sum(shift(C.mass_b, C.abs_mag_g_b, C.bp_rp_b))
    return (b - a).where((C.bp_rp_a.between(.5, 1.6)) & (C.bp_rp_b.between(.5, 1.6)))


def add_columns(C):
    C = C.copy()
    C['starlight_kms'] = predicted(C).round(4)
    left_in = ~C.rv_source.isin(CORRECTED) & (C.clean36 == 1)
    for c in ('x', 'ex', 'y', 'ey', 'z', 'ez', 'depth', 'edepth'):
        C[f'star_{c}'] = C[f'dr4sky_{c}'].where(C.rv_source != 'APOGEE', C[f'shift_{c}'])
    C.loc[left_in, 'star_z'] = (C.star_z + C.starlight_kms / C.vc_kms)[left_in].round(5)
    C.loc[C.clean36 != 1, [c for c in C if c.startswith('star_')]] = np.nan
    return C


if __name__ == '__main__':
    old = pd.read_csv(FILE)
    new = add_columns(old)
    new.to_csv(FILE, index=False)
    k = (new.clean36 == 1) & ~new.rv_source.isin(CORRECTED)
    print(new.loc[k, ['pair', 'rv_source', 'starlight_kms']].to_string(index=False))
