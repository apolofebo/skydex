"""Animated flyby: where 30 stations placed asteroid 2025 JA, as reported and after correction.

The correction of each station comes from other asteroids only. Writes an SVG that animates by itself.
Usage: python figure_flyby.py results/flyby_2025_JA.csv flyby.svg
"""
import sys

import numpy as np
import pandas as pd

LOOP = 10.0                       # seconds
KEYS = "0;.30;.42;.88;1"          # hold as reported, slide, hold corrected, slide back
EASE = f'keyTimes="{KEYS}" calcMode="spline" keySplines="0 0 1 1;.4 0 .2 1;0 0 1 1;.4 0 .2 1" dur="{LOOP:g}s" repeatCount="indefinite"'
SPEED = 5.323                     # km/s relative to Earth at closest approach (JPL)
EARLY, LATE = "#338ced", "#e76624"
INK, INK_2, GRID, SURFACE = "#efefef", "#9c9c9c", "#2a2f3a", "#0b0d12"
WIDTH, HEIGHT = 1080, 590
X_TRUE, PX_PER_KM = 380.0, 62.0
ROCK = "M-7 -3.2L-3.6 -6.4L1.8 -6.8L6 -3.6L7.2 .8L4.6 5L-.6 6.8L-5.4 4.8L-7.4 .8Z"


def typical(x):
    """Typical size of an error, not driven by a few large ones."""
    return 1.4826 * np.median(np.abs(x))


def caption(first):
    """Fade of the two captions: one is gone before the other appears."""
    values, keys = ("1;1;0;0;1", "0;.31;.35;.95;1") if first else ("0;0;1;1;0;0", "0;.36;.41;.89;.94;1")
    return f'<animate attributeName="opacity" values="{values}" keyTimes="{keys}" dur="{LOOP:g}s" repeatCount="indefinite"/>'


def main(csv, out_svg):
    d = pd.read_csv(csv).sort_values("measured_s").reset_index(drop=True)
    left = d.measured_s - d.predicted_s
    rng = np.random.default_rng(4)
    edge = X_TRUE / WIDTH
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" '
           f'font-family="Inter, Helvetica, Arial, sans-serif" role="img"><title>Asteroid 2025 JA timed by {len(d)} stations</title>'
           f'<style>.k{{font-size:13px;fill:{INK_2}}}.h{{font-size:17px;font-weight:600;fill:{INK}}}</style>'
           '<defs><radialGradient id="r" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#d9cdb8"/>'
           '<stop offset=".6" stop-color="#8f8370"/><stop offset="1" stop-color="#3b352c"/></radialGradient>'
           # behind the true place a line is orange, ahead of it blue, wherever the rock slides
           f'<linearGradient id="s" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{WIDTH}" y2="0">'
           f'<stop offset="{edge:.5f}" stop-color="{LATE}"/><stop offset="{edge:.5f}" stop-color="{EARLY}"/></linearGradient>'
           f'<path id="a" d="{ROCK}"/></defs><rect width="{WIDTH}" height="{HEIGHT}" fill="{SURFACE}"/>']
    # stars drift to the left, as seen by someone flying with the asteroid
    for layer, (count, radius, seconds) in enumerate(((60, 0.7, 40), (26, 1.1, 22))):
        dots = "".join(f"M{rng.uniform(0, WIDTH):.0f} {rng.uniform(96, HEIGHT - 60):.0f}h.01" for _ in range(count))
        shape = (f'<path d="{dots}" stroke="#7d8699" stroke-opacity="{0.45 + 0.2 * layer}" stroke-width="{2 * radius}" '
                 'stroke-linecap="round" fill="none"/>')
        out.append(f'<g>{shape}<g transform="translate({WIDTH} 0)">{shape}</g><animateTransform attributeName="transform" '
                   f'type="translate" values="0 0;{-WIDTH} 0" dur="{seconds}s" repeatCount="indefinite"/></g>')
    out.append(f'<text x="24" y="36" font-size="22" font-weight="700" fill="{INK}">One asteroid, timed by {len(d)} stations</text>'
               '<text x="24" y="60" class="k">Each small rock is where one station\'s reported time puts asteroid 2025 JA in its flyby of '
               f'2 May 2025. It moves to the right at {SPEED:.1f} km per second.</text>')
    # distance scale
    base = HEIGHT - 58
    for km in range(-5, 11, 5):
        x = X_TRUE + km * PX_PER_KM
        label = "true place" if km == 0 else f"{abs(km)} km {'ahead' if km > 0 else 'behind'}"
        line, opacity, start = (INK, 0.55, 124) if km == 0 else (GRID, 1, 92)
        out.append(f'<path d="M{x:.0f} {start}V{base}" stroke="{line}" stroke-opacity="{opacity}" stroke-width="1"/>'
                   f'<text x="{x:.0f}" y="{base + 20}" class="k" text-anchor="middle">{label}</text>')
    # the asteroid itself, at its true place
    out.append(f'<g transform="translate({X_TRUE:.0f} 104) scale(2.6)"><use href="#a" fill="url(#r)"/></g>'
               f'<text x="{X_TRUE - 28:.0f}" y="109" class="k" style="fill:{INK};font-weight:600" text-anchor="end">2025 JA</text>')
    top, step = 142.0, (base - 154.0) / (len(d) - 1)
    for i, row in d.iterrows():
        before, after = (X_TRUE - offset * SPEED * PX_PER_KM for offset in (row.measured_s, left[i]))
        y = top + i * step
        track = [before, before, after, after, before]
        lines = ";".join(f"M{X_TRUE:.0f} {y:.1f}H{x:.1f}" for x in track)
        places = ";".join(f"{x:.1f} {y:.1f}" for x in track)
        out.append(f'<path d="M{X_TRUE:.0f} {y:.1f}H{before:.1f}" stroke="url(#s)" stroke-opacity=".6" stroke-width="2">'
                   f'<animate attributeName="d" values="{lines}" {EASE}/></path>'
                   f'<g transform="translate({before:.1f} {y:.1f})"><animateTransform attributeName="transform" type="translate" '
                   f'values="{places}" {EASE}/><use href="#a" fill="url(#r)" stroke="{SURFACE}" stroke-width="1"/></g>')
    for first, head, values in ((True, "As reported", d.measured_s), (False, "Corrected with offsets learned from other asteroids", left)):
        out.append(f'<g opacity="{int(first)}">{caption(first)}<text x="1056" y="{base - 62}" class="h" text-anchor="end">{head}</text>'
                   f'<text x="1056" y="{base - 40}" class="k" text-anchor="end">typical error {typical(values):.2f} s, or '
                   f'{typical(values) * SPEED:.1f} km</text><text x="1056" y="{base - 22}" class="k" text-anchor="end">'
                   f'{int((np.abs(values) < 0.25).sum())} of {len(d)} within a quarter of a second</text></g>')
    y = HEIGHT - 26
    out.append(f'<rect x="24" y="{y}" width="11" height="11" rx="2" fill="{EARLY}"/><text x="41" y="{y + 10}" class="k">time reported too '
               f'early, asteroid placed ahead</text><rect x="356" y="{y}" width="11" height="11" rx="2" fill="{LATE}"/>'
               f'<text x="373" y="{y + 10}" class="k">too late, placed behind</text></svg>')
    svg = "".join(out)
    with open(out_svg, "w") as f:
        f.write(svg)
    print(out_svg, len(svg.encode()) // 1024, "KB,", len(d), "stations,", f"{typical(d.measured_s):.2f} -> {typical(left):.2f} s")


if __name__ == "__main__":
    main(*sys.argv[1:3])
