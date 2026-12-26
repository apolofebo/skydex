"""fit of the self-gravity law to six dates: surface density, width, ring centre; bootstrap, families, profiles, hold-outs. Every wave has its own free starting phase; nothing else is free per wave"""
import sys; sys.argv=['x']; from law import *; import os,itertools
from multiprocessing import Pool
ep=['f23','f24','v1','f162','v2','f140']; tt=np.array([T[s]-T['v1'] for s in ep]); INFL=np.array([1.5,1.3,1,1.3,1.6,1.3])
def data(lo,hi,floor=25.,smin=1.):
    D=[]
    for k in (-1,1):
        ms=np.arange(max(lo,2 if k<0 else 1),hi+1); P=[(lambda q,s:(q[0]*np.exp(1j*np.radians((k*KP[g]*(T[s]-T['v1']))%360)),q[1]))(amps(s,k,ms),s) for s in ep]
        for i,m in enumerate(ms):
            if (k,m)==(-1,6): continue           # raised by Ophelia
            z=np.array([p[0][i] for p in P]); e=np.array([p[1][i] for p in P])*INFL; sn=abs(z)/e; s=np.hypot(np.radians(floor),1/np.maximum(sn,.3)); w=1/s**2*(sn>smin); 
            c=1/(1/w[3]+1/w[4]) if w[3]*w[4]>0 else 0     # F162M and visit 2 are one day apart: share the systematic floor
            D.append((k,m,np.angle(z),w,sn,abs(z)))
    return [np.array([d[i] for d in D]) for i in range(6)]
def pred(kk,jj,sig,w,x0,prof='flat',X=None):
    X=xeff(np.arange(1,jj.max()+1),sig,w,prof,80)[jj-1] if X is None else X; return S1*jj*(kk*X-x0)          # deg/day; x0: ring centre outside the adopted radius -> slower
def wave_score(dw,PH,W): R=np.exp(1j*(PH+np.radians(dw[:,None]*tt[None]))); return abs((W*R).sum(1))
def grid(a):
    prof,sg,w,X0,idx,lo,hi,fl=a; kk,mm,PH,W,sn,A=data(lo,hi,fl); jj=mm+kk; X=xeff(np.arange(1,jj.max()+1),sg,w,prof,80)[jj-1]; return [wave_score(pred(kk,jj,sg,w,x0,X=X),PH,W*np.isin(np.arange(6),idx)) for x0 in X0]
if __name__=='__main__':
    rng=np.random.default_rng(4); SG=np.r_[np.arange(30,121,5),140,160]; X0=np.arange(-.3,.301,.05); ALL=(0,1,2,3,4,5)
    with Pool(3) as p:
        for lab,lo,hi,idx in (('m 1-50',1,50,ALL),('m 1-20',1,20,ALL),('m 21-50',21,50,ALL),('m 1-50, 2023+2024+visit 1',1,50,(0,1,2)),('m 1-50, visit 1 onwards',1,50,(2,3,4,5))):
            O=np.array(p.map(grid,[('flat',s,3.38,X0,idx,lo,hi,25.) for s in SG])); S=O.sum(2); i,j=np.unravel_index(S.argmax(),S.shape); bs=[]
            for _ in range(300): q=rng.integers(0,O.shape[2],O.shape[2]); B=O[:,:,q].sum(2); a,b=np.unravel_index(B.argmax(),B.shape); bs.append((SG[a],X0[b]))
            bs=np.array(bs); kk=data(lo,hi)[0]; f=[SG[O[:,j][:,kk==k].sum(1).argmax()] for k in (-1,1)]
            print('%-28s waves %d best Sigma %d, centre offset %+.2f km; bootstrap Sigma %s, offset %s; k=-1 alone %d, k=+1 alone %d; profile over Sigma: %s'%(lab,O.shape[2],SG[i],X0[j],np.percentile(bs[:,0],(2.5,16,50,84,97.5)),np.round(np.percentile(bs[:,1],(16,50,84)),2),f[0],f[1],' '.join('%d:%.0f'%(a,b) for a,b in zip(SG,S.max(1)-S.max()))),flush=True)
        WW=np.array([2.2,2.6,3.0,3.4,3.8,4.2,4.8,5.6]); SS=np.array([15,25,35,45,55,65,75,85,95,110,130,160,200,260]); O=np.array(p.map(grid,[('flat',s,w,np.array([-.1,-.05,0,.05,.1]),ALL,1,50,25.) for w in WW for s in SS])).sum(2).max(1).reshape(len(WW),len(SS)); print('Sigma-width map (minus best)'); print('       '+' '.join('%5d'%s for s in SS))
        for w,r in zip(WW,O-O.max()): print('w %.1f '%w+' '.join('%5.0f'%x for x in r))
        for prof in ('ell','edge'):
            for w in (3.0,3.38,3.8): S=np.array(p.map(grid,[(prof,s,w,np.array([-.1,-.05,0,.05,.1]),ALL,1,50,25.) for s in SG])).sum(2).max(1); print('profile',prof,'w',w,'best Sigma',SG[S.argmax()],'score relative to flat map best %.0f'%(S.max()-O.max()))
