"""Recompute all numbers and figures of skydex entry ztf-galactic-plane-dimming-candidates-hendrik.
Runs the per-object analyses (ztf686213300121228/ = lead, ztf640208100066819/) and prints catalog.csv.
Usage: python3 analyze.py   (needs numpy, pandas, matplotlib)"""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
print(open(f'{H}/catalog.csv').read())
for sub in ('ztf686213300121228', 'ztf640208100066819'):
    print(f'===== {sub} =====', flush=True)
    subprocess.run([sys.executable, f'{H}/{sub}/analyze_object.py'], check=True)
