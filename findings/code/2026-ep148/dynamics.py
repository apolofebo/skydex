import rebound
import numpy as np, pandas as pd, sys, json
from pathlib import Path

gm = np.array(json.loads(Path("states.json").read_text())["gm"])
r = np.deg2rad(84381.448 / 3600)
rot = np.array([[1, 0, 0], [0, np.cos(r), np.sin(r)], [0, -np.sin(r), np.cos(r)]])


def state():
    import orbit as o

    mask = o.q.group.isin(["S011750", "D12065", "2026EP148"]).values
    sig = np.where(o.q.site == "X05", 0.08, 0.18)
    s = o.solve(mask, sig)
    eps = np.array([1e-6] * 3 + [2e-10] * 3)
    j = np.stack(
        [(o.res(s + h) - o.res(s - h)) / (2 * b) for h, b in zip(np.diag(eps), eps)],
        axis=-1,
    )
    w = (j[mask] / sig[mask, None, None]).reshape(-1, 6)
    return s, np.linalg.inv(w.T @ w), o.solve(mask)


def simulate(dt, years, nc, seed, out):
    s, cov, seedfit = state()

    def ecl(p):
        return np.r_[rot @ p[:3], rot @ p[3:]]

    sim = rebound.Simulation()
    sim.G = gm[0]

    def add(p, m=0.0):
        x, y, z, vx, vy, vz = ecl(p)
        sim.add(m=m, x=x, y=y, z=z, vx=vx, vy=vy, vz=vz)

    planets = np.loadtxt("start.csv", delimiter=",")
    add(np.average(planets[:5], weights=gm[:5], axis=0), sum(gm[:5]) / gm[0])
    for i in range(5, 9):
        add(planets[i], gm[i] / gm[0])
    add(s)
    add(seedfit)
    labels = ["nominal", "equal"]
    rng = np.random.default_rng(seed)
    for scale in [1.0, 3.0]:
        for z in rng.multivariate_normal(s, cov * scale**2, nc):
            add(z)
            labels.append("x" + str(int(scale)))
    # orbit controls at fixed barycentric e,i and phase with semimajor axis scaled away from 3:2
    for delta in [-0.9, 0.9]:
        t = 1.0 + delta / 39.48
        add(np.r_[s[:3] * t, s[3:] / np.sqrt(t)])
        labels.append("off" + str(delta))
    sim.N_active = 5
    sim.testparticle_type = 0
    sim.move_to_com()
    sim.integrator = "whfast"
    sim.dt = dt * 365.25
    print("start", len(labels), dt, years, flush=True)
    a = []
    am = []
    phi = []
    phi_b = []
    for i in range(abs(years) // 50 + 1):
        if i > 0:
            sim.steps(round(50 / abs(dt)))
        if i % 500 == 0:
            print("epoch", i * 50, flush=True)
        for primary, store in [
            (sim.particles[0], phi),
            (rebound.Particle(m=sum(gm) / gm[0]), phi_b),
        ]:
            o = sim.orbits(primary=primary)
            z = np.array([w.l for w in o[4:]])
            arg = 3 * z - 2 * o[3].l - np.array([w.pomega for w in o[4:]])
            store.append(np.rad2deg(arg) % 360)
        a.append([w.a for w in o[4:]])
        am.append([w.e for w in o[4:]])
    T = np.arange(len(a)) * 50 * np.sign(dt)
    np.savez_compressed(
        out + ".npz", phi=phi, bary=phi_b, a=a, e=am, t=T, labels=labels
    )
    table = []
    for key, data in [("helio", phi), ("bary", phi_b)]:
        for j, (l, deg) in enumerate(zip(labels, np.transpose(data))):
            ph = np.rad2deg(np.unwrap(np.deg2rad(deg)))
            table.append(
                dict(
                    frame=key,
                    label=l,
                    j=j,
                    a0=a[0][j],
                    e0=am[0][j],
                    phi0=deg[0],
                    span=np.ptp(ph),
                    center=(0.5 * (ph.max() + ph.min())) % 360,
                    winding=(ph[-1] - ph[0]) / 360,
                    minimum=deg.min(),
                    maximum=deg.max(),
                )
            )
    m = pd.DataFrame(table)
    m.to_csv(out + ".csv", index=False)
    print(m.groupby(["frame", "label"]).span.agg(["min", "max"]).round(2))


if __name__ == "__main__":
    simulate(float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), 2412, sys.argv[4])
