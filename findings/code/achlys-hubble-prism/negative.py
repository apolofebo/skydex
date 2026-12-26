from benchmark import *
from sensitivity import adjust


def extended():
    out = []
    meta = pd.read_csv("flags.csv")
    row = d[d.visit == "j9fs07"].iloc[0]
    for mode, L in [("prism", frames()), ("direct", dframes())]:
        for s in L:
            masked = adjust(s, meta)
            for deg in range(0, 360, 3):
                axis = offset(row, 0.22, (321 + deg) % 360)
                if abs(axis[1]) < 6.5:
                    continue
                flux = fit(s, L, axis, mode)
                filtered = fit(masked, L, axis, mode)
                out.append([mode, s[0], deg, *axis, *flux, *filtered])
    q = pd.DataFrame(
        out, columns="channel field rotation dx dy a b clean_a clean_b".split()
    )
    q.to_csv("angles.csv", index=False, float_format="%.8g")
    for m in [["a", "b"], ["clean_a", "clean_b"]]:
        q["score"] = q[m].min(1)
        tab = q.pivot(
            index=["field", "rotation"], columns="channel", values="score"
        ).reset_index()
        at = tab.query("field=='2003AZ84' and rotation==0").iloc[0]
        for k in ["direct", "prism"]:
            sel = tab.query("field!='2003AZ84'")
            print(
                m,
                k,
                "foreign",
                sum(sel[k] >= at[k]),
                len(sel),
                "own",
                sum(
                    (tab.field == "2003AZ84")
                    & (tab.rotation >= 30)
                    & (tab.rotation <= 330)
                    & (tab[k] >= at[k])
                ),
            )

        print(
            "joint exceedances",
            tab[(tab.direct >= at.direct) & (tab.prism >= at.prism)],
        )


if __name__ == "__main__":
    extended()
