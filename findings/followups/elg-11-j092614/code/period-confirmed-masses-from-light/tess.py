"""ELG-11 in all seven TESS sectors (full-frame images)."""
import numpy as np,json
from tesspix import extract
from multiprocessing import Pool
S=[14,20,40,47,53,60,74]
def one(s):
    try:
        t,o,bg,p=extract('elg11',s,141.561936,73.539783);np.savez(f's{s}.npz',t=t,bg=bg,p=json.dumps(p),**o);return s,len(t),p
    except Exception as e:return s,repr(e)
if __name__=='__main__':
    print(one(14))
    with Pool(3) as p:
        for r in p.imap(one,S[1:]):print(r)
