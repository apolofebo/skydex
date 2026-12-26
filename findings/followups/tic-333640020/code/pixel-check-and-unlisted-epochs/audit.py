"""TIC 333640020: depth of the seven listed transits from TESS pixels, control ephemerides, position of the dip, and the
predicted transits that are not in the finding's list. Run: python3 audit.py"""
from tesspix import *
import json
TIC,ra,de,P,T0,D='333640020',13.171190,-2.827028,15.201664,3048.0213,4.4/24
S=[3,30,42,43,70,97];LISTED=[(30,-61),(30,-60),(42,-38),(70,11),(70,12),(97,59),(97,60)];OTHER=[(3,-109),(3,-108),(42,-39),(43,-37),(97,61)]
EX={s:extract(TIC,s,ra,de) for s in S};out={}
def loc(s,c,key,win=.6):
    """box depth with a cubic baseline and a background term, using only data within win days"""
    t,o,bg,_=EX[s];m=abs(t-c)<win;t,f,b=t[m],o[key][m],bg[m]
    if len(t)<20:return None
    n=(30 if np.median(np.diff(t))>.015 else 10)/1440;B=np.floor(t/n);u,i=np.unique(B,return_inverse=True);k=np.bincount(i)
    t,f,b=[np.bincount(i,z)/k for z in (t,f,b)];x=t-c;use=(abs(x)<.45*D)|(abs(x)>.58*D);x,f,b=x[use],f[use],b[use];box=(abs(x)<.45*D)*1.
    if box.sum()<4 or (x<-.58*D).sum()<8:return None
    bb=(b-np.median(b))/(np.ptp(b)+1e-9);A=np.stack([np.ones_like(x),x,x*x,x**3,bb,-box],1);g=np.ones(len(x),bool)
    for _ in range(4):
        co=np.linalg.lstsq(A[g],f[g],rcond=None)[0];r=f-A@co;sd=1.4826*np.median(abs(r[g]));g=abs(r)<4*sd
    cv=np.linalg.pinv(A[g].T@A[g])*sd**2;return co[5]*1e6/co[0],cv[5,5]**.5*1e6/co[0]
def comb(v):
    v=np.array(v);w=v[:,1]**-2;d=(w*v[:,0]).sum()/w.sum();return d,w.sum()**-.5,((v[:,0]-d)**2*w).sum()
for key in ('ap1.0','ap1.6','ap2.3','psf'):
    v=[loc(s,T0+k*P,key) for s,k in LISTED];d=comb(v);odd=comb([a for a,(s,k) in zip(v,LISTED) if k%2]);ev=comb([a for a,(s,k) in zip(v,LISTED) if not k%2])
    # control: same seven sectors, each at a random time with the same local fit
    rng=np.random.default_rng(4);one=[]
    for s,k in LISTED:
        t=EX[s][0];bg=EX[s][2];tc=[a+T0 for a in ()]
        while len(tc)<150:
            c=rng.uniform(t[0]+.7,t[-1]-.7)
            if min(abs(c-T0-j*P) for q,j in LISTED+OTHER)<.4:continue
            m=abs(t-c)<.6
            if m.sum()*np.median(np.diff(t))<1.05 or np.ptp(bg[m])>150:continue
            r=loc(s,c,key)
            if r:tc.append(r[0])
        one.append(tc)
    one=np.array(one);w=np.array([a[1]**-2 for a in v]);w=w/w.sum();draw=np.array([sum(w[j]*rng.choice(one[j]) for j in range(7)) for _ in range(20000)])
    r=dict(depth=d[0],white=d[1],chi2=d[2],control_sd=draw.std(),control_mean=draw.mean(),sigma=(d[0]-draw.mean())/draw.std(),controls_as_deep=int((draw>=d[0]).sum()),odd=odd[:2],even=ev[:2],each={f'S{s} k{k}':a for (s,k),a in zip(LISTED,v)},each_control_sd=one.std(1).tolist())
    out[key]=r;print(key,{a:(round(float(b),1) if np.isscalar(b) else b if isinstance(b,dict) else [round(float(q)) for q in b]) for a,b in r.items() if a!='each'},{a:(round(b[0]),round(b[1])) for a,b in r['each'].items()},flush=True)
o={}
for s,k in OTHER:
    h=cutout(TIC,s,ra,de)[1].data;t,q=h['TIME'],h['QUALITY'];w=abs(t-T0-k*P)<D/2;c=np.median(np.nan_to_num(h['FLUX'][w]).max((1,2))) if w.any() else np.nan
    r=loc(s,T0+k*P,'ap1.6') if s!=3 else None
    o[f'S{s} k{k}']=dict(btjd=T0+k*P,good_fraction=float((q[w]==0).mean()) if w.any() else None,brightest_pixel=float(c),depth=r);print(f'S{s}',o[f'S{s} k{k}'])
out['unlisted']=o
# position
yy,xx=np.mgrid[:15,:15];ea=np.arange(-40,40.1,1.);tot=0;c0=np.cos(np.radians(de))
for s in (30,42,70,97):
    t,F,X,Y,R,i0,g=scene(TIC,s,ra,de);p=EX[s][3];w=WCS(cutout(TIC,s,ra,de)[2].header);Ds=[]
    for a,k in LISTED:
        if a!=s:continue
        x=t-T0-k*P;m=abs(x)<.45;x=x[m];f=F[m].reshape(m.sum(),-1);inn=(abs(x)<.45*D);ou=abs(x)>.58*D;A=np.stack([np.ones_like(x),x,x*x],1);co=np.linalg.lstsq(A[ou],f[ou],rcond=None)[0];Ds.append((A[inn]@co-f[inn]).mean(0).reshape(15,15))
    Dm=np.mean(Ds,0);gy,gx=np.gradient(np.median(F,0));wn=np.hypot(xx-X[i0],yy-Y[i0])<3.5
    def rss(E,N):
        px,py=w.all_world2pix(ra+E/3600/c0,de+N/3600,0);M=np.stack([img(px+p['dx'],py+p['dy'],p['sg'])[wn],np.ones(wn.sum()),gx[wn],gy[wn]],-1);return np.sum((Dm[wn]-M@np.linalg.lstsq(M,Dm[wn],rcond=None)[0])**2)
    C=np.array([[rss(E,N) for E in ea] for N in ea]);tot=tot+C/(C.min()/(wn.sum()-6))
d=tot-tot.min();j=np.unravel_index(d.argmin(),d.shape);EE,NN=np.meshgrid(ea,ea)
out['position']=dict(E=ea[j[1]],N=ea[j[0]],dchi2_target=d[40,40],err68=np.hypot(EE-ea[j[1]],NN-ea[j[0]])[d<2.3].max(),beyond20=d[np.hypot(EE,NN)>20].min(),beyond30=d[np.hypot(EE,NN)>30].min());print(out['position'])
json.dump(out,open('results.json','w'),indent=1,default=float)
