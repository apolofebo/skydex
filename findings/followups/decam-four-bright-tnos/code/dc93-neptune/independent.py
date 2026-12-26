"""Compare WHFast and adaptive IAS15 on a common, dense time grid."""

import sim, rebound
from seed import *


def evaluate(integrator, sign, states):
    sim1 = rebound.Simulation()
    sim1.G = GM[0]
    system = ecliptic(PLANETS)
    for row, mass in (
        [(np.average(system[:5], weights=GM[:5], axis=0), sum(GM[:5]))]
        + list(zip(system[5:], GM[5:]))
        + [(s, 0) for s in states]
    ):
        keys = dict(zip("x y z vx vy vz".split(), row))
        sim1.add(m=mass / GM[0], **keys)
    sim1.N_active = 5
    sim1.move_to_com()
    sim1.integrator = integrator
    sim1.dt = 0.5 * 365.25 * sign
    if integrator == "ias15":
        sim1.ri_ias15.epsilon = 1e-9
    else:
        sim1.ri_whfast.safe_mode = 0

    # Compute longitudes by vector algebra without REBOUND's orbital-element helper.
    def longitude(s):
        r, v = np.array(s.xyz), np.array(s.vxyz)
        h = np.cross(r, v)
        n = np.cross([0, 0, 1], h)
        L = np.linalg.norm
        e = np.cross(v, h) / GM.sum() - r / L(r)
        a = 1 / (2 / L(r) - v @ v / GM.sum())
        E = np.arctan2(r @ v / np.sqrt(a * GM.sum()), 1 - L(r) / a)
        w = np.arctan2(np.cross(n, e) @ h / L(h), n @ e)
        p = np.arctan2(n[1], n[0]) + w
        return E - L(e) * np.sin(E) + p, p

    phases = []
    for t in range(0, 50001, 25):
        if t:
            if integrator == "ias15":
                sim1.integrate(t * 365.25 * sign)
            else:
                sim1.steps(50)
                sim1.synchronize()
        n, _ = longitude(sim1.particles[4])
        row = []
        for j in range(len(states)):
            l, p = longitude(sim1.particles[5 + j])
            row.append(4 * l - n - 3 * p)
        phases.append(row)
    return np.degrees(np.unwrap(phases, axis=0))


def main():
    inp = pd.read_csv("series_0.5_3_1000000.csv", float_precision="round_trip")
    d = inp[inp.name == "2026DC93"]
    states = d.iloc[:, 4:10].to_numpy()
    out = pd.DataFrame({"mode": d["mode"]})
    tracks = []
    for method in ("whfast", "ias15"):
        past = evaluate(method, -1, states)
        future = evaluate(method, 1, states)
        ph = np.vstack([past[:0:-1], future])
        out["range_" + method] = np.ptp(ph, axis=0)
        tracks.append(ph)
    out["max_delta_deg"] = np.max(np.abs(tracks[0] - tracks[1]), axis=0)
    print(out)
    out.to_csv("integrators.csv", index=False)


if __name__ == "__main__":
    main()
