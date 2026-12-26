"""Sorts objects with SBDynT (https://github.com/small-body-dynamics/SBDynT, commit 49f917c5 of 4 November 2026; the release v1.0.0
has another layout and does not work here), the tool used by the 2025 paper.  Installation: see README.md.

python3 sort_objects.py 11 "2011 BR163" "2015 RR245"       best fit and 10 clones, about 3 minutes per object
python3 sort_objects.py 91 "2011 BR163"                    as in catalog.csv: resonant_share is the number called Nresonant divided by 91
"""
import collections, os, sys, tempfile, warnings
import common as C
from orbits import clones

warnings.filterwarnings("ignore")
import rebound
from sbdynt import tno_classifier as TC


def published(X, jd):
    """everything done by the tool itself, starting from our orbits; X[0] is the best fit, the rest are clones"""
    r, v = C.planets(jd)
    s = rebound.Simulation()
    s.units = ("yr", "AU", "Msun")
    for k, n in enumerate(("sun", "jupiter", "saturn", "uranus", "neptune")):
        s.add(m=C.GM[k] / s.G, r=1e-5, x=r[k][0], y=r[k][1], z=r[k][2], vx=v[k][0], vy=v[k][1], vz=v[k][2], hash=n)
    s.N_active, s.dt, s.testparticle_type = 5, 0.2, 0
    for k, x in enumerate(X):
        s.add(m=0.0, x=x[0], y=x[1], z=x[2], vx=x[3], vy=x[4], vz=x[5], hash="x" if k == 0 else "x_%d" % k)
    s.move_to_com()
    with tempfile.TemporaryDirectory(dir=C.DATA) as where:     # 4 MB per clone; own folder, so that several runs do not mix
        return TC.run_and_MLclassify_TNO(sim=s, des="x", clones=len(X) - 1, saveic=False, save_sbdb=False, archivefile=os.path.join(where, "a.bin"), deletefile=True)[1]


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2 or not a[0].isdigit() or not 2 <= int(a[0]) <= 91:
        sys.exit(__doc__)
    n = int(a[0])
    for name in a[1:]:
        X, jd, src = clones(name)
        k = collections.Counter(published(X[:n], jd).clone_classification)
        print("%s (%s orbit): %s, resonant share %.3f" % (name, src, dict(k), k["Nresonant"] / n), flush=True)
