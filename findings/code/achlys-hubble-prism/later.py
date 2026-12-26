from stat1 import *


def pairs(a, b):
    p = np.array([[z, i, j, E[i, j], N[i, j]] for z, i, j in peaks(a)])
    q = np.array([[z, i, j, E[i, j], N[i, j]] for z, i, j in peaks(b)])
    r = np.sqrt(np.sum((p[:, None, -2:] - q[None, :, -2:]) ** 2, axis=2))
    ia, ib = np.where(r <= 0.07)
    if not len(ia):
        return np.empty((0, 7))
    z = np.minimum(p[ia, 0], q[ib, 0])
    return np.c_[z, p[ia, 0], q[ib, 0], p[ia, -2:], q[ib, -2:]][np.argsort(-z)]


def test():
    allz = {}
    marks = []
    for name, g in d.groupby("visit", sort=False):
        z = []
        b = []
        for k, row in g.iterrows():
            w, x, y, s, f = load(row)
            q, l = score(row, w, x, y)
            z.append(q)
            b.append(l)
        z = np.array(z)
        b = np.array(b)
        if len(z) == 2:
            a, c = z
        else:
            a, c = merge(z[::2]), merge(z[1::2])
        allz[name] = (a, c)
        m = pairs(a, c)
        peak = m[0] if len(m) else [np.nan] * 7
        i, j = np.unravel_index(np.minimum(a, c).argmax(), a.shape)
        marks.append([name, len(z), np.minimum(a, c)[i, j], E[i, j], N[i, j], *peak])
    show = pd.DataFrame(
        marks,
        columns="visit n max_shared east north max_paired scoreA scoreB eastA northA eastB northB".split(),
    )
    print(show.round(3).to_string(index=False), flush=True)
    show.to_csv("screens.csv", index=False, float_format="%.7g")
    wf = d.query("target=='Achlys'").visit.unique()
    wf = [q for q in wf if q.startswith("u")]
    null = []
    for v in wf:
        for w in wf:
            if v == w:
                continue
            p = pairs(allz[v][0], allz[w][1])
            null.append(
                [
                    v,
                    w,
                    p[0, 0] if len(p) else np.nan,
                    np.minimum(allz[v][0], allz[w][1]).max(),
                ]
            )
    null = pd.DataFrame(null, columns="F606W F814W max_paired max_shared".split())
    null.to_csv("mismatch.csv", index=False, float_format="%.7g")
    print(
        "mispaired successes",
        sum(null.max_paired >= 4),
        sum(null.max_shared >= 4),
        flush=True,
    )


def inject():
    injected = []
    for name, g in d[d.target == "Achlys"].groupby("visit"):
        if name.startswith("j"):
            continue
        frames = []
        for k, row in g.iterrows():
            w, x, y, s, f = load(row)
            template = w * np.clip(5 - np.hypot(X - x, Y - y), 0, 1)
            frames.append((row, w, x, y, template))
        for radius in [0.16, 0.22, 0.28, 0.34, 0.42, 0.5]:
            for deg in np.arange(0, 360, 15):
                theta = np.radians(deg)
                e, n = radius * np.array([np.sin(theta), np.cos(theta)])
                z = []
                for row, w, x, y, template in frames:
                    dx, dy = np.linalg.solve(matrix(row), [e, n])
                    zz, _ = score(
                        row, w + 0.01 * shift(template, [dy, dx], order=3), x, y
                    )
                    z.append(zz)
                z = np.array(z)
                a, c = merge(z[::2]), merge(z[1::2])
                p = pairs(a, c)
                near = np.hypot(p[:, 3] - e, p[:, 4] - n) <= 0.07
                near &= np.hypot(p[:, 5] - e, p[:, 6] - n) <= 0.07
                matched = p[near, 0].max(initial=0)
                shared = np.minimum(a, c)[np.hypot(E - e, N - n) <= 0.07].max()
                injected.append([name, radius, deg, matched, shared])
        print(name, "finished injections", flush=True)
    q = pd.DataFrame(injected, columns="visit sep pa max_paired max_shared".split())
    q.to_csv("inject.csv", index=False, float_format="%.7g")
    q["got"] = q.max_paired >= 4
    print(q.groupby(["sep", "visit"]).got.sum().unstack(), flush=True)


if __name__ == "__main__":
    test()
    inject()
