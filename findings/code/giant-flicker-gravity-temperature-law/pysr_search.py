"""PySR search on the Kepler giants: log10(flicker) from numax, temperature, mass and [Fe/H].

Usage: python3 pysr_search.py [SEED]      about one minute; writes pysr_front_SEED.csv
The published pysr_front.csv is seed 1 of the original run on 1,566 stars; a new run can differ in detail."""

import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from pysr import PySRRegressor

HERE = Path(__file__).resolve().parent
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
d = pd.read_csv(HERE / "kepler.csv").dropna(subset=["mass", "feh"])
d = d[(d.numax > 0.4) & (d.scatter**2 - d.floor**2 > 0.1 * d.floor**2)]
y = 0.5 * np.log10(d.scatter**2 - d.floor**2)
d, y = d[y > -0.3], y[y > -0.3]
X = pd.DataFrame({"n": np.log10(d.numax), "t": 10 * np.log10(d.teff / 4400), "m": np.log10(d.mass), "z": d.feh})
bins = np.digitize(X.n, np.arange(-0.4, 1.2, 0.2))
w = 1 / np.bincount(bins)[bins]
w = np.minimum(w / w.mean(), 4)  # flat in log numax, no star counts more than four times
model = PySRRegressor(
    niterations=10000,
    timeout_in_seconds=65,
    procs=2,
    parallelism="multithreading",
    populations=12,
    maxsize=16,
    binary_operators=["+", "-", "*", "/"],
    unary_operators=["exp"],
    constraints={"exp": 6},
    elementwise_loss="loss(x,y,w)=w*(abs(x-y)<0.12f0 ? 0.5f0*(x-y)^2 : 0.12f0*(abs(x-y)-0.06f0))",
    progress=False,
    verbosity=0,
    random_state=SEED,
    output_directory=tempfile.mkdtemp(),
)
model.fit(X, y, weights=w)
front = model.equations_[["complexity", "loss", "equation"]].assign(loss=lambda e: 1000 * e.loss)
front.to_csv(HERE / f"pysr_front_{SEED}.csv", index=False)
print(len(d), "stars")
print(front.to_string(index=False))
