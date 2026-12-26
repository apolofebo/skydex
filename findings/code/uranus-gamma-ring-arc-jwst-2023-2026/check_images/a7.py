"""second path without any ring or PSF model: raw residual pixels near the gamma ring binned in co-moving longitude"""
import sys,pickle; sys.argv=['a7.py','b','0']; from ext import *; import ext; from an import four,field,smooth
from a3 import xenv,peak,TH,fld
SETS=dict(V1=['v%02d'%i for i in range(1,11)],V2=['v%02d'%i for i in range(11,17)],F140M=['f%d'%i for i in range(9)]); ms=np.arange(21,61); NB=240
def tents(E,r0,r1,rate):
    z=(E.a>r0)&(E.a<r1)&E.ok; yb=E.y[:,z]; yb=yb-yb.mean(0); num=np.zeros((len(E.te),NB)); den=np.zeros_like(num); l=np.degrees(E.l[z])
    for f in range(len(E.te)):
        th=(l-rate*(E.te[f].mean()-E.ep)-n0*(E.ep-EP[1]))%360/(360/NB); i=np.floor(th).astype(int)%NB; u=th-np.floor(th)
        for j,w in ((i,1-u),((i+1)%NB,u)): num[f]+=np.bincount(j,w*yb[f],NB); den[f]+=np.bincount(j,w,NB)
    return num,den
RES={}
for nm,(r0,r1,n0) in dict(gamma=(47200,47950,1147.33),delta=(48250,48800,1123.4)).items():
  for s in SETS:
    G=[];t=[]
    for a in SETS[s]:
        E=SW(int(a[1:])) if a[0]=='v' else F1(int(a[1:])); q,d=tents(E,r0,r1,n0)
        for h in (0,1): G.append((q[h::2].sum(0),d[h::2].sum(0))); 
        t.append(E.te.mean()-E.ep)
    t=np.array(t); m=np.array([q/np.maximum(d,1e-3) for q,d in G]); ff=lambda v:np.fft.fft(v,axis=-1)[...,:90]*2/NB
    f=field(ff(m),ms,TH).real; cr=(f[0::2]*f[1::2]).mean(0)   # odd x even integrations: free of noise bias
    D=ff((m[0::2]+m[1::2])/2); k=np.radians(1145.58 if nm=='gamma' else 1121.7)*t; X=np.stack([np.cos(k),np.sin(k)],1); c=np.linalg.lstsq(X,D,rcond=None)[0]; ap,am=(c[0]+1j*c[1])/2,(c[0]-1j*c[1])/2; e=np.exp(1j*TH); q=(cr*e).sum()/cr.sum()
    RES[nm,s]=dict(cr=cr,p=ap,m=am,lev=np.nanmedian(E.S[(E.a>r0)&(E.a<r1)&E.ok])); out=[]
    for x in (ap,am): p=abs(fld(x,ms))**2; out.append('%.0f R %.2f in %.2f'%(np.degrees(np.angle((p*e).sum()))%360,abs((p*e).sum())/p.sum(),p[135:255].sum()/p.sum()))
    print(nm,s,'rms %.1f'%abs(cr.mean())**.5,'centroid %.0f R %.2f in 135-255 %.2f'%(np.degrees(np.angle(q))%360,abs(q),cr[135:255].sum()/cr.sum()),'| k+1',out[0],'| k-1',out[1],np.round(smooth(cr,5,1).reshape(12,30).mean(1),1),flush=True)
for nm in ('gamma','delta'):
  for lo,hi in ((21,60),(26,60),(21,40)):
    mm=np.arange(lo,hi+1)
    for a,b in (('V1','V2'),('V1','F140M'),('V2','F140M')):
        print(nm,a,b,'m%d-%d'%(lo,hi),' '.join('%s %+.1f (c %.2f)'%((n,)+peak(xenv(abs(fld(RES[nm,a][k],mm))**2,abs(fld(RES[nm,b][k],mm))**2,5),60)) for n,k in (('k+1','p'),('k-1','m'))))
pickle.dump(RES,open(OUT+'a7.pkl','wb'))
