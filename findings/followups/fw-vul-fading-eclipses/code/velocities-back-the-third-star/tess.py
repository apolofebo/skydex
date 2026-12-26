"""FW Vul in TESS sectors 14, 41 and 54."""
import numpy as np
from tesspix import extract
from multiprocessing import Pool
def one(s):
    t,o,bg,p=extract('t',s,295.213536,27.217025);np.savez(f's{s}.npz',t=t,bg=bg,**o);return s,len(t),t[0],t[-1],p
if __name__=='__main__':
    print(one(14))
    with Pool(2) as p:print(p.map(one,(41,54)))
