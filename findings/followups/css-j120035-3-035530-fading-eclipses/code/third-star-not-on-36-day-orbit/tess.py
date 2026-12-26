"""CSS_J120035.3+035530 in TESS sectors 46 and 72."""
import numpy as np,json
from tesspix import extract
for s in(46,72):
    t,o,bg,p=extract('t',s,180.147081,3.925009);np.savez(f's{s}.npz',t=t,bg=bg,**o);print(s,len(t),t[0],t[-1],p)
