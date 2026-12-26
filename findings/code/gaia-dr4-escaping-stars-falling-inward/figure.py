#!/usr/bin/env python3
"""Draw checks.png from results.json (needs matplotlib)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__))
r = json.load(open(os.path.join(H, "results.json")))
n = r["published"]["stars"]; m = list(r["bound_model"].values())
rng = lambda k: (min(a[k] for a in m) * 100, max(a[k] for a in m) * 100)
disc = [v for k, v in r["escapers"].items() if k.startswith("disc")]
span = lambda q: (min(v[q] for v in disc) * 100, max(v[q] for v in disc) * 100)
rows = [("Escaping, from the Galactic centre", *[(100 * r["escapers"]["galactic centre"][k],) * 2 for k in ("inward", "los_share_above_0p5")]),
        ("Escaping, from the disc", span("inward"), span("los_share_above_0p5")),
        (f"The {n} published stars", *[(100 * r["published"][k] / n,) * 2 for k in ("inward", "los_share_above_0p5")]),
        ("Bound stars with distance errors", rng("inward"), rng("los_share_above_0p5"))]
bg, ink, mut = "#191919", "#efefef", "#9c9c9c"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 11, "text.color": ink})
fig, ax = plt.subplots(1, 2, figsize=(10, 3.7), facecolor=bg, sharey=True)
for j, (a, t) in enumerate(zip(ax, ("Falling towards the Galactic centre", "Moving mostly along our line of sight"))):
    a.set_facecolor(bg); a.set_title(t, loc="left", fontsize=12.5, fontweight="semibold", color=ink, pad=12)
    for y, row in enumerate(rows):
        lo, hi = row[j + 1]; c = "#e76624" if y == 2 else "#338ced"
        a.barh(y, (lo + hi) / 2, height=.42, color=c)
        if hi > lo: a.plot([lo, hi], [y, y], color=ink, lw=2, solid_capstyle="round")
        a.text(hi + 1.5, y, f"{lo:.0f}%" if hi == lo else f"{lo:.0f} to {hi:.0f}%", va="center", color=ink)
    a.set_xlim(0, 72); a.invert_yaxis() if j == 0 else None
    a.set_yticks(range(4), [q[0] for q in rows]); a.tick_params(colors=mut, length=0, labelsize=10); a.set_xticks([])
    for s in a.spines.values(): s.set_visible(False)
    a.axvline(0, color="#444444", lw=1)
for t, w in zip(ax[0].get_yticklabels(), (0, 0, 1, 0)): t.set_color(ink); t.set_fontweight("semibold" if w else "normal")
fig.text(.01, .02, "Share of stars. White bars: range over versions of each model. Line of sight: more than half of the total speed.", color=mut, fontsize=9)
fig.tight_layout(rect=(0, .06, 1, 1), w_pad=3)
out = os.path.join(H, "..", "..", "assets", os.path.basename(H), "checks.png")
fig.savefig(out if os.path.isdir(os.path.dirname(out)) else os.path.join(H, "checks.png"), dpi=110, facecolor=bg)
