"""Machine-readable relative astrometry and local circular-fit covariance."""

from replay import *


def export():
    f = fit(seeds()[0], offset, u)
    n = obs.visit != "icoh03"
    e = pd.read_csv("exposures.csv")
    good = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
    uv = e[good].groupby("visit")
    dates = [
        (dt.datetime(1858, 11, 17) + dt.timedelta(days=v)).isoformat(
            timespec="milliseconds"
        )
        + "Z"
        for v in obs.mjd
    ]
    pos = orbit(f.x)
    miss = offset - pos
    data = pd.DataFrame(
        dict(
            visit=obs.visit,
            program=obs.visit.map(uv.program.first()),
            frames=obs.visit.map(uv.id.count()),
            utc=dates,
            mjd_utc=obs.mjd,
            emission_mjd=t,
            delta_au=d,
            ra_primary_deg=np.degrees(np.arctan2(M[:, 2, 1], M[:, 2, 0])) % 360,
            dec_primary_deg=np.degrees(np.arcsin(M[:, 2, 2])),
            used=np.isfinite(u).astype(int),
            east_mas=offset[:, 0],
            north_mas=offset[:, 1],
            sigma_axis_mas=u,
            model_east_mas=pos[:, 0],
            model_north_mas=pos[:, 1],
            observed_minus_model_east_mas=miss[:, 0],
            observed_minus_model_north_mas=miss[:, 1],
            split_difference_px=obs.split,
            low_half_score=obs.score,
        )
    )
    for name in ["program", "frames"]:
        data[name] = data[name].astype("Int64")
    data[n].to_csv("relative.csv", index=False, float_format="%.12g")
    C = np.linalg.inv(f.jac.T @ f.jac)
    names = ["period_d", "a_km", "theta_rad", "cos_i", "lambda_rad"]
    pars = pd.DataFrame(dict(parameter=names, value=f.x, sigma=np.sqrt(np.diag(C))))
    for name, row in zip(names, C.T):
        pars["cov_with_" + name] = row
    pars.to_csv("parameters.csv", index=False)
    print("Saved 15 HST visit rows and five circular parameters with their covariance.")


if __name__ == "__main__":
    export()
