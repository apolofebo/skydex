"""Offline replay from this directory or any other working directory."""

from pathlib import Path
import os, sys, subprocess

os.chdir(Path(__file__).resolve().parent)
os.environ.update(
    MPLBACKEND="Agg", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1"
)
for f in ["study.py", "plots.py"]:
    subprocess.run([sys.executable, "-B", f], check=True)
import pandas as pd

v = pd.read_csv("scale.csv").iloc[0]
assert v.n == 8101 and v.improved == 6725 and abs(v.corrected_abs - 17.8437) < 0.001
assert len(pd.read_csv("catalog.csv")) == 8101
assert len(pd.read_csv("speeds.csv")) == 11
print("Offline replay passed.")
