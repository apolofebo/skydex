"""BD-06 1124 (TIC 249030605) in all TESS sectors with full-frame images."""
import numpy as np,json
from tesspix import extract
from multiprocessing import Pool
S=[5,32,98,110]
def one(s):
    try:
        t,o,bg,p=extract('t',s,78.956333,-5.874194);np.savez(f's{s}.npz',t=t,bg=bg,p=json.dumps(p),**o);return s,len(t),t[0],t[-1],p
    except Exception as e:return s,repr(e)
if __name__=='__main__':
    print(one(S[0]))
    with Pool(3) as p:
        for r in p.imap(one,S[1:]):print(r)
