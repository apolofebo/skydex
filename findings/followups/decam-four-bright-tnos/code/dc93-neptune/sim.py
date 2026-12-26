"""Test Neptune resonance using archived states, REBOUND 4.5.0, days and au."""

from seed import *
import rebound, sys


def initial(clones):
    cat = pd.read_csv("catalog.csv", float_precision="round_trip")
    if clones:
        import dynamics as D

        arc = pd.read_csv("arc.csv")
        rng = np.random.default_rng(18894)
    states = []

    def add(name, k, p, q, s):
        states.append([name, k, p, q, *s])

    for i, r in cat.iterrows():
        name = r["name"]
        p, q = [(2, 1), (2, 1), (4, 1), (8, 3)][i]
        x = r.iloc[1:7].to_numpy(float)
        s = ecliptic(x)
        add(name, "joint", p, q, s)
        if clones:
            a = arc[arc.name == name]

            def fit(d, nightly=False):
                w = 0.13 * np.sqrt(
                    np.where(
                        d.site.eq("W84") | nightly,
                        d.groupby(["date", "site"]).date.transform("size"),
                        1,
                    )
                )
                return D.fit(d, x, sig=w)

            y, _, j = fit(a)
            assert np.max(abs(y - x)) < 1e-5
            _, v, h = np.linalg.svd(j, full_matrices=False)
            for k, c in enumerate(rng.standard_normal((clones, 6)) @ (h / v[:, None])):
                add(name, "clone%02d" % k, p, q, ecliptic(y + c))
            for k, d in [
                ("nightly", a),
                ("skip_first", a[a.mjd.astype(int) > int(a.mjd.min())]),
            ]:
                add(name, k, p, q, ecliptic(fit(d, k == "nightly")[0]))
        else:
            for off in [-2, 2]:
                f = 1 + off / r.a
                add(name, "shift%+d" % off, p, q, np.r_[s[:3] * f, s[3:] / np.sqrt(f)])
    if not clones:
        test = pd.read_csv("bench.csv")
        for n, s in zip(test.name, start(test)):
            add(n, "benchmark", 3 if "Pluto" in n else 2, 2 if "Pluto" in n else 1, s)
    return pd.DataFrame(states, columns="name mode p q x y z vx vy vz".split())


def integrate(d, dt, years, stride):
    sim = rebound.Simulation()
    sim.G = GM[0]

    def add(s, m=0.0):
        x, y, z, vx, vy, vz = s
        sim.add(m=m, x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)

    planets = ecliptic(PLANETS)
    add(np.average(planets[:5], weights=GM[:5], axis=0), GM[:5].sum() / GM[0])
    for i in range(5, 9):
        add(planets[i], GM[i] / GM[0])
    for s in d.iloc[:, 4:].values:
        add(s)
    sim.N_active = 5
    sim.testparticle_type = 0
    sim.move_to_com()
    sim.integrator = "whfast"
    sim.dt = dt * 365.25
    sim.ri_whfast.safe_mode = 0
    primary = rebound.Particle(m=GM.sum() / GM[0])
    times = np.arange(0, years + 1, stride) * np.sign(dt)
    a = np.zeros((len(times), len(d)))
    phi = a.copy()
    p, q = d.p.values, d.q.values
    assert stride / abs(dt) == round(stride / abs(dt))
    for i, t in enumerate(times):
        if i:
            sim.steps(round(stride / abs(dt)))
            sim.synchronize()
        o = sim.orbits(primary=primary)
        a[i] = [b.a for b in o[4:]]
        phi[i] = [
            m * b.l - n * o[3].l - (m - n) * b.pomega for m, n, b in zip(p, q, o[4:])
        ]
    return times, a, phi


def run(dt, clones, years=1000000, stride=50):
    d = initial(clones)
    past = integrate(d, -dt, years, stride)
    future = integrate(d, dt, years, stride)
    t, a, phi = [np.concatenate([u[:0:-1], v]) for u, v in zip(past, future)]
    phi = np.degrees(np.unwrap(phi, axis=0))
    out = d.copy()
    out["a0"] = a[len(t) // 2]
    out["span"] = np.ptp(phi, axis=0)
    out["maxstep"] = abs(np.diff(phi, axis=0)).max(axis=0)
    out["center"] = ((phi.max(axis=0) + phi.min(axis=0)) / 2) % 360
    out["confined"] = out.span < 360
    out["width_a"] = np.ptp(a, axis=0)
    out["past"] = np.ptp(phi[t <= 0], axis=0)
    out["future"] = np.ptp(phi[t >= 0], axis=0)
    tag = "series_%s_%s_%s" % (dt, clones, years)
    out.to_csv(tag + ".csv", index=False)
    sig = d["mode"].isin(["joint", "benchmark"])
    pd.DataFrame(phi[::10, sig] % 360, columns=d.name[sig], index=t[::10]).to_csv(
        tag + "_angles.csv", index_label="year", float_format="%.3f"
    )
    print(
        out[["name", "mode", "a0", "span", "center", "maxstep", "confined", "width_a"]]
        .round(3)
        .to_string(index=False)
    )


if __name__ == "__main__":
    run(float(sys.argv[1]), *map(int, sys.argv[2:]))
