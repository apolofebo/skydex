"""Eclipse times in all nine sectors and a search over every period, with the entry's 30.609 d tested."""
import numpy as np,json
from scipy.optimize import least_squares
S=[2,3,29,30,69,104,105,106,107];ev=[(2,1361.39),(2,1376.76),(29,2090.97),(30,2126.62),(30,2141.97),(69,3197.94),(104,4182.62),(105,4218.25),(106,4233.55),(107,4269.27),(107,4284.64)];D={s:np.load(f's{s}.npz') for s in S};R=[]
sh=lambda x,p:1-p[0]*np.exp(-(abs(x-p[1])/p[2])**p[3])
W=[]
for s,c in ev:
    d=D[s];t,f=d['t'],d['ap1.6'];w=abs(t-c)<.45;t,f=t[w],f[w]/np.median(f[w]);o=abs(t-c)>.2
    if min((o&(t<c)).sum(),(o&(t>c)).sum())<5:
        R.append((s,c,np.nan,np.nan,np.nan,np.nan,int((t<c).sum()),int((t>c).sum())));continue
    co=np.polyfit(t[o]-c,f[o],1);f=f/np.polyval(co,t-c);r=least_squares(lambda p:sh(t,p)-f,[.4,c,.09,2.5],x_scale=[.1,.01,.01,.5],loss='soft_l1',f_scale=.005);e=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))*2*r.cost/(len(t)-4));R.append((s,c,r.x[1],e[1],r.x[0],2*r.x[2]*np.log(2)**(1/r.x[3])*24,int((t<c).sum()),int((t>c).sum())));W.append((s,r.x[1]))
for r in R:print(r)
T=np.array([[r[2],r[3]] for r in R if np.isfinite(r[2])])
dur=np.array([r[5] for r in R if np.isfinite(r[2])])
def par(P,T0=1361.39):return ((T[:,0]-T0)/P+.5)%1-.5
A=abs(par(51.015))<.05;B=~A;n=np.round((T[:,0]-1361.39)/51.015-np.where(A,0,.3013))
M=np.stack([A*1.,B*1.,n],1);sig=np.hypot(T[:,1],.002);co=np.linalg.lstsq(M/sig[:,None],T[:,0]/sig,rcond=None)[0];cv=np.linalg.inv((M/sig[:,None]).T@(M/sig[:,None]));res=T[:,0]-M@co
print('TA,TB,P',co,np.sqrt(np.diag(cv)),'residual min',np.round(res*1440,1),'n',n,'A',A);P=co[2];sep=(co[1]-co[0])/P;print('phase of B',sep,'rms',res.std()*1440)
print('FWHM hours A',dur[A],'B',dur[B])
# depth in 6-hour windows centred on predicted times
def depth(c):
    o=[]
    for s in S:
        t,f=D[s]['t'],D[s]['ap1.6'];w=abs(t-c)<.06;b=(abs(t-c)>.3)&(abs(t-c)<1)
        if w.sum()>=.5*.12/np.median(np.diff(t)) and b.sum()>5:o.append(1-np.median(f[w])/np.median(f[b]))
    return o
chk=[]
for nm,TA,PP,ph in(('entry 30.609 d',58360.8898-56999.5,30.60925,.5023),('new 51.015 d',co[0],P,sep)):
    for k in range(0,100):
        for l,x in(('first',0),('second',ph)):
            c=TA+(k+x)*PP;d=depth(c)
            if d:chk.append((nm,l,k,round(c,2),round(d[0],3)));print(*chk[-1])
# exhaustive search: every period 3-120 d, two eclipses at any separation; count of covered predicted eclipses that are missing
obs=T[:,0];import itertools
grid=[];allt=[(D[s]['t'],D[s]['ap1.6']/np.median(D[s]['ap1.6'])) for s in S];cover=np.concatenate([t for t,_ in allt]);cover.sort();cov=lambda c:np.diff(np.searchsorted(cover,[c-.05,c+.05]))[0]>=3
ok=[]
for PP in np.arange(3,120,.002):
    ph=((obs-obs[0])/PP);ph0=np.sort(ph%1);tol=.15/PP
    # cluster phases into at most two groups
    g=[];
    for x in ph%1:
        for y in g:
            if abs((x-y+.5)%1-.5)<tol:break
        else:g.append(x)
        if len(g)>2:break
    if len(g)>2:continue
    miss=sum(1 for y in g for k in range(int((4291-obs[0])/PP)+2) if cov(obs[0]+(k+y)*PP) and np.min(abs(obs-(obs[0]+(k+y)*PP)))>.3 and abs(obs[0]+(k+y)*PP-4233.55)>.3);ok.append((round(PP,3),len(g),miss))
print('periods that fit all eclipses',len(ok),sorted(ok,key=lambda q:q[2])[:12])
json.dump(dict(events=R,TA=co[0],TB=co[1],P=P,err=np.sqrt(np.diag(cv)).tolist(),phaseB=sep,res_min=(res*1440).tolist(),check=chk,search=[list(map(float,x)) for x in sorted(ok,key=lambda q:q[2])[:20]],n_search=len(ok)),open('times.json','w'),indent=1,default=float)
