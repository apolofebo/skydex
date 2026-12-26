"""Predictions at exact instants before reduction of either candidate stack."""

from orbit import np, pd, q, solve, res


def predictions(write=False):
    v = q.label.str.startswith("c4d_")
    A = q.label.isin(["H359706", "H360027", "DY92"])
    B = q.label.str.startswith("raw") | q.label.eq("DY92")
    df = (
        q.loc[v, ["label", "mjd", "ra", "dec"]]
        .rename(columns={"label": "key"})
        .reset_index(drop=True)
    )
    for name, mask in [("subaru", A), ("later", B), ("all", A | B)]:
        sol = solve(mask.to_numpy(), np.where(q.label.eq("DY92"), 0.10, 0.20))
        df[[name + "_e", name + "_n"]] = res(sol)[v]
    if write:
        df.to_csv("predictions.csv", index=False, float_format="%.13g")
    return df


if __name__ == "__main__":
    print(predictions(True).round(4).iloc[[0, 3, 16, 17, 22, -1]])
