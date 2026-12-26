"""TIC 7586789: independent depth from TESS pixels, odd/even test, and a search for a secondary eclipse at every phase,
compared with the eclipse a TRAPPIST-1-like star would cause. Run: python3 audit.py"""
from tesspix import *
import json
TIC,ra,de,P,T0,D,S='7586789',63.654898,-37.025086,2.2613868,2850.9469,1.54/24,[4,5,31,32,106,107]
# TESS-band absolute magnitudes. Host: TIC Tmag 14.5393, 172.152 pc. TRAPPIST-1: TIC Tmag 13.8529, 12.43 pc.
M_HOST=14.5393-5*np.log10(17.2152);M_T1=13.8529-5*np.log10(1.243);RATIO=10**(-.4*(M_T1-M_HOST))
def pertr(L,P,T0,D):
    out=[]
    for s in L:
        t,f=L[s];sg=1.4826*np.median(abs(f-1));n=np.round((t-T0)/P);x=t-T0-n*P
        for k in np.unique(n[abs(x)<.4*D]):
            j=(n==k)&(abs(x)<.4*D);o=(n==k)&(abs(x)>.65*D)&(abs(x)<max(.35,2*D))
            if j.sum()<2 or o.sum()<6:continue
            out.append((s,int(k),1e6*(f[o].mean()-f[j].mean()),1e6*sg*np.sqrt(1/j.sum()+1/o.sum())))
    return np.array(out)
def mean(A):
    w=A[:,3]**-2;d=np.sum(w*A[:,2])/w.sum();c=np.sum(w*(A[:,2]-d)**2)/max(1,len(A)-1);return d,w.sum()**-.5*max(1,c)**.5,len(A)

fold=lambda t,a=0.:(t-T0-a*P+P/2)%P-P/2
EX={s:extract(TIC,s,ra,de) for s in S};out=dict(host_MT=M_HOST,trappist1_MT=M_T1,expected_ppm=RATIO*1e6);print(out)
def curve(key,oot=False,inj=None):
    L={}
    for s,(t,o,bg,p) in EX.items():
        f=o[key]*(1-RATIO*(abs(fold(t,inj))<D/2)) if inj is not None else o[key]
        y=detrend(t,f,bg,abs(fold(t))<.6*D,clip=5 if oot else 25);T,Y,n=binn(y[0],y[1],10/1440)
        if oot:m=abs(fold(T))>.6*D;T,Y=T[m],Y[m]
        L[s]=(T,Y)
    return L
for key in ('psf','ap1.0','ap1.6'):
    L=curve(key);A=pertr(L,P,T0,D);n=A[:,1].astype(int)%2!=0;o,e=mean(A[n]),mean(A[~n]);Q=curve(key,True)
    ph=np.arange(.08,.921,.01);z=np.array([mean(pertr(Q,P,T0+a*P,D))[0] for a in ph]);half=mean(pertr(Q,P,T0+P/2,D))
    rec=[mean(pertr(curve(key,True,a),P,T0+a*P,D))[0]-mean(pertr(Q,P,T0+a*P,D))[0] for a in (.2,.35,.5,.65,.8)]
    r=dict(depth=mean(A),odd=o,even=e,odd_even_sigma=(o[0]-e[0])/np.hypot(o[1],e[1]),phase_half=half,scan_sd=z.std(),scan_max=z.max(),scan_max_phase=ph[z.argmax()],limit3=z.max()+3*z.std(),limit_MT=M_HOST-2.5*np.log10((z.max()+3*z.std())/1e6),star_excluded_sigma=(RATIO*1e6-z.max())/z.std(),injected_recovered=np.mean(rec)/(RATIO*1e6))
    out[key]=r;print(key,{a:(tuple(round(float(q),1) for q in b) if isinstance(b,tuple) else round(float(b),2)) for a,b in r.items()},flush=True)
    if key=='psf':open('phase_scan.csv','w').write('phase,depth_ppm\n'+'\n'.join(f'{a:.2f},{b:.0f}' for a,b in zip(ph,z))+'\n')
json.dump(out,open('results.json','w'),indent=1,default=float)
