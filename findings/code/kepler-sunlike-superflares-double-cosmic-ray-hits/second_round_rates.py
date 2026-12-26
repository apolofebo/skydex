#!/usr/bin/env python3
"""Second round: superflare rates per 1,000 years from the new Kepler and TESS searches.

Reads second_round.json (flares per star in energy bins, star-years, share of planted flares found) and prints every
rate quoted on the page. Needs numpy only. Usage: python3 second_round_rates.py [--json out.json]
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "second_round.json")))
SLOPES = np.array(D["slopes"])
PRIOR = np.exp(-0.5 * ((SLOPES - 1.9) / 0.5) ** 2)  # weak prior on the slope of the energy distribution
DURATION = (0.89, 1.29)  # share found when the planted flare lengths are made flat or longer, against the mix used


def slope_weights(counts, eff):
    p = eff / eff.sum(1, keepdims=True)
    like = (counts * np.log(p + 1e-9)).sum(1)
    w = np.exp(like - like.max()) * PRIOR
    return w / w.sum()


def kepler(group, strong=False, snr=12, pixel=(114, 16), draws=6000, seed=8):
    """Best value and draws. The star, not the flare, is the unit: gamma for the number of flaring stars, Bayesian bootstrap over their flares."""
    rng = np.random.default_rng(seed)
    eff = np.array(D["efficiency"][str(snr)]["strong" if strong else "all"])
    c = np.array(group["strong_flares_per_star" if strong else "flares_per_star"], float).reshape(-1, eff.shape[1])
    keep, keep_draws = 1.0, np.ones(draws)
    if "ordinary_searched" in group:
        a, n = group["ordinary_with_short_period"], group["ordinary_searched"]
        keep, keep_draws = 1 - a / n, 1 - rng.beta(a + 0.5, n - a + 0.5, draws)
    years, found = group["star_years"], eff.sum(1)
    kept = pixel[0] / sum(pixel)
    w = slope_weights(c.sum(0), eff)
    best = 1e3 * c.sum() / (years * keep) * (w / (found * kept * np.mean(DURATION))).sum()
    out = np.empty(draws)
    for i in range(draws):
        x = rng.dirichlet(np.ones(len(c))) @ c * rng.gamma(len(c) + 0.5)
        s = rng.choice(len(SLOPES), p=slope_weights(x, eff))
        out[i] = 1e3 * x.sum() / (years * keep_draws[i]) / (found[s] * rng.beta(pixel[0] + 1, pixel[1] + 1) * rng.uniform(*DURATION))
    return int(c.sum()), len(c), years * keep, best, out


def tess(group, strong=False, draws=20000, seed=8):
    rng = np.random.default_rng(seed)
    c = np.array(group["strong_flares_per_star" if strong else "flares_per_star"], float)
    e = D["tess_efficiency"]["strong" if strong else "all"]
    x = rng.gamma(len(c) + 0.5, 1, draws) * (rng.dirichlet(np.ones(len(c)), draws) @ c)
    return int(c.sum()), len(c), group["star_years"], 1e3 * c.sum() / group["star_years"] / e, 1e3 * x / group["star_years"] / e / rng.normal(1, 0.12, draws)


def main():
    res = {}

    def show(name, r, years=None):
        n, k, y, best, d = r
        lo, hi = np.percentile(d, [2.5, 97.5])
        res[name] = dict(flares=n, stars=k, star_years=round(y), rate=round(best, 2), low=round(lo, 2), high=round(hi, 2))
        print(f"{name:62s} {n:4d} flares, {k:3d} stars, {y:7.0f} yr: {best:6.2f} ({lo:.2f} to {hi:.2f})")

    for strong, tag in ((False, "1e34-1e35"), (True, "3e34-1e35")):
        print(f"\nQuiet stars, 5500 to 6000 K, flares of {tag} erg per 1,000 years (95% range)")
        for name, g in D["groups"].items():
            show(f"Kepler, {name.strip()} [{tag}]", kepler(g, strong))
        for name, g in D["tess"].items():
            show(f"TESS, {name}, any rotation [{tag}]", tess(g, strong))
        pool = [kepler(v, strong, v["snr"], v["pixel_kept_lost"], 1000, i)[4] for i, v in enumerate(D["variants"])]
        lo, hi = np.percentile(np.concatenate(pool), [2.5, 97.5])
        res[f"main group, pooled over {len(pool)} choices of the analysis [{tag}]"] = dict(low=round(lo, 2), high=round(hi, 2))
        print(f"main group, pooled over {len(pool)} choices of pixel rule, S/N cut and period limit: {lo:.2f} to {hi:.2f}")
    print("\nMean light of published events, brightest reading = 1")
    for v, s in D["light_curve_shape"].items():
        print(f"{v:10s} {s['events']:4d} events", s["mean"], "+-", s["error"], f"| found {s['found']}, pass all tests {s['pass_all_tests']}")
    if "--json" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)


if __name__ == "__main__":
    main()
