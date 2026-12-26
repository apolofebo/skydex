"""Second, independent photometry: PSF fit in a small window with LOCAL background; bias and noise from 24 star-free positions 2.5-9" away.
All Ks tiles (short) + J/H; nightly stacks for limits. usage: local.py id:ra:de[:filters] ... -> local_<id>.pkl"""
from forced import *
from multiprocessing import Pool
ZF={'Ks':'ks_p50','H':'phot_h_mean_mag','J':'phot_j_mean_mag'}
def nbf(ra,de):
    f=f'{W}/nbf_{ra:.5f}_{de:.5f}.pkl'
    if not os.path.exists(f): tap(ESO,f"select sourceid,ra,de,pmra,pmde,ref_epoch,ks_p50,ks_p4,ks_p96,ks_n_det,phot_j_mean_mag,phot_h_mean_mag,duplicate from safcat.VVVX_VIRAC_V2_SOURCES where 1=CONTAINS(POINT('ICRS',ra,de),CIRCLE('ICRS',{ra},{de},0.0075))",timeout=90).to_pickle(f)
    n=pd.read_pickle(f); return n[(n.ks_n_det>=10)&(n.duplicate==0)]
def fitw(im,xy,fw,x0,y0,R):
    """linear fit in a circle R px around x0,y0: all stars within R+2fw, constant background. first star = target"""
    yy,xx=np.indices(im.shape); m=((xx-x0)**2+(yy-y0)**2<R*R)&np.isfinite(im); k=np.hypot(xy[:,0]-x0,xy[:,1]-y0)<R+1.5*fw; k[0]=True
    al=fw/2/np.sqrt(2**(1/3.)-1); P=lambda x,y:(1+((xx[m]-x)**2+(yy[m]-y)**2)/al**2)**-3.*2/np.pi/al**2
    A=np.stack([P(x,y) for x,y in xy[k]]+[np.ones(m.sum())],1); G=A.T@A+1e-9*np.eye(A.shape[1]); return np.linalg.solve(G,A.T@im[m])[0]
def one(a):
    dp,mjd,flt,sid,ra,de,n=a
    try:
        c=cut(dp,ra,de,30)
        if not c: return None
        im,w,h=c[0]; ps=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; q0=[int(round(float(v))) for v in w.all_world2pix(ra,de,0)]; e_=int(6/ps); bx=im[max(q0[1]-e_,0):q0[1]+e_+1,max(q0[0]-e_,0):q0[0]+e_+1]
        if bx.shape!=(2*e_+1,)*2 or not np.isfinite(bx).all() or (bx==0).mean()>.02: return None   # detector edge within 6 arcsec
        dt=(mjd-51544.5)/365.25+2000-n.ref_epoch.values
        x,y=w.all_world2pix((n.ra+n.pmra.fillna(0)*dt/3.6e6/np.cos(np.radians(de))).values,(n.de+n.pmde.fillna(0)*dt/3.6e6).values,0)
        z=n[ZF[flt]].values; ti=int(np.where(n.sourceid==sid)[0][0]); im=im-np.nanmedian(im)
        # seeing + registration from 6 bright isolated comparison stars
        ok=(z>11.8)&(z<(16 if flt!='J' else 17.5))&(x>8)&(y>8)&(x<im.shape[1]-9)&(y<im.shape[0]-9)&((n.ks_p96-n.ks_p4)<.6).values; ok[ti]=False
        d=np.hypot(x[:,None]-x,y[:,None]-y); np.fill_diagonal(d,99); iso=np.array([not np.any((d[i]<2./ps)&(z<z[i]+2)) for i in range(len(z))]); I=np.where(ok&iso)[0]; I=I[np.argsort(z[I])][:14]
        if len(I)<4: return None
        sh_=[]
        for i in I:
            xi,yi=int(round(x[i])),int(round(y[i])); s=im[yi-4:yi+5,xi-4:xi+5]; yy,xx=np.indices(s.shape); b=np.median(np.r_[s[0],s[-1],s[:,0],s[:,-1]]); s=s-b
            f=lambda p:np.sum((s-p[3]*(1+((xx-4-p[0])**2+(yy-4-p[1])**2)/(abs(p[2])/2/np.sqrt(2**(1/3.)-1))**2)**-3.)**2); o=minimize(f,[x[i]-xi,y[i]-yi,.8/ps,s.max()],method='Nelder-Mead',options=dict(maxiter=300)); sh_.append((xi+o.x[0]-x[i],yi+o.x[1]-y[i],abs(o.x[2])))
        dx,dy,fw=np.median(sh_,0); x=x+dx; y=y+dy; xy=np.c_[x,y]; R=max(2.2/ps,1.6*fw); T=lambda i:np.r_[[xy[i]],np.delete(xy,i,0)]
        zi=np.array([z[i]+2.5*np.log10(max(fitw(im,T(i),fw,x[i],y[i],R),1e-3)) for i in I]); zp=np.median(zi); zs=1.4826*np.median(abs(zi-zp)); F=fitw(im,T(ti),fw,x[ti],y[ti],R)
        rng=np.random.default_rng(3); E=[]; far=np.delete(xy,ti,0)
        for _ in range(3000):
            r=rng.uniform(2.5,9)/ps; t=rng.uniform(0,6.3); p=xy[ti]+[r*np.cos(t),r*np.sin(t)]
            if np.hypot(*(far-p).T).min()>1.0/ps and np.hypot(*(xy[ti]-p))>2/ps and (R<p[0]<im.shape[1]-R) and (R<p[1]<im.shape[0]-R): E.append(fitw(im,np.r_[[p],xy],fw,p[0],p[1],R))
            if len(E)==24: break
        S=10**(-.4*(zp-25)); E=np.array(E)*S; F*=S; sg=1.4826*np.median(abs(E-np.median(E))) if len(E)>5 else np.nan
        return dict(dp=dp,mjd=mjd,flt=flt,fw=fw*ps,zp=zp,zs=zs,ng=len(I),f25=F,bias=np.median(E) if len(E) else np.nan,sig=sg,nempty=len(E))
    except Exception as e: return dict(dp=dp,mjd=mjd,flt=flt,err=repr(e)[:80])
if __name__=='__main__':
    for a in sys.argv[1:]:
        q=a.split(':'); sid,ra,de=int(q[0]),float(q[1]),float(q[2]); FL=(q[3] if len(q)>3 else 'Ks,J,H').split(','); n=nbf(ra,de).reset_index(drop=True); J=[]
        for fl in FL:
            t=images(ra,de,fl); t=t[t.t_exptime<=60]; t['night']=t.t_min.round(1); t['n2']=t.t_min.round(3)
            t=t.sort_values('s_resolution')
            if fl=='Ks':
                t=t.drop_duplicates('night'); yy=((t.t_min-51544.5)/365.25*2).round(); t=t.groupby(yy).head(6)   # 6 sharpest nights per half year
            else: t=t.drop_duplicates('n2').head(24)
            J+=[(i.dp_id,i.t_min,fl,sid,ra,de,n) for i in t.itertuples()]
        t0=time.time()
        with P(6) as p: list(p.map(lambda j:cut(j[0],ra,de,30),J))
        with Pool(4) as p: r=pd.DataFrame([x for x in p.map(one,J) if x]).sort_values(['flt','mjd'])
        r.to_pickle(f'{W}/local_{sid}.pkl'); r['yr']=(r.mjd-51544.5)/365.25+2000; g=r[r.f25.notna()].copy(); g['f']=g.f25-g.bias; g['s']=g.sig.clip(lower=1)
        print(sid,len(J),'images',len(g),'ok',round(time.time()-t0),'s; errors',(r['err'].value_counts().to_dict() if 'err' in r else {}))
        g['h']=g.yr.round(1)
        for (fl,h),k in g.groupby(['flt','h']):
            wt=1/k.s**2; m=(k.f*wt).sum()/wt.sum(); e=max(wt.sum()**-.5, k.f.std()/np.sqrt(len(k)) if len(k)>2 else 0); zs=k.zs.median()/np.sqrt(8)
            print(f'  {fl:2s} {h:.1f} n={len(k)} sn={m/e:6.1f} '+(f'mag={25-2.5*np.log10(m):.2f}+-{np.hypot(1.086*e/m,zs):.2f}' if m>3*e else f'>{25-2.5*np.log10(max(m,0)+5*e):.2f}')+f'  seeing {k.fw.median():.2f} bias/sig {(k.bias/k.s).median():.1f}')
