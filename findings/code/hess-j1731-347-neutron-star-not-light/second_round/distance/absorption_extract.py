# spectra per region per exposure + filter-wheel-closed background at the same detector place
import sys,glob,numpy as np; sys.path.insert(0,'work/absorption_map/scripts')
from geom import *; from astropy.io import fits
R='work/red/'; CC='work/ccf/'
src=[l.split('\t') for l in open(N+'data/xmmsrc.tsv') if l[:1].isdigit()]
S=np.array([[float(q[0]),float(q[1]),float(q[3] or 0),float(q[6] or 0),float(q[7] or 0)] for q in src])
S=S[(S[:,4]==0)&(S[:,3]>30)&(S[:,2]>1.5e-14)]; sx,sy=tan(S[:,0],S[:,1]); print('point sources masked',len(S))
cx,cy=tan(263.01421,-34.75461)
pix=.1 # arcmin sky mask grid
g=np.arange(-30,30,pix); GX,GY=np.meshgrid(g+pix/2,g+pix/2)
q=np.c_[GX.ravel(),GY.ravel()]; L=np.full(len(q),-1)
for k in polys: L[Path(polys[k]).contains_points(q)&(L<0)]=k
for x,y,f in zip(sx,sy,S[:,2]): L[np.hypot(q[:,0]-x,q[:,1]-y)<(.5 if f<1e-13 else .75)]=-1
L[np.hypot(q[:,0]-cx,q[:,1]-cy)<3.0]=-1; L=L.reshape(GX.shape)
def lab(x,y):
    i=np.floor((x+30)/pix).astype(int); j=np.floor((y+30)/pix).astype(int); o=(i>=0)&(j>=0)&(i<len(g))&(j<len(g)); r=np.full(len(x),-1); r[o]=L[j[o],i[o]]; return r
bins=np.arange(1000,14001,20)
for ob in ('0405680201','0694030101','0722090101'):
    for ins in ('mos1','mos2','pn'):
        f=glob.glob(R+f'{ob}/e*proc/*{"EPN" if ins=="pn" else "E"+ins.upper()}_S*ImagingEvts.ds')[0]; h=fits.open(f,memmap=True)['EVENTS']; H=h.header; e=h.data
        PI=np.array(e['PI']); k=(PI>1000)&(PI<14000)&((e['FLAG']==0) if ins=='pn' else ((e['FLAG']&0x766ba000)==0))&(e['PATTERN']<=(4 if ins=='pn' else 12)); e=e[k]; PI=PI[k]
        lc=fits.open(R+f'{ob}/spec/{ins}_flare.lc')['RATE']; t=lc.data['TIME']; dt=lc.header['TIMEDEL']; r=lc.data['RATE']; lim=.6 if ins=='pn' else .35; good=(r<=lim)&(r>0)
        ix=np.clip(np.round((e['TIME']-t[0])/dt).astype(int),0,len(t)-1); gd=good[ix]; T=good.sum()*dt; e=e[gd]; PI=PI[gd]
        X=np.array(e['X'],float); Y=np.array(e['Y'],float); DX=np.array(e['DETX'],float); DY=np.array(e['DETY'],float)
        ra0,de0=float(H['REFXCRVL']),float(H['REFYCRVL']); xi=-(X-25921)/20/3600; et=(Y-25921)/20/3600
        # inverse TAN
        x,y=np.radians(xi),np.radians(et); d0=np.radians(de0); rho=np.sqrt(1+x*x+y*y); dec=np.arcsin((np.sin(d0)+y*np.cos(d0))/rho); ra=np.radians(ra0)+np.arctan2(x,np.cos(d0)-y*np.sin(d0))
        tx,ty=tan(np.degrees(ra),np.degrees(dec)); M=np.c_[DX,DY,np.ones(len(DX))]; C,_,_,_=np.linalg.lstsq(M,np.c_[tx,ty],rcond=None); rs=np.std(M@C-np.c_[tx,ty],axis=0)*60
        lr=lab(tx,ty); th=np.hypot(*(tan(ra0,de0)-np.c_[tx,ty]).T)
        # live map 0.4 arcmin in detector coords
        nb=100; H2,ex,ey=np.histogram2d(DX,DY,bins=nb,range=[[-20000,20000]]*2); live=H2>max(1,.08*np.median(H2[H2>3])); 
        w=fits.open(CC+dict(mos1='EMOS1_FWC_0005.CCF',mos2='EMOS2_FWC_0005.CCF',pn='EPN_FWC_0005.CCF')[ins],memmap=True)['EVENTS'].data
        p=np.array(w['PI']); rev=np.array(w['REV']); r0={'0405680201':1333,'0694030101':2425,'0722090101':2532}[ob]; kk=(p>1000)&(p<14000)&(np.abs(rev-r0)<(900 if r0<2000 else 600)); w=w[kk]; p=p[kk]
        fl=np.array(w['FLAG']); kk=((fl==0) if ins=='pn' else ((fl&0x766ba000)==0))&(w['PATTERN']<=(4 if ins=='pn' else 12)); w=w[kk]; p=p[kk]
        wx=np.array(w['DETX'],float); wy=np.array(w['DETY'],float); i=np.clip(((wx+20000)/400).astype(int),0,nb-1); j=np.clip(((wy+20000)/400).astype(int),0,nb-1); kk=live[i,j]; wx,wy,p=wx[kk],wy[kk],p[kk]; wc=np.array(w['CCDNR'])[kk]
        ws=np.c_[wx,wy,np.ones(len(wx))]@C; lw=lab(ws[:,0],ws[:,1]); hi=(10000,14000) if ins=='pn' else (10000,12000)
        oc=np.array(e['CCDNR']); hO=(PI>hi[0])&(PI<hi[1]); hW=(p>hi[0])&(p<hi[1]); 
        if ins=='pn': sc=np.full(13,hO.sum()/hW.sum()) 
        else: sc=np.array([ (hO&(oc==c)).sum()/max((hW&(wc==c)).sum(),1) for c in range(13)])
        wt=sc[wc]; out={}
        for k in polys:
            a=lr==k; b=lw==k
            if a.sum()<100: continue
            i=np.floor((tx[a]+30)/.4).astype(int)*1000+np.floor((ty[a]+30)/.4).astype(int); u,cn=np.unique(i,return_counts=True); ar=(cn>=max(1,.1*np.median(cn))).sum()*.16
            out[f'o{k}']=np.histogram(PI[a],bins)[0]; out[f'b{k}']=np.histogram(p[b],bins,weights=wt[b])[0]; out[f'v{k}']=np.histogram(p[b],bins,weights=wt[b]**2)[0]; out[f't{k}']=np.histogram(th[a],np.arange(0,18.1,.5))[0]; out[f'A{k}']=ar
        np.savez(N+f'data/sp_{ob}_{ins}.npz',bins=bins,T=T,**out)
        q=lambda s,k,a,b:int(out[s+str(k)][(bins[:-1]>=a)&(bins[:-1]<b)].sum())
        print(ob,ins,'T ks',round(T/1e3,1),'fit resid"',rs.round(1),'scale',np.unique(sc.round(4)),'| reg:(1.2-5 obs,qpb,hi obs,hi qpb,area)',{k:(q('o',k,1200,5000),q('b',k,1200,5000),q('o',k,*hi),q('b',k,*hi),round(out[f'A{k}'])) for k in polys if f'o{k}' in out},flush=True)
