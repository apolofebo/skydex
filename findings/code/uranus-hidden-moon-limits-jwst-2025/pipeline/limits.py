"""measured limits of the inner search: response from fake moons, noise of the real maps, completeness against radius"""
import sys,os,json,glob,numpy as np
from scipy.stats import norm as gau
W=os.path.expanduser('work/wA/'); RO=os.path.expanduser('work/out/'); FU={1:22.1,2:25.3}
def recs(v): return [o for R in (1,2) if os.path.exists(W+'out/rec_%d_v%d.json'%(R,v)) for o in json.load(open(W+'out/rec_%d_v%d.json'%(R,v)))]
def response(v,circ=True):
    L=[o for o in recs(v) if o['cov']>0.7 and (o['circ'] if circ else True)]; a=np.array([o['a'] for o in L]); r=np.array([o['resp0'] for o in L]); w=np.sqrt(np.array([o['f'] for o in L])); u=(a-95000)/45000; k=np.ones(len(a),bool)
    for it in range(4): c=np.polyfit(u[k],r[k],3,w=w[k]); e=r-np.polyval(c,u); s=1.4826*np.median(np.abs(e[k])); k=np.abs(e)<4*s
    return c,s
def noise(v):
    r=np.load(RO+'map4_v%d.npz'%v); A=r['AA']; D=r['D']; s=r['s']; SL=r['SL']; med=np.median(D,1,keepdims=True); sg=np.maximum(np.broadcast_to(s[:,None],SL.shape),SL)/np.sqrt(np.maximum(D,1e-9)); sg[D<0.25*med]=np.inf; return A,sg
def comp(f,sg,thr): return gau.cdf(f/sg-thr).mean()
def solve(sg,thr,p):
    lo,hi=0.05,60.
    if comp(hi,sg,thr)<p: return np.nan
    for _ in range(40):
        m=np.sqrt(lo*hi)
        if comp(m,sg,thr)<p: lo=m
        else: hi=m
    return m
if __name__=='__main__':
    T1=float(sys.argv[1]) if len(sys.argv)>1 else 5.5; T2=float(sys.argv[2]) if len(sys.argv)>2 else 7.0; out={}; G=np.arange(55000,140001,1000.); S={}
    for v in (1,2):
        c,s=response(v); A,sg=noise(v); S[v]=[]; print('visit',v,'response at 55,65,80,100,120,139 thousand km',[round(float(np.polyval(c,(a-95000)/45000)),3) for a in (55e3,65e3,80e3,100e3,120e3,139e3)],'scatter %.3f'%s); r5=[];r9=[]; cv=[]
        for a in G:
            i=np.where(np.abs(A-a)<=525)[0]; x=(sg[i]/np.polyval(c,(A[i]-95000)/45000)[:,None]).ravel()[::3]; S[v].append(x); r5.append(solve(x,T1,.5)); r9.append(solve(x,T1,.9)); cv.append(np.isfinite(x).mean())
        out[v]=dict(f50=r5,f90=r9,cov=cv)
        # check prediction against the fakes
        L=[o for o in recs(v) if o['circ']]; pz=np.array([o['f']*o['resp0']/o['sig'] for o in L]); Z=np.array([o['Z'] for o in L]); det=Z>=T1; pr=gau.cdf(pz-T1)
        print('  circular fakes %d: found %d, predicted %.1f'%(len(L),det.sum(),pr.sum()),' by expected S/N:',[(lo,hi,int(((pz>=lo)&(pz<hi)).sum()),int(det[(pz>=lo)&(pz<hi)].sum()),round(float(pr[(pz>=lo)&(pz<hi)].sum()),1)) for lo,hi in ((0,3),(3,4.5),(4.5,5.5),(5.5,6.5),(6.5,8),(8,200))],'missed above 8:',[(o['id'],round(o['a']),round(o['f'],2),round(o['Z'],1)) for o,q in zip(L,pz) if q>8 and o['Z']<T1])
        N=[o for o in recs(v) if not o['circ']]; ac=np.array([np.polyval(c,(o['a']-95000)/45000) for o in N]); ex=np.array([o['f'] for o in N])*ac/np.array([o['sig'] for o in N]); zz=np.array([o['Z'] for o in N]); e=np.array([o['e'] for o in N]); inc=np.array([o['inc'] for o in N])
        for nm,m in (('e<0.004',e<0.004),('0.004-0.007',(e>=.004)&(e<.007)),('e>0.007',e>=.007),('inc>0.3',inc>.3)): 
            if m.any(): print('  %-12s n %d  Z relative to a circular orbit %.2f (min %.2f)'%(nm,m.sum(),np.median((zz/ex)[m&(ex>7)]) if (m&(ex>7)).any() else np.nan,np.min((zz/ex)[m&(ex>7)]) if (m&(ex>7)).any() else np.nan))
    # both visits together: q = flux relative to S/2025 U1
    rng=np.random.default_rng(1); q5=[];q9=[]
    for k,a in enumerate(G):
        n=4000; x1=rng.choice(S[1][k],n); x2=rng.choice(S[2][k],n); e1,e2=rng.normal(size=(2,n)); 
        def pq(q): z1=q*FU[1]/x1+e1; z2=q*FU[2]/x2+e2; return ((z1>T1)|(z2>T1)|((z1>3)&(z2>3)&(np.hypot(z1,z2)>T2))).mean()
        for p,L in ((.5,q5),(.9,q9)):
            lo,hi=0.003,3.
            for _ in range(24):
                m=np.sqrt(lo*hi); lo,hi=(m,hi) if pq(m)<p else (lo,m)
            L.append(m if pq(3.)>p else np.nan)
    res=dict(radius_km=G.tolist(),threshold_single=T1,threshold_pair=T2,flux_unit='peak DN per group difference (21.474 s)',visit1=out[1],visit2=out[2],q50=q5,q90=q9,flux50_nJy=[70*x for x in q5],flux90_nJy=[70*x for x in q9],radius50_km=[4.5*np.sqrt(x) for x in q5],radius90_km=[4.5*np.sqrt(x) for x in q9]); json.dump(res,open(W+'limits_inner.json','w'))
    print('   a      f50v1 f90v1 cov1  f50v2 f90v2 cov2   both q50   q90   nJy50 nJy90  R50 R90 (km, S/2025 U1 = 4.5 km)')
    for k in range(0,len(G),5): print('%7.0f  %5.2f %5.2f %.2f  %5.2f %5.2f %.2f   %.4f %.4f  %5.1f %5.1f  %.2f %.2f'%(G[k],out[1]['f50'][k],out[1]['f90'][k],out[1]['cov'][k],out[2]['f50'][k],out[2]['f90'][k],out[2]['cov'][k],q5[k],q9[k],70*q5[k],70*q9[k],4.5*np.sqrt(q5[k]),4.5*np.sqrt(q9[k])))
