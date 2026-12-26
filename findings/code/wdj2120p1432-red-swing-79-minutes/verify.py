"""Recompute every number quoted in the entry from the tables beside this file and compare it with the text.
Standard library only, about ten seconds. Exit code 1 if anything disagrees.   python3 verify.py"""
import csv, math, random, re, statistics as st, sys
from pathlib import Path
H = Path(__file__).resolve().parent
MD = H.parent.parent / (H.name + ".md")
read = lambda n: list(csv.DictReader(open(H / n)))
P = 78.72596 / 1440        # days: ZTF's period
T0 = 58500.0
ok = True


def solve(M, v):
    n = len(v); A = [r[:] + [x] for r, x in zip(M, v)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(A[k][i])); A[i], A[p] = A[p], A[i]
        for k in range(n):
            if k != i:
                f = A[k][i] / A[i][i]; A[k] = [a - f * b for a, b in zip(A[k], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]


def sine(D, per, ph=0.0, harm=1):
    """weighted fit of a constant and sines; returns coefficients, covariance (errors enlarged if chi2 per point > 1), chi2"""
    n = 1 + 2 * harm; M = [[0.0] * n for _ in range(n)]; v = [0.0] * n; X = []
    for t, y, e in D:
        a = 2 * math.pi * ((t - T0) / per - ph); r = [1.0] + [f(k * a) for k in range(1, harm + 1) for f in (math.cos, math.sin)]; w = 1 / e ** 2; X.append((r, y, w))
        for i in range(n):
            v[i] += w * r[i] * y
            for j in range(n): M[i][j] += w * r[i] * r[j]
    c = solve(M, v); chi = sum(w * (y - sum(a * b for a, b in zip(r, c))) ** 2 for r, y, w in X); s = max(1.0, chi / max(1, len(D) - n))
    C = [solve(M, [1.0 if i == j else 0.0 for i in range(n)]) for j in range(n)]
    return c, [[s * C[j][i] for j in range(n)] for i in range(n)], chi


def free(D, per):          # full swing, error, phase of the faintest point, error; phase free
    c, C, _ = sine(D, per); h = math.hypot(c[1], c[2])
    s = math.sqrt(c[1] ** 2 * C[1][1] + c[2] ** 2 * C[2][2] + 2 * c[1] * c[2] * C[1][2]) / h
    q = math.sqrt(c[2] ** 2 * C[1][1] + c[1] ** 2 * C[2][2] - 2 * c[1] * c[2] * C[1][2]) / h ** 2 / 2 / math.pi
    return 2 * h, 2 * s, (math.atan2(c[2], c[1]) / 2 / math.pi) % 1, q


def fixed(D, per, ph):     # full swing in step with a given phase
    c, C, _ = sine(D, per, ph); return 2 * c[1], 2 * math.sqrt(C[1][1])


def diff(a, b): d = a[0] - b[0]; s = math.hypot(a[1], b[1]); return d, s, d / s
def mean(a, b): w = 1 / a[1] ** 2, 1 / b[1] ** 2; return (a[0] * w[0] + b[0] * w[1]) / sum(w), sum(w) ** -.5
def load(n, **k): 
    D = {}
    for r in read(n):
        if all(r[a] == b for a, b in k.items()): D.setdefault(r["band"], []).append((float(r["mjd_tdb_sun"]), float(r["change_mag"]), float(r["error_mag"])))
    return D


Z, S = load("ztf.csv"), load("panstarrs.csv"); N = {}
print("points", {b: len(v) for b, v in Z.items()}, {b: len(v) for b, v in S.items()})
# period: ZTF red light alone, near the period and at its daily echoes; Gaia DR4's own number
f0 = 1 / P; T = Z["r"][-1][0] - Z["r"][0][0]
scan = lambda c, w, n: min((sine(Z["r"], 1 / f)[2], f) for f in (c + w * (2 * k / n - 1) for k in range(n + 1)))
best = min(scan(f0 + a * 1.0027379, 2.5 / T, 50) for a in (-2, -1, 0, 1, 2)); best = scan(best[1], .15 / T, 60)
gf = float(read("gaia_dr4_period.csv")[0]["model_frequency_per_day"]); N["ztf_period"], N["gaia_period"] = 1440 / best[1], 1440 / gf
print("period: ZTF r %.4f min, Gaia DR4 table %.4f min" % (N["ztf_period"], N["gaia_period"]))
# swings, each colour by itself
Zf = {b: free(Z[b], P) for b in "gr"}; Sf = {b: free(S[b], P) for b in "gr"}
ph = free(Z["g"] + Z["r"], P)[2]
Zp, Sp = {b: fixed(Z[b], P, ph) for b in "gri"}, {b: fixed(S[b], P, ph) for b in "griz"}
for n, a, b in (("ZTF", Zf, Zp), ("Pan-STARRS", Sf, Sp)):
    print(n, "free phase", {k: "%.3f+-%.3f ph %.3f+-%.3f" % v for k, v in a.items()}, "| in step", {k: "%.3f+-%.3f" % v for k, v in b.items()})
G = [(float(r["mjd_tcb_sun"]), float(r["g_mag"]), float(r["error_mag"])) for r in read("gaia_dr4.csv")]; gs = free(G, P); print("Gaia G %.3f+-%.3f phase %.3f+-%.3f" % gs)
ri, rizo, rib = diff(Sp["r"], Sp["i"]), diff(Zp["r"], Zp["i"]), diff(mean(Zp["r"], Sp["r"]), mean(Zp["i"], Sp["i"]))
rgz, rgs = diff(Zp["r"], Zp["g"]), diff(Sp["r"], Sp["g"]); print("r-i: Pan-STARRS %.3f+-%.3f (%.2f sigma), ZTF (%.2f), both %.3f+-%.3f (%.2f)" % (*ri, rizo[2], *rib), "| r-g: ZTF %.3f+-%.3f (%.2f), Pan-STARRS (%.2f)" % (*rgz, rgs[2]))
i2 = mean(Zp["i"], Sp["i"]); up = lambda q: max(q[0], 0) + 1.645 * q[1]; print("i, 95%% limits: ZTF %.3f, Pan-STARRS %.3f, both %.3f" % (up(Zp["i"]), up(Sp["i"]), up(i2)))
# halves of ZTF, folded with Gaia's period
HV = [free([x for x in Z["r"] if (x[0] < 59396) == k], 1440 / N["gaia_period"] and N["gaia_period"] / 1440) for k in (True, False)]
eg = 2 * math.sqrt(3) * free(G, N["gaia_period"] / 1440)[3] / (G[-1][0] - G[0][0]); tm = [st.mean(x[0] for x in Z["r"] if (x[0] < 59396) == k) for k in (True, False)]
dp = (HV[1][2] - HV[0][2] + .5) % 1 - .5; sp = math.sqrt(HV[0][3] ** 2 + HV[1][3] ** 2 + (eg * (tm[1] - tm[0])) ** 2); print("halves r: %.3f+-%.3f, %.3f+-%.3f, phase difference %.3f+-%.3f" % (*HV[0][:2], *HV[1][:2], dp, sp))
c, C, _ = sine(Z["r"], P, 0, 2); h2 = 2 * math.hypot(c[3], c[4]); print("second hump in r %.3f+-%.3f" % (h2, 2 * math.sqrt(C[3][3])))
# Pan-STARRS g and r against 5,000 random periods
rnd = random.Random(228); gr = lambda per: sine(S["g"], per)[2] + sine(S["r"], per)[2]; c0 = gr(P); good = sum(gr(1 / rnd.uniform(1, 60)) <= c0 for _ in range(5000)); print("random periods as good in Pan-STARRS g+r: %d of 5000" % good)
# comparison stars
K = read("comparison_ztf.csv"); test = [k for k in K if k["testable"] == "yes"]; lim = rgz[2]
bad = [k for k in test if (float(k["r_swing_at_78p7min"]) >= 5 * float(k["r_err"]) and float(k["r_minus_g_sigma"]) >= lim) or (float(k["own_r_swing"]) >= 5 * float(k["own_r_err"]) and float(k["own_r_minus_g_sigma"]) >= lim)]
near = max(test, key=lambda k: float(k["own_r_minus_g_sigma"])); print("comparison stars", len(K), "testable", len(test), "like ours", len(bad), "| closest %.2f sigma (ours %.2f) at %s min, swing %s" % (float(near["own_r_minus_g_sigma"]), lim, near["own_best_period_min"], near["own_r_swing"]), "| strongest r at our period %.1f sigma" % max(float(k["r_swing_at_78p7min"]) / float(k["r_err"]) for k in test))
ids = sorted({r["gaia_dr3_id"] for r in read("comparison_panstarrs.csv")}); W = [load("comparison_panstarrs.csv", gaia_dr3_id=i) for i in ids]; z = [diff(fixed(w["r"], P, ph), fixed(w["i"], P, ph))[2] for w in W]
print("Pan-STARRS r-i of %d stars at our period: rms %.2f sigma, largest %.2f" % (len(W), math.sqrt(st.mean(x * x for x in z)), max(z)))
pl = 0; n = 0
for w in W:
    for _ in range(150):
        f = rnd.random(); q = [fixed([(t, y + .095 * math.cos(2 * math.pi * ((t - T0) / P - f)), e) for t, y, e in w[b]], P, f) for b in "ri"]; n += 1; pl += diff(*q)[2] >= ri[2]
print("one-colour waves of 0.19 mag planted: %d, r-i as strong as ours: %d" % (n, pl))
# colours and brightness
bb = lambda lam, tt: -2.5 * math.log10(lam ** -3 / math.expm1(14387.7 / (lam * tt))); cs = read("colours.csv")
smooth = {}
for r in cs[:2]:
    q = float(r["g"]) - float(r["r"]); tt = min(range(6000, 60000, 50), key=lambda x: abs(bb(.481, x) - bb(.617, x) - q)); smooth[r["survey"][:3]] = (float(r["r"]) - float(r["i"]), bb(.617, tt) - bb(.752, tt)); print(r["survey"], "g-r %.2f r-i %.2f, smooth (blackbody) spectrum of the same g-r: %.2f" % (q, *smooth[r["survey"][:3]]))
plx, epl, gm = 2.4200, .4597, 19.9881; MG = lambda p: gm + 5 * math.log10(p / 100); print("distance %.0f pc (%.0f to %.0f), absolute magnitude %.1f (%.1f to %.1f)" % (1000 / plx, 1000 / (plx + epl), 1000 / (plx - epl), MG(plx), MG(plx - epl), MG(plx + epl)))

text = MD.read_text().replace("\u2212", "-") if MD.exists() else ""
pm = lambda v, n=2: f"{v[0]:.{n}f} ± {v[1]:.{n}f}"
Q = {"period of ZTF": "%.3f minutes" % N["ztf_period"], "period of Gaia": "%.3f" % N["gaia_period"], "table green": f"| Green (g) | {pm(Zp['g'])} | {pm(Sp['g'])} |", "table red": f"| Red (r) | {pm(Zp['r'])} | {pm(Sp['r'])} |",
     "table i": f"| Near infrared (i) | {pm(Zp['i'])} | {pm(Sp['i'])} |", "table z": f"{pm(Sp['z'])}", "Gaia swing": f"{gs[0]:.2f} mag", "i limit": "%.2f mag" % up(i2), "r-i Pan-STARRS alone": "%.1f sigma" % ri[2], "r-i both": "%.1f sigma" % rib[2], "r-g ZTF": "%.1f sigma" % rgz[2], "r-g Pan-STARRS": "%.1f sigma" % rgs[2],
     "half 1": pm(HV[0][:2]), "half 2": pm(HV[1][:2]), "random periods": "none of 5,000", "testable": f"{len(test)} comparison stars", "planted": f"{n:,}", "r-i Pan-STARRS colour": "%.2f" % smooth["Pan"][0], "r-i SDSS colour": "%.2f" % smooth["SDS"][0], "smooth colour": "%.1f" % smooth["Pan"][1],
     "absolute magnitude": "%.1f" % MG(plx), "distance": "%d light-years" % (round(1000 / plx * 3.2616, -2)), "points r": f"{len(S['r'])}", "visits ZTF": f"{len(Z['g']) + len(Z['r']) + len(Z['i']):,}"} 
for k, v in Q.items():
    hit = v in text; ok &= hit; print("ok  " if hit else "MISSING", k, "->", v)
for k, v in (("no comparison star like ours", not bad), ("no planted wave like ours", pl == 0), ("no random period as good", good == 0), ("phase of halves agrees", abs(dp) < sp), ("one hump only", h2 < 3 * 2 * math.sqrt(C[3][3]))): ok &= v; print("ok  " if v else "FAILS", k)
print("ALL NUMBERS AGREE" if ok else "MISMATCH"); sys.exit(0 if ok else 1)
