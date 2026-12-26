"""DECam: nine archive images. White dwarf against all steady stars within 50 arcsec, same star list as phot.py; one point-spread shape per image."""
import numpy as np,pandas as pd,os,requests,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import least_squares
from phot import S,I0,I1,RA,DE,cd,D0
os.makedirs('dec',exist_ok=True);H=pd.read_csv('hdu.csv');out=[]
for _,h in H.iterrows():
    n=h.archive_filename.split('/')[-1];f='dec/'+n
    if '20210815' in h.archive_filename or '20220805' in h.archive_filename:continue   # star falls in a gap between detectors
    if not os.path.exists(f):
        u,i=h.url.split('?hdus=0,');r=requests.get(f'{u}?hdus=0,{int(i)+1}',timeout=170);r.raise_for_status();open(f,'wb').write(r.content)
    L=fits.open(f);d=L[-1];b=n.split('_ooi_')[1][0];w=WCS(d.header);t=pd.Timestamp(h.file_dateobs).to_julian_date();yr=(t-2457389)/365.25
    x,y=w.all_world2pix(S[:,0]+S[:,2]*yr/3.6e6/cd,S[:,1]+S[:,3]*yr/3.6e6,0);x0,y0=x[I0],y[I0];R=190;a,c=int(max(0,x0-R)),int(max(0,y0-R));Z=d.data[c:int(y0+R),a:int(x0+R)].astype(float);x-=a;y-=c;ny,nx=Z.shape;yy,xx=np.mgrid[:ny,:nx]
    bg=np.median(Z);sg=1.4826*np.median(abs(Z-bg));m=S[:,4+'griz'.index(b)] if b!='z' else S[:,6]-.2
    res={}
    def fit(j,p=None):   # local fit: star j + everything within 6 arcsec
        near=[k for k in range(len(S)) if np.hypot(x[k]-x[j],y[k]-y[j])<32 and (k==j or m[k]<m[j]+3.5)]
        w_=(np.hypot(xx-x[j],yy-y[j])<15)&np.isfinite(Z)&(Z<40000)
        X,Y,Q=xx[w_],yy[w_],Z[w_];V=sg**2+np.maximum(Q-bg,0)/float(d.header.get('GAINA',4) or 4)
        def lin(q):
            r=[(1+((X-x[k]-q[0])**2+(Y-y[k]-q[1])**2)/q[2]**2)**-q[3]*(q[3]-1)/np.pi/q[2]**2 for k in near]+[np.ones(len(X)),(X-x[j])/20,(Y-y[j])/20];A=np.stack(r,-1)/V[:,None]**.5;c_=np.linalg.lstsq(A,Q/V**.5,rcond=None)[0];return c_,Q/V**.5-A@c_,A
        if p is None:p=least_squares(lambda q:np.arcsinh(lin(q)[1]/3)*3,[0,0,3.,3.],bounds=([-3,-3,1,1.5],[3,3,12,9])).x;return p
        s=least_squares(lambda q:np.arcsinh(lin([*q,p[2],p[3]])[1]/3)*3,p[:2],bounds=(p[:2]-1,p[:2]+1)).x;c_,r,A=lin([*s,p[2],p[3]]);return c_[near.index(j)],np.linalg.inv(A.T@A)[near.index(j),near.index(j)]**.5*max(1,np.mean(r**2)**.5)
    good=[k for k in range(len(S)) if 20<x[k]<nx-20 and 20<y[k]<ny-20 and S[k,7]==1 and 16<m[k]<18.8]
    P=np.median([fit(k) for k in good],0)
    cmp=[k for k in range(len(S)) if S[k,7]==1 and 20<x[k]<nx-20 and 20<y[k]<ny-20 and 16<m[k]<19.6 and D0[k]<53]+[I0]
    for k in cmp:
        try:F,e=fit(k,P);out.append((n,b,t,k,F,e,P[2]*2*(2**(1/P[3])-1)**.5*.263))
        except Exception as q:print(repr(q)[:200]) if k==I0 else 0
    print(n,b,len(cmp),'fwhm',round(out[-1][-1],2),flush=True)
o=pd.DataFrame(out,columns='img band jd star flux err fwhm'.split());o.to_csv('decam_raw.csv',index=False);
import json
O={}
for b in 'gi':   # brightness against steady stars seen in every image of the band
    p=o[(o.band==b)&(o.flux>0)].assign(m=lambda q:-2.5*np.log10(q.flux),yr=lambda q:(q.jd-2451544.5)/365.25+2000).drop_duplicates(['yr','star']).pivot(index='yr',columns='star',values='m').dropna(axis=1);c=[k for k in p if k not in(I0,I1)]
    for _ in range(6):v=p-p.median();st=1.4826*v[c].abs().median();p=p.sub(v[[k for k in c if st[k]<=st.quantile(.7)]].median(axis=1),axis=0)
    v=p-p.mean();sd=np.maximum(1.4826*v[c].abs().median(axis=1),0);r=pd.DataFrame(dict(wd=v[I0],neighbour=v[I1] if I1 in v else np.nan,scatter=sd)).round(3);print(b,len(c),'steady stars; largest change of any',v[c].apply(lambda x:x.max()-x.min()).sort_values().tail(3).round(3).tolist());print(r.to_string());O[b]=dict(stars=len(c),table=r.reset_index().values.tolist(),ranges=sorted(v[c].apply(lambda x:x.max()-x.min()).round(4).tolist()))
json.dump(O,open('decam.json','w'),indent=1)
