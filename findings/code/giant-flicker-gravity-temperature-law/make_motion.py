"""Writes flicker.svg: five giants animated from their real Gaia light curves (light_curves.csv).

Usage: python3 make_motion.py [OUT_FILE]
Disc sizes are to scale, from the gravity for 1.1 solar masses. Disc brightness follows the measured magnitudes
(joined by straight lines), enlarged AMPLIFY times. All five light curves share one vertical scale."""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "flicker.svg"
AMPLIFY, MASS, SECONDS, HOLD = 7, 1.1, 16, 0.92  # HOLD: part of the loop in which time runs
W, H = 1080, 640
DISC_Y, CURVE_Y, HALF, RANGE = 236, 548, 58, 80  # curve centre, half height in pixels, half range in mmag
SCALE = 1.6  # pixels per solar radius
WHITE, SOFT, FAINT = "#efefef", "#a9aeb8", "#343840"
HOT = [("#ffd58c", "#ffaa55", "#e0752c"), ("#ffcb7e", "#ff9d47", "#d66523"), ("#ffc472", "#ff943d", "#cf5c1e"), ("#ffbc66", "#ff8a33", "#c7531a"), ("#ffb35a", "#ff7f2a", "#bd4a15")]

stars = pd.read_csv(HERE / "kepler.csv").set_index("gaia_dr4_id")
curves = pd.read_csv(HERE / "light_curves.csv")
constant = json.loads((HERE / "results.json").read_text())["constants"]["LAW  g^-1/2 T^-4"][0]

S = []
for i in curves.gaia_dr4_id.unique():
    q, c = stars.loc[i], curves[curves.gaia_dr4_id == i]
    S.append(
        dict(
            day=c.day.values,
            mmag=1000 * (c.g_mag.values - c.g_mag.median()),
            radius=np.sqrt(MASS * 10 ** (4.438 - q.logg)),
            teff=q.teff,
            measured=np.sqrt(q.scatter**2 - q.floor**2) / 10.857,
            law=10 ** (constant - 0.5 * (q.logg - 1.5) - 4 * np.log10(q.teff / 4400)) / 10.857,
            inside=q.numax > 1,
        )
    )
S.sort(key=lambda s: s["radius"])
width = np.array([max(162, 2 * s["radius"] * SCALE + 26) for s in S])
width *= (W - 40) / width.sum()
left = 20 + np.r_[0, np.cumsum(width)[:-1]]
T0, T1 = min(s["day"].min() for s in S), max(s["day"].max() for s in S)
LOOP = f'dur="{SECONDS}s" repeatCount="indefinite"'


def text(x, y, words, size, fill=SOFT, weight=400, anchor="middle", inner=""):
    return f'<text x="{x:.0f}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}">{words}{inner}</text>'


defs, body = [], []
for n, (s, x0, w, hot) in enumerate(zip(S, left, width, HOT)):
    x, r = x0 + w / 2, s["radius"] * SCALE
    defs.append(
        f'<radialGradient id="d{n}"><stop offset="0" stop-color="{hot[0]}"/><stop offset=".62" stop-color="{hot[1]}"/>'
        f'<stop offset=".93" stop-color="{hot[2]}"/><stop offset="1" stop-color="{hot[2]}" stop-opacity=".75"/></radialGradient>'
        f'<radialGradient id="g{n}"><stop offset=".6" stop-color="{hot[1]}" stop-opacity=".5"/><stop offset=".75" stop-color="{hot[2]}" stop-opacity=".16"/>'
        f'<stop offset="1" stop-color="{hot[2]}" stop-opacity="0"/></radialGradient>'
    )
    light = np.clip(0.76 * 10 ** (-0.4 * AMPLIFY * s["mmag"] / 1000), 0, 1)
    when = HOLD * (s["day"] - T0) / (T1 - T0)
    keys = ";".join(f"{k:.4f}" for k in [0, *when, 1])
    values = ";".join(f"{v:.3f}".lstrip("0") for v in [light[0], *light, light[0]])
    body.append(
        f'<g opacity=".76"><circle cx="{x:.0f}" cy="{DISC_Y}" r="{1.62 * r:.1f}" fill="url(#g{n})"/>'
        f'<circle cx="{x:.0f}" cy="{DISC_Y}" r="{r:.1f}" fill="url(#d{n})"/>'
        f'<animate attributeName="opacity" values="{values}" keyTimes="{keys}" {LOOP}/></g>'
    )
    a, b = x0 + 10, w - 20
    px = a + (s["day"] - T0) / (T1 - T0) * b
    py = CURVE_Y + s["mmag"] / RANGE * HALF
    defs.append(
        f'<clipPath id="c{n}"><rect x="{a - 4:.1f}" y="480" width="{b + 8:.1f}" height="136">'
        f'<animate attributeName="width" values="4;{b + 5:.1f};{b + 8:.1f}" keyTimes="0;{HOLD};1" {LOOP}/></rect></clipPath>'
    )
    points = " ".join(f"{u:.1f},{v:.1f}" for u, v in zip(px, py))
    dots = "".join(f"M{u:.1f} {v:.1f}h0" for u, v in zip(px, py))
    body.append(
        f'<path d="M{a:.0f} {CURVE_Y}h{b:.0f}" stroke="{FAINT}"/><g clip-path="url(#c{n})" fill="none" stroke="{hot[1]}">'
        f'<polyline points="{points}" stroke-opacity=".45"/><path d="{dots}" stroke-width="4.4" stroke-linecap="round"/></g>'
    )
    body.append(text(x, 442, f"{s['radius']:.0f} × the Sun", 16, WHITE, 600))
    note = f"law {s['law']:.2f}%, Gaia {s['measured']:.2f}%" + ("" if s["inside"] else " (too large for the law)")
    body.append(text(x, 464, note, 12.5))
for year in range(2014, 2021):
    t = [HOLD * np.clip(((y - 2010) * 365.25 - T0) / (T1 - T0), 0, 1) for y in (year, year + 1)]
    if t[1] <= 0 or t[0] >= HOLD:
        continue
    end = 1 if t[1] >= HOLD else t[1]
    if t[0] == 0:
        steps = f'values="1;0" keyTimes="0;{end:.4f}"'
    elif end == 1:
        steps = f'values="0;1" keyTimes="0;{t[0]:.4f}"'
    else:
        steps = f'values="0;1;0" keyTimes="0;{t[0]:.4f};{end:.4f}"'
    body.append(f'<g opacity="{int(end == 1)}">' + text(W - 24, 38, year, 24, WHITE, 600, "end") + f'<animate attributeName="opacity" calcMode="discrete" {steps} {LOOP}/></g>')
body.insert(0, text(24, 36, "Five red giants, watched by Gaia for five years", 23, WHITE, 600, "start"))
body.insert(1, text(24, 60, "The bigger and cooler the star, the more it flickers: flicker × √gravity × temperature⁴ = constant", 14, SOFT, 400, "start"))
body.append(f'<circle cx="30" cy="404" r="{SCALE}" fill="#fff4e0"/>' + text(38, 408, "the Sun", 12, SOFT, 400, "start"))
body.append(text(24, 627, "Sizes to scale. Brightness changes enlarged for the eye. Dots: every Gaia measurement, on one scale for all five stars.", 12.5, SOFT, 400, "start"))
OUT.write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Inter, Helvetica, Arial, sans-serif" role="img">'
    "<title>Five red giants flickering, from real Gaia light curves</title>"
    f'<defs>{"".join(defs)}</defs><rect width="{W}" height="{H}" fill="#0a0c11"/>{"".join(body)}</svg>\n'
)
print(OUT, OUT.stat().st_size // 1024, "KB")
