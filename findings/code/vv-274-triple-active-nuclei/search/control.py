"""Step 6. Control: trios of DESI galaxies at least 5 arcsec apart, compared with activity labels swapped between galaxies of similar mass and redshift."""
import numpy as np,pandas as pd,sys

from groups import DA
P=pd.read_pickle('P.pkl');T=np.load('T2.npy');L=np.load('links.npy')
mass=np.concatenate([np.load(f'd{j}.npy',mmap_mode='r')['LOGMSTAR'] for j in range(12)])
ND=len(mass);z=P.z.values
L=L[(L<ND).all(1)]
ra,de=np.radians(P.ra.values[:ND]),np.radians(P.dec.values[:ND]);X=np.c_[np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)]
sep=np.linalg.norm(X[L[:,0]]-X[L[:,1]],axis=1)*206265
ok=(sep>=5)&(z[L].max(1)<0.35)&(z[L].min(1)>0.02);L=L[ok];sep=sep[ok]
# one mass cut to avoid HII regions and dwarfs; also drop near-duplicate fragments: keep objects with logM>9.5
m=(mass[L]>9.5).all(1);L=L[m]
from collections import defaultdict
nb=defaultdict(set)
for a,b in L: nb[a].add(b);nb[b].add(a)
tri=set()
for a in nb:
    s=sorted(nb[a])
    for i in range(len(s)):
        for j in range(i+1,len(s)):
            b,c=s[i],s[j]
            t=X[b]-X[c];d=np.linalg.norm(t)
            if d*206265<5 or d*DA(z[a])>100: continue
            tri.add(tuple(sorted((a,b,c))))
tri=np.array(sorted(tri));print('triples',len(tri))
def dedupe(tri): # count systems, not combos
    g=P.g.values[tri[:,0]];return g
strong=np.isin(T[:ND],['B','S','n']);wk=np.isin(T[:ND],['C','l']);
def count(st,wk):
    s=st[tri].sum(1);a=(st|wk)[tri].sum(1);g=P.g.values[tri[:,0]]
    f=lambda c:len(np.unique(g[c]))
    return np.array([f(s>=1),f(s>=2),f(s>=3),f((s>=2)&(a>=3)),f((s>=1)&(a>=3))])
print('labels: >=1 strong, >=2, 3, 2+C, 1+2C');obs=count(strong,wk);print('obs',obs)
# shuffle labels among all DESI galaxies in the same z,mass bin
U=np.unique(tri);allz=(z[:ND]>0.02)&(z[:ND]<0.35)&(mass>9.5);
key=(np.floor(z[:ND]/0.02)*1000+np.floor(np.nan_to_num(mass,nan=0)/0.2)).astype(int)
rng=np.random.default_rng(3)
def shuffled(pool):
    r=[]
    order=pool[np.argsort(key[pool],kind='stable')];ks=key[order]
    lo=np.searchsorted(ks,key[U],'left');hi=np.searchsorted(ks,key[U],'right')
    for _ in range(300):
        pick=order[(lo+rng.random(len(U))*(hi-lo)).astype(int)]
        s=np.zeros(ND,bool);w=np.zeros(ND,bool);s[U]=strong[pick];w[U]=wk[pick];r.append(count(s,w))
    return np.array(r)
A=shuffled(np.flatnonzero(allz));print('field labels',A.mean(0).round(2),A.std(0).round(2))
B=shuffled(U);print('shuffled in triples',B.mean(0).round(2),B.std(0).round(2),'max3',B[:,2].max())
s=strong[tri].sum(1);a=(strong|wk)[tri].sum(1)
for t in tri[(s>=2)&(a>=3)|(s>=3)]: print(P.g.values[t[0]],[f"{T[i]} {P.ra.values[i]:.4f} {P.dec.values[i]:.4f} {z[i]:.4f} M{mass[i]:.1f}" for i in t])
