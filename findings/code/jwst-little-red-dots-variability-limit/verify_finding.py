#!/usr/bin/env python3
"""Recompute the numbers quoted in the finding from the tables in this folder. Standard library only."""
import csv
import math
import re
from collections import Counter
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
PAGE = HERE.parents[1] / f"{HERE.name}.md"
YEAR = 365.25
LONG = {"F277W", "F356W", "F444W"}
OK = []


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}{': ' + str(detail) if detail != '' else ''}")
    OK.append(bool(ok))


def limit(rates):
    """95% upper limit f for zero detections: the product of (1 - f * rate) equals 0.05."""
    rates = list(rates)
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if sum(math.log1p(-mid * c) for c in rates) > math.log(0.05):
            lo = mid
        else:
            hi = mid
    return 100 * lo


sample, rows = table("lrd_sensitive_sample_65.csv"), table("lrd_epoch_pair_photometry.csv")
recovery, limits = table("recovery_by_significance.csv"), table("upper_limits.csv")
pairs = {}
for r in rows:
    pairs.setdefault((r["source_id"], r["pair"]), []).append(r)
num = lambda r, k: float(r[k])


def snr(r):
    return num(r, "mean_flux_njy") / num(r, "flux_change_error_njy")


def predicted(p, scale):
    """Expected significance of a change in the two most sensitive filters."""
    return [scale * s for s in sorted(map(snr, p), reverse=True)[:2]]


# --- sample ---------------------------------------------------------------------------------
check("360 usable image pairs of 274 sources", len(pairs) == 360 and len({k[0] for k in pairs}) == 274)
planned = 10**0.06 - 10**-0.06  # 0.30 mag, the definition fixed in advance
sensitive = {k: p for k, p in pairs.items() if predicted(p, planned)[0] >= 6.5 and predicted(p, planned)[1] >= 4.5}
ids = {k[0] for k in sensitive}
check("77 pairs of 65 sources are sensitive to 0.30 mag", len(sensitive) == 77 and len(ids) == 65)
check("the same pairs are marked in the table", {k for k, p in pairs.items() if p[0]["sensitive_pair"] == "1"} == set(sensitive))
check("the 65-source table lists the same sources", {r["source_id"] for r in sample} == ids and len(sample) == 65)
fields = Counter(r["field"] for r in sample)
check("seven fields", len(fields) == 7, ", ".join(f"{k} {v}" for k, v in fields.most_common()))
z = [num(r, "redshift") for r in sample]
check("redshifts 2.3 to 7.5, 31 spectroscopic", (round(min(z), 1), round(max(z), 1)) == (2.3, 7.5) and sum(r["redshift_type"] == "spectroscopic" for r in sample) == 31)

# --- time spans -----------------------------------------------------------------------------
longest = {s: max(num(p[0], "baseline_days") for k, p in sensitive.items() if k[0] == s) for s in ids}
check("longest pair per source matches the 65-source table", all(abs(longest[r["source_id"]] - num(r, "baseline_days_observed")) < 0.06 for r in sample))
years = [d / YEAR for d in longest.values()]
check("time spans 0.74 to 4.14 years, median 1.4", [f"{v:.2f}" for v in (min(years), max(years))] == ["0.74", "4.14"] and f"{median(years):.1f}" == "1.4")
rest = [longest[r["source_id"]] / (1 + num(r, "redshift")) for r in sample]
check("42 to 361 days in the sources' own time, median 93", (int(min(rest)), math.ceil(max(rest)), round(median(rest))) == (42, 361, 93), f"{min(rest):.1f} to {max(rest):.1f}, median {median(rest):.1f}")
check("47 sources span over one year and 25 over two", (sum(y > 1 for y in years), sum(y > 2 for y in years)) == (47, 25))
check("54 of 65 rest on two filters at 2.8 to 4.4 microns", sum({r["best_filter"], r["second_filter"]} <= LONG for r in sample) == 54)

# --- detections -----------------------------------------------------------------------------


def qualifies(p):
    """5 sigma and 0.25 mag in one filter, 3 sigma with the same sign in another. The image-shape test is not included."""
    out = []
    for r in p:
        f, d, e = (num(r, k) for k in ("mean_flux_njy", "flux_change_njy", "flux_change_error_njy"))
        lo, hi = sorted((f - d / 2, f + d / 2))
        out.append((d / e, 2.5 * math.log10(max(hi, e) / max(lo, e))))
    return any(abs(a) >= 5 and m >= 0.25 and any(j != i and a * b > 0 and abs(b) >= 3 for j, (b, _) in enumerate(out)) for i, (a, m) in enumerate(out))


check("0 of 77 sensitive pairs pass the brightness-change rule", not any(map(qualifies, sensitive.values())))
bad = []
for r in sample:
    p = max((p for k, p in sensitive.items() if k[0] == r["source_id"]), key=lambda p: num(p[0], "baseline_days"))
    best = sorted(p, key=snr, reverse=True)[:2]
    for q, pre in zip(best, ("", "second_")):
        got = [2.5 / math.log(10) * num(q, k) / num(q, "mean_flux_njy") for k in ("flux_change_njy", "flux_change_error_njy")]
        same = q["filter"] == r["best_filter" if not pre else "second_filter"]
        if not same or abs(got[0] - num(r, pre + "change_mag")) > 6e-4 or abs(got[1] - num(r, pre + "change_error_mag")) > 6e-4:
            bad.append((r["source_id"], q["filter"]))
check("changes in the two best filters match the fluxes for all 65", not bad, bad[:4] or "")
largest = max(abs(num(r, "change_mag")) for r in sample)
check("largest change in a best filter is 0.11 mag", f"{largest:.2f}" == "0.11", f"{largest:.3f}")
other = sorted({k[0] for k, p in pairs.items() if qualifies(p)})
check("LRD-065 alone passes the brightness rule elsewhere, and it is not one of the 65", other == ["LRD-065"] and "LRD-065" not in ids)

# --- limits ---------------------------------------------------------------------------------
injected, recovered = (sum(int(r[k]) for r in recovery) for k in ("injected", "recovered"))
check("344 of 360 simulated changes recovered", (injected, recovered) == (360, 344), f"{100 * recovered / injected:.1f}%")
check("recovery rates used are (k + 1/2) / (n + 1)", all(abs((int(r["recovered"]) + 0.5) / (int(r["injected"]) + 1) - num(r, "recovery_rate_used")) < 1e-6 for r in recovery))
rate = {}
for (s, _), p in sensitive.items():
    second = predicted(p, planned)[1]
    c = [num(r, "recovery_rate_used") for r in recovery if second >= num(r, "predicted_significance_min")][-1]
    rate[s] = max(rate.get(s, 0), c)
check("recovery rates match the 65-source table", all(abs(rate[r["source_id"]] - num(r, "recovery_rate_used")) < 1e-6 for r in sample))
main, n = limit(rate.values()), len(rate)
check("main result: 0 of 65, at most 4.733% (95%)", f"{main:.3f}" == "4.733", f"{main:.4f}%")
abell = {r["source_id"] for r in sample if r["field"] == "Abell 2744"}
effective = sum(rate.values())  # 61.9 sources
named = {
    "exact binomial, recovery by significance": main,
    "planned fractional estimate": 100 * (1 - 0.05 ** (1 / effective)),
    "Poisson approximation": -100 * math.log(0.05) / effective,
    "perfect recovery (Clopper-Pearson)": 100 * (1 - 0.05 ** (1 / n)),
    "exact binomial, without Abell 2744": limit(c for s, c in rate.items() if s not in abell),
}
zed = {r["source_id"]: num(r, "redshift") for r in rows if r["redshift"]}
wrong, done, skipped = [], 0, []
for r in limits:
    name = r["calculation"]
    if name in named:
        value = named[name]
    elif name.endswith("uniform recovery 344/360"):
        contrast = 2 * math.tanh(0.2 * math.log(10) * num(r, "minimum_change_mag"))
        found = set()
        for (s, _), p in pairs.items():
            days = num(p[0], "baseline_days")
            if r["baseline_frame"] == "rest":
                days = days / (1 + zed[s]) if s in zed else -1
            best, second = predicted(p, contrast)
            if days >= num(r, "minimum_baseline_days") and best >= 6.5 and second >= 4.5:
                found.add(s)
        value = limit([344 / 360] * len(found)) if len(found) == int(r["sensitive_sources"]) else math.nan
    else:
        skipped.append(name)
        continue
    done += 1
    if not abs(value - num(r, "upper_limit_95_percent")) < 2e-4:
        wrong.append((name, r["minimum_change_mag"], value))
check(f"{done} of {len(limits)} limits in upper_limits.csv reproduced", not wrong and done == 23, wrong or f"not recomputed: {', '.join(skipped)}")

# --- page -----------------------------------------------------------------------------------
if PAGE.is_file():
    text = PAGE.read_text(encoding="utf-8")
    plotted = [tuple(map(float, m)) for m in re.findall(r"^ +- \[([\d.]+), (-?[\d.]+), ([\d.]+)\]\n", text, re.M)]
    want = [(round(num(r, "baseline_days_observed") / YEAR, 3), num(r, "change_mag"), num(r, "change_error_mag")) for r in sample]
    check("the 65 plotted points match the table", sorted(plotted) == sorted(want), f"{len(plotted)} points")
print("Quoted from the Zenodo note, not recomputable from these tables: 926 published sources, 30 of 31 transients (24 confirmed), 3 of 17,363 field sources.")
print(f"{sum(OK)}/{len(OK)} checks passed")
raise SystemExit(0 if all(OK) else 1)
