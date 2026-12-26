"""Offline replay from compact extracts, launched anywhere with python -B run.py."""

import hashlib, os, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
os.chdir(Path(__file__).resolve().parent)
os.environ.update(
    OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", MPLBACKEND="Agg"
)
import replay as r
import pandas as pd
import numpy as np

for line in Path("frozen.sha256").read_text().splitlines():
    h, p = line.split()
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest() == h
train = pd.read_csv("training.csv")
x = pd.read_csv("s111.csv")
b = r.measured(x.btjd.values, x.flux.values)[0]
f = pd.read_csv("forecast.csv").set_index("model")
for model in ["linear", "quadratic", "delay"]:
    pred = r.predict(train, [4380.613541495574], model)[0]
    print(model, "S111 observed minus predicted (s)", b - pred)
    assert abs(pred - f.loc[model].predicted_s) < 0.01
assert abs(b - f.loc["delay"].predicted_s - 22.363) < 0.01
for p in [
    "benchmark",
    "wilson",
    "census",
    "orbit_checks",
    "more",
    "drift",
    "figure",
    "comparison",
]:
    subprocess.run([sys.executable, "-B", p + ".py"], check=True)
z = pd.read_csv("phase.csv")
assert len(z) == 30 and (z.refit < 0).sum() == 28
assert pd.read_csv("summary.csv").iloc[1].consistent_miss_3 == 15
