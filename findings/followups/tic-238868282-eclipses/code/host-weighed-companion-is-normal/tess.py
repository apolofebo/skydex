"""TIC 238868282 in all ten TESS sectors (full-frame images)."""
import numpy as np,json
from tesspix import extract
from multiprocessing import Pool
S=[1,27,28,67,68,95,101,102,103,104]
def one(s):
    try:
        t,o,bg,p=extract('t',s,343.15036,-68.49275);np.savez(f's{s}.npz',t=t,bg=bg,p=json.dumps(p),**o);return s,len(t),p
    except Exception as e:return s,repr(e)
if __name__=='__main__':
    print(one(1))
    with Pool(3) as p:
        for r in p.imap(one,S[1:]):print(r)
