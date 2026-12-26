"""measured limits of the outer search: response from fake moons, error maps of the real search, all orbital longitudes (also those that fall off the detector)"""
import sys,os,json,numpy as np
from scipy.stats import norm as gau
sys.path.insert(0,os.path.expanduser('work/wA/code')); from epsf import *; W=os.path.expanduser('work/wA/'); RO=os.path.expanduser('work/out/'); FU={1:22.1,2:25.3}
T1=float(sys.argv[1]); T2=float(sys.argv[2]); G=np.arange(130000,620001,10000.); F0=fits('sw'); S={}; cov={}; out={}
def resp(v):
    f=W+'out/orec_%s_v%d.json'%({1:'late',2:'full'}[v],v); L=[o for o in json.load(open(f)) if not o['masked'] and np.isfinite(o['resp0']) and o['f']>1.5]; a=np.array([o['a'] for o in L]); r=np.array([o['resp0'] for o in L]); w=np.sqrt([o['f'] for o in L]); u=(a-350000)/250000; k=np.ones(len(a),bool)
    for _ in range(4): c=np.polyfit(u[k],r[k],2,w=w[k]); e=r-np.polyval(c,u); s=1.4826*np.median(np.abs(e[k])); k=np.abs(e)<4*s
    return c,s,L
R={}
def transfer():
    f=W+'out/orec_late_v2.json'
    if not os.path.exists(f): return np.array([0.,1.])
    A=json.load(open(W+'out/orec_full_v2.json')); B=json.load(open(f)); a=[];r=[]
    for x,y in zip(A,B):
        if not x['masked'] and not y['masked'] and x['f']>1.5 and y['resp0'] and np.isfinite(x['resp0']+y['resp0']) and y['resp0']>0.5 and x['resp0']>0.5: a.append((x['a']-350000)/250000); r.append(x['resp0']/y['resp0'])
    a,r=np.array(a),np.array(r); k=np.abs(r-np.median(r))<0.25; print('full chain / residual stage in visit 2: median %.3f, scatter %.3f, n %d'%(np.median(r),1.4826*np.median(np.abs(r-np.median(r))),len(r))); return np.polyfit(a[k],r[k],1)
TR=transfer()
for v,j in ((1,6),(2,14)):
    c,s,L=resp(v)
    if v==1:
        c=np.polymul(c,TR)
        for o_ in L: o_['resp0']*=float(np.polyval(TR,(o_['a']-350000)/250000))
    R[v]=c; z=np.load(RO+'outer5_v%d.npz'%v); Z,f=z['Zc'],z['fc']; sg=np.where((Z>-8)&(np.abs(Z)>1e-3),np.abs(f/np.where(np.abs(Z)>1e-3,Z,1e-3)),np.inf); q,m,o,cam,T,co=setup('sw',j,F0); S[v]=[]; cov[v]=[]
    print('visit',v,'response at 130,200,300,400,500,600 thousand km',[round(float(np.polyval(c,(a-350000)/250000)),3) for a in (13e4,2e5,3e5,4e5,5e5,6e5)],'scatter %.3f'%s)
    for a in G:
        lam=np.tile(np.arange(0,2*np.pi,2*np.pi/1440),5); aa=np.repeat(a+np.array([-4000,-2000,0,2000,4000.]),1440); rr=aa*(E1[:,None]*np.cos(lam)+E2[:,None]*np.sin(lam)); xi,eta=o.proj(rr); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); ix,iy=np.rint(x).astype(int),np.rint(y).astype(int); ok=(ix>=1)&(iy>=1)&(ix<2047)&(iy<2047); e=np.full(len(x),np.inf); e[ok]=sg[iy[ok],ix[ok]]/np.polyval(c,(a-350000)/250000); S[v].append(e); cov[v].append(float(np.isfinite(e).mean()))
    pz=np.array([o_['f']*o_['resp0']/o_['sig'] if o_['sig']>0 else 0 for o_ in L]); Zf=np.array([o_['Z'] for o_ in L]); print('   fakes brighter than 1.5 DN: %d, found above %.1f: %d, predicted %.1f'%(len(L),T1,(Zf>=T1).sum(),gau.cdf(pz-T1).sum()),[(lo,hi,int(((pz>=lo)&(pz<hi)).sum()),int((Zf[(pz>=lo)&(pz<hi)]>=T1).sum())) for lo,hi in ((0,4),(4,5.5),(5.5,7),(7,9),(9,999))])
def bis(fun,p,lo,hi):
    if fun(hi)<p: return np.nan
    for _ in range(26):
        m=np.sqrt(lo*hi); lo,hi=(m,hi) if fun(m)<p else (lo,m)
    return m
rng=np.random.default_rng(2)
for v in (1,2): out[v]=dict(f50=[bis(lambda f:gau.cdf(f/s-T1).mean(),.5,.05,60) for s in S[v]],f90=[bis(lambda f:gau.cdf(f/s-T1).mean(),.9,.05,60) for s in S[v]],f50_on=[bis(lambda f:gau.cdf(f/s[np.isfinite(s)]-T1).mean(),.5,.05,60) if np.isfinite(s).sum()>50 else np.nan for s in S[v]],f90_on=[bis(lambda f:gau.cdf(f/s[np.isfinite(s)]-T1).mean(),.9,.05,60) if np.isfinite(s).sum()>50 else np.nan for s in S[v]],cov=cov[v])
q5=[];q9=[];ce=[]
for k in range(len(G)):
    x1=rng.choice(S[1][k],6000); x2=rng.choice(S[2][k],6000); e1,e2=rng.normal(size=(2,6000)); fn=lambda q:(((q*FU[1]/x1+e1)>T1)|((q*FU[2]/x2+e2)>T1)|(((q*FU[1]/x1+e1)>3.6)&((q*FU[2]/x2+e2)>3.6)&(np.hypot(q*FU[1]/x1+e1,q*FU[2]/x2+e2)>T2))).mean(); q5.append(bis(fn,.5,.002,3)); q9.append(bis(fn,.9,.002,3)); ce.append(float((np.isfinite(x1)|np.isfinite(x2)).mean()))
json.dump(dict(radius_km=G.tolist(),threshold_single=T1,threshold_pair=T2,visit1=out[1],visit2=out[2],q50=q5,q90=q9,either_visit_coverage=ce,flux50_nJy=[70*x for x in q5],flux90_nJy=[70*x for x in q9],radius50_km=[4.5*np.sqrt(x) for x in q5],radius90_km=[4.5*np.sqrt(x) for x in q9]),open(W+'limits_outer.json','w'))
print('   a     f50v1 f90v1(on chip) cov1   f50v2 f90v2 cov2   q50  q90  cov  R50 R90')
for k in range(0,len(G),4): print('%7.0f  %5.2f %5.2f %.2f   %5.2f %5.2f %.2f   %.4f %.4f %.2f  %.2f %.2f'%(G[k],out[1]['f50_on'][k],out[1]['f90_on'][k],cov[1][k],out[2]['f50_on'][k],out[2]['f90_on'][k],cov[2][k],q5[k],q9[k],ce[k],4.5*np.sqrt(q5[k]),4.5*np.sqrt(q9[k])))
