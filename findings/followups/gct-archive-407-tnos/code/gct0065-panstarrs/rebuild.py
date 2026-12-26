"""PS1 and DR10 pixel replay. Run in a scratch directory with the code on your Python path."""

from pathlib import Path
from downps import work, ThreadPoolExecutor
from sampleps import run
from static import backgrounds
import json
import pandas as pd, numpy as np

root = Path(__file__).resolve().parent
read = lambda name: pd.read_csv(root / (name + ".csv"), float_precision="round_trip")
d = read("pan")
Path("warps").mkdir(exist_ok=True)
with ThreadPoolExecutor(2) as pool:
    list(pool.map(work, d.itertuples(index=False)))
for r in d.itertuples():
    p = Path("warps", r.shortname + ".npz")
    assert p.exists(), r.shortname
    assert json.loads(str(np.load(p)["row"]))["sha"] == r.sha256, r.shortname
q, s, t = run(d.drop(columns=["status", "on", "w84", "aperture"]))
assert (q.status == d.status).all()
np.testing.assert_allclose(
    q[["on", "w84", "aperture"]],
    d[["on", "w84", "aperture"]],
    rtol=0.0001,
    atol=0.0001,
    equal_nan=True,
)


def compare(a, b):
    assert list(a.file) == list(b.file)
    np.testing.assert_allclose(
        a.iloc[:, 1:], b.iloc[:, 1:], rtol=0.00015, atol=0.00015, equal_nan=True
    )


compare(s, read("control"))
compare(t, pd.concat([read("sky0"), read("sky1")]))
compare(backgrounds(d[d.status == "usable"]), read("background"))
print("Image replay passed")
