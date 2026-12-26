"""Start with just the first and last DECam lines of sight and assumed distances."""

from replay import *


def test():
    p = pd.read_csv("arc.csv", float_precision="round_trip")
    stats = []
    for name, q in p.groupby("name"):
        d = q[q.site == "W84"].sort_values("tdb")
        w = 0.13 * np.sqrt(d.groupby("date").date.transform("size")).to_numpy()
        ends = d.iloc[[0, -1]]
        u = axes(ends.ra.to_numpy(), ends.dec.to_numpy())[0]
        ob = ends[["ox", "oy", "oz"]].to_numpy()
        t = ends.tdb.to_numpy()
        for dist in [38.0, 45.0, 50.0, 55.0, 65.0]:
            r = ob + u * dist
            v = (r[1] - r[0]) / (t[1] - t[0])
            seed0 = np.r_[r[1] + v * (61200 - t[1]), v]
            state, err, _ = fit(d, seed0, sig=w)
            forecast = residual(q[q.site == "X05"], state)
            stats.append(
                dict(
                    name=name,
                    initial_au=dist,
                    decam_rms=rms(err),
                    rubin_rms=rms(forecast),
                )
            )
    b = pd.DataFrame(stats)
    print("Range of Rubin RMS, starting from DECam only")
    print(b.groupby("name").rubin_rms.agg(["min", "max"]))
    if "--write" in sys.argv:
        b.to_csv("starts.csv", index=False)
    else:
        np.testing.assert_allclose(
            b.rubin_rms, pd.read_csv("starts.csv").rubin_rms, atol=0.01
        )


if __name__ == "__main__":
    test()
