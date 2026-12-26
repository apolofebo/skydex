from xspec import *; import numpy as np
Xset.chatter=0; Xset.abund='wilm'; Xset.xsect='vern'
AllData.dummyrsp(1.0,8.0,1400,'lin')
def flux(expr,p):
    AllModels.clear(); m=Model(expr); m.setPars(*p) if p else None; return np.array(m.energies(0)),np.array(m.values(0))
e,a=flux('TBabs*powerlaw',(1.0,0.0,1.0)); _,b=flux('powerlaw',(0.0,1.0)); _,ap=flux('apec',(0.74,1.0,0.0,1.0)); 
Xset.abund='angr'; Xset.xsect='bcmc'; _,w=flux('wabs*powerlaw',(1.0,0.0,1.0))
np.savez('work/absorption_map/data/xs.npz',e=e,sig=-np.log(a/b),sigw=-np.log(w/b),apec=ap)
c=(e[1:]+e[:-1])/2
for x in (1.2,1.5,2,3): i=np.argmin(abs(c-x)); print(x,-np.log(a/b)[i],-np.log(w/b)[i])
