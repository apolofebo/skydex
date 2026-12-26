"""The same early/late comparison (a) in the nightly points printed in the parent entry, (b) inside one ZTF field. python3 cross.py parent.md"""
import sys,re,json,numpy as np
from slim import load
t=open(sys.argv[1]).read();S={};cur=None
for l in t.splitlines():
    m=re.match(r'\s+- label: (.*)',l)
    if m:cur=m[1];S[cur]=[]
    m=re.match(r'\s+- - ([\d.]+)$',l)
    if m:x=float(m[1])
    m=re.match(r'\s+  - (-?[\d.]+)$',l)
    if m and cur and '- - ' not in l:S[cur].append((x,float(m[1])/100))
S={k:np.array(v) for k,v in S.items() if len(v)>20};print({k:len(v) for k,v in S.items()})
g=[v for k,v in S.items() if 'ZTF g' in k][0];r=[v for k,v in S.items() if 'ZTF r' in k][0]
P=[(a,b,r[j,1]) for a,b in g for j in [np.argmin(abs(r[:,0]-a))] if abs(r[j,0]-a)<.0016 and a>2021.27];P=np.array(P);print('pairs',len(P))
O={}
def cmp(P,nm):
    k=np.log(np.clip(P[:,1],.01,None))/np.log(np.clip(P[:,2],.01,None))
    for lo,hi in((.45,.65),(.65,.85)):
        w=(P[:,2]>lo)&(P[:,2]<hi);e,l=w&(P[:,0]<2023),w&(P[:,0]>=2024)
        if min(e.sum(),l.sum())<3:print(nm,lo,'too few',e.sum(),l.sum());continue
        o=dict(n=[int(e.sum()),int(l.sum())],r=[float(np.median(P[e,2])),float(np.median(P[l,2]))],g=[float(np.median(P[e,1])),float(np.median(P[l,1]))],k=[float(np.median(k[e])),float(np.median(k[l]))],k_err=[float(1.2533*np.std(k[q])/q.sum()**.5) for q in(e,l)]);O[f'{nm} {lo}-{hi}']=o;print(nm,lo,hi,json.dumps(o))
cmp(P,'catalogue')
import os
if os.path.exists('images.txt'):   # field of every image, from the file name
    from astropy.time import Time
    fl=[]
    for f in open('images.txt').read().split():
        if '_sciimg' in f and ('_zg_' in f or '_zr_' in f):
            d=f.split('_')[2];fl.append((Time(f'{d[:4]}-{d[4:6]}-{d[6:8]}').jd+float('.'+d[8:]),f.split('_')[4],f.split('_')[3]+f.split('_')[5]+f.split('_')[7]))
    L={b:sorted((a,c) for a,bb,c in fl if bb==b) for b in('zg','zr')}
    Q=[]
    G=load('zg')
    gr=np.loadtxt('pairs.csv',delimiter=',',skiprows=1);nd={round(y,4):j for y,j in zip(G['year'],G['jd'])}
    for q in gr:
        j=nd.get(round(q[0],4));o=[min(L[b],key=lambda v:abs(v[0]-j)) for b in('zg','zr')]
        if q[0]>2021.27:Q.append((q[0],q[1],q[3],o[0][1],o[1][1]))
    from collections import Counter
    print(Counter((a[3],a[4]) for a in Q).most_common(8))
    for fd in sorted({a[3] for a in Q}):
        X=np.array([a[:3] for a in Q if a[3]==fd and a[4]==fd]);
        if len(X)>10:cmp(X,'field '+fd)
json.dump(O,open('cross.json','w'),indent=1)
