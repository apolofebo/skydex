"""Post-hoc phase controls with the actual observation dates and widths held fixed."""
import numpy as np
import pandas as pd
from scipy.stats import rankdata
from physics import proj
from analysis import samples


def unit_rank(x):
    r = rankdata(x, axis=0)
    r -= r.mean(axis=0)
    return r / np.linalg.norm(r, axis=0)


def main():
    d = pd.read_csv("daily.csv").merge(samples(), on="source_id")
    dates = pd.read_csv("catalog.csv").dropna(subset=["rho"])
    rng = np.random.default_rng(8537)
    tests = []
    for label, g in [("validation", dates[dates["sample"] == "validation"]),
                     ("all_mass", dates[dates["sample"].str.startswith("mass")])]:
        sims = []
        for row in g.itertuples():
            q = d[d.source_id == row.source_id]
            predictions = abs(proj(q, np.arange(1024)/1024) - q.center_of_mass_velocity.values[:,None])
            sims.append(unit_rank(q.vbroad) @ unit_rank(predictions))
        sims = np.stack(sims)
        assert np.max(abs(sims[:,0] - g.rho.values)) < 1e-7
        R = unit_rank(g.R)
        estimate = R @ unit_rank(sims[:,0])
        counter = 0
        for i in range(100):
            trial = rng.integers(1024, size=(len(g),1000))
            aligned = np.take_along_axis(sims, trial, axis=1)
            counter += np.sum(R @ unit_rank(aligned) <= estimate + 1e-12)
        tests.append(dict(sample=label, n=len(g), rho=estimate, extreme=counter, p=(counter+1)/100001))
    result = pd.DataFrame(tests)
    print(result)
    result.to_csv("phase.csv", index=False, float_format="%.8g")


if __name__ == "__main__":
    main()
