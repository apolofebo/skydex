"""TIC 158589156: independent seven-sector photometry from TESS pixels. Depth, per-transit odd/even test, control folds,
pixel-level injections, and position of the dip. Run: python3 audit.py [parent lightcurve.csv]"""
from tesspix import *
import json, sys
P,T0,D=2.900778,1857.4669,.094; ra,de=223.50631,57.2655; S=[15,22,23,49,50,76,77]; TIC='158589156'
ph=lambda t,T0=T0,P=P:(t-T0+P/2)%P-P/2
def pertr(L,P=P,T0=T0):
    out=[]
    for s in L:
        t,f=L[s];sg=1.4826*np.median(abs(f-1));n=np.round((t-T0)/P);x=t-T0-n*P;i=abs(x)<.4*D
        for k in np.unique(n[i]):
            j=i&(n==k);o=(n==k)&(abs(x)>.06)&(abs(x)<.35)
            if j.sum()<2 or o.sum()<8:continue
            out.append((s,int(k),1e6*(np.median(f[o])*0+f[o].mean()-f[j].mean()),1e6*sg*np.sqrt(1/j.sum()+1/o.sum())))
    return np.array(out)

def mean(A):
    w=A[:,3]**-2;d=np.sum(w*A[:,2])/w.sum();ch=np.sum(w*(A[:,2]-d)**2)/(len(A)-1);return d,w.sum()**-.5*max(1,ch)**.5,len(A)
out={};SC={s:scene(TIC,s,ra,de) for s in S};EX={s:extract(TIC,s,ra,de) for s in S};KEYS=('psf','ap1.0','ap1.6')
def curves(EX,sh=None):
    L={k:{} for k in KEYS}
    for s in S:
        t,o,bg,_=EX[s];tr=abs(ph(t))<.08
        if sh is not None:tr=tr|(abs(ph(t,T0+sh))<.08)
        for k in KEYS:
            x,y,_=detrend(t,o[k],bg,tr);L[k][s]=binn(x,y)[:2]
    return L
LC=curves(EX);rng=np.random.default_rng(3);tab=[]
if len(sys.argv)>1:
    t,f,e,s=np.loadtxt(sys.argv[1],delimiter=',',skiprows=1,unpack=True);LC['TGLC']={int(k):binn(t[s==k],f[s==k])[:2] for k in np.unique(s)}
TR={}
for k in LC:
    A=pertr(LC[k]);TR[k]={(int(a[0]),int(a[1])):a for a in A};a=mean(A);r={'all':a};odd=A[:,1].astype(int)%2!=0;o,e=mean(A[odd]),mean(A[~odd])
    q=a[1]/np.sum(A[:,3]**-2)**-.5;sg=lambda B:np.sum(B[:,3]**-2)**-.5*q
    df=o[0]-e[0];pm=[]
    for _ in range(20000):
        p=rng.permutation(odd);w=A[:,3]**-2;pm.append(abs((w[p]*A[p,2]).sum()/w[p].sum()-(w[~p]*A[~p,2]).sum()/w[~p].sum()))
    r.update(odd=(o[0],sg(A[odd])),even=(e[0],sg(A[~odd])),odd_even_sigma=df/np.hypot(sg(A[odd]),sg(A[~odd])),perm_p=float(np.mean(np.array(pm)>=abs(df))),s15_50=mean(A[A[:,0]<60]))
    if k!='TGLC':
        r['s76_77']=mean(A[A[:,0]>60]);c=[]
        for _ in range(1500):
            p=rng.uniform(2.2,3.8);B=pertr(LC[k],p,T0+rng.uniform(0,p))
            if len(B)>5:m=mean(B);c.append(m[0]/m[1])
        r['snr']=a[0]/a[1];r['control_max']=max(c);r['control_sd']=float(np.std(c));h=mean(pertr(LC[k],P,T0+P/2));r['half_orbit']=h
    out[k]=r;print(k,{a:(tuple(round(float(z),2) for z in b) if isinstance(b,tuple) else round(float(b),3)) for a,b in r.items()},flush=True)
for a in sorted(TR['psf'].values(),key=lambda a:a[1]):tab.append(f'{int(a[0])},{int(a[1])},{T0+a[1]*P:.4f},{a[2]:.0f},{a[3]:.0f}')
open('transit_depths.csv','w').write('sector,epoch,btjd_mid,depth_ppm,err_ppm\n'+'\n'.join(tab)+'\n')
if 'TGLC' in LC:
    r=np.array([TR['TGLC'][k][2]-TR['psf'][k][2] for k in TR['psf'] if k in TR['TGLC']]);out['paired_TGLC_minus_psf']=(r.mean(),r.std(ddof=1)/len(r)**.5,len(r));print('paired TGLC - psf',out['paired_TGLC_minus_psf'])
# folded curve
X=np.concatenate([ph(LC['psf'][s][0]) for s in S]);Y=np.concatenate([LC['psf'][s][1] for s in S]);Wt=np.concatenate([np.full(len(LC['psf'][s][0]),(1.4826*np.median(abs(LC['psf'][s][1]-1)))**-2) for s in S])
rows=[]
for c0 in np.arange(-7.5,7.51,.5):
    m=abs(X*24-c0)<.25;rows.append(f'{c0:.2f},{100*(Wt[m]*Y[m]).sum()/Wt[m].sum():.4f},{100*Wt[m].sum()**-.5:.4f}')
open('folded.csv','w').write('hours_from_mid,flux_percent,err_percent\n'+'\n'.join(rows)+'\n')
# position of the dip
yy,xx=np.mgrid[:15,:15];ea=np.arange(-24,24.1,1.);tot=0;c=np.cos(np.radians(de))
for s in S:
    t,F,X,Y,R,i0,g=SC[s];p=EX[s][3];bg=np.median(F,(1,2));ok=bg<np.quantile(bg,.97);x=ph(t);n=np.round((t-T0)/P);Ds=[]
    for k in np.unique(n):
        i=ok&(n==k)&(abs(x)<.4*D);o=ok&(n==k)&(abs(x)>.06)&(abs(x)<.2);l,r=o&(x<0),o&(x>0)
        if min(i.sum(),l.sum(),r.sum())>=3:Ds.append((F[l].mean(0)+F[r].mean(0))/2-F[i].mean(0))
    Dm=np.mean(Ds,0);wn=np.hypot(xx-X[i0],yy-Y[i0])<3.5;w=WCS(cutout(TIC,s,ra,de)[2].header)
    def rss(E,N):
        px,py=w.all_world2pix(ra+E/3600/c,de+N/3600,0);M=np.stack([img(px+p['dx'],py+p['dy'],p['sg'])[wn],np.ones(wn.sum()),(xx-7)[wn],(yy-7)[wn]],-1);return np.sum((Dm[wn]-M@np.linalg.lstsq(M,Dm[wn],rcond=None)[0])**2)
    C=np.array([[rss(E,N) for E in ea] for N in ea]);tot=tot+C/(C.min()/(wn.sum()-6))
d=tot-tot.min();j=np.unravel_index(d.argmin(),d.shape);EE,NN=np.meshgrid(ea,ea);rad=np.hypot(EE,NN)
out['position']=dict(E=ea[j[1]],N=ea[j[0]],dchi2_target=d[24,24],err68=np.hypot(EE-ea[j[1]],NN-ea[j[0]])[d<2.3].max(),ring9p4=d[abs(rad-9.4)<.8].min(),ring11p8=d[abs(rad-11.8)<.8].min());print(out['position'])
# injections of 3000 ppm at eight other phases, in the pixels
rec={k:[] for k in KEYS};base=scene
for sh in np.linspace(.3,2.6,8):
    E2={}
    for s in S:
        t,F,X,Y,R,i0,g=SC[s];p=EX[s][3];pr=img(X[i0]+p['dx'],Y[i0]+p['dy'],p['sg']);F2=F-(abs(ph(t,T0+sh))<D/2)[:,None,None]*.003*p['A']*pr
        import tesspix;tesspix.scene=lambda *a:(t,F2,X,Y,R,i0,g);E2[s]=tesspix.extract(TIC,s,ra,de);tesspix.scene=base
    a,b=curves(E2,sh),curves(EX,sh)
    for k in KEYS:rec[k].append(((mean(pertr(a[k],P,T0+sh))[0]-mean(pertr(b[k],P,T0+sh))[0])/3000,mean(pertr(b[k],P,T0+sh))[0]))
for k,v in rec.items():v=np.array(v);out['inject_'+k]=dict(recovered=v[:,0].mean(),blank_mean=v[:,1].mean(),blank_sd=v[:,1].std());print(k,out['inject_'+k])
json.dump(out,open('results.json','w'),indent=1,default=float)
