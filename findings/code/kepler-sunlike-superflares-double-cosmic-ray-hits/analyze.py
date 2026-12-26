"""Recompute the numbers of the entry.

python3 analyze.py
    uses only the files in this folder. Shares of real flares are refitted from the stored histograms; their errors are the stored ones.
python3 analyze.py science.adl5441_data_s1.txt science.adl5441_data_s2.txt
    also rebuilds the histograms and errors for each group of stars from your own copy of Data S1 and S2 of Vasilyev et al. (2024).
    The published star numbers, times and energies are not repeated here: flares.csv names each flare by its row in Data S2.
"""
import csv, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(HERE, f))))
F, D, P, I = rd("flares.csv"), rd("days.csv"), rd("planted_flares.csv"), json.load(open(os.path.join(HERE, "inputs.json")))
col = lambda k: np.array([float(r[k]) if r[k] not in ("", "nan") else np.nan for r in F])
p, dchi, fade, clean = col("p_star"), col("dchi2_star_minus_pixel"), col("fade"), col("gaia_dr4_binary_or_ruwe") == 0
bins, hit = np.array(I["p_bins"]), np.array(I["template_double_hit"])
grid = np.linspace(0, 1, 1001)
out = {}


def histogram(m):
    return np.r_[np.histogram(p[m][dchi[m] < 0], bins)[0], np.histogram(p[m][dchi[m] >= 0], bins)[0]]


def share(h, fademean):
    """Real share: pixel shape (listed flares with a third bright reading as template), the same with planted flares, fading after the pair."""
    fit = lambda t: float(grid[int(np.argmax([(h * np.log(x * np.array(t) + (1 - x) * hit + 1e-12)).sum() for x in grid]))])
    return fit(I["template_star"]), fit(I["template_planted"]), (fademean - I["fade_double_hit"]) / (I["fade_star"] - I["fade_double_hit"])


if len(sys.argv) == 3:
    s1 = {int(r[0]): (float(r[3]), float(r[2])) for r in (l.split() for l in open(sys.argv[1]).readlines()[1:])}
    s2 = [l.split() for l in open(sys.argv[2]).readlines()[1:]]
    row = col("data_s2_row").astype(int) - 1
    kic = np.array([int(s2[i][0]) for i in row])
    E = np.array([float(s2[i][3]) for i in row])
    teff, prot = np.array([s1[k] for k in kic]).T
    nlist = np.array([(kic == k).sum() for k in kic])
    e34 = (E >= 1e34) & (E < 1e35)
    top = (E >= 3e34) & (E < 1e35)
    sun = (teff >= 5500) & (teff <= 6000) & (col("star_varies_below_0p3_percent") > 0)
    rot = sun & (prot >= 20) & (prot <= 30)
    allf = np.ones(len(F), bool)
    G = {"every listed flare": allf, "stars with one listed flare": nlist == 1, "stars with two": nlist == 2, "stars with three or more": nlist >= 3}
    for lab, m in (("all stars", allf), ("5500 to 6000 K, quiet", sun)):
        for el, em in (("1e34 to 1e35 erg", e34), ("3e34 to 1e35 erg", top)):
            G[lab + ", " + el] = m & em
            G[lab + ", " + el + ", no Gaia DR4 companion"] = m & em & clean
            G[lab + ", " + el + ", stars with one or two listed flares"] = m & em & (nlist <= 2)
    G["rotation 20 to 30 days, 1e34 to 1e35 erg"] = rot & e34
    I["groups"] = {}
    for name, m in G.items():
        # errors from resampling whole stars, because a few stars flare many times
        idx, rng = np.where(m)[0], np.random.default_rng(1)
        ks = np.unique(kic[idx])
        of = {k: idx[kic[idx] == k] for k in ks}
        b = []
        for _ in range(200):
            j = np.concatenate([of[k] for k in rng.choice(ks, len(ks))])
            v = share(histogram(j), np.nanmean(fade[j]))
            b.append([*v, v[0] * len(j) / len(idx)])
        I["groups"][name] = dict(flares=len(idx), stars=len(ks), histogram=histogram(idx).tolist(), mean_fade=float(np.nanmean(fade[idx])), errors=np.round(np.std(b, 0), 4).tolist())
    json.dump(I, open(os.path.join(HERE, "inputs.json"), "w"), indent=1)

for name, g in I["groups"].items():
    v = share(np.array(g["histogram"]), g["mean_fade"])
    out[name] = dict(flares=g["flares"], share_pixels=[round(v[0], 3), g["errors"][0]], share_pixels_planted_template=[round(v[1], 3), g["errors"][1]], share_fading=[round(v[2], 3), g["errors"][2]])


def found(stars, lo, hi, slope):
    """Listed over true number of flares between two energies, for planted flares with N(>E) falling as E^-(slope-1); one value for each realistic shape.
    A flare is counted at its measured energy. The 16% of flares lost to gaps and curve ends at any energy are not corrected, as in the paper."""
    res = []
    for sh in sorted({r["flare_shape"] for r in P if r["flare_shape"][0].isdigit()}, key=lambda s: int(s.split()[0])):
        q = [r for r in P if r["stars"] == stars and r["flare_shape"] == sh]
        le, fr = np.array([float(r["log10_energy_erg"]) for r in q]), np.array([float(r["fraction_found"]) for r in q])
        sh_ = np.array([float(r["median_log10_measured_minus_true"] or 0) for r in q])
        x = np.linspace(33.6, 35.6, 2001)
        w, f, mm = 10 ** (-(slope - 1) * (x - 34)), np.interp(x, le, fr) / fr[-4:].mean(), x + np.interp(x, le, sh_)
        res.append((w * f)[(mm >= lo) & (mm < hi)].sum() / w[(x >= lo) & (x < hi)].sum())
    return res


S, R, bg = I["stars"], I["published_rate_per_year"], I["published_background_factor"]
for lab, rate, ns, nc in (("all stars", R["all"], S["all"], S["all_clean"]), ("5500 to 6000 K, quiet", R["sunlike"], S["sunlike"], S["sunlike_clean"])):
    n34 = I["groups"][lab + ", 1e34 to 1e35 erg"]["flares"]
    for el, lo in (("1e34 to 1e35 erg", 34.0), ("3e34 to 1e35 erg", math.log10(3e34))):
        mid = float(np.mean(found(lab, lo, 35, 2.0)))
        rng_ = [x for sl in (1.5, 2.0, 2.5) for x in found(lab, lo, 35, sl)]
        for tail, scale in (("", 1.0), (", no Gaia DR4 companion", ns / nc), (", stars with one or two listed flares", 1.0)):
            g, o = I["groups"][lab + ", " + el + tail], out[lab + ", " + el + tail]
            # the published rate carries a factor 0.8 for background flares: take it out before applying the real share
            k = 1e3 * rate / bg * g["flares"] / n34 * scale
            seen, es = k * o["share_pixels"][0], k * g["errors"][3]
            o["published_per_1000_yr"] = round(1e3 * rate * I["groups"][lab + ", " + el]["flares"] / n34, 2)
            o["seen_per_1000_yr"] = [round(seen, 2), round(es, 2)]
            o["fraction_found"] = [round(float(v), 2) for v in (mid, min(rng_), max(rng_))]
            # range: flare shape and energy slope, with the counting error added in quadrature (in the logarithm)
            # plus the difference between the three ways to measure the share
            up, dn = math.hypot(math.log(mid / min(rng_)), es / seen, math.log(max(1, o["share_fading"][0] / o["share_pixels"][0]))), math.hypot(math.log(max(rng_) / mid), es / seen, math.log(o["share_pixels"][0] / o["share_pixels_planted_template"][0]))
            c = seen / mid
            o["corrected_per_1000_yr"] = [round(c, 2), round(c * math.exp(-dn), 2), round(c * math.exp(up), 2)]
            o["once_per_years"] = [round(1e3 / c), round(1e3 / c * math.exp(-up)), round(1e3 / c * math.exp(dn))]
g = out["rotation 20 to 30 days, 1e34 to 1e35 erg"]
g["seen_per_1000_yr"] = [round(7.70 / bg * g["share_pixels"][0], 2), round(7.70 / bg * I["groups"]["rotation 20 to 30 days, 1e34 to 1e35 erg"]["errors"][3], 2)]

for g, v in I["binaries"].items():
    f = v["gaia_dr4_binaries"] / v["stars"]
    out["Gaia DR4 binaries, " + g] = [v["stars"], round(100 * f, 1), round(100 * math.sqrt(f * (1 - f) / v["stars"]), 1)]

b = I["published_background_test"]
for lab, q in (("assumed in the paper", b["p_assumed"]), ("measured on real pairs of hits", b["p_measured"])):
    out["contamination from the paper's equation S17, p " + lab] = round(b["outside"] / b["inside"] * q / (1 - q), 2)

# listed flares per day against particle hits, only days that stayed in the list
absent = {"1231", "1232", "250"}  # no flares shown in the paper's Figure S2; two storm days and one instrument glitch
kept = [(float(r["hits_times_normal"]), int(r["published"]), int(r["readings"])) for r in D if r["hits_times_normal"] and int(r["readings"]) >= 30 and int(r["dropped_by_the_paper"]) == 0 and r["day_bkjd"] not in absent]
h, n, c = np.array(kept).T
base = n[h < 1.1].sum() / c[h < 1.1].sum()
for lo, hi in ((1.1, 1.25), (1.25, 1.5), (1.5, 2.5), (1.25, 2.5)):
    m = (h >= lo) & (h < hi)
    out["listed flares on kept days with %.4g to %.4g times normal hits" % (lo, hi)] = dict(days=int(m.sum()), listed=int(n[m].sum()), expected=round(float(base * c[m].sum()), 1), mean_square_of_hits=round(float((h[m] ** 2).mean()), 2))
out["flares on the 11 days the paper dropped"] = sum(int(r["dropped_by_the_paper"]) for r in D)

json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
for k, v in out.items():
    print(k, v)
