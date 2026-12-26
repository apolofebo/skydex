import numpy as np


def extra(o):
    q = o.q
    ep = "D12065" in q.group.values
    prior = q.group.ne("pixels").values
    w = np.where(q.site == "X05", 0.08, np.where(prior, 0.18, 0.2))
    mask = q.site.eq("X05").values
    print("Formal barycentric semimajor axis sensitivity")
    for fit in [mask, prior, prior | q.use.values]:
        s = o.solve(fit, w)
        eps = np.array([1e-6] * 3 + [2e-10] * 3)
        J = np.stack(
            [
                (o.res(s + h) - o.res(s - h)) / (2 * b)
                for h, b in zip(np.diag(eps), eps)
            ],
            axis=-1,
        )
        F = (J[fit] / w[fit, None, None]).reshape(-1, 6)
        C = np.linalg.inv(F.T @ F)
        grad = np.array(
            [
                (o.elements(s + h)["a"] - o.elements(s - h)["a"]) / (2 * b)
                for h, b in zip(np.diag(eps), eps)
            ]
        )
        print("n,a,formal_se", sum(fit), o.elements(s)["a"], np.sqrt(grad @ C @ grad))
    if ep:
        for use in ["both", "2013", "2019"]:
            ids = q.label.str.startswith(
                "c4d_13" if use == "2013" else "c4d_19" if use == "2019" else "c4d_"
            ).values
            m = mask | (ids & q.use.values)
            if m.sum() <= mask.sum():
                continue
            s = o.solve(m, w)
            for k in ["S011750", "D12065"]:
                held = q.group.eq(k).values
                print(
                    "Refit Rubin +",
                    use,
                    sum(m) - sum(mask),
                    "centroids. Max miss",
                    k,
                    np.max(np.linalg.norm(o.res(s)[held], axis=1)),
                )
        # Orbit input sensitivity, retain each full year or perturb its weight.
        pix = ~prior
        k = q.group.eq("D12065").values
        for name, m, err in [
            ("all measured centroids", mask | pix, w),
            (
                "omit near bright star Feb 4",
                mask
                | (pix & q.use.values & ~q.label.str.startswith("c4d_130204").values),
                w,
            ),
            ("equal", mask | (pix & q.use.values), np.ones(len(q))),
            (
                "per night",
                mask | (pix & q.use.values),
                w * np.sqrt(q.groupby("night").night.transform("size").values),
            ),
        ]:
            s = o.solve(m, err)
            print("D12065", name, lengthmax(o.res(s)[k]))


def lengthmax(x):
    return np.max(np.linalg.norm(x, axis=1))
