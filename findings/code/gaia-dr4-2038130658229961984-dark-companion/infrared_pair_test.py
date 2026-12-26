"""Does the star show the extra infrared light of a hidden pair of K dwarfs? Compared with field stars of similar colour, brightness and distance; fake pairs are added to them."""
import numpy as np
from scipy.spatial import cKDTree
def rd(f):
    L=[x for x in open(f).read().split('\n') if x and x[0]!='#']; h=L[0].split('\t'); R=[]
    for x in L[3:]:
        v=x.split('\t')
        if len(v)==len(h): R.append(v)
    c={k:i for i,k in enumerate(h)}
    def g(k):
        o=[]
        for r in R:
            try:o.append(float(r[c[k]]))
            except: o.append(np.nan)
        return np.array(o)
    return g,R,c
g,R,c=rd('sed/gaia.tsv'); ra,de=g('RA_ICRS'),g('DE_ICRS'); xy=lambda a,b:np.c_[(a-290.27258)*np.cos(np.radians(28.774)),b-28.77421]*3600
F={k:g(k) for k in('Plx','Gmag','BPmag','RPmag')}
def match(f,cols):
    h,_,_=rd(f); T=cKDTree(xy(h('RAJ2000'),h('DEJ2000'))); d,i=T.query(xy(ra,de)); d2,_=T.query(xy(ra,de),k=2); ok=(d<1)&(d2[:,1]>6); 
    for k in cols: v=h(k); F[k]=np.where(ok,v[np.minimum(i,len(v)-1)],np.nan)
match('sed/tm.tsv',['Jmag','Hmag','Kmag']); match('sed/wise.tsv',['W1mag','W2mag'])
tg=dict(G=13.99359,bprp=.71686554,Plx=1.0824,Jmag=13.114,Hmag=12.850,Kmag=12.858,W1mag=12.770,W2mag=12.787); 
import csv; 
bprp=F['BPmag']-F['RPmag']; plx=F['Plx']+.04; M=F['Gmag']+5*np.log10(plx/100); tM=tg['G']+5*np.log10(tg['Plx']/100)
B=['Jmag','Hmag','Kmag','W1mag','W2mag']
E=[l.split() for l in open('sed/eem.txt')]; hd=next(x for x in E if x and x[0]=='#SpT'); T=[x for x in E if x and x[0][-1:]=='V' and x[0][0] in 'AFGKM' and len(x)>=len(hd)-1]
def col(k): 
    j=hd.index(k); o=[]
    for x in T:
        try:o.append(float(x[j].rstrip(':')))
        except:o.append(np.nan)
    return np.array(o)
ms,MG,BR,GR,MJ,JH,MK,KW,WW=[col(k) for k in('Msun','M_G','Bp-Rp','G-Rp','M_J','J-H','M_Ks','Ks-W1','W1-W2')]
ok=np.all(np.isfinite([ms,MG,BR,GR,MJ,JH,MK,KW,WW]),axis=0)&(ms<2)&(ms>.2); s=np.argsort(ms[ok]); ip=lambda m,y:np.interp(m,ms[ok][s],y[ok][s])
def mags(m): G=ip(m,MG); RP=G-ip(m,GR); K=ip(m,MK); W=K-ip(m,KW); return dict(G=G,BP=RP+ip(m,BR),RP=RP,Jmag=ip(m,MJ),Hmag=ip(m,MJ)-ip(m,JH),Kmag=K,W1mag=W,W2mag=W-ip(m,WW))
def add(a,b,n=2): return {k:-2.5*np.log10(10**(-.4*a[k])+n*10**(-.4*b[k])) for k in a}
for (lo,hi) in((.8,1.4),(.9,1.3),(.6,1.8)):
    q=(plx>lo)&(plx<hi)&(abs(bprp-tg['bprp'])<.13)&(abs(M-tM)<.7)&np.all([np.isfinite(F[k]) for k in B],axis=0)
    Y=np.array([F['Gmag'][q]-F[k][q] for k in B]); X=np.c_[np.ones(q.sum()),bprp[q]-tg['bprp'],M[q]-tM]; keep=np.ones(q.sum(),bool)
    for _ in range(5):
        C=np.linalg.lstsq(X[keep],Y[:,keep].T,rcond=None)[0]; r=Y.T-X@C; sd=1.4826*np.median(abs(r[keep]-np.median(r[keep],0)),axis=0); keep=(abs(r)<4*sd).all(1)
    S=np.cov(r[keep].T); obs=np.array([tg['G']-tg[k] for k in B])-C[0]; print(f'\nplx {lo}-{hi} N={keep.sum()} scatter',np.sqrt(np.diag(S)).round(3),'target excess',obs.round(3),'(+ = redder)')
    Si=np.linalg.inv(S); null=obs@Si@obs
    print('  no companion light: chi2 %.1f /5; field stars worse: %.0f%%'%(null,100*np.mean(np.einsum('ij,jk,ik->i',r,Si,r)>null)))
    for m1 in(1.25,):
      for m2 in(.7,.75,.8):
        h=mags(m1); p=mags(m2); t=add(h,p); sh=np.array([(t['G']-t[k])-(h['G']-h[k]) for k in B]); dc=(t['BP']-t['RP'])-(h['BP']-h['RP']); dM=t['G']-h['G']
        x=sh-C[1]*dc-C[2]*dM; k=(x@Si@obs)/(x@Si@x); print(f'   pair 2x{m2}: expected excess',x.round(3),'chi2 %.1f  best fraction %.2f +- %.2f'%((obs-x)@Si@(obs-x),k,(x@Si@x)**-.5))

print('\nINJECTION: field stars with a fake pair added that look as pair-free as the target')
for m1 in(1.0,1.12,1.25):
  for m2 in(.7,.75,.8,.9):
    h=mags(m1);p=mags(m2);t=add(h,p);sh=np.array([(t['G']-t[k])-(h['G']-h[k]) for k in B]);dc=(t['BP']-t['RP'])-(h['BP']-h['RP']);x=sh-C[1]*dc-C[2]*(t['G']-h['G'])
    kf=r[keep]@Si@x/(x@Si@x); kt=x@Si@obs/(x@Si@x); print(m1,f'2x{m2} target k={kt:.2f}; plain field k 1-99%:',np.percentile(kf,[1,50,99]).round(2),'injected as low as target:',int((kf+1<=kt).sum()),'of',len(kf))
