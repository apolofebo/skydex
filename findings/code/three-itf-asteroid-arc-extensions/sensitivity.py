"""Refit the RX17 station test and the OF743 multi-date omissions. MIT."""
import sys
from orbit_check import Arc, HERE, KERNEL, SPK, Path, csv, ecliptic, hashlib, json, np


def influence(arc, keep):
    ref = keep & ~arc.added
    combined, res = arc.fit(arc.start, keep)
    first, old = arc.fit(combined, ref)
    _, deriv = arc.evaluate(first)
    a = (deriv[ref] * arc.weight[ref, None, None]).reshape(-1, 6)
    scale = np.linalg.norm(a, axis=0)
    _, d, v = np.linalg.svd(a / scale, full_matrices=False)
    root = (v.T / d) / scale[:, None]
    r, v0 = first[:3], first[3:]
    from orbit_check import GM
    sma = ecliptic(first)["a_au"]
    grad = 2 * sma**2 * np.r_[r / np.linalg.norm(r)**3, v0 / GM[0]]
    delta = ecliptic(combined)["a_au"] - sma
    change = np.sum((res[ref]**2 - old[ref]**2) * arc.weight[ref, None]**2)
    print("n_reference=%d  reference delta chi2=%.4f  delta a/formal error=%+.4f" %
          (ref.sum(), change, delta / np.linalg.norm(grad @ root)))


def main(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != KERNEL:
        raise ValueError("DE440s kernel mismatch")
    with (HERE / "positions.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    book = json.loads((HERE / "orbits.json").read_text())
    with SPK.open(str(path)) as kernel:
        for name, record in book.items():
            print(name)
            subset = [r for r in rows if r["object"] == name]
            arc = Arc(kernel, record, subset)
            influence(arc, np.ones(len(subset), bool))
            if name == "2001 RX17":
                # Only a diagnostic. Keep the entire station in the primary solution.
                influence(arc, np.array([r["station"] != "291" for r in subset]))
            if name == "2025 OF743":
                for year in ("2017", "2025"):
                    hold = np.array([r["utc"].startswith(year) for r in subset])
                    _, residuals = arc.fit(arc.start, ~hold)
                    print(year, "max dropped-group radial error %.3f arcsec" %
                          np.linalg.norm(residuals[hold], axis=1).max())


if __name__ == "__main__":
    main(Path(sys.argv[1]))
