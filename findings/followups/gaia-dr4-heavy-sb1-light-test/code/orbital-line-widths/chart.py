"""Observed rank statistics, epoch widths and one archived APOGEE profile."""

from profile_fig import *

t = pd.read_csv("catalog.csv").dropna(subset=["rho"])
a = t[t["sample"] == "validation"]
b = t[t["sample"].str.startswith("mass")]
sid = 2510368050474698880
d = pd.read_csv("daily.csv").query("source_id==@sid")
raw = pd.read_csv("extra_ccf.csv").query("58055<mjd<58056")
f = plt.figure(figsize=(13.5, 9.4), facecolor=paper)
f.text(
    0.065,
    0.943,
    "GAIA DR4   /   APOGEE                         BINARY ORBITS",
    color=blue,
    size=12,
    weight="bold",
)
f.text(
    0.065,
    0.874,
    "How well does line width track orbital motion?",
    size=26,
    weight="bold",
)
f.text(
    0.065,
    0.822,
    "In double-lined binaries, the link is strongest when the centre of light traces a small orbit.",
    size=14,
    color=gray,
)
for i, (g, y, name) in enumerate(
    [(a, 0.499, "92 double-lined binaries"), (b, 0.154, "94 high mass functions")]
):
    ax = f.add_axes([0.088, y, 0.38, 0.235])
    ax.set_title(name, loc="left", size=14, pad=11, weight="bold")
    ax.axhline(0, lw=0.9, c=light)
    ax.axvline(1, lw=1, c=gray, ls=":")
    ax.set(
        xlim=(0, 1.42),
        ylim=(-1, 1.08),
        ylabel="Width correlation",
        yticks=[-1, -0.5, 0, 0.5, 1],
    )
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1, 1.25])
    if i == 1:
        ax.set_xlabel("Photocentre orbit / inferred stellar orbit")
    ax.scatter(
        g.R,
        g.rho,
        color=blue if i == 0 else gray,
        alpha=0.84,
        s=34,
        edgecolor=paper,
        linewidth=0.6,
    )
    if not i:
        w = g.query("source_id==@sid").iloc[0]
        ax.scatter(w.R, w.rho, color=red, marker="D", edgecolor=paper, s=77)
    ax.text(
        0.03,
        0.06,
        f"Spearman  {g.R.corr(g.rho, method='spearman'):.2f}",
        color=ink,
        size=11,
        transform=ax.transAxes,
    )
f.text(0.558, 0.775, "◆  2M01440222+0106154", color=red, size=14, weight="bold")
ax = f.add_axes([0.57, 0.534, 0.36, 0.20])
ax.errorbar(
    d.offset,
    d.vbroad,
    yerr=d.vbroad_error,
    fmt="o",
    ms=6,
    c=red,
    mec=paper,
    ecolor="#d6a697",
    elinewidth=1.2,
)
ax.set(
    xlabel="Predicted speed from systemic velocity (km/s)",
    ylabel="Gaia width (km/s)",
    ylim=(0, 55),
    xlim=(0, 12),
)
ax.text(0.03, 0.86, "19 dates  •  Spearman  +0.93", transform=ax.transAxes, size=11)
ax = f.add_axes([0.57, 0.154, 0.36, 0.209])
ax.set_title(
    "APOGEE spectrum  /  MJD 58055", loc="left", size=13, pad=11, weight="bold"
)
r = pd.read_csv("margins.csv").iloc[0]
g = r.center_of_mass_velocity
lim = r.K * (1 + r.eccentricity)
ax.axvspan(g - lim, g + lim, color="#d7e3f5")
ax.plot(raw.v, raw.ccf, c=red, lw=1.9)
ax.text(g, 0.195, "Gaia\nbound", size=10, color=blue, ha="center", va="center")
ax.set(
    xlim=(-55, 55),
    xlabel="Velocity (km/s)",
    ylabel="Cross-correlation",
    ylim=(-0.1, 0.42),
)
f.text(
    0.065,
    0.041,
    "Each dot on the left is one binary. The shaded interval encloses all velocities allowed for the single star by its nominal Gaia orbit.",
    size=11,
    color=gray,
)
save(f, "widths.webp")
