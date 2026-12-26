"""Local uncertainty for the six circular solutions fitted without ifoo02.

Run python3 -B uncertainty.py after generating masked.csv, view48.csv and
excluded.csv. Per-branch draws assume the adopted positional errors and
the local linearization of the residuals, including soft upper limits.
The 465 km threshold is illustrative. Fractions are conditional on the
chosen branch, errors, circular orbit and threshold. They do not give
posterior odds of an event. The sky separation is evaluated at the mean
reception time of the first four pointings, with light travel removed.
"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
N = 20_000
LIMIT = 465.0
AU = 149597870.7
MAS = 206264806.2471


def unit(x):
    return x / np.linalg.norm(x, axis=1)[:, None]


def projected_km(parameters, dt, projection):
    """Propagate one or many circular orbits to a given vector of epochs."""
    period, axis, angle, c, phase = np.atleast_2d(parameters).T
    u = np.column_stack([np.cos(angle), np.sin(angle), np.zeros_like(c)])
    v = np.column_stack([-c*np.sin(angle), c*np.cos(angle), np.sqrt(1-c*c)])
    arg = phase[:, None] + 2*np.pi*dt[None, :]/period[:, None]
    xyz = axis[:, None, None] * (np.cos(arg)[:, :, None]*u[:, None, :]
                                + np.sin(arg)[:, :, None]*v[:, None, :])
    return np.einsum('ijk,nik->nij', projection, xyz)


def run():
    data = pd.read_csv(ROOT/'masked.csv')
    views = pd.read_csv(ROOT/'view48.csv')
    solutions = pd.read_csv(ROOT/'excluded.csv').iloc[:6]
    assert data.visit.equals(views.visit) and data.visit.iloc[7] == 'ifoo02'
    v = views[['x', 'y', 'z']].to_numpy()
    distance = np.linalg.norm(v, axis=1)
    z = unit(v)
    e = unit(np.cross([0., 0., 1.], z))
    frames = np.stack([e, np.cross(z, e), z], axis=1)
    projection = frames[:, :2] @ frames[0].T
    times = data.mjd.to_numpy() - distance*0.00577551833
    dt = times - times[0]
    clear = [0, 1, 3, 6, 8, 9]
    weak = [2, 4, 10]
    observed = data[['east', 'north']].to_numpy()[clear]
    errors = np.array([4., 9., 4., 6., 7., 7.])

    def residual(w):
        q = projected_km(w, dt, projection)[0] * MAS/(AU*distance[:, None])
        position = ((q[clear] - observed)/errors[:, None]).ravel()
        soft = np.maximum(np.linalg.norm(q[weak], axis=1)-103., 0.)/10.
        return np.r_[position, soft]

    rng = np.random.default_rng(2026)
    rows = []
    for i, fit in solutions.iterrows():
        w = fit[['period_day', 'a_km', 'angle_rad', 'cos_i', 'phase_rad']].to_numpy()
        r = residual(w)
        np.testing.assert_allclose(r @ r, fit.score, atol=1.e-5)
        step = np.cbrt(np.finfo(float).eps) * np.maximum(1., abs(w))
        jac = np.column_stack([(residual(w+d)-residual(w-d))/(2*s)
                               for d, s in zip(np.diag(step), step)])
        assert np.linalg.matrix_rank(jac) == 5
        covariance = np.linalg.inv(jac.T @ jac)
        draws = rng.multivariate_normal(w, covariance, size=N)
        assert np.all(abs(draws[:, 3]) < 1)
        q = projected_km(np.vstack([w, draws]), dt[7:8], projection[7:8])
        sep = np.linalg.norm(q[:, 0], axis=1)
        rows.append([i, w[0], sep[0], *np.percentile(sep[1:], [16, 50, 84]),
                     np.mean(sep[1:] < LIMIT)])
    return pd.DataFrame(rows, columns=['branch', 'period_day', 'best_km',
                        'p16_km', 'p50_km', 'p84_km', 'conditional_fraction_lt465km'])


if __name__ == '__main__':
    table = run()
    print(table.round(5).to_string(index=False))
    table.to_csv(ROOT/'uncertainty.csv', index=False, float_format='%.10g')
