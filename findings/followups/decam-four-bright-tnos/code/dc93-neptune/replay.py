"""Verify summaries. Add --integrate to regenerate every simulation in scratch space."""

from pathlib import Path
import sys, os, subprocess, tempfile, shutil
import pandas as pd, numpy as np

root = Path(__file__).resolve().parent
os.chdir(root)
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def evaluate(r):
    def tab(name):
        a = pd.read_csv(r / name)
        assert np.all((a.span < 360) == a.confined) and a.maxstep.max() < 20
        return a

    long = tab("series_0.5_2_10000000.csv")
    assert len(long) == 12
    assert long.groupby("name").confined.sum().tolist() == [3, 3, 3, 0]
    print(long[["name", "mode", "span", "confined"]].round(2))
    for dt in (0.25, 0.5):
        d = tab(f"series_{dt}_0_1000000.csv")
        assert len(d) == 15 and d[d["mode"] == "benchmark"].confined.sum() == 3
        assert not d[d["mode"].str.startswith("shift")].confined.any()
        assert list(d[d["mode"] == "joint"].confined) == [True, True, True, False]
    assert tab("series_0.5_16_1000000.csv").groupby("name").confined.sum().tolist() == [
        19,
        19,
        19,
        0,
    ]
    m = tab("series_0.5_3_1000000.csv")
    dc = m[m.name == "2026DC93"]
    assert list(dc.confined) == [False, True, True, True]
    print(dc[["mode", "a0", "span"]])
    d = tab("series_0.5_64_500000.csv")
    assert d.groupby("name").confined.sum().to_dict() == dict(X05=12, both=64)
    print(d.groupby("name").confined.agg(["sum", "size"]))
    i = pd.read_csv(r / "integrators.csv")
    assert len(i) == 4 and i.max_delta_deg.max() < 0.017
    print("Largest angular difference", i.max_delta_deg.max())


evaluate(root)
subprocess.run([sys.executable, "-B", "verify_sources.py"], check=True)
if "--integrate" in sys.argv:
    with tempfile.TemporaryDirectory() as tmp:
        r = Path(tmp)
        for p in root.iterdir():
            if (
                p.is_file()
                and p.suffix in (".py", ".csv", ".cpp")
                and not p.name.startswith("series_")
            ):
                shutil.copy(p, r)
        for cmd in [
            "sim.py .5 0",
            "sim.py .25 0",
            "sim.py .5 16",
            "alternate.py",
            "extend.py",
            "draws.py",
            "independent.py",
        ]:
            subprocess.run([sys.executable, "-B", *cmd.split()], check=True, cwd=r)
        evaluate(r)
print("Checks passed.")
