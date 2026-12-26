"""ELG-13 in all nine TESS sectors (full-frame images): light curves and eclipse times."""
import numpy as np,json,sys
from tesspix import extract
from multiprocessing import Pool
P,T0=30.60925,58360.8898-56999.5;S=[2,3,29,30,69,104,105,106,107]
def one(s):
    try:
        t,o,bg,p=extract('elg13',s,22.94969,-41.10045);np.savez(f's{s}.npz',t=t,bg=bg,p=json.dumps(p),**o);return s,len(t),p
    except Exception as e:return s,repr(e)
if __name__=='__main__':
    print(one(2))
    with Pool(4) as p:
        for r in p.imap(one,S[1:]):print(r)
