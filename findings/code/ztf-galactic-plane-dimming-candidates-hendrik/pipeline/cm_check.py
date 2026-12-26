"""Gleichtakt-Test für nicht periodische Endkandidaten: 24 nächste ZTF-Objekte desselben Feldes – dunkeln sie in den Dip-Belichtungen ab?
usage: cm_check.py final.jsonl out.json [sign]"""
import sys, os, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__)); import lcana, stage3
F = [json.loads(l) for l in open(sys.argv[1])]; out = sys.argv[2]; sign = int(sys.argv[3]) if len(sys.argv) > 3 else 1
R = json.load(open(out)) if os.path.exists(out) else {}
from concurrent.futures import ThreadPoolExecutor
def one(w):
    d = lcana.clean(pd.read_csv(f"{lcana.LCDIR}/q{w['oid']}.csv"))
    if sign < 0: d['mag'] = 2 * d.med - d.mag; d['dm'] = -d.dm
    d['z'] = d.dm / d.sig; d['isdip'] = (d.z > 4) & (d.dm > 0.1)
    try: nb = stage3.neighbour_check(w['ra'], w['dec'], w['oid'], d, [], sign)
    except Exception as ex: nb = dict(err=str(ex)[:200])
    return w['oid'], nb
todo = [w for w in F if not w['periodic'] and str(w['oid']) not in R]
with ThreadPoolExecutor(4) as ex:
    for oid, nb in ex.map(one, todo):
        R[str(oid)] = nb; json.dump(R, open(out, 'w'), indent=1, default=float)
        print(oid, {k: v for k, v in nb.items() if k != 'close_neighbours'}, flush=True)
