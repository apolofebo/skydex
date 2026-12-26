"""Refit the frozen path, verify forecasts, and test date omissions, without network access."""

from pathlib import Path
import os, sys

os.chdir(Path(__file__).resolve().parent)
from dynamics import *


def read(s):
    return pd.read_csv(s + ".csv", float_precision="round_trip")


def err(x, a, cols=("ra", "dec")):
    h = calc(x, a.tdb.values, a[["ox", "oy", "oz"]].values)
    u, e, f = axes(*(a[c].values for c in cols))
    z = (h - u) * sec
    return np.c_[(z * e).sum(1), (z * f).sum(1)]


def rms(y):
    return np.sqrt(np.mean(norm(y) ** 2))


q = read("rubin")
t = read("training")
d = read("complete")
m = read("translated")
s = seeds()["2025MD350"]
x, r, j = fit(pd.concat([q, t]), s, sig=0.11)
test = err(x, d, ["pred_ra", "pred_dec"])
print("Frozen forecast max discrepancy", norm(test).max())
assert norm(test).max() < 0.004
ok = (
    (d.sn > 4.5)
    & (d.width.between(0.65, 1.4))
    & (d.med < 1.15)
    & (d.score > 3)
    & (np.hypot(d.east, d.north) < 0.6)
)
assert (ok == d.used).all()
assert list(m.file) == list(d.file)
np.testing.assert_allclose(m.on, d.score, atol=0.0001)
u = d[ok]
print(
    "DECam accepted", len(u), "of", len(d), "images across", d.date.nunique(), "dates"
)
print("Arc in years", np.ptp(np.r_[u.mjd, q.mjd]) / 365.25)
for key, subset in [
    ("before 2019", d.date < "2019"),
    ("June 2019", d.date == "2019-06-02"),
    ("2023", d.date.str.startswith("2023")),
]:
    z = m.loc[subset].drop(columns="file").groupby(d.date[subset]).median().median()
    print(
        key,
        round(z.on, 3),
        "translated equal or stronger",
        int((z.iloc[1:] >= z.on).sum()),
        "of",
        z.iloc[1:].notna().sum(),
    )
out = []


def run(label, train, test, weight=None):
    y, b, j = fit(train, s, sig=0.11 if weight is None else weight)
    _, v, w = np.linalg.svd(j, full_matrices=False)
    c = elements(y)
    da = np.sqrt(sum((elements(y + dv)["a"] - c["a"]) ** 2 for dv in w / v[:, None]))
    out.append(
        dict(
            sample=label,
            fit_n=len(train),
            rms_fit=rms(b),
            a=c["a"],
            q=c["q"],
            i=c["i"],
            formal_a=da,
            test_n=len(test),
            rms_test=rms(err(y, test)) if len(test) else np.nan,
        )
    )


run("Rubin only", q, u)
run("DECam only", u, q)
run("all", pd.concat([q, u]), u.iloc[:0])
run("2021 and later", pd.concat([q, u[u.date > "2020"]]), u[u.date < "2020"])
for dt in u.date:
    run("omit " + dt, pd.concat([q, u[u.date != dt]]), u[u.date == dt])
for year in ["2019", "2021", "2024"]:
    keep = ~u.date.str.startswith(year)
    run("omit " + year, pd.concat([q, u[keep]]), u[~keep])
run("DECam 2021 and 2024 vs 2019", u[u.date > "2020"], u[u.date < "2020"])
run("DECam 2021 and 2024 vs Rubin", u[u.date > "2020"], q)
a = pd.DataFrame(out)
print(a.round(4).to_string(index=False))
if "--write" in sys.argv:
    a.to_csv("fits.csv", index=False)
else:
    np.testing.assert_allclose(
        a.iloc[:, 1:], read("fits").iloc[:, 1:], rtol=0.002, atol=0.0005
    )
