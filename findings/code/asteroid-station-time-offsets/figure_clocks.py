"""Animated wall of clocks: the 50 busiest stations of the dated table, 1998 to 2026.

Each clock shows how far the station's reported times were off: 12 o'clock is on time and
one hour mark is one second. Writes an SVG that animates by itself (SMIL), no script needed.
Usage: python figure_clocks.py results/station_offsets.csv clocks.svg
"""
import sys

import numpy as np
import pandas as pd

YEAR_START, YEAR_END = 1998.0, 2027.0
RUN_SECONDS, HOLD_SECONDS = 17.0, 4.0
LOOP = RUN_SECONDS + HOLD_SECONDS
SWEEP = 0.30                       # seconds a hand takes to move to a new offset
COLUMNS, ROWS = 10, 5
RADIUS = 37
EARLY, LATE = "#338ced", "#e76624"
INK, INK_2, RING, SURFACE = "#efefef", "#9c9c9c", "#3a3f4a", "#0b0d12"
SHORT_NAMES = {
    "I52": "Mt. Lemmon 1.0 m", "G96": "Mt. Lemmon", "703": "Catalina", "F51": "Pan-STARRS 1",
    "F52": "Pan-STARRS 2", "T05": "ATLAS", "T08": "ATLAS", "W68": "ATLAS", "J04": "ESA Tenerife",
    "I41": "PTF", "704": "LINEAR", "691": "Spacewatch", "291": "Spacewatch II",
    "807": "programme 0W", "474": "Mt John", "T12": "Hawaii 2.2 m", "K88": "Piszkéstető",
    "033": "Tautenburg", "U68": "SynTrack 1", "U74": "SynTrack 2", "J95": "Great Shefford",
    "926": "Tenagra II", "H01": "Magdalena Ridge", "246": "Kleť",
}


def loop_fraction(year):
    """Position of a date in the loop, from 0 to 1."""
    seconds = (np.clip(year, YEAR_START, YEAR_END) - YEAR_START) / (YEAR_END - YEAR_START) * RUN_SECONDS
    return seconds / LOOP


def fmt(x, digits=1):
    text = f"{x:.{digits}f}"
    return text.rstrip("0").rstrip(".") if "." in text else text


def animate(attribute, times, values, mode="linear", extra=""):
    keys = ";".join(fmt(t, 4) for t in times)
    return (f'<animate attributeName="{attribute}" values="{";".join(values)}" keyTimes="{keys}" '
            f'calcMode="{mode}" dur="{LOOP:g}s" repeatCount="indefinite"{extra}/>')


def hand_track(periods):
    """Key times and offsets: hold each offset, then sweep to the next one."""
    times, offsets = [0.0], [periods[0][2]]
    for (_, _, before), (start, _, after) in zip(periods[:-1], periods[1:]):
        t = loop_fraction(start)
        t = max(t, times[-1] + 1e-4)
        times += [t, min(t + SWEEP / LOOP, 1.0)]
        offsets += [before, after]
    for i in range(1, len(times)):          # key times must increase
        times[i] = max(times[i], times[i - 1] + 1e-4)
    return times + [1.0], offsets + [offsets[-1]]


def visibility_track(periods):
    """On while the station has a measured offset, dim otherwise."""
    gap = 0.35                               # years without data before a clock dims
    spans = []
    for start, end, _ in periods:
        if spans and start - spans[-1][1] < gap:
            spans[-1][1] = end
        else:
            spans.append([start, end])
    times, values = [0.0], [".2"]
    for start, end in spans:
        on, off = loop_fraction(start), loop_fraction(end)
        if on <= times[-1]:
            values[-1] = "1"
        else:
            times.append(on)
            values.append("1")
        if end < 2026.0:
            times.append(max(off, on + 0.004))
            values.append(".2")
    return times, values


def clock(x, y, code, periods):
    times, offsets = hand_track(periods)
    parts = [f'<g transform="translate({fmt(x)} {fmt(y)})">']
    on_times, on_values = visibility_track(periods)
    parts.append(f'<g opacity=".2">{animate("opacity", on_times, on_values, "discrete")}')
    parts.append('<use href="#f"/>')
    for sign, colour in ((-1, EARLY), (1, LATE)):
        arcs = [max(sign * o, 0) * 30 for o in offsets]
        if max(arcs) < 0.05:
            continue
        flip = "scale(-1 1) " if sign < 0 else ""
        parts.append(f'<circle r="15" fill="none" stroke="{colour}" stroke-opacity=".55" stroke-width="30" pathLength="360" '
                     f'transform="{flip}rotate(-90)" stroke-dasharray="0 360">'
                     + animate("stroke-dasharray", times, [f"{fmt(a)} 360" for a in arcs]) + "</circle>")
    parts.append('<path d="M0 5V-30" stroke="#fff" stroke-width="3" stroke-linecap="round">'
                 f'<animateTransform attributeName="transform" type="rotate" values="{";".join(fmt(o * 30) for o in offsets)}" '
                 f'keyTimes="{";".join(fmt(t, 4) for t in times)}" dur="{LOOP:g}s" repeatCount="indefinite"/></path>'
                 '<circle r="3.2" fill="#fff"/></g>')
    parts.append(f'<text y="{RADIUS + 15}" class="c">{code}</text>')
    if code in SHORT_NAMES:
        parts.append(f'<text y="{RADIUS + 27}" class="n">{SHORT_NAMES[code]}</text>')
    parts.append("</g>")
    return "".join(parts)


def decimal_year(day):
    t = pd.to_datetime(day)
    return t.dt.year + (t.dt.day_of_year - 0.5) / 365.25


def main(table_csv, out_svg):
    table = pd.read_csv(table_csv, dtype={"station": str, "programme": str})
    table["start"], table["end"] = decimal_year(table.first_night), decimal_year(table.last_night)
    # leave out shifts on the sky, which are no offsets in time, and programmes that differ from their station
    table = table[(table.status != "speed-dependent") & table.programme.isna()]
    busiest = table.groupby("station").asteroids.sum().sort_values(ascending=False).index[:COLUMNS * ROWS]
    tracks = {}
    for code in busiest:
        rows = table[table.station == code].sort_values("start")
        tracks[code] = [(r.start, r.end, r.offset_s) for r in rows.itertuples()]

    width, height = 1080, 716
    left, top, pitch_x, pitch_y = 58, 128, 107, 113
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
           'font-family="Inter, Helvetica, Arial, sans-serif" role="img">'
           '<title>Time offsets of the 50 busiest stations in the table, 1998 to 2026</title>'
           f'<style>.c{{font-size:12.5px;font-weight:600;fill:{INK};text-anchor:middle}}.n{{font-size:9.5px;fill:{INK_2};text-anchor:middle}}'
           f'.k{{font-size:13px;fill:{INK_2}}}</style><defs><g id="f"><circle r="{RADIUS}" fill="#14171f" stroke="{RING}" stroke-width="1.5"/>']
    for hour in range(12):
        major = hour == 0
        out.append(f'<path d="M0 {-RADIUS + 2}v{7 if major else 3.5}" stroke="{INK if major else "#6b7280"}" '
                   f'stroke-width="{2 if major else 1.2}" transform="rotate({hour * 30})"/>')
    out.append(f'</g></defs><rect width="{width}" height="{height}" fill="{SURFACE}"/>')
    out.append(f'<text x="22" y="36" font-size="22" font-weight="700" fill="{INK}">How far off were the times sent by asteroid trackers?</text>'
               f'<text x="22" y="60" class="k">12 o\'clock is on time and each hour mark is one second.</text>'
               f'<rect x="386" y="50" width="11" height="11" rx="2" fill="{EARLY}"/><text x="403" y="60" class="k">reported times too early</text>'
               f'<rect x="570" y="50" width="11" height="11" rx="2" fill="{LATE}"/><text x="587" y="60" class="k">too late</text>'
               f'<text x="662" y="60" class="k">dim: not measured</text>')
    for i, code in enumerate(busiest):
        out.append(clock(left + (i % COLUMNS) * pitch_x, top + (i // COLUMNS) * pitch_y, code, tracks[code]))

    # year counter with the number of clocks within a quarter of a second
    years = np.arange(int(YEAR_START), int(YEAR_END))
    for year in years:
        begin, end = loop_fraction(year), loop_fraction(year + 1) if year < years[-1] else 1.0
        now = [next((p[2] for p in t if p[0] <= year + 0.5 <= p[1]), None) for t in tracks.values()]
        now = [o for o in now if o is not None]
        good = sum(abs(o) <= 0.25 for o in now)
        if begin > 0:
            times, values = [0.0, begin], ["0", "1"]
        else:
            times, values = [0.0], ["1"]
        if end < 1:
            times.append(end)
            values.append("0")
        out.append(f'<g opacity="{1 if year == years[-1] else 0}">{animate("opacity", times, values, "discrete")}'
                   f'<text x="1058" y="42" font-size="34" font-weight="700" fill="{INK}" text-anchor="end">{year}</text>'
                   f'<text x="1058" y="62" class="k" text-anchor="end">{good} of {len(now)} within 0.25 s</text></g>')

    # time line
    x0, x1, y = 40, 1040, 690
    out.append(f'<path d="M{x0} {y}H{x1}" stroke="{RING}" stroke-width="2"/>')
    for year in range(2000, 2027, 5):
        x = x0 + (year - YEAR_START) / (YEAR_END - YEAR_START) * (x1 - x0)
        out.append(f'<path d="M{fmt(x)} {y - 4}v8" stroke="{INK_2}" stroke-width="1"/><text x="{fmt(x)}" y="{y + 19}" class="n" style="font-size:11px">{year}</text>')
    out.append(f'<circle cy="{y}" r="5" fill="{INK}" cx="{x1}">' + animate("cx", [0, RUN_SECONDS / LOOP, 1], [str(x0), str(x1), str(x1)]) + "</circle></svg>")
    svg = "".join(out)
    open(out_svg, "w").write(svg)
    print(out_svg, len(svg.encode()) // 1024, "KB,", len(tracks), "clocks")


if __name__ == "__main__":
    main(*sys.argv[1:3])
