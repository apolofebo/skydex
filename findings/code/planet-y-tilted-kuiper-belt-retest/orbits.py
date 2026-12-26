"""Downloads an orbit with its error matrix (JPL, else Minor Planet Center) and draws 90 clones, as SBDynT does.

python3 orbits.py "2011 BR163"
"""
import json, os, sys, time, urllib.parse, urllib.request
import numpy as np
from common import D, DATA, SUN, elements, planets, states


def _get(url, body=None):
    q = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"} if body else {}, method="GET")
    for k in range(4):
        try:
            return json.load(urllib.request.urlopen(q, timeout=60))
        except Exception:
            time.sleep(1 + 2 * k)
    return None


def _cached(name, fetch):
    path = os.path.join(DATA, "orbits", name.replace(" ", "_") + ".json")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        j = fetch()
        if j is None:
            raise RuntimeError("download failed, nothing stored: " + name)
        with open(path + ".part", "w") as f:
            json.dump(j, f)
        os.replace(path + ".part", path)
    return json.load(open(path))


def _factor(C):
    s = np.sqrt(np.diag(C))
    ev, V = np.linalg.eigh(C / np.outer(s, s))
    return s, V * np.sqrt(np.clip(ev, 0, None))


def from_jpl(name, clones=90, seed=1):
    j = _cached("jpl_" + name, lambda: _get("https://ssd-api.jpl.nasa.gov/sbdb.api?" + urllib.parse.urlencode({"sstr": name, "cov": "mat", "full-prec": "1"})))
    o = (j or {}).get("orbit") or {}
    c = o.get("covariance")
    if not (c and c.get("data")):
        return None
    el = {x["name"]: float(x["value"]) for x in (c.get("elements") or o["elements"]) if x["value"] is not None}
    jd, lab = float(c.get("epoch") or o["epoch"]), c["labels"]
    k = [lab.index(x) for x in ("e", "q", "tp", "node", "peri", "i")]
    m, (s, L) = np.array([el[x] for x in ("e", "q", "tp", "om", "w", "i")]), _factor(np.array(c["data"], float)[np.ix_(k, k)])
    rng, Z = np.random.default_rng([seed, int(j["object"]["spkid"])]), [m]
    for _ in range(200):
        z = m + s * (L @ rng.standard_normal(6))
        if 0 <= z[0] < 0.9999 and z[1] > 1 and len(Z) <= clones:
            Z.append(z)
    if len(Z) <= clones:
        return None                      # errors too large to draw 90 bound orbits
    E = np.array(Z)
    a = E[:, 1] / (1 - E[:, 0])
    X = states(a, E[:, 0], E[:, 5] * D, E[:, 3] * D, E[:, 4] * D, np.sqrt(SUN / a**3) * (jd - E[:, 2]) / 365.25, SUN)
    r, v = planets(jd)
    return X + np.concatenate([r[0], v[0]]), jd


def from_mpc(name, clones=90, seed=2):
    j = _cached("mpc_" + name, lambda: _get("https://data.minorplanetcenter.net/api/get-orb", json.dumps({"desig": name}).encode()))
    try:
        m = j[0]["mpc_orb"][0]
    except (TypeError, KeyError, IndexError):
        return None
    c, jd = m["CAR"], float(m["epoch_data"]["epoch"]) + 2400000.5
    x, C = np.array(c["coefficient_values"][:6], float), np.zeros((6, 6))
    for i in range(6):
        for k in range(i, 6):
            C[i, k] = C[k, i] = c["covariance"]["cov%d%d" % (i, k)]
    (s, L), rng, Z = _factor(C), np.random.default_rng([seed, int.from_bytes(name.encode(), "little") % 2**32]), [x]
    for _ in range(100 * clones):
        z = x + s * (L @ rng.standard_normal(6))
        if len(Z) <= clones and 2 / np.sqrt((z[:3] ** 2).sum()) - ((z[3:] * 365.25) ** 2).sum() / SUN > 1 / 20000.0:
            Z.append(z)
    X = np.array(Z)
    X[:, 3:] *= 365.25
    r, v = planets(jd)
    return X + np.concatenate([r[0], v[0]]), jd


def clones(name):
    """91 barycentric ecliptic states (best orbit first), their date, and where the orbit comes from"""
    for f, src in ((from_jpl, "JPL"), (from_mpc, "MPC")):
        o = f(name)
        if o is not None and len(o[0]) == 91:
            return (*o, src)
    raise ValueError("no usable orbit for " + name)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        X, jd, src = clones(n)
        a, e, i, O, w, M = elements(X)
        print("%s from %s at JD %.1f: a %.3f +- %.3f au, q %.3f, i %.3f, node %.3f deg" % (n, src, jd, a[0], a.std(), a[0] * (1 - e[0]), i[0] / D, O[0] / D))
