"""Offline replay and checks from a checkout. Writes derived tables and both images."""

import os, subprocess, sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
os.environ.update(
    OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1", MPLBACKEND="Agg"
)
import pandas as pd

for p in ["analysis", "timing", "sensitivity", "guard", "transverse", "extra", "chart", "profile_fig"]:
    subprocess.run([sys.executable, "-B", p + ".py"], check=True)
t = pd.read_csv("summary.csv").set_index("group")
assert (
    int(t.loc["validation", "n"]) == 92 and int(t.loc["validation", "bonferroni"]) == 27
)
assert abs(t.loc["validation", "rho_R"] + 0.56645) < 1e-4
assert int(t.loc["all_mass", "n"]) == 94 and t.loc["all_mass", "bonferroni"] == 0
assert pd.read_csv("margins.csv").query("margin_3>0").source_id.nunique() == 2
assert pd.read_csv("phase.csv").iloc[0].extreme == 0
s = pd.read_csv("spans.csv").query("method=='combined'")
assert len(s) == 2 and (s[["strong", "weak"]].min(axis=1) > s.upper3).all()
print("Offline replay passed")
