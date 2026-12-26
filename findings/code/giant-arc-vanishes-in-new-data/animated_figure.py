"""The animated chart: six giants as claimed and as measured, and all groups found by the same recipe before and after new light. usage: python animated_figure.py OUTPUT.svg"""

import csv, pathlib, sys
import numpy as np

T = pathlib.Path(__file__).resolve().parent / "tables"
read = lambda n: list(csv.DictReader(open(T / n)))
W, H, DUR = 1200, 700, 13.0
BG, INK, SUB, GRID = "#0b0e14", "#f1f3f8", "#a3adc0", "#232a37"
BLUE, ORANGE, AQUA, VIOLET = "#338ced", "#e76624", "#00a888", "#9085e9"
FALL, LANDED, BACK = 0.24, 0.40, 0.955  # moments of the loop: dots start to fall, all have landed, loop starts again
out = []


def text(x, y, s, size=15, fill=INK, anchor="start", weight=400, extra="", inner=""):
    out.append(
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}" {extra}>{s}{inner}</text>'
    )


def anim(attr, values, keys, smooth=True):
    spline = ";".join([".45 0 .25 1"] * (len(values) - 1))
    times = ";".join(f"{k:.3f}".rstrip("0").rstrip(".") for k in keys)
    return (
        f'<animate attributeName="{attr}" dur="{DUR}s" repeatCount="indefinite" values="{";".join(values)}" keyTimes="{times}"'
        + (f' calcMode="spline" keySplines="{spline}"' if smooth else "")
        + "/>"
    )


# ---------------------------------------------------------------- the numbers: density of each volume in times the average
sd = lambda rows, a, b: (np.array([float(r[a]) for r in rows]) / np.array([float(r[b]) for r in rows])).std()
gas = {(r["sample"], r["volume"]): float(r["found"]) / float(r["expected"]) for r in read("arc_gas.csv")}
gal = [r for r in read("arc_galaxies.csv") if r["variant"] == "baseline" and r["volume"] == "hull"][0]
pl = read("galaxy_random_places.csv")
s_gal = max(
    np.array([float(r["hull"]) / float(r["hull_expected"]) for r in rows]).std()
    for rows in (
        [r for r in pl if r["where"].endswith("at the arc")],
        [r for r in pl if r["where"].startswith("mock") and r["where"].endswith("random place")],
        [r for r in pl if r["where"].startswith("data") and float(r["deg_from_arc"]) > 25],
    )
)
Q = {(r["structure"], r["test"]): (float(r["found"]) / float(r["expected"]), float(r["scatter"])) for r in read("older_quasar_groups.csv")}


def sdss(k):
    r = [r for r in read("sdss_look.csv") if r["volume"] == k][0]
    return float(r["weighted"]) / float(r["expected"]), sd(
        [q for q in read("sdss_random_places.csv") if q["volume"] == k], "found", "expected"
    )


def gravity(k):
    r = [r for r in read("weigh_look.csv") if r["volume"] == k and r["map"] == "lensing"][0]
    x = [float(q["extra_density"]) for q in read("weigh_random_places.csv") if q["volume"] == k and q["map"] == "lensing"]
    return 1 + float(r["extra_density"]), np.std(x)


hq = "Huge-LQG, main part and branch"
giants = [  # name, colour, claimed density, looks at it
    ("Giant Arc", ORANGE, 2.30, [("gas in new light", gas["new", "hull"], sd([r for r in read("gas_random_places.csv") if r["volume"] == "hull"], "found", "expected")),
                                 ("DESI red galaxies", float(gal["weighted"]) / float(gal["expected"]), s_gal), ("gravity", *gravity("Giant Arc"))]),
    ("Big Ring", VIOLET, 1.75, [("SDSS red galaxies", *sdss("Big Ring")), ("gravity", *gravity("Big Ring"))]),
    ("Giant Ring", VIOLET, 1.40, [("SDSS red galaxies", *sdss("Giant Ring")), ("gravity", *gravity("Giant Ring"))]),
    ("Huge-LQG", AQUA, 2.12, [("new DESI quasars", *Q[hq, "new DESI quasars"]), ("gravity", *gravity("Huge-LQG"))]),
    ("U1.28", AQUA, 1.83, [("new DESI quasars", *Q["U1.28", "new DESI quasars"]), ("gravity", *gravity("U1.28"))]),
    ("U1.11", AQUA, 1.55, [("new DESI quasars", *Q["U1.11", "new DESI quasars"]), ("gravity", *gravity("U1.11"))]),
]  # fmt: skip

# ---------------------------------------------------------------- left: six giants, claimed and measured
out.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Inter,Helvetica,Arial,sans-serif"><title>Six giant structures as claimed and as measured, and {len(read("groups.csv"))} groups found by one recipe in the light that revealed them and in new light</title><rect width="{W}" height="{H}" fill="{BG}"/>'
)
X0, X1, LO, HI, TOP, BOT = 270, 572, 0.5, 2.5, 150, 600
X = lambda v: X0 + (v - LO) / (HI - LO) * (X1 - X0)
text(40, 54, "Six giants, claimed and measured", 23, weight=600)
for s, first, keys in (
    ("As claimed: density of each volume, in times the average sky", True, [0, FALL - 0.01, FALL + 0.02, BACK, 1]),
    ("As measured in independent data, in times the average sky", False, [0, LANDED - 0.06, LANDED - 0.02, BACK, 1]),
):
    text(
        40,
        80,
        s,
        14.5,
        SUB,
        extra='opacity="0"' if first else "",
        inner=anim("opacity", ["1", "1", "0", "0", "1"] if first else ["0", "0", "1", "1", "0"], keys, False),
    )
for v in (0.5, 1, 1.5, 2, 2.5):
    out.append(
        f'<path d="M{X(v):.1f} {TOP - 6}V{BOT}" stroke="{SUB if v == 1 else GRID}"'
        + (' stroke-width="1.5" stroke-dasharray="6 4"' if v == 1 else "")
        + "/>"
    )
    text(X(v), BOT + 20, f"{v:g}&#215;", 13, SUB, "middle")
text(X(1), TOP - 13, "average sky", 13.5, INK, "middle")
text(X(2.3), TOP - 4, "claimed", 13, SUB, "middle")


def slide(attr, a, b, t):  # from the claim to the measurement
    return anim(attr, [f"{a:.1f}", f"{a:.1f}", f"{b:.1f}", f"{b:.1f}", f"{a:.1f}", f"{a:.1f}"], [0, t, t + 0.06, BACK, 0.995, 1])


y, n = TOP + 16, 0
for name, colour, claim, looks in giants:
    text(40, y + 5, name, 15.5, INK, weight=600)
    for what, v, s in looks:
        t = FALL + 0.008 * n
        text(133, y + 5, what, 13.5, SUB)
        out.append(f'<circle cx="{X(claim):.1f}" cy="{y}" r="5" fill="none" stroke="{SUB}" stroke-width="1.8"/>')
        out.append(
            f'<path d="M{X(v - s):.1f} {y}H{X(v + s):.1f}" stroke="{colour}" stroke-width="2" stroke-linecap="round">'
            + anim("opacity", ["0", "0", "1", "1", "0"], [0, t + 0.05, t + 0.08, BACK, 1])
            + "</path>"
        )
        out.append(
            f'<circle cx="{X(v):.1f}" cy="{y}" r="6" fill="{colour}" stroke="{BG}" stroke-width="1.5">'
            + slide("cx", X(claim), X(v), t)
            + "</circle>"
        )
        y, n = y + 32, n + 1
    y += 7
text(40, BOT + 48, "Open circles: as claimed. Filled: measured in data that played no part in finding", 12.5, SUB)
text(40, BOT + 65, "the giant. Bars: natural scatter of the sky (1 sigma). Gravity: all matter, dark matter", 12.5, SUB)
text(40, BOT + 82, "included, weighed by how it bends the oldest light in the universe (Planck).", 12.5, SUB)

# ---------------------------------------------------------------- right: every group, twice
G = read("groups.csv")
g = {k: np.array([float(r[k]) for r in G]) for k in ("clouds", "discovery_found", "discovery_expected", "new_found", "new_expected")}
a, b, arc = (
    g["discovery_found"] / g["discovery_expected"],
    g["new_found"] / g["new_expected"],
    np.array([r["giant_arc"] == "yes" for r in G]),
)
mean = lambda k: g[k + "_found"].sum() / g[k + "_expected"].sum()
R0, R1, YMAX = 672, 1165, 5.75
Y = lambda v: BOT - v / YMAX * (BOT - TOP)
XN = lambda n: R0 + np.log(n / 18.5) / np.log(185 / 18.5) * (R1 - R0)
text(640, 54, f"{len(G)} giants found by the same recipe", 23, weight=600)
text(
    640,
    80,
    f"In the light that revealed them: {mean('discovery'):.2f} times the average",
    14.5,
    SUB,
    extra='opacity="0"',
    inner=anim("opacity", ["1", "1", "0", "0", "1"], [0, FALL + 0.01, FALL + 0.04, BACK, 1], False),
)
text(
    640,
    80,
    f"In new light through the same places: {mean('new'):.2f} times the average",
    14.5,
    SUB,
    inner=anim("opacity", ["0", "0", "1", "1", "0"], [0, LANDED - 0.06, LANDED - 0.02, BACK, 1], False),
)
for v in range(6):
    out.append(
        f'<path d="M{R0} {Y(v):.1f}H{R1}" stroke="{SUB if v == 1 else GRID}"'
        + (' stroke-width="1.5" stroke-dasharray="6 4"' if v == 1 else "")
        + "/>"
    )
    text(R0 - 10, Y(v) + 4.5, "0" if v == 0 else f"{v}&#215;", 13, SUB, "end")
halo = f'paint-order="stroke" stroke="{BG}" stroke-width="4"'
text(R1, Y(1) - 9, "average sky", 13.5, INK, "end", extra=halo)
for n in (20, 50, 100, 170):
    out.append(f'<path d="M{XN(n):.1f} {BOT}v5" stroke="{SUB}"/>')
    text(XN(n), BOT + 20, str(n), 13, SUB, "middle")
text((R0 + R1) / 2, BOT + 40, "gas clouds in the group", 13, SUB, "middle")
drop = "".join(f"M{XN(n):.1f} {Y(p):.1f}V{Y(q):.1f}" for n, p, q in zip(g["clouds"], a, b))
start = "".join(f"M{XN(n) - 3:.1f} {Y(p):.1f}h6" for n, p in zip(g["clouds"], a))
out.append(
    f'<g opacity=".3" stroke="{BLUE}" fill="none"><path d="{drop}" stroke-width=".8"/><path d="{start}" stroke-width="1.6"/>'
    + anim("opacity", ["0", "0", ".3", ".3", "0"], [0, FALL + 0.03, LANDED, BACK, 1])
    + "</g>"
)
rng = np.random.default_rng(4)


def path(p, q, when, shift=0.0):  # wait high, fall, stay low, return
    t = FALL + 0.10 * when
    return [f"{k + shift:.1f}" for k in (p, p, q, q, p, p)], [0, t, t + 0.06, BACK, 0.995, 1]


def dot(n, p, q, colour, r, square=False, when=None):
    when = rng.random() if when is None else when
    if square:
        out.append(
            f'<rect x="{XN(n) - r:.1f}" y="{Y(q) - r:.1f}" width="{2 * r}" height="{2 * r}" rx="2" fill="{colour}" stroke="{BG}" stroke-width="1.5">'
            + anim("y", *path(Y(p), Y(q), when, -r))
            + "</rect>"
        )
    else:
        fade = ' fill-opacity=".85"' if colour == BLUE else ""
        out.append(
            f'<circle cx="{XN(n):.1f}" cy="{Y(q):.1f}" r="{r}" fill="{colour}" stroke="{BG}" stroke-width="1.2"{fade}>'
            + anim("cy", *path(Y(p), Y(q), when))
            + "</circle>"
        )


def label(x, p, q, s, when):
    out.append(
        f'<text x="{x:.1f}" y="{q + 5:.1f}" font-size="14.5" font-weight="600" fill="{INK}" {halo}>{s}'
        + anim("y", *path(p, q, when, 5))
        + "</text>"
    )


for n, p, q, k in zip(g["clouds"], a, b, arc):
    if not k:
        dot(n, p, q, BLUE, 4.6)
for name, n in ((hq, 73), ("U1.28", 34), ("U1.11", 38)):
    dot(n, Q[name, "discovery quasars"][0], Q[name, "gas clouds"][0], AQUA, 5.5, True, 0.5 if n == 73 else 0.3)
n, p, q = g["clouds"][arc][0], a[arc][0], b[arc][0]
dot(n, p, q, ORANGE, 7.5, when=0.8)
label(XN(73) + 12, Y(Q[hq, "discovery quasars"][0]), Y(Q[hq, "gas clouds"][0]) - 15, "Huge-LQG", 0.5)
label(XN(n) + 13, Y(p), Y(q) + 22, "Giant Arc", 0.8)
for x, c, s, square in (
    (640, ORANGE, "Giant Arc, main part", False),
    (806, BLUE, f"{len(G) - 1} other groups", False),
    (950, AQUA, "3 giant groups of quasars", True),
):
    out.append(
        f'<rect x="{x}" y="102" width="10" height="10" rx="2" fill="{c}"/>'
        if square
        else f'<circle cx="{x + 5}" cy="107" r="5.5" fill="{c}"/>'
    )
    text(x + 17, 112, s, 13.5, SUB)
sum_, ds = gravity("groups")
text(640, BOT + 65, "A real giant would stay high. Small groups scatter more, up and down, by chance.", 12.5, SUB)
text(
    640,
    BOT + 82,
    f"Gravity agrees: together they hold {100 * (sum_ - 1):.0f} &#177; {100 * ds:.0f}% of the extra mass that their first light suggests.",
    12.5,
    SUB,
)
out.append("</svg>")
f = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "figure.svg")
f.write_text("\n".join(out))
print(f.name, len("\n".join(out)) // 1024, "KB")
