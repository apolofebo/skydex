"""Eclipse times in all sectors, one clock, missing-eclipse test, search over every period, ZTF and Gaia check."""
import numpy as np,json,pandas as pd
from scipy.optimize import least_squares
S=[14,20,40,47,53,60,74];ev=[(14,1707.27,0),(40,2403.98,0),(40,2412.15,1),(60,2944.92,1),(74,3313.77,1)];D={s:np.load(f's{s}.npz') for s in S};R=[]
def shp(t,p,ex):return 1-p[0]*np.mean([np.exp(-(abs((t+o*ex-p[1])/p[2]))**p[3]) for o in(-.4,-.2,0,.2,.4)],0)
for s,c,h in ev:
    d=D[s];t,f=d['t'],d['ap1.6'];w=(abs(t-c)<.55)&(t<3313.92 if s==74 else True);t,f=t[w],f[w]/np.median(f[w]);ex=np.median(np.diff(t));o=abs(t-c)>(.12 if h==0 else .26);side=[(o&(t<c)).sum(),(o&(t>c)).sum()]
    one=min(side)<4;g=lambda p:(p[4]+(0 if one else p[5])*(t-c))*shp(t,p,ex)-f;r=least_squares(g,[.5,c,.05+.07*h,2.,1.,0.],x_scale=[.1,.01,.01,.5,.01,.01],loss='soft_l1',f_scale=.01);sd=np.sqrt(2*r.cost/(len(t)-6));J=r.jac if not one else r.jac[:,:5];e=np.sqrt(np.diag(np.linalg.inv(J.T@J)))*sd;fw=2*r.x[2]*np.log(2)**(1/r.x[3])*24;R.append((s,h,r.x[1],e[1],r.x[0],e[0],fw,sd,side));print(s,'wide' if h else 'narrow','t %.4f+-%.4f depth %.3f+-%.3f fwhm %.2f h sd %.4f'%(r.x[1],e[1],r.x[0],e[0],fw,sd),side)
T=np.array([r[2] for r in R]);E=np.array([max(r[3],.001) for r in R]);H=np.array([r[1] for r in R]);E[-1]=np.hypot(E[-1],.01);n=np.array([0,17,17,30,39]);M=np.stack([1-H,H,n],1).astype(float);W=M/E[:,None];co=np.linalg.lstsq(W,T/E,rcond=None)[0];cv=np.linalg.inv(W.T@W);ph=(co[1]-co[0])/co[2];print('TA %.4f TB %.4f P %.5f'%tuple(co),np.sqrt(np.diag(cv)),'phase wide %.5f'%ph,'residual min',((T-M@co)*1440).round(1))
P,TA,TB=co[2],co[0],co[1]
def depth(c,hw=.05):
    o=[]
    for s in S:
        t,f=D[s]['t'],D[s]['ap1.6'];w=abs(t-c)<hw;b=(abs(t-c)>.35)&(abs(t-c)<1.2)
        if w.sum()>=.5*2*hw/np.median(np.diff(t)) and b.sum()>5:o.append((s,1-np.median(f[w])/np.median(f[b])))
    return o
print('all predicted eclipses that TESS covers:');chk=[]
for k in range(-1,42):
    for l,x in(('narrow',TA),('wide',TB)):
        for s,d in depth(x+k*P):chk.append((l,k,x+k*P,s,d));print('  ',l,k,round(x+k*P,2),s,round(d,3))
cover=np.sort(np.concatenate([D[s]['t'] for s in S]));cov=lambda c:np.diff(np.searchsorted(cover,[c-.04,c+.04]))[0]>=3;ok=[]
for q in np.arange(3,400,.001):   # every period: one narrow and one wide eclipse per cycle at fixed phases
    a=(T[1]-T[0])/q;b=(T[3]-T[2])/q;c=(T[4]-T[2])/q
    if max(abs(a-round(a)),abs(b-round(b)),abs(c-round(c)))*q>.06:continue
    miss=sum(1 for t0 in(T[0],T[2]) for k in range(int((1683-t0)/q)-1,int((3340-t0)/q)+2) if cov(t0+k*q) and np.min(abs(T-(t0+k*q)))>.3);ok.append((round(q,3),miss))
g=[]
for q,m in ok:
    if not g or q-g[-1][0]>.05:g.append((q,m))
print('periods that fit',g)
z=pd.read_csv('e_ztf.csv');z=z[z.catflags==0];z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));gg=pd.read_csv('e_gaia.csv')
print('ZTF/Gaia points inside eclipses and dips outside');rows=[]
for nm,t,f in [(b,z[z.filtercode==b].hjd.values-2457000,z[z.filtercode==b].f.values) for b in('zg','zr','zi')]+[('gaia_g',gg.g_obs_time.values+2455197.5-2457000,(gg.g_flux/gg.g_flux.median()).values)]:
    xa=((t-TA)/P+.5)%1-.5;xb=((t-TB)/P+.5)%1-.5;ia,ib=abs(xa)*P<.09,abs(xb)*P<.2;print(' ',nm,len(t),'narrow',[(round(a*P*24,1),round(b,2)) for a,b in zip(xa[ia],f[ia])],'wide',[(round(a*P*24,1),round(b,2)) for a,b in zip(xb[ib],f[ib])],'other <0.85:',[(round(((a-TA)/P)%1,3),round(b,2)) for a,b in zip(t[~ia&~ib],f[~ia&~ib]) if b<.85])
json.dump(dict(P=P,TA=TA,TB=TB,err=np.sqrt(np.diag(cv)).tolist(),phaseB=ph,res_min=((T-M@co)*1440).tolist(),events=R,check=chk,periods=g),open('times.json','w'),indent=1,default=float)
