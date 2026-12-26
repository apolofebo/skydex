from reverse import *


def edges(cache=None):
    q, x = assemble(cache)
    q = q[select(q)]
    if cache:
        bank = np.load(cache / "grid.npz")
        r = pd.DataFrame(dict(id=q.id))
        for j in (1, 2, 3):
            r[str(j)] = [
                np.isfinite(
                    bank[i + "_0"][40 - j * 10 : 41 + j * 10, 40 - j * 10 : 41 + j * 10]
                ).all()
                for i in q.id
            ]
        r.to_csv("masks.csv", index=False)
    else:
        r = pd.read_csv("masks.csv")
    for j in ("1", "2", "3"):
        u = q[q.id.isin(r.id[r[j]])]
        b = sample(u, x)[0].sum(0)
        print("Complete half-width", j, "arcsec", len(u), "frames", sum(b[1:] >= b[0]))


if __name__ == "__main__":
    edges(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
