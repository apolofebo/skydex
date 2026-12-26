"""Sensitivity to phenomenological plane drift, without a torque model."""

from replay import *


def predict(w):
    per, a, th, c, lam, dt1, dc = w
    years = (t - epoch) / 365.25
    th = th + dt1 * years
    c = c + dc * years
    l = lam + (t - epoch) * 2 * np.pi / per
    z = a * np.column_stack(
        [
            np.cos(th) * np.cos(l) - c * np.sin(th) * np.sin(l),
            np.sin(th) * np.cos(l) + c * np.cos(th) * np.sin(l),
            np.sqrt(1 - c * c) * np.sin(l),
        ]
    )
    return np.einsum("ijk,ik->ij", G, z) * MAS / (d[:, None] * AU)


def run():
    m = np.isfinite(u)
    dates, yrs, lines = track()
    sel = (yrs >= 2023) & (yrs <= 2027)
    tm = (dates[sel] - epoch) / 365.25
    rows = []
    for cap in [0.005, 0.012, 0.025, 0.05]:
        for side, s in enumerate(seeds()):
            start = fit(s, offset, u)

            def residual(w):
                return ((predict(w)[m] - offset[m]) / u[m, None]).ravel()

            low = [17.9, 1e4, -20, -0.35, -20, -cap, -cap]
            high = [18.2, 4e4, 20, 0.35, 20, cap, cap]
            r = least_squares(
                residual,
                [*start.x, 0.0, 0.0],
                bounds=(low, high),
                xtol=1e-12,
                ftol=1e-11,
                x_scale="jac",
            )
            z = r.x
            poles = np.array(
                [
                    pole([z[0], z[1], z[2] + z[5] * dt, z[3] + z[6] * dt, z[4]])
                    for dt in tm
                ]
            )
            floor = z[1] * np.min(abs(np.sum(poles * lines[sel], axis=1)))
            rows.append(
                dict(
                    side=side,
                    cap=cap,
                    chi2=2 * r.cost,
                    minimum_km=floor,
                    period=z[0],
                    a=z[1],
                    theta=z[2],
                    cosi=z[3],
                    longitude=z[4],
                    dtheta=z[5],
                    dcosi=z[6],
                )
            )
    tab = pd.DataFrame(rows)
    print(tab.round(5).to_string())
    tab.to_csv("drift.csv", index=False)


if __name__ == "__main__":
    run()
