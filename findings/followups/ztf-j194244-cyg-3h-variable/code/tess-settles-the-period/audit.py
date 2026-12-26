"""Which of the daily aliases is real? Periodograms of ZTF (one site, strong daily aliases), Gaia DR4 visits (no daily pattern) and TESS (continuous)."""
import numpy as np,pandas as pd,json
from tess import get
f1,f2=1/.1412227,1/.1645207;print('P1,P2 frequencies',f1,f2,f1-f2)
def power(x,y,e,F,g=None,nh=1):
    """chi-square drop for nh harmonics + one offset per group"""
    g=np.zeros(len(x),int) if g is None else np.asarray(g);w=1/e**2;U=np.unique(g);y=y.copy()
    G=np.array([(g==u) for u in U],float);W=G@w
    dm=lambda q:q-((q*w)@G.T/W)@G
    y0=dm(y);o=np.empty(len(F))
    for i,f in enumerate(F):
        C=[]
        for n in range(1,nh+1):C+=[dm(np.cos(2*np.pi*n*f*x)),dm(np.sin(2*np.pi*n*f*x))]
        A=np.array(C);M=(A*w)@A.T;b=(A*w)@y0;o[i]=b@np.linalg.solve(M,b)
    return o,(w*y0*y0).sum()
def peaks(F,p,n=8,sep=.01):
    r=[];q=p.copy()
    for _ in range(n):
        i=q.argmax();r.append((round(F[i],5),round(24/F[i],4),round(q[i],1)));q[abs(F-F[i])<sep]=0
    return r
O={}
if __name__=="__main__":
    z=pd.read_csv('ztf.csv');z=z[(z.catflags==0)&(z.magerr<.2)];F=np.arange(.5,16,1e-4)
    for b in('zr','zg','zi'):
        d=z[z.filtercode==b];med=d.groupby('oid').mag.transform('median');d=d[abs(d.mag-med)<.6];p,c0=power(d.hjd.values-2459000,d.mag.values,np.hypot(d.magerr.values,.02),F,d.oid.values);print('ZTF',b,len(d),'chi2',round(c0),peaks(F,p));O['ztf_'+b]=dict(n=len(d),chi2=c0,peaks=peaks(F,p));np.save(f'p_{b}.npy',p)
    g=pd.read_csv('gaia_epoch.csv');FG=np.arange(.5,16,5e-5)
    for s,l in((2033269820427764224,'target'),(2033269820387794944,'c1'),(2033269820419633024,'c2'),(2033269816109670784,'c3')):
        d=g[(g.source_id==s)&g.g_flux.notna()];m=d.g_flux.median();y=d.g_flux.values/m;k=abs(y-1)<.8;e=np.full(k.sum(),1.4826*np.median(abs(y[k]-np.median(y[k]))));x=d.g_obs_time.values[k]
        p,c0=power(x,y[k],e,FG);print('Gaia',l,k.sum(),'chi2',round(c0),peaks(FG,p))
        if l=='target':
            for nm,f in(('P1',f1),('P2',f2)):
                w=abs(FG-f)<4e-4;print('   ',nm,round(p[w].max(),1),'rank share of frequencies above',(p>=p[w].max()).mean());O['gaia_'+nm]=float(p[w].max())
            print(d[['g_obs_time','g_mag','g_n_obs']].describe())
    # TESS
    def lc(s,r=1.5):
        t,F_,x,y=get(s);yy,xx=np.mgrid[:15,:15];ap=np.hypot(xx-x,yy-y)<r;bgp=np.percentile(F_,20,axis=(1,2));f=F_[:,ap].sum(1)-bgp*ap.sum();good=np.isfinite(f)&(f!=0)&(bgp<np.quantile(bgp,.85));t,f=t[good],f[good]
        n=np.floor(t*48);_,i=np.unique(n,return_inverse=True);c=np.bincount(i);t,f=np.bincount(i,t)/c,np.bincount(i,f)/c
        from scipy.ndimage import median_filter
        seg=np.cumsum(np.r_[0,np.diff(t)>.2]);o=np.full(len(t),np.nan)
        for u in np.unique(seg):
            w=np.where(seg==u)[0]
            if len(w)>40:
                v=f[w]-median_filter(f[w],25,mode='nearest');v[:3]=np.nan;v[-3:]=np.nan;o[w]=v
        sd=1.4826*np.nanmedian(abs(o));k=abs(o)<4*sd;return t[k],o[k],sd
    X=[];FT=np.arange(3,16,2e-4)
    for s in(14,40,41,54,55,74,75,81):
        try:t,f,sd=lc(s)
        except Exception as e:print(s,e);continue
        if len(t)<200:continue
        X.append((s,t,f,sd));FF=np.arange(3,16,.005);p,_=power(t,f,np.full(len(t),sd),FF);print('TESS',s,len(t),'sd e/s',round(sd,2),peaks(FF,p,4,.08),'P1 %.1f P2 %.1f'%(p[abs(FF-f1)<.02].max(),p[abs(FF-f2)<.02].max()))
    t=np.concatenate([x[1] for x in X]);f=np.concatenate([x[2] for x in X]);e=np.concatenate([np.full(len(x[1]),x[3]) for x in X]);g_=np.concatenate([np.full(len(x[1]),x[0]) for x in X]);p,_=power(t,f,e,FT,g_);print('TESS all',peaks(FT,p,8,.02));print('P1',p[abs(FT-f1)<.003].max(),'P2',p[abs(FT-f2)<.003].max())
    np.savez('tess_all.npz',t=t,f=f,e=e,s=g_)
    json.dump(O,open('audit.json','w'),default=float)
