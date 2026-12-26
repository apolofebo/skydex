import numpy as np, pandas as pd, hashlib
from stack import p

a = []
for j, f in enumerate(pd.read_csv("jwforecast.csv").name):
    t = np.load(p / f"jw{j}.npz")
    a.append(
        dict(
            product=f,
            im_sha256=hashlib.sha256(t["im"].astype("<f4").tobytes()).hexdigest(),
        )
    )
pd.DataFrame(a).to_csv("jw_hashes.csv", index=False)
