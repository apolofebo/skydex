"""TIC 190943559 in all eight TESS sectors (full-frame images)."""
import numpy as np,json
from tesspix import extract
from multiprocessing import Pool
S=[8,9,35,62,89,109,110,111]
def one(s):
    try:
        t,o,bg,p=extract('t',s,134.272844,-37.413980);np.savez(f's{s}.npz',t=t,bg=bg,p=json.dumps(p),**o);return s,len(t),p
    except Exception as e:return s,repr(e)
if __name__=='__main__':
    print(one(S[0]))
    with Pool(3) as p:
        for r in p.imap(one,S[1:]):print(r)
