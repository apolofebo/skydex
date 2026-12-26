from old import files
from find import *
from orbit import offset, orbit, u, seeds, fit, proj, base
from horizon import horizons


def getold():
    rows = []
    cube = []
    for k in files:
        h = np.load(p / (k + ".npz"))
        x, y = h["x"].item(), h["y"].item()
        J = h["J"]
        im = h["im"][y - B : y + B + 1, x - B : x + B + 1].astype(float)
        im -= np.median(im)
        fx = fy = 0
        for _ in range(25):
            w = np.exp(-((X - fx) ** 2 + (Y - fy) ** 2) / (2 * 3.5**2)) * im
            fx, fy = np.sum(w * X) / w.sum(), np.sum(w * Y) / w.sum()
        z = shift(im, (-fy, -fx), order=3)
        flx = z[R < 8].sum()
        rows.append(
            dict(
                id=k,
                visit=k[:6],
                mjd=h["mjd"].item(),
                x=x + 1800 + fx,
                y=y + 840 + fy,
                flux=flx,
                xx=J[0, 0],
                xy=J[0, 1],
                yx=J[1, 0],
                yy=J[1, 1],
                row_md5=h["md5"].item(),
            )
        )
        cube.append(z / flx * 1e6)
    tab = pd.DataFrame(rows)
    tab.to_csv("discovery.csv", index=False)
    return tab, np.array(cube)


def verify():
    f = fit(seeds()[0], offset, u)
    tab, cube = getold()
    dates = tab.groupby("visit").mjd.mean().values
    if not Path("v2015.csv").exists():
        A = horizons(dates, "500@-48")
        pd.DataFrame(dict(mjd=dates, x=A[:, 0], y=A[:, 1], z=A[:, 2])).to_csv(
            "v2015.csv", index=False
        )
    a = pd.read_csv("v2015.csv")[["x", "y", "z"]].values
    K, r = proj(a)
    forecast = orbit(f.x, dates - r * 499.00478 / 86400, K[:, :2] @ base.T, r)
    print(forecast)
    out = []
    for j, (v, g) in enumerate(tab.groupby("visit")):
        cd = g[["xx", "xy", "yx", "yy"]].mean().values.reshape(2, 2) * 1000
        x, y = np.linalg.solve(cd, forecast[j])
        ref = merge(cube[tab.visit != v])
        n, m = np.rint([x, y]).astype(int)
        for h, ix in enumerate([g.index, g.index[::2], g.index[1::2]]):
            z = merge(cube[ix]) - ref
            sn = snr(z)
            t = sn[B + m, B + n]
            dx, dy, amp, sig = measure(z, n, m)
            east, north = cd @ [dx, dy]
            dr = np.linalg.norm(np.array([east, north]) - forecast[j])
            out.append(
                dict(
                    visit=v,
                    part=h,
                    pred_x=x,
                    pred_y=y,
                    x=dx,
                    y=dy,
                    peak=amp,
                    sigma=sig,
                    score=t,
                    east=east,
                    north=north,
                    miss_mas=dr,
                )
            )
    R = pd.DataFrame(out)
    print(R.round(2).to_string())
    R.to_csv("old_test.csv", index=False)


if __name__ == "__main__":
    verify()
