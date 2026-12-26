"""Compare measured eclipse times with the curve predicted from Gaia DR4 orbits.
Only the inner pair's period and reference time (and an offset between the two eclipse types,
where both were measured) are adjusted. Needs numpy. Usage: python3 check.py

catalog.csv copies the Gaia DR4 orbit values; t_periastron_btjd is Gaia's value + 936.875.
TIC 152625504: Gaia gives only a lower limit of 0.78 Msun for m2; 0.80 is used here."""
import csv, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
C_KMS = 299792.458
FLOOR = 1.2 / 1440  # days, added in quadrature


def anomalies(t, P, T, e):
    M = 2 * np.pi * (((t - T) / P) % 1)
    E = M + e * np.sin(M)
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    v = (2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))) % (2 * np.pi)
    return v, M


def predicted(t, o):
    """Light travel time plus coplanar dynamical delay (Borkovits et al. 2015), in days."""
    P, T, e, w, K, m1, m2, pin = (float(o[k]) for k in ('outer_period_d', 't_periastron_btjd', 'eccentricity', 'arg_periastron_deg', 'k1_kms', 'm1_sun', 'm2_sun', 'pair_period_d'))
    w = np.radians(w)
    v, M = anomalies(t, P, T, e)
    a1 = K * P * 86400 * np.sqrt(1 - e * e) / (2 * np.pi * C_KMS) / 86400
    light = a1 * (1 - e * e) / (1 + e * np.cos(v)) * np.sin(v + w)
    third = o['gaia_follows'] == 'third star'
    if third:
        light = -light * m1 / m2
    q = (m1 if third else m2) / (m1 + m2)
    return light + pin ** 2 / (2 * np.pi * P) * q * (1 - e * e) ** -1.5 * (v - M + e * np.sin(v))


def main():
    rows = list(csv.DictReader(open(HERE / 'eclipse_times.csv')))
    out = {}
    for o in csv.DictReader(open(HERE / 'catalog.csv')):
        r = [x for x in rows if x['tic'] == o['tic']]
        t, s, n, k = (np.array([float(x[c]) for x in r]) for c in ('time_btjd', 'time_error_d', 'cycle_index', 'eclipse_type'))
        s = np.hypot(s, FLOOR)
        X = np.column_stack([np.ones_like(n), n] + ([k] if len(set(k)) > 1 else []))
        fit = lambda y: np.linalg.lstsq(X / s[:, None], y / s, rcond=None)[0]
        chi = lambda y: float(np.sum(((y - X @ fit(y)) / s) ** 2))
        m = predicted(t, o)
        print(f"TIC {o['tic']}: {len(t)} eclipses, {len(t) - X.shape[1]} dof, chi2 constant period {chi(t):.0f}, Gaia prediction {chi(t - m):.0f}")
        P, T = float(o['outer_period_d']), float(o['t_periastron_btjd'])
        ph = np.linspace(0, .9999, 80)
        curve = predicted(T + ph * P, o)
        y = t - X @ fit(t - m)
        c0 = curve.mean()
        order = np.argsort(((t - T) / P) % 1)
        out[o['tic']] = {'observed': [[round(float(((t[i] - T) / P) % 1), 4), round(float((y[i] - c0) * 1440), 2), round(float(s[i] * 1440), 2)] for i in order],
                         'predicted': [[round(float(a), 4), round(float((b - c0) * 1440), 2)] for a, b in zip(ph, curve)]}
    (HERE / 'plot_points.json').write_text(json.dumps(out))


if __name__ == '__main__':
    main()
