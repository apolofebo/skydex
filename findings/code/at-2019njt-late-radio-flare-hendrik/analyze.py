#!/usr/bin/env python3
"""Summarise photometry.csv: per object and band the brightest/faintest detection, their ratio, and the limits.
Usage: python3 analyze.py   (Python 3 standard library only)"""
import csv, os, collections
here = os.path.dirname(os.path.abspath(__file__))
g = collections.OrderedDict()
for r in csv.DictReader(open(os.path.join(here, "photometry.csv"))):
    g.setdefault((r["object"], r["band"], r["unit"]), []).append(r)
for (obj, band, unit), rows in g.items():
    det = [(float(r["value"]), r["year"], r["err"]) for r in rows if r["limit"] == "0"]
    lim = [(float(r["value"]), r["year"]) for r in rows if r["limit"] == "1"]
    out = [f"{obj} | {band} | {len(det)} det, {len(lim)} limits"]
    if det:
        lo, hi = min(det), max(det)
        if unit.startswith("mag"):
            out.append(f"brightest {lo[0]} ({lo[1]}), faintest {hi[0]} ({hi[1]}), range {hi[0]-lo[0]:.2f} mag = x{10**(0.4*(hi[0]-lo[0])):.1f}")
        else:
            out.append(f"max {hi[0]} ({hi[1]}), min {lo[0]} ({lo[1]}) {unit}" + (f", x{hi[0]/lo[0]:.1f}" if lo[0] > 0 else ""))
    if lim:
        d = max(lim) if unit.startswith("mag") else min(lim)
        out.append(f"deepest limit {d[0]} ({d[1]})")
    print("; ".join(out))
