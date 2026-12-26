"""Test Neptune resonance using archived states, REBOUND 4.5.0, days and au."""

from seed import *
import rebound, sys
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
