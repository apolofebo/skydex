"""TIC 209451163: both dips re-measured from TESS full-frame pixels, a random-time control, the position of each dip,
and every period alias tested against all eight sectors. Run: python3 audit.py"""
from tesspix import *
import json
TIC,ra,de,D='209451163',45.690007,-34.506678,5.1/24
S=[3,4,30,31,97,105,106,107];T1,T2=2124.784,3979.479;out={}
EX={s:extract(TIC,s,ra,de) for s in S}
def loc(s,c,key,win=.75):
    """box depth with a cubic baseline and a background term"""
    t,o,bg,_=EX[s];m=abs(t-c)<win;t,f,b=t[m],o[key][m],bg[m]
    if len(t)<20:return None
    n=(30 if np.median(np.diff(t))>.015 else 10)/1440;B=np.floor(t/n);u,i=np.unique(B,return_inverse=True);k=np.bincount(i)
    t,f,b=[np.bincount(i,z)/k for z in (t,f,b)];x=t-c;use=(abs(x)<.45*D)|(abs(x)>.55*D);x,f,b=x[use],f[use],b[use];box=(abs(x)<.45*D)*1.
    full=.9*D/n
    if box.sum()<.5*full or (x<-.55*D).sum()*n<.15 or (x>.55*D).sum()*n<.15:return None
    bb=(b-np.median(b))/(np.ptp(b)+1e-9);A=np.stack([np.ones_like(x),x,x*x,x**3,bb,-box],1);g=np.ones(len(x),bool)
    if not (np.isfinite(A).all() and np.isfinite(f).all()):return None
    for _ in range(4):
        co=np.linalg.lstsq(A[g],f[g],rcond=None)[0];r=f-A@co;sd=1.4826*np.median(abs(r[g]));g=(abs(r)<4*sd)|(box>0)
    cv=np.linalg.pinv(A[g].T@A[g])*sd**2;return co[5]*1e6/co[0],cv[5,5]**.5*1e6/co[0],float(np.ptp(b))
rng=np.random.default_rng(8);KEYS=('psf','ap1.0','ap1.6','ap2.3')
for key in KEYS:
    r={}
    for s,c in ((30,T1),(97,T2)):
        d=loc(s,c,key);t=EX[s][0];z=[]
        for q in np.arange(t[0]+.4,t[-1]-.4,.05):
            if abs(q-c)<.45:continue
            v=loc(s,q,key)
            if v and v[2]<150:z.append(v[0])
        z=np.array(z);r[s]=dict(depth=d[0],white=d[1],bg=d[2],control_n=len(z),control_mean=z.mean(),control_sd=z.std(),control_max=z.max(),frac_as_deep=float((z>=d[0]).mean()))
    out[key]=r;print(key,{s:{a:round(float(b),3) for a,b in q.items()} for s,q in r.items()},flush=True)
# every period alias, in each extraction, against the depth measured in that same extraction (shallower than the finding's)
for key in KEYS:
    dep=np.mean([out[key][30]['depth'],out[key][97]['depth']]);Zc={}
    for s in S:
        t=EX[s][0];Zc[s]=np.array([v[0] for q in np.arange(t[0]+.4,t[-1]-.4,.05) if min(abs(q-T1),abs(q-T2))>.45 for v in [loc(s,q,key)] if v and v[2]<150])
    al=[]
    for n in range(1,63):
        P=(T2-T1)/n;h=[]
        for s in S:
            t=EX[s][0]
            for k in range(int(np.ceil((t[0]-T1)/P)),int(np.floor((t[-1]-T1)/P))+1):
                c=T1+k*P
                if min(abs(c-T1),abs(c-T2))<.1:continue
                v=loc(s,c,key)
                if v is None or v[2]>=150 or len(Zc[s])<20:h.append(dict(sector=s,btjd=c,usable=False));continue
                sg=max(Zc[s].std(),v[1]);h.append(dict(sector=s,btjd=c,usable=True,depth=v[0],sd=sg,sigma=(dep-v[0])/sg,control_low=float((Zc[s]<=v[0]-dep).mean())))
        u=[q['sigma'] for q in h if q['usable']];al.append(dict(n=n,P=P,tests=h,sigma=max(u,default=None),min=min(u,default=None)))
    ok=[a for a in al if a['sigma'] is None or a['sigma']<3]
    out['alias_'+key]=dict(depth=dep,control_sd={s:float(z.std()) if len(z) else None for s,z in Zc.items()},allowed=[a['P'] for a in ok],periods=al)
    print(key,'depth %.0f'%dep,'sd',{s:round(float(z.std())) if len(z) else None for s,z in Zc.items()});print('  allowed',[(a['n'],round(a['P'],2),a['sigma'] and round(float(a['sigma']),1)) for a in ok]);print('  weakest exclusions',sorted([(round(float(a['sigma']),1),round(a['P'],2)) for a in al if a not in ok])[:8])
# position of each dip
yy,xx=np.mgrid[:15,:15];ea=np.arange(-40,40.1,1.);c0=np.cos(np.radians(de))
for s,c in ((30,T1),(97,T2)):
    t,F,X,Y,R,i0,g=scene(TIC,s,ra,de);p=EX[s][3];x=t-c;m=abs(x)<.6;x=x[m];f=F[m].reshape(m.sum(),-1);inn=abs(x)<.45*D;ou=abs(x)>.55*D;A=np.stack([np.ones_like(x),x,x*x],1);co=np.linalg.lstsq(A[ou],f[ou],rcond=None)[0]
    Dm=(A[inn]@co-f[inn]).mean(0).reshape(15,15);gy,gx=np.gradient(np.median(F,0));wn=np.hypot(xx-X[i0],yy-Y[i0])<3.5;w=WCS(cutout(TIC,s,ra,de)[2].header)
    def rss(E,N):
        px,py=w.all_world2pix(ra+E/3600/c0,de+N/3600,0);M=np.stack([img(px+p['dx'],py+p['dy'],p['sg'])[wn],np.ones(wn.sum()),gx[wn],gy[wn]],-1);return np.sum((Dm[wn]-M@np.linalg.lstsq(M,Dm[wn],rcond=None)[0])**2)
    C=np.array([[rss(E,N) for E in ea] for N in ea]);d=C/(C.min()/(wn.sum()-6));d-=d.min();j=np.unravel_index(d.argmin(),d.shape);EE,NN=np.meshgrid(ea,ea)
    out[f'pos{s}']=dict(E=ea[j[1]],N=ea[j[0]],target=d[40,40],err=np.hypot(EE-ea[j[1]],NN-ea[j[0]])[d<2.3].max(),beyond30=d[np.hypot(EE,NN)>30].min());print(s,out[f'pos{s}'])
G=gaia(TIC,ra,de);G['T']=Tm(np.array(G['g'],float),np.array(np.ma.filled(G['bp_rp'].astype(float),np.nan)));G['sep']=np.hypot((G['ra']-ra)*c0,G['dec']-de)*3600;G.sort('sep');print([(round(float(a),1),round(float(b),1)) for a,b in zip(G['sep'][:6],G['T'][:6])])
rows=[]
for s,c in ((30,T1),(97,T2)):
    t,o,bg,_=EX[s];m=abs(t-c)<.75;T,Y,n=binn(t[m]-c,o['ap1.6'][m],1/48.);ou=abs(T)>.55*D;Y=Y/np.polyval(np.polyfit(T[ou],Y[ou],3),T);rows+=[f'{s},{a*24:.2f},{(b-1)*1e6:.0f}' for a,b in zip(T,Y)]
open('dips.csv','w').write('sector,hours,ppm\n'+'\n'.join(rows)+'\n');json.dump(out,open('results.json','w'),indent=1,default=float)
