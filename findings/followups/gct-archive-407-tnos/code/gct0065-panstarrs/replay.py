"""Recreate both orbital forecasts, then score nights and comparison tracks."""

from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
from dynamics import *
from tests import evaluate


def read(n):
    return pd.read_csv(n + ".csv", float_precision="round_trip")


a = read("observations")
w = a[a.site == "W84"]
z = a[a.site == "X05"]
s0 = np.loadtxt("initial.csv")
x, r, _ = fit(w, s0, sig=0.14)
y, b, _ = fit(a, s0, sig=0.14)


def sep(s, d, ra, dec):
    u = calc(s, d.tdb.values, d[["ox", "oy", "oz"]].values)
    return norm(u - axes(d[ra].values, d[dec].values)[0]) * sec


r = sep(x, z, "ra", "dec")
single = z.mjd.astype(int).map(z.mjd.astype(int).value_counts()).values == 1
rms = lambda v: np.mean(v**2) ** 0.5
print(
    "X05 forecast RMS and maximum", rms(r), max(r), "three singletons", rms(r[single])
)
assert (
    len(w) == 35
    and len(z) == 10
    and single.sum() == 3
    and abs(rms(r) - 0.14904) < 0.001
)
print("joint elements", elements(y))
d = read("pan")
S = read("control")
L = read("background")
assert d.shortname.is_unique and len(d) == 103 and (d.status == "usable").sum() == 46
for state, suffix in [(x, "w"), (y, "both")]:
    delta = sep(state, d, "ra_" + suffix, "dec_" + suffix)
    print(suffix, "PS1 pointing check, max arcsec", delta.max())
    assert delta.max() < 0.002
q = d[d.status == "usable"]
np.testing.assert_allclose(
    q.on, pd.concat([read("sky0"), read("sky1")]).p840, atol=0.001
)
res, days = evaluate(d, S, L)
print(res.round(4).to_string(index=False))
print(days.median())
np.testing.assert_allclose(
    res.iloc[:, 1:].values, read("summary").iloc[:, 1:].values, atol=0.0001
)
assert len(days) == 24 and (days.on > 0).sum() == 21
# Nominal central offset of the brightest pixel in a small box, descriptive only.
p = pd.concat([read("sky0"), read("sky1")]).set_index("file")
p.index = q.date.values
p = p.where((L.on.values < 3)[:, None] * np.ones(p.shape, dtype=bool))
for title, v in [
    ("first", p[p.index < "2012"]),
    ("second", p[p.index >= "2012"]),
    ("all", p),
]:
    m = v.groupby(level=0).median().median().values.reshape(41, 41)
    j, i = np.unravel_index(np.nanargmax(m[12:29, 12:29]), (17, 17))
    print(
        title,
        "peak within 2 arcsec box, E/N arcsec",
        (0.25 * (8 - i), 0.25 * (8 - j)),
        m[12 + j, 12 + i],
        "center",
        m[20, 20],
    )
print("PASS")
