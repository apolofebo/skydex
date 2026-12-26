"""Recomputes the quoted numbers from the tables in this folder. Standard library only. Usage: python3 verify.py"""
import csv, math, os, sys

D = os.path.dirname(os.path.abspath(__file__)); bad = 0
def tab(n): return list(csv.DictReader(open(os.path.join(D, n))))
def median(x): x = sorted(x); n = len(x); return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2
def near(what, got, want, tol):
    global bad; ok = abs(got - want) <= tol; bad += not ok
    print(("ok   " if ok else "FAIL ") + f"{what}: {got:.4g}" + ("" if ok else f"   expected {want} +- {tol}"))
def mean(rows, flux, floor=.1):
    """weighted mean; no single plate counts with an error below 0.1"""
    w = [1 / max(float(r["error"]), floor) ** 2 for r in rows]
    return sum(a * float(r[flux]) for a, r in zip(w, rows)) / sum(w), sum(w) ** -.5
mag = lambda f, unit: unit - 2.5 * math.log10(f)
sig = lambda r, k: float(r[k]) / float(r["error"])

print("1. ZTF24aaadpke")
N = {r["plate"]: r for r in tab("nova_1901_plates.csv")}; O = {(r["object"], r["instrument"]): r for r in tab("other_measurements.csv")}
near("magnitude 17 September", float(N["i27498"]["mag_b"]), 9.4, .01)
near("magnitude 20 September", float(N["ac01754"]["mag_b"]), 8.82, .001); near("  error", float(N["ac01754"]["error"]), .22, .001)
near("magnitude 4 October", float(N["i27672"]["mag_b"]), 13.87, .001); near("  error", float(N["i27672"]["error"]), .11, .001)
near("magnitude 14 November", float(N["b28804"]["mag_b"]), 14.97, .001); near("  error", float(N["b28804"]["error"]), .24, .001)
near("limit 6 September", float(N["b28464"]["limit_b"]), 14.7, .001)
near("largest distance from the Gaia star (arcsec, below 2)", max(float(r["offset_from_gaia_arcsec"]) for r in N.values() if r["offset_from_gaia_arcsec"]), 1.6, .05)
near("telescopes that show it", len({r["telescope"] for r in N.values() if r["seen"] == "yes"}), 3, 0)
near("times brighter than today (17.2)", 10 ** (.4 * (17.2 - 8.82)), 2250, 30)
p = O["ZTF24aaadpke", "Gaia DR4"]; far = 1 / (float(p["value"]) + 3 * float(p["error"]))
near("smallest distance, 3 standard errors (kpc)", far, 3.7, .06); near("absolute magnitude at that distance", 8.82 - 5 * math.log10(far * 100), -4.05, .06)
near("shell after 125 years, 1000 km/s, 5 kpc (arcsec)", 1000 * 1.0227e-6 * 125 / 5000 * 206265, 5.3, .1)

print("2. UY Vol")
U = [r for r in tab("uy_vol_plates.csv") if float(r["error"]) < 1]
def pick(a, b, tel): return [r for r in U if a <= r["date_ut"] < b and r["telescope"].startswith(tel)]
q = pick("1933", "1937-05", "10-inch"); e = pick("1933", "1937-05", "8-inch")
near("plates 1933 to April 1937", len(q + e), 50, 0); near("  mean light", mean(q + e, "flux_b17")[0], 0, .05); near("  strongest (standard errors)", max(sig(r, "flux_b17") for r in q + e), 1.6, .45)
d = pick("1937-12", "1937-12-20", "8-inch"); near("8-inch plates December 1937", len(d), 2, 0)
near("  first (standard errors)", sig(d[0], "flux_b17"), 3.5, .05); near("  second", sig(d[1], "flux_b17"), 3.8, .05); near("  magnitude of the two", mag(mean(d, "flux_b17")[0], 17), 16.8, .05)
SE = [("winter 1937/38", "1937-12", "1938-05", 40, .64, .04, 17.5), ("February to May 1941", "1941-02-15", "1941-06", 21, 1.01, .05, 17.0), ("1942", "1942-01", "1942-06", 28, .53, .05, 17.7), ("March 1944", "1944-03", "1944-04", 10, .53, .07, 17.7)]
tot = len(d)
for n, a, b, k, f, s, m in SE:
    r = pick(a, b, "10-inch"); x = mean(r, "flux_b17"); tot += len(r)
    near(f"10-inch, {n}: plates", len(r), k, 0); near("  mean light", x[0], f, .01); near("  error", x[1], s, .006); near("  magnitude", mag(x[0], 17), m, .06)
    for c in ("control_a", "control_b"): near(f"  {c} (standard errors, below 2)", mean(r, c)[0] / mean(r, c)[1], 0, 2)
near("plates of the active periods", tot, 101, 0)
g = pick("1938-10", "1939-03", "10-inch"); near("October 1938 to February 1939: mean light", mean(g, "flux_b17")[0], 0, .07)
near("24 January 1941 (standard errors)", sig(pick("1941-01-24", "1941-01-25", "8-inch")[0], "flux_b17"), 0, .5)
z = pick("1945", "1950", "10-inch"); near("1945 to 1949: mean light", mean(z, "flux_b17")[0], 0, .06); near("  plates", len(z), 13, 0)
v = pick("1952", "1953", "8-inch"); near("plates of 1952", len(v), 2, 0); near("  first (standard errors)", sig(v[0], "flux_b17"), 3.4, .05); near("  second", sig(v[1], "flux_b17"), 4.3, .06)

print("3. PDS 35")
P = [r for r in tab("pds35_plates.csv") if r["colour"] == "blue"]; m = lambda a, b: [float(r["mag"]) for r in P if a <= r["date_ut"] < b]
near("plates before 1955", len(m("1890", "1955")), 307, 0); near("  median", median(m("1890", "1955")), 14.7, .05)
near("1971 to May 1979: median", median(m("1971", "1979-06")), 13.7, .05); near("27 and 28 May 1979", median(m("1979-05-27", "1979-05-29")), 13.8, .05); near("8 February 1981", median(m("1981-02-08", "1981-02-09")), 12.1, .05)
near("plates between those dates", len(m("1979-05-29", "1981-02-08")), 0, 0)
near("January to May 1983", median(m("1983-01", "1983-07")), 10.1, .05); near("8 February 1981 brighter than May 1979 by", median(m("1979-05-27", "1979-05-29")) - median(m("1981-02-08", "1981-02-09")), 1.7, .06)
near("Tycho", float(O["PDS 35", "Tycho-2"]["value"]), 10.4, .001)
near("objects", len(tab("objects.csv")), 3, 0)
print("ALL QUOTED NUMBERS REPRODUCED" if not bad else f"{bad} NUMBERS DO NOT MATCH"); sys.exit(bool(bad))
