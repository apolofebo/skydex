from match import *


def vizread(s):
    z = (
        pd.read_csv(s + ".tsv", sep="\t", comment="#", dtype=str, skip_blank_lines=True)
        .iloc[2:]
        .copy()
    )
    for k in z:
        z[k] = z[k].str.strip()
        if k not in ("ID", "LAMOST", "GaiaDR3", "DR16comp"):
            z[k] = pd.to_numeric(z[k], errors="coerce")
    return z.rename(columns={"RAJ2000": "ra", "DEJ2000": "dec"})


def ready(g, s):
    z = vizread(s)
    m = build(g, 2000 if s.startswith("apo") else 2016)
    y, off = query(m, z.dropna(subset=["ra", "dec"]))
    y["source_id"] = g.source_id.iloc[y.idx].values
    print(s, len(z), len(y), off, "stars", y.source_id.nunique(), flush=True)
    if s == "apo1":
        y = y.merge(vizread("apo3"), on="ID")
    if s in ("apo1", "apoa"):
        y["rv"] = y.RVel1
        y["rv2"] = y.RVel2
        y["mjd"] = y.HJD - 0.5
    elif s == "lamorbit":
        y["mjd"] = 57936.375
    else:
        y["mjd"] = y.BJDmid - 2400000.5
    y.to_csv(s + "_match.csv", index=False)
    if len(y) == 0:
        return
    t = annotate(g, y)
    t["gamma"] = t.center_of_mass_velocity
    if s in ("apo1", "apoa"):
        t["match"] = abs(t.rv - t.pred) < np.maximum(5, t.K * 0.25)
        t["opp"] = (t.rv - t.gamma) * (t.rv2 - t.gamma) < 0
        t["q"] = (t.rv - t.gamma) / (t.gamma - t.rv2)
        t["L"] = (1 - t.R) * t.q / (1 + t.q)
        t["count"] = t.groupby("source_id").source_id.transform("size")
        print(
            "n primary, opposite sign",
            t.match.sum(),
            (t.match & t.opp).sum(),
            flush=True,
        )
        print(
            t[t.opp & t.match]
            .sort_values(["count", "source_id"], ascending=False)[
                [
                    "source_id",
                    "ID",
                    "rv",
                    "rv2",
                    "gamma",
                    "pred",
                    "K",
                    "period",
                    "R",
                    "Rmax",
                    "mf",
                    "q",
                    "L",
                    "match",
                    "opp",
                    "count",
                ]
            ]
            .round(3)
            .head(22)
            .to_string(index=False),
            flush=True,
        )
    else:
        print(
            t[
                t.columns.intersection(
                    "source_id period Per K1 K2 K R mf RVabsB RVabsR PbpB8-50 pred".split()
                )
            ]
            .head(15)
            .to_string(index=False)
        )


if __name__ == "__main__":
    import sys

    g = pd.read_csv("orbits.csv")
    for s in sys.argv[1:]:
        ready(g, s)
