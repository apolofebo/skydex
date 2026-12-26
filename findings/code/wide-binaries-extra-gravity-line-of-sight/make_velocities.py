"""How the velocities along the line of sight (vz of fresh_pairs.csv, dv_kms of shift_pairs.csv) follow from the two radial velocities.
Needs the pair table that select_fresh_pairs.py writes (raw/pairs1.pkl) and the APOGEE velocities (raw/ext.pkl), that is the Gaia DR4 and APOGEE
catalogues. Only --test runs without them.

Until 2026-12-25 the perspective term pz was subtracted here. It has to be added:
  pz is the line-of-sight part of (space motion of B) - (space motion of A) when both stars are given the same radial velocity. Two stars that share
  one space motion have RV_B - RV_A = -pz, because the line of sight turns between them. The relative velocity is therefore (RV_B - RV_A) + pz.
The two published tables were corrected by adding 2 pz to their old values; the small trend with colour (photospheric below) was not fitted again.
  python3 make_velocities.py --test    gives two stars the same space motion and prints what is left with either sign
"""
import sys
import numpy as np
import pandas as pd


def triad(ra, de):
    r, d = np.radians(ra), np.radians(de)
    return (np.c_[-np.sin(r), np.cos(r), 0 * r], np.c_[-np.sin(d) * np.cos(r), -np.sin(d) * np.sin(r), np.cos(d)], np.c_[np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])


def test(n=5):
    rng = np.random.default_rng(1)
    ra, de, V = rng.uniform(0, 360, n), rng.uniform(-60, 60, n), rng.normal(0, 30, (n, 3))              # km/s
    A, B = triad(ra, de), triad(ra + .1, de + .05)
    rvA, rvB = (V * A[2]).sum(1), (V * B[2]).sum(1)
    m = A[2] + B[2]
    m /= np.linalg.norm(m, axis=1)[:, None]
    full = lambda t, rv: rv[:, None] * t[2] + sum((V * k).sum(1)[:, None] * k for k in t[:2])
    pz = ((full(B, (rvA + rvB) / 2) - full(A, (rvA + rvB) / 2)) * m).sum(1)
    print('RV_B - RV_A      ', (rvB - rvA).round(4))
    print('minus pz (wrong) ', (rvB - rvA - pz).round(4))
    print('plus pz (right)  ', (rvB - rvA + pz).round(4))


def photospheric(P, survey):
    """smooth trend of the signed velocity differences with colour, magnitude and (Gaia) faintness: a robust fit to all clean pairs, km/s"""
    X = [P.bp_rp_B - P.bp_rp_A, P.bp_rp_B**2 - P.bp_rp_A**2, P.MG_B - P.MG_A]
    if survey == 'G':
        a, b = (P['grvs_mag_' + x].fillna(P['phot_g_mean_mag_' + x] - .4 - .6 * (P['bp_rp_' + x] - .8)) for x in 'AB')
        X.append(np.maximum(b - 10, 0) - np.maximum(a - 10, 0))
    X = np.array(X, float).T
    k = (P.base & ~P.nss & (P['e_' + survey] < (.4 if survey == 'G' else .15)) & (P.bp_rp_B < 3)).values & np.isfinite(X).all(1)
    y, s, c = (P['dv_' + survey] + P.pz).values[k], np.hypot(P['e_' + survey], .6 * P.vc).values[k], np.zeros(X.shape[1])     # + pz
    for _ in range(50):
        r = (y - X[k] @ c) / s
        w = 1 / s**2 / (1 + (r / 2.5)**2)
        c = np.linalg.solve(X[k].T @ (X[k] * w[:, None]) + 1e-6 * np.eye(len(c)), X[k].T @ (w * y))
    cov = np.linalg.inv(X[k].T @ (X[k] * w[:, None]))
    return X @ c, np.sqrt(np.einsum('ij,jk,ik->i', X, cov, X))


def visit_error(e, n):
    """APOGEE: catalogue error e of the mean of n visits, enlarged as in Brown et al. 2020"""
    return np.sqrt((3.5 * (e * np.sqrt(n))**1.2)**2 + .072**2) / np.sqrt(n)


def main():
    P, ext = pd.read_pickle('raw/pairs1.pkl'), pd.read_pickle('raw/ext.pkl')
    P = P[np.isfinite(P.bp_rp_A) & np.isfinite(P.bp_rp_B)].copy()
    ext['ei'] = visit_error(ext.erv, ext.nv.clip(lower=1))
    P['vz'], P['ez'], P['velocity_source'] = np.nan, np.nan, ''
    for survey, limit in (('G', .3), ('AP17', .1), ('AP19', .1)):                                       # APOGEE overrides Gaia, DR19 overrides DR17
        shift, eshift = photospheric(P, survey)
        e = P.e_G
        if survey != 'G':
            i = ext[ext.src == survey].set_index('source_id').ei
            e = np.hypot(i.reindex(P.source_id_A).values, i.reindex(P.source_id_B).values)
        k = P['e_' + survey] < limit
        P.loc[k, 'vz'] = -(P['dv_' + survey] + P.pz - shift)[k]                                         # + pz; minus sign: z points towards us
        P.loc[k, 'ez'] = np.hypot(e, eshift)[k]
        P.loc[k, 'velocity_source'] = survey
    P[P.ok & (P.velocity_source != '')].to_pickle('raw/fresh.pkl')


if __name__ == '__main__':
    test() if '--test' in sys.argv else main()
