"""TIC 33296787 in all four TESS sectors (full-frame images)."""
import numpy as np,json
from tesspix import extract
from multiprocessing import Pool
S=[7,33,87,111]
def one(s):
    try:
        t,o,bg,p=extract('t',s,105.938322,-0.536307);np.savez(f's{s}.npz',t=t,bg=bg,p=json.dumps(p),**o);return s,len(t),p
    except Exception as e:return s,repr(e)
if __name__=='__main__':
    print(one(S[0]))
    with Pool(3) as p:
        for r in p.imap(one,S[1:]):print(r)
