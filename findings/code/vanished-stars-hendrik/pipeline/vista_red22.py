"""Reduces the 2022 raw chips (flat/sky = median of all frames), astrometry refitted to VIRAC2 stars, then local PSF photometry + stack."""
from local import *
from scipy.ndimage import median_filter, maximum_filter, gaussian_filter
from scipy.spatial import cKDTree
import glob
RA,DE,SID=263.65298,-32.73967,13890488010919
F=sorted(glob.glob(W+'/raw/*.npz')); D=[dict(np.load(f,allow_pickle=True)) for f in F]; A=np.stack([d['a']/np.median(d['a']) for d in D])
pat=np.median(A,0); print(len(F),'frames; pattern scatter',round(float(1.4826*np.median(abs(pat-1))),4))
f2=W+'/nb2.pkl'
if not os.path.exists(f2): tap(ESO,f"select sourceid,ra,de,pmra,pmde,ref_epoch,ks_p50,ks_p4,ks_p96,ks_n_det,duplicate from safcat.VVVX_VIRAC_V2_SOURCES where 1=CONTAINS(POINT('ICRS',ra,de),CIRCLE('ICRS',{RA},{DE},0.025)) and ks_p50<17",timeout=120).to_pickle(f2)
n=pd.read_pickle(f2); n=n[(n.ks_n_det>=20)&(n.duplicate==0)]; n=pd.concat([n[n.sourceid!=SID],nbf(RA,DE).query('sourceid==@SID')[n.columns.intersection(nbf(RA,DE).columns)]]).reset_index(drop=True); ti=int(np.where(n.sourceid==SID)[0][0])
out=[]; stk=[]; H=150
for f,d in zip(F,D):
    med=float(np.median(d['a'])); bad=~((pat>.4)&(pat<2)); im=np.where(bad,0,(d['a']/med/np.where(bad,1,pat)-1)*med); mjd=float(d['mjd']); w=WCS(fits.Header.fromstring(str(d['hdr'])))
    dt=(mjd-51544.5)/365.25+2000-n.ref_epoch.values; r=(n.ra+n.pmra.fillna(0)*dt/3.6e6/np.cos(np.radians(DE))).values; de=(n.de+n.pmde.fillna(0)*dt/3.6e6).values
    x,y=w.all_world2pix(r,de,0); im=im-median_filter(im[::8,::8],15).repeat(8,0).repeat(8,1)[:im.shape[0],:im.shape[1]]
    g=gaussian_filter(im,1); s=1.4826*np.median(abs(g)); pk=np.argwhere((g==maximum_filter(g,5))&(g>8*s))[:,::-1].astype(float); pk=pk[(abs(pk[:,0]-x[ti])<330)&(abs(pk[:,1]-y[ti])<330)]
    b=(n.ks_p50<14.5).values&(n.ks_p50>11.5).values; c=np.c_[x,y][b]; q=(c[:,None]-pk[None]).reshape(-1,2); q=q[(abs(q)<60).all(1)]; h,ex,ey=np.histogram2d(q[:,0],q[:,1],bins=60,range=[[-60,60]]*2); h=gaussian_filter(h,1); i,j=np.unravel_index(h.argmax(),h.shape); o=np.array([ex[i]+1,ey[j]+1]); X=np.c_[x,y]-o
    T=cKDTree(pk)
    for tol in (3,2,1.2,1.0):
        dd,k=T.query(X[b]); m=dd<tol; B=np.c_[X[b][m]-X[ti],np.ones(m.sum())]; co=np.linalg.lstsq(B,pk[k[m]],rcond=None)[0]; X=np.c_[X-X[ti],np.ones(len(X))]@co
    rms=np.median(T.query(X[b])[0]); x,y=X.T; print(os.path.basename(f)[5:24],'peaks',len(pk),'cat',b.sum(),'offset',o.round(1),'hist',round(h.max(),1),round(np.median(h),1),'match',m.sum(),'rms px',round(rms,2),'target',X[ti].round(1),im.shape)
    x0,y0=int(x[ti]),int(y[ti]); a0,b0=max(x0-H,0),max(y0-H,0); im=im[b0:y0+H,a0:x0+H]; x=x-a0; y=y-b0; ps=.341
    z=n.ks_p50.values; k=(z>12)&(z<15)&((n.ks_p96-n.ks_p4)<.4).values&(x>12)&(y>12)&(x<im.shape[1]-12)&(y<im.shape[0]-12); k[ti]=False
    dm=np.hypot(x[:,None]-x,y[:,None]-y); np.fill_diagonal(dm,99); iso=np.array([not np.any((dm[i]<6)&(z<z[i]+2)) for i in range(len(z))]); I=np.where(k&iso)[0]; S_=[]
    if len(I)<5: print('few comparison stars',len(I),k.sum()); continue
    for i in I:
        xi,yi=int(round(x[i])),int(round(y[i])); s_=im[yi-4:yi+5,xi-4:xi+5]; yy,xx=np.indices(s_.shape); s_=s_-np.median(np.r_[s_[0],s_[-1],s_[:,0],s_[:,-1]])
        fn=lambda p:np.sum((s_-p[3]*(1+((xx-4-p[0])**2+(yy-4-p[1])**2)/(abs(p[2])/2/np.sqrt(2**(1/3.)-1))**2)**-3.)**2); oo=minimize(fn,[0,0,2.5,s_.max()],method='Nelder-Mead',options=dict(maxiter=300)); S_.append((xi+oo.x[0]-x[i],yi+oo.x[1]-y[i],abs(oo.x[2])))
    dx,dy,fw=np.median(S_,0); sc=1.4826*np.median(abs(np.array(S_)[:,:2]-[dx,dy])); x=x+dx; y=y+dy; xy=np.c_[x,y]; R=max(6.5,1.6*fw); TT=lambda i:np.r_[[xy[i]],np.delete(xy,i,0)]
    zi=np.array([z[i]+2.5*np.log10(max(fitw(im,TT(i),fw,x[i],y[i],R),1e-3)) for i in I]); zp=np.median(zi); zs=1.4826*np.median(abs(zi-zp)); Sg=10**(-.4*(zp-25))
    Ft=fitw(im,TT(ti),fw,x[ti],y[ti],R)*Sg; far=np.delete(xy,ti,0); rng=np.random.default_rng(3); E=[]; IN={16:[],17:[]}
    for _ in range(4000):
        r_=rng.uniform(2.5,14)/ps; t=rng.uniform(0,6.3); p=xy[ti]+[r_*np.cos(t),r_*np.sin(t)]
        if np.hypot(*(far-p).T).min()>3.2 and (R<p[0]<im.shape[1]-R) and (R<p[1]<im.shape[0]-R): E.append(fitw(im,np.r_[[p],xy],fw,p[0],p[1],R)*Sg)
        if len(E)==30: break
    E=np.array(E); sg=1.4826*np.median(abs(E-np.median(E))); fl=Ft-np.median(E)
    out.append(dict(f=os.path.basename(f)[5:24],mjd=mjd,fw=fw*ps,ncmp=len(I),reg=sc*ps,zp=zp,zs=zs,f25=fl,sig=sg,sn=fl/sg,lim5=25-2.5*np.log10(5*sg)))
    yy,xx=np.indices((101,101)); from scipy.ndimage import map_coordinates; MM=np.linalg.lstsq(np.c_[(n.ra-RA).values*np.cos(np.radians(DE))*3600,(n.de-DE).values*3600,np.ones(len(n))],xy,rcond=None)[0]
    PX=.17; e,nn=-(xx-50)*PX,(yy-50)*PX; P2=np.stack([e.ravel(),nn.ravel(),np.ones(e.size)],1)@MM; stk.append((mjd,map_coordinates(im,[P2[:,1],P2[:,0]],order=1).reshape(101,101)*Sg))
o=pd.DataFrame(out); o.to_pickle(W+'/raw22_phot.pkl'); pd.to_pickle(stk,W+'/raw22_stk.pkl'); print(o.round(2).to_string())
wt=1/o.sig**2; m=(o.f25*wt).sum()/wt.sum(); e=max(wt.sum()**-.5,o.f25.std()/np.sqrt(len(o))); print('2022 combined flux',round(m,1),'+-',round(e,1),'S/N',round(m/e,1),'5-sigma limit',round(25-2.5*np.log10(5*e+max(m,0)),2))
