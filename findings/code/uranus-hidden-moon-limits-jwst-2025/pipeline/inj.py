"""fake moons: catalogue and injection into the raw group differences (visit ePSF x flux at the exact sub-pixel position of every group difference)"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from epsf import *; from orbfit import orbit; from prep import stampP; from major import mv
W=os.path.expanduser('work/wA/'); FU={1:22.1,2:25.3}   # peak DN per group of S/2025 U1
def catalogue(R,n=112,seed=11,a0=54600.,a1=139800.):
    rng=np.random.default_rng(seed+R); F=fits('sw'); C=[]; X={1:[],2:[]}; edges=np.linspace(a0,a1,n+1)
    big={v:None for v in (1,2)}
    for v,j in ((1,5),(2,13)):
        o=Obs(meta('sw',j)); r=mv(705,np.array([F[v]['epoch']]))[:,0]; big[v]=(E1@r,E2@r)
    for i in range(n):
        for tr in range(4000):
            a=rng.uniform(edges[i],edges[i+1]); q=np.exp(rng.uniform(np.log(1.2),np.log(8.0)))/FU[1]; nc=rng.random()<0.27; e=rng.uniform(0.001,0.01) if nc else 0.; inc=np.radians(rng.uniform(0.05,0.5)) if nc else 0.; w,om=rng.uniform(0,2*np.pi,2); L={v:rng.uniform(0,2*np.pi) for v in (1,2)}; good=True
            for v in (1,2):
                x,y=a*np.cos(L[v]),a*np.sin(L[v])
                for k,p in F[v]['orb'].items():
                    d=abs((np.degrees(L[v]-p[1])+180)%360-180); wd={'Puck':16,'Portia':18,'Juliet':16,'Belinda':15,'Cressida':14,'Desdemona':14,'Rosalind':14}.get(k,8); wa={'Puck':3500,'Portia':3000}.get(k,1800)
                    if abs(p[0]-a)<wa and d<wd: good=False
                if np.hypot(x-big[v][0],y-big[v][1])<17000: good=False
                for (x2,y2,a2) in X[v]:
                    if np.hypot(x-x2,y-y2)<6500 or (abs(a-a2)<2600 and np.hypot(x-x2,y-y2)<16000): good=False
            if good: break
        else: print('no place for',i,a); continue
        for v in (1,2): X[v].append((a*np.cos(L[v]),a*np.sin(L[v]),a))
        C.append(dict(id=len(C),a=float(a),q=float(q),e=float(e),inc=float(np.degrees(inc)),w=float(w),om=float(om),lon1=float(L[1]),lon2=float(L[2]),circ=bool(not nc)))
    json.dump(C,open(W+'cat_%d.json'%R,'w')); return C
def elements(c,v): return [c['a'],c['lon%d'%v],c['e']*np.sin(c['w']),c['e']*np.cos(c['w']),np.radians(c['inc'])*np.sin(c['om']),np.radians(c['inc'])*np.cos(c['om'])]
def track(j,c,F0=None):
    q,m,o,cam,T,co=setup('sw',j,F0); te=(o.emit(T.ravel())-q['epoch'])*86400; rv=orbit(elements(c,visit(j)),te); xi,eta=o.proj(rv); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); return x-co[...,0].ravel(),y-co[...,1].ravel()
def add(D,j,C,c0=0,h=25,y0=0):
    """D (90,ny,nx) cut starting at column c0 and row c0+y0"""
    v=visit(j); EP=np.load(O+'epsf_sw2_v%d.npy'%v); F0=fits('sw'); ny,nx=D.shape[1:]
    for c in C:
        x,y=track(j,c,F0); f=c['q']*FU[v]
        for k in range(len(x)):
            ix,iy=int(round(x[k])),int(round(y[k])); a0,a1,b0,b1=iy-h-c0-y0,iy+h+1-c0-y0,ix-h-c0,ix+h+1-c0
            s0,s1,t0,t1=max(a0,0),min(a1,ny),max(b0,0),min(b1,nx)
            if s0>=s1 or t0>=t1: continue
            p=stampP(EP,x[k]-ix,y[k]-iy,h); D[k][s0:s1,t0:t1]+=(f*p[s0-a0:s1-a0,t0-b0:t1-b0]).astype(D.dtype)
    return D
if __name__=='__main__':
    for R in (1,2): C=catalogue(R); print(R,len(C),'circular',sum(c['circ'] for c in C),'flux V1 range %.2f %.2f'%(min(c['q'] for c in C)*22.1,max(c['q'] for c in C)*22.1))
def catalogue2(R=2,n=150,seed=23,a0=54600.,a1=139800.):
    """second set: fluxes around the measured 5.5-sigma level of the first set"""
    import inj as I
    rng=np.random.default_rng(seed); C=I.catalogue(R,n=n,seed=seed,a0=a0,a1=a1); f55=lambda a: np.interp(a,[54600,56000,65000,78000,92000,110000,140000],[2.8,2.45,2.05,1.6,1.25,1.08,0.98])
    for c in C: c['q']=float(f55(c['a'])*rng.uniform(0.35,1.9)/FU[1])
    json.dump(C,open(W+'cat_%d.json'%R,'w')); return C
