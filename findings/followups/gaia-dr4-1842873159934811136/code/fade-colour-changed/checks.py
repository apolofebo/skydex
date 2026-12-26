"""Checks on audit.py: control stars, choice of nights, ordinary dust plus constant red light, and dust laws. Run after audit.py."""
import numpy as np,json
from itertools import product
gr=np.loadtxt('pairs.csv',delimiter=',',skiprows=1);D=gr[gr[:,0]>2021.27];R=json.load(open('results.json'));s=R['g_vs_r']['extra_scatter'];O={}
S=np.linspace(0,1,1001)
def chi(xm,ym,D,s=s):
    ex,ey=np.hypot(D[:,4],s),np.hypot(D[:,2],s);d=((D[:,3,None]-xm)/ex[:,None])**2+((D[:,1,None]-ym)/ey[:,None])**2;return (np.minimum(np.sqrt(d.min(1)),4)**2).sum()
S2=np.linspace(0,1.3,1301)
def fk(D,s=s,G=np.arange(1,3.51,.02)):
    c=[chi(S2,S2**k,D,s) for k in G];return float(G[np.argmin(c)]),float(min(c))
rng=np.random.default_rng(1)
yrs=np.unique(np.floor(D[:,0]));bs=[]
for _ in range(100):   # resample 30-day blocks
    b=np.floor(D[:,0]*12);u=np.unique(b);bs.append(fk(np.vstack([D[b==q] for q in rng.choice(u,len(u))]),G=np.arange(1.4,3,.04))[0])
O['k_all']=fk(D)[0];O['k_block_err']=float(np.std(bs))
for nm,w in dict(r_above_0p3=D[:,3]>.3,r_above_0p5=D[:,3]>.5,r_below_0p5=D[:,3]<.5).items():O['k_'+nm]=fk(D[w])+(int(w.sum()),)
for u in yrs:
    w=np.floor(D[:,0])==u;O['k_%d'%u]=fk(D[w])+(int(w.sum()),)
for z in (-.03,.03):   # zero-level error in either band
    for c,n in((1,'g'),(3,'r')):
        E=D.copy();E[:,c]+=z;O[f'k_{n}_shift{z:+}']=fk(E)[0]
for z in (.95,1.05):
    for c,n in((1,'g'),(3,'r')):
        E=D.copy();E[:,c]*=z;O[f'k_{n}_scale{z}']=fk(E)[0]
# dust k on part of the light with separate constant parts in g and r
def two(k):
    b=None
    for fg,fr in product(np.arange(0,.3,.02),np.arange(0,.4,.02)):
        c=chi(fr+(1-fr)*S2,fg+(1-fg)*S2**k,D)
        if b is None or c<b[2]:b=(float(fg),float(fr),float(c))
    return b
for k in (1.2,1.4,1.6,1.8,2.0,2.2,2.4):O['two_k%.1f'%k]=two(k)
# one fading component, both ends free: g = a + c r
b=min(((chi(S2,a+c*S2,D),a,c) for a in np.arange(-.4,.2,.02) for c in np.arange(.6,1.8,.02)));O['free_line']=tuple(map(float,b))
# CCM89 optical law
def ccm(l,RV):
    y=1/l-1.82;a=np.polyval([.32999,-.77530,.01979,.72085,-.02427,-.50447,.17699,1],y);bb=np.polyval([-2.09002,5.30260,-.62251,-5.38434,1.07233,2.28305,1.41338,0],y);return a+bb/RV
O['ccm']={str(r):(float(ccm(.4746,r)/ccm(.6366,r)),float(ccm(.7829,r)/ccm(.6366,r))) for r in (1.5,2,2.5,3.1,5)}
O['powerlaw_for_k']=float(np.log(O['k_all'])/np.log(.6366/.4746))
for k,v in O.items():print(k,v)
json.dump(O,open('checks.json','w'),indent=1)
