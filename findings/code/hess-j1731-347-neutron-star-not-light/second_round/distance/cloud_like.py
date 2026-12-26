# likelihood ratio with my infrared star data. In front of the wall: N_H = c + R*Afore(r). Behind: + R*w(r), w from total infrared dust or CO.
import sys; sys.path.insert(0,'work/absorption_map/scripts')
from nhcomb import *; import pandas as pd
B='work/break_wall/data/'; d=pd.read_pickle(B+'stars.pkl'); z=np.load(B+'atot.npz'); X,Y,AT,L=z['X'],z['Y'],z['AT'],z['L']
d['L']=label(d.ra.values,d.dec.values); dd=1/d.p; q=(d.p/d.ep>6)&(d.c2<12); co=np.load(N+'data/co_regions.npz')
F=np.zeros(22);eF=np.zeros(22)
for r in range(22):
    s=q&(d.L==r)&(dd>1.5)&(dd<1.95); a=d.A[s].values; F[r]=np.median(a) if len(a) else np.nan; eF[r]=max(1.25*np.std(a)/max(len(a),1)**.5,.25) if len(a)>1 else .8
F=np.where(np.isfinite(F),F,np.nanmedian(F)); at=np.array([np.nanmean(AT[L==r]) for r in range(22)]); W2=np.maximum(co['12coWn2'],0)
print('reg: N_H(A,1.45) Afore Atot Wn2',[(r,round(TAB[r][1]*1.45,2),round(F[r],1),round(at[r],1),round(W2[r])) for r in range(3,22)])
nw=[14,19,20];ea=[3,4,12,16,17,18]; print('fore NW',F[nw].mean().round(2),'E',F[ea].mean().round(2),' tot NW',at[nw].mean().round(1),'E',at[ea].mean().round(1))
SZ=dict(k=np.array([14,19,20,21,8,3,4,5,7,6,10,11,12]),v=np.array([3.34,3.38,2.75,2.11,2.94,1.6,1.89,1.28,2.16,2.42,1.86,1.75,1.61]),e=np.array([.26,.35,.14,.32,.32,.5,.16,.17,.12,.17,.1,.14,.19]))
SZ={a:np.delete(b,5) for a,b in SZ.items()}
R=np.linspace(.05,.6,45); c=np.linspace(-1,2,61); sg_=np.geomspace(.02,.6,10); f=np.linspace(0,1,21)
def lev(k,v,e,w,phys=False,minus=()):
    m=~np.isin(k,minus); k,v,e=k[m],v[m],e[m]; out=[]
    for ff in ([0],f):
        tot=[]
        for g in ff:
            x=F[k]+g*w[k]; V=e**2+sg_[:,None,None]**2+(R[None,:,None]*eF[k])**2; r=v-R[None,:,None]*x-0; r=r[:,:,None,:]-c[None,None,:,None]
            l=-.5*(r**2/V[:,:,None,:]).sum(-1)-.5*np.log(V).sum(-1)[:,:,None]
            if phys: l=l-.5*((R-.26)/.06)[None,:,None]**2-.5*(c/.3)[None,None,:]**2
            tot.append(l)
        tot=np.array(tot); mx=tot.max(); out.append(mx+np.log(np.exp(tot-mx).mean()))
    return out[1]-out[0]
sets={}
for t in 'AB': k,v,e=nh(t); sets[t]=(k,v,np.hypot(e,.05*v))
sets['Suzaku']=(SZ['k'],SZ['v'],np.hypot(SZ['e'],.05*SZ['v']))
for nm,(k,v,e) in sets.items():
    print(nm,len(k),'ln L(behind wall)-lnL(in front): w=Atot-Afore',[round(lev(k,v,e,at-F,p,mi),1) for p in (False,True) for mi in ((),(14,),(14,19,20))],' w=CO',[round(lev(k,v,e,W2*.15,p,mi),1) for p in (False,True) for mi in ((),(14,),(14,19,20))],'(shape: all, no 14, no NW; physical: same)')
