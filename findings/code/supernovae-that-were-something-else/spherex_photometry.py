# SPHEREx quick release 3: fetches cutouts from the IRSA image service (needs a list of exposures with file name, date and wavelength at the target)
import csv,re,io,os,time,requests,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
S=requests.Session(); S.headers['User-Agent']='archive-client/1.0'
P=dict(saz=(27.2875,8.50978),wqo=(118.06292,-1.14111),gzi=(266.52017,42.27625),c1=(349.098534,15.860234),c2=(349.576105,15.302462),c3=(27.552,7.916856),c4=(27.613949,8.399845))
n0=0
for k,(ra,de) in P.items():
    a=S.get('https://irsa.ipac.caltech.edu/SIA',params={'COLLECTION':'spherex_qr3','POS':f'circle {ra} {de} 0.002','RESPONSEFORMAT':'CSV','MAXREC':5000},timeout=170); open(f'data/sia_{k}.csv','w').write(a.text)
    rr=list(csv.reader(io.StringIO(a.text))); L=pd.DataFrame([x[:len(rr[0])-4] for x in rr[1:]],columns=rr[0][:-4]); print(k,'exposures listed',len(L),flush=True); L=L[L.dataproduct_subtype=='science']; u={f"{a}_{b[-2:]}":c for a,b,c in zip(L.obs_id,L.energy_bandpassname,L.access_url)}
    F=pd.read_csv(f'spherex_exposure_list_{k}.csv'); 
    F=F[F.f.isin(u)]; print('usable',len(F),flush=True)
    for nm,lo,hi,n in (('w2',4.2,4.95,7),('w1',3.0,3.7,4)):
        q=F[F.lam.between(lo,hi)].sort_values('mjd'); q=q.iloc[np.unique(np.linspace(0,len(q)-1,min(n,len(q))).round().astype(int))]
        for r in q.itertuples():
            f=f'data/spx/{k}_{r.f}.npz'
            if os.path.exists(f): continue
            for t in range(3):
                try:
                    x=S.get(u[r.f],params=dict(center=f'{ra},{de}',size='0.07'),timeout=90); x.raise_for_status(); h=fits.open(io.BytesIO(x.content)); break
                except Exception as e: h=None; print(k,r.f,repr(e)[:90],flush=True); time.sleep(4)
            if h is None: continue
            if n0==0: h.info(); print({q:h['IMAGE'].header.get(q) for q in ('BUNIT','NAXIS1','CRPIX1A','CRPIX1W')}); 
            n0+=1
            K=h['IMAGE'].header; px,py=WCS(K).all_world2pix(ra,de,0); 
            np.savez_compressed(f,I=h['IMAGE'].data.astype('f4'),F=h['FLAGS'].data,V=h['VARIANCE'].data.astype('f4'),x=px,y=py,mjd=r.mjd,lam=r.lam,X=K.get('CRPIX1A',0),Y=K.get('CRPIX2A',0),pa=np.degrees(np.arctan2(*(np.array(WCS(K).all_world2pix(ra,de+.01,0))-[px,py])))); time.sleep(.3)
    print(k,len([x for x in os.listdir('data/spx') if x.startswith(k+'_')]),time.strftime('%H:%M:%S'),flush=True)

# part 2: circle photometry (18.45 arcseconds) in SPHEREx and in unWISE images from before the events
import glob,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
P=dict(c1=(349.098534,15.860234),c2=(349.576105,15.302462),c3=(27.552,7.916856),c4=(27.613949,8.399845),saz=(27.2875,8.50978),wqo=(118.06292,-1.14111),gzi=(266.52017,42.27625))
BAD=sum(1<<b for b in (0,1,2,6,7,9,10,11,14,15,17,19)); RAD=18.45; F0=dict(w1=309.54,w2=171.787)
def ap(I,x,y,sc,rin=(30,48),bad=None):
    s=5; n=I.shape; yy,xx=np.mgrid[:n[0],:n[1]]; r=np.hypot(xx-x,yy-y)*sc; a=np.zeros(n)
    for i in range(s):
        for j in range(s): a+=np.hypot(xx+(i-2)/s-x,yy+(j-2)/s-y)*sc<RAD
    a/=s*s; g=np.isfinite(I)&(~bad if bad is not None else True); an=(r>rin[0])&(r<rin[1])&g; b=I[an]; m=np.median(b); e=1.4826*np.median(abs(b-m)); b=b[abs(b-m)<3*e]; return ((I-b.mean())*a)[g].sum(),e*np.sqrt((a**2).sum()+a.sum()**2/len(b)),bool((a[~g]>0).any())
R=[];DROP=[]
for k,(ra,de) in P.items():
    q=dict(k=k)
    for b,lo,hi in (('w1',3.0,3.7),('w2',4.2,4.95)):
        U=[]
        for f in glob.glob(f'unwise/{k}/*{b}-img-m.fits'):
            h=fits.open(f)[0]; x,y=map(float,WCS(h.header).all_world2pix(ra,de,0)); ed=min(x,y,h.data.shape[1]-x,h.data.shape[0]-y); U.append((ed,h.data.astype(float),x,y))
        _,I,x,y=max(U,key=lambda z:z[0]); y0,x0=int(y)-40,int(x)-40; I=I[max(y0,0):y0+81,max(x0,0):x0+81]; q['u'+b]=ap(I,x-max(x0,0),y-max(y0,0),2.75)[0]*1e-9*F0[b]*1e3
        S=[]
        for f in glob.glob(f'data/spx/{k}_*.npz'):
            z=np.load(f)
            if not lo<=float(z['lam'])<=hi: continue
            I=z['I'].astype(float); B=((z['F'].astype(np.int64)&BAD)!=0)|~np.isfinite(I); yy,xx=np.mgrid[:I.shape[0],:I.shape[1]]; rr=np.hypot(xx-float(z['x']),yy-float(z['y']))
            if B[rr<1.6].any() or B[rr<3.5].sum()>5: DROP.append((k,b,int(B[rr<1.6].sum()),int(B[rr<3.5].sum()))); continue
            for j,i in np.argwhere(B&(rr<4)): J=I[max(j-1,0):j+2,max(i-1,0):i+2]; G=~B[max(j-1,0):j+2,max(i-1,0):i+2]; I[j,i]=J[G].mean() if G.any() else np.nan
            v,e,bd=ap(I,float(z['x']),float(z['y']),6.15,(30,55),~np.isfinite(I)|(B&(rr>=4)))
            S.append((float(z['mjd']),float(z['lam']),v*(6.15/206265)**2*1e9,e*(6.15/206265)**2*1e9))
        S=np.array(S).reshape(-1,4); q['n'+b]=len(S)
        if len(S)>1: q['s'+b]=np.median(S[:,2]); q['e'+b]=max(1.4826*np.median(abs(S[:,2]-np.median(S[:,2])))*1.25/len(S)**.5,np.sqrt((S[:,3]**2).sum())/len(S)); q['all'+b]=' '.join('%.0f:%.2f'%(a[0],a[2]) for a in S[np.argsort(S[:,0])])
    R.append(q)
R=pd.DataFrame(R); C=R[R.k.isin(['c1','c2','c3','c4'])]
for b in ('w1','w2'):
    r=C['s'+b]/C['u'+b]; K,sd=r.mean(),r.std(ddof=1); R['ratio'+b]=R['s'+b]/R['u'+b]; R['x'+b]=R['s'+b]-K*R['u'+b]; R['ex'+b]=np.hypot(R['e'+b],sd*R['u'+b]); print(b,'controls SPHEREx/unWISE',r.round(3).tolist(),'mean %.3f sd %.3f'%(K,sd))
R['col']=R.sw2/R.sw1; R['ucol']=R.uw2/R.uw1; pd.set_option('display.width',250); print(R[['k','nw1','uw1','sw1','ew1','xw1','exw1','nw2','uw2','sw2','ew2','xw2','exw2','ucol','col']].round(3).to_string())
for r in R.itertuples(): print(r.k,'4.6:',r.allw2)
print('dropped',len(DROP),pd.DataFrame(DROP).groupby([0,1]).size().to_dict() if DROP else '')
