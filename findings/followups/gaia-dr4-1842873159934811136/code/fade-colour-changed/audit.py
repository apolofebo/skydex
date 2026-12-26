"""Fading star: calibrated g, r, i fluxes per night, controls, place of the lost light, and dust against a fading component in the flux-flux plane.
Run after run.py: python3 audit.py"""
import numpy as np,json
from slim import load
from scipy.optimize import minimize_scalar,least_squares
n='g1842';A0,B0=2021.17,2021.27;rng=np.random.default_rng(3);out={};LC={}
for f in ('zg','zr','zi'):
    z=load(f);y,F,g,i0=z['year'],z['F'],z['g'],int(z['i0']);ns=np.isfinite(F).sum(0);cal=(g>15.3)&(g<18.8)&(ns>=.9*len(y));cal[i0]=False;zp=np.ones(len(y))
    for _ in range(15):
        m=np.nanmedian(F/zp[:,None],0);q=F/zp[:,None]/m;sd=1.4826*np.nanmedian(abs(q-np.nanmedian(q,0)),0);c=cal&(sd<2.5*np.nanmedian(sd[cal]));zp*=np.nanmedian(q[:,c],1)
    N=F/zp[:,None];E=z['E']/zp[:,None];pre,post=y<A0,y>B0;good=abs(np.log(zp/np.median(zp)))<.7;t=N[:,i0];b0=np.nanmedian(t[pre&good]);k=good&np.isfinite(t)
    base=1.4826*np.nanmedian(abs(t[pre&good]/b0-1));con=[j for j in range(len(g)) if j!=i0 and abs(g[j]-g[i0])<1 and ns[j]>.8*len(y)]
    cc=np.array([np.nanmedian(N[post&good,j])/np.nanmedian(N[pre&good,j]) for j in con]);cm=np.array([np.nanpercentile(N[post&good,j],3)/np.nanmedian(N[pre&good,j]) for j in con])
    LC[f]=(y[k],z['jd'][k],t[k]/b0,np.hypot(E[k,i0]/b0,.015));X,Y=z['FX'][:,i0]/zp,z['FY'][:,i0]/zp;lo=post&good&(t/b0<.5)
    ps=[]
    for V in (X,Y):
        fn=lambda i,j:(np.nanmedian(V[j])-np.nanmedian(V[i]))/(np.nanmedian(t[j])-np.nanmedian(t[i]));I,J=np.where(pre&good)[0],np.where(lo)[0]
        if len(J)>4:ps.append((fn(I,J),np.std([fn(rng.choice(I,len(I)),rng.choice(J,len(J))) for _ in range(500)])))
    out[f]=dict(n=int(k.sum()),n_pre=int((pre&k).sum()),base_scatter=base,calib=int(c.sum()),post_median=float(np.median(t[post&k])/b0),post_min=float((t[post&k]/b0).min()),controls=len(con),control_median_range=[cc.min(),cc.max()],control_p3_min=cm.min(),target_p3=float(np.percentile(t[post&k]/b0,3)),position=ps)
    print(f,json.dumps(out[f],default=lambda v:round(float(v),3)))
def pair(a,b,tol=.6):
    A,B=LC[a],LC[b];r=[]
    for i in range(len(A[0])):
        j=np.argmin(abs(B[1]-A[1][i]))
        if abs(B[1][j]-A[1][i])<tol:r.append((A[0][i],A[2][i],A[3][i],B[2][j],B[3][j]))
    return np.array(r)
gr,ir=pair('zg','zr'),pair('zi','zr');post=gr[:,0]>B0;D=gr[post];print('pairs g-r',len(gr),'after onset',len(D),' i-r',len(ir),(ir[:,0]>B0).sum())
# curves y(x) in normalised flux; x = r flux
S=np.linspace(1e-3,1.3,1301)
MOD={'dust, any law: g = r^k':(lambda x,p:x**p[0],[1.5]),
 'fading component: g = 1 - c(1 - r)':(lambda x,p:1-p[0]*(1-x),[1.2]),
 'ordinary dust, k = 1.40':(lambda x,p:x**1.40,[]),
 'ordinary dust over part of the light':(lambda x,p:np.where(x>p[0],p[0]+(1-p[0])*np.maximum((x-p[0])/(1-p[0]),0)**1.40,0),[.1]),
 'any dust over part of the light':(lambda x,p:np.where(x>p[0],p[0]+(1-p[0])*np.maximum((x-p[0])/(1-p[0]),0)**p[1],0),[.1,1.6])}
def dist(m,p,D,s):
    """orthogonal distance in units of the errors, with extra scatter s in both"""
    y=m(S,p);ex,ey=np.hypot(D[:,4],s),np.hypot(D[:,2],s);d=((D[:,3,None]-S)/ex[:,None])**2+((D[:,1,None]-y)/ey[:,None])**2;return np.sqrt(d.min(1))
def fit(name,D,s):
    m,p0=MOD[name]
    if not p0:return [],(np.minimum(dist(m,[],D,s),4)**2).sum()
    best=None
    from itertools import product
    G=[np.linspace(.6,2.4,37)] if 'any law' in name or 'component' in name else [np.linspace(0,.6,31)]+([np.linspace(1,3,41)] if len(p0)>1 else [])
    for q in product(*G):
        c=(np.minimum(dist(m,q,D,s),4)**2).sum()
        if best is None or c<best[1]:best=(list(map(float,q)),c)
    return best
s=.04;res={}
for _ in range(6):   # extra scatter so that the best model has chi2 per point of one
    c=min(fit(k,D,s)[1] for k in MOD);s*=np.sqrt(c/len(D))**1.0
print('extra scatter %.3f of the baseline flux'%s)
for k in MOD:
    p,c=fit(k,D,s);bs=[]
    # held-out years
    cv=0;yy=np.floor(D[:,0])
    for u in np.unique(yy):q,_=fit(k,D[yy!=u],s);cv+=(np.minimum(dist(MOD[k][0],q,D[yy==u],s),4)**2).sum()
    res[k]=dict(par=p,chi2=c,heldout=cv,n=len(D));print('  %-40s par %s chi2 %.1f  held-out years %.1f'%(k,np.round(p,2),c,cv))
out['g_vs_r']=dict(extra_scatter=s,models=res)
# binned curve and the local slope
bins=[]
for a,b in zip([.05,.15,.25,.35,.45,.55,.65,.75,.85,.95],[.15,.25,.35,.45,.55,.65,.75,.85,.95,1.1]):
    w=(D[:,3]>=a)&(D[:,3]<b)
    if w.sum()>2:bins.append((np.median(D[w,3]),np.median(D[w,1]),1.2533*np.std(D[w,1])/w.sum()**.5,int(w.sum())))
print('r flux, g flux, err, n');[print('  %.2f %.2f %.2f %d   dust1.40 %.2f'%(*q,q[0]**1.4)) for q in bins];out['bins']=bins
D2=ir[(ir[:,0]>B0)];print('i-r pairs (year, i, r):',[(round(a,2),round(b,2),round(d,2)) for a,b,_,d,_ in D2])
w=D2[:,3]<.85
if w.sum()>3:
    k=[np.median(np.log(D2[w,1][q])/np.log(D2[w,3][q])) for q in [rng.integers(0,w.sum(),w.sum()) for _ in range(500)]];out['i_over_r']=(float(np.median(np.log(D2[w,1])/np.log(D2[w,3]))),float(np.std(k)),int(w.sum()));print('i/r fade ratio in magnitudes',out['i_over_r'],'dust R_V=3.1: about 0.74')
open('nights.csv','w').write('band,year,flux,err\n'+'\n'.join(f'{f[1]},{a:.4f},{c:.3f},{d:.3f}' for f in LC for a,_,c,d in zip(*LC[f]))+'\n');np.savetxt('pairs.csv',gr,'%.6f',',',header='year,g,g_err,r,r_err',comments='');json.dump(out,open('results.json','w'),indent=1,default=float)
for u in range(2018,2026):
    print(u,{f:(round(float(np.median(LC[f][2][np.floor(LC[f][0])==u])),2),round(float(LC[f][2][np.floor(LC[f][0])==u].min()),2)) for f in LC if (np.floor(LC[f][0])==u).any()})
