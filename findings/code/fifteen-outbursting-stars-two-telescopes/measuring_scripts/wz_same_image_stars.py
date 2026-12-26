# common-cause test: field stars, empty places, sky, shifts at 75-90 min and at half of that; phases; pre-outburst limit; apertures; wave image
import numpy as np,glob,re,sys; sys.path.insert(0,'.')
from wz_wave_tools import *
from scipy.special import erf
T=dict(hop=("s0091",3780.45,3782.6,79.60,(3775.3,3779.8)),rj=("s0006",1484.95,1490.1,79.73,(1468.3,1484.3)),box=("s0009",1546.75,1555.6,82.66,(1543.9,1546.3)))
log={}
def ls1(t,y,w,P,t0,nh=1):
    A,e,ph,rs,c=harm(t,y,w,1440/P,nh,t0); return A,e,ph,c
for n,(sec,a,b,P,pre) in T.items():
    print("=====",n,sec,"window %.2f-%.2f"%(a,b),"P",P)
    z,q=load("clc/%s.npz"%n); t=z["t"]; ok=q&(t>a)&(t<b)&(z["bg"]<400); w=1/z["rms"][ok]; t0=.5*(a+b); dk=.35
    H=2 if n=="hop" else 1
    s,g=spl(t[ok],z["f"][ok],w,dk); A,e,ph,c=ls1(t[ok][g],(z["f"][ok]-s)[g],w[g],P,t0,2); print("target: semi-amp %.2f+-%.2f e/s, 2nd %.2f+-%.2f; mean flux %.1f"%(A[0],e[0],A[1],e[1],s.mean())); Atar=A[0]
    # apertures
    for r,x in zip((1.1,1.8,2.6),z["ap"]):
        x=x-np.median(x[q&(t>pre[0])&(t<pre[1])]); s1,g1=spl(t[ok],x[ok],w,dk); B,eb,pb,_=ls1(t[ok][g1],(x[ok]-s1)[g1],w[g1],P,t0,2); print("  aperture radius %.1f px: semi-amp %.2f+-%.2f, mean flux %.1f, ratio %.3f, phase %.3f (PSF fit ratio %.3f, phase %.3f)"%(r,B[0],eb[0],s1.mean(),B[0]/s1.mean(),pb[0],A[0]/s.mean(),ph[0]))
    # before the outburst, same place
    k=q&(t>pre[0])&(t<pre[1])&(z["bg"]<400); s2,g2=spl(t[k],z["f"][k],1/z["rms"][k],.6); B,eb,_,_=ls1(t[k][g2],(z["f"][k]-s2)[g2],1/z["rms"][k][g2],P,t0,1); fr=np.arange(1440/90,1440/75,.02); 
    mx=max(ls1(t[k][g2],(z["f"][k]-s2)[g2],1/z["rms"][k][g2],1440/f,t0,1)[0][0] for f in fr); print("  before the outburst (%.1f d): semi-amp at P %.2f+-%.2f e/s; largest anywhere in 75-90 min %.2f e/s (outburst %.2f)"%(pre[1]-pre[0],B[0],eb[0],mx,Atar))
    # wave against own light
    mid=np.percentile(s,50); 
    for nm,sel in (("bright half",s>=mid),("faint half",s<mid)):
        gg=g&sel; B,eb,pb,_=ls1(t[ok][gg],(z["f"][ok]-s)[gg],w[gg],P,t0,1); print("  %s: flux %.1f semi-amp %.2f+-%.2f e/s = %.3f+-%.3f of the light, phase %.2f"%(nm,s[gg].mean(),B[0],eb[0],B[0]/s[gg].mean(),eb[0]/s[gg].mean(),pb[0]))
    # wave image
    C=z["cut"][ok][g]; tt=t[ok][g]; ss=s[g]; X=np.array([np.ones(len(tt)),tt-t0,ss]+[h(2*np.pi*1440/P*(tt-t0))*ss for h in (np.cos,np.sin)]).T; W=w[g]; co,*_=np.linalg.lstsq(X*W[:,None],C.reshape(len(tt),-1)*W[:,None],rcond=None); Cv=np.linalg.inv((X*W[:,None]).T @ (X*W[:,None])); res=(C.reshape(len(tt),-1)-X @ co)*W[:,None]; sp=res.std(0)
    cc=np.cos(2*np.pi*ph[0]); sn=np.sin(2*np.pi*ph[0]); im=(co[3]*cc+co[4]*sn).reshape(15,15); er=(sp*np.sqrt(Cv[3,3])).reshape(15,15); li=co[2].reshape(15,15); p=z["p"]; yy,xx=np.mgrid[:15,:15]; tx,ty=z["txy"]-np.array([z["cutx"],z["cuty"]])
    def psf(x,y):
        one=lambda a,b_: .25*(erf((xx-x+.5)/a/2**.5)-erf((xx-x-.5)/a/2**.5))*(erf((yy-y+.5)/b_/2**.5)-erf((yy-y-.5)/b_/2**.5)); return (1-p[4])*one(p[2],p[3])+p[4]*one(p[5],p[5])
    def fitpos(I,E):
        from scipy.optimize import least_squares
        m=np.hypot(xx-tx,yy-ty)<3.2; r=least_squares(lambda v: ((I-v[2]*psf(v[0],v[1])-v[3])/E)[m],[tx,ty,I[m].sum(),0],x_scale=[.1,.1,abs(I[m].sum())+1e-3,1e-3]); cv=np.linalg.inv(r.jac.T @ r.jac); return r.x,np.sqrt(np.diag(cv)),2*r.cost/(m.sum()-4)
    v,ev,ch=fitpos(im,er); v2,e2,_=fitpos(li,np.full((15,15),np.median(er))); print("  wave image: centre minus star's light: dx %.2f+-%.2f dy %.2f+-%.2f px (21 arcsec), strength %.1f sigma, chi2/dof %.2f"%(v[0]-v2[0],ev[0],v[1]-v2[1],ev[1],v[2]/ev[2],ch)); log[n+"_wave"]=im; log[n+"_light"]=li; log[n+"_waveerr"]=er; log[n+"_txy"]=np.array([tx,ty])
    # field stars, empty places in this and the control cutouts
    Fs=[];Es=[];SK=[]
    bands={"75-90":(75,90),"37.5-45":(37.5,45),"60-72":(60,72),"95-114":(95,114),"P+-1%":(P*.99,P*1.01)}
    if n!="hop": bands["37.5-45 seen at"]=(1440/(48-1440/90*2) if 0 else 1440/(48-2*1440/90.),1440/(48-2*1440/75.)) if 48-2*1440/75.>0 else (100,200)
    for f in ["clc/%s.npz"%n]+sorted(glob.glob("clc/%s_c*.npz"%sec)):
        y,qq=load(f); tt=y["t"]; k=qq&(tt>a)&(tt<b)&(y["rms"]<3*np.median(y["rms"])); ww=1/y["rms"][k]; tk=tt[k]; same=f.split("/")[1][:-4]
        def one(x):
            x=x-np.median(x); s,g=spl(tk,x,ww,dk); return tk[g],(x-s)[g],ww[g]
        def rec(x,mag,kind):
            u,v,wv=one(x); fr=np.arange(1440/120,1440/34.,.04) if n=="hop" else np.arange(1440/120,24,.04); p=gls(u,v,wv,fr,1); A,e,ph,c=ls1(u,v,wv,P,t0,1); o=[same,kind,mag,A[0],e[0],c[2],c[3]]
            for nm,(lo,hi) in bands.items():
                m=(1440/fr>=lo)&(1440/fr<=hi); o.append(p[m].max() if m.any() else np.nan)
            o.append(1440/fr[(1440/fr>=75)&(1440/fr<=90)][np.argmax(p[(1440/fr>=75)&(1440/fr<=90)])]); return o
        for x,m in zip(y["fs"],y["fmag"]): Fs.append(rec(x[k],m,"star"))
        for x in y["ec"][:16]: Es.append(rec(x[k],np.nan,"empty"))
        SK.append(rec(y["bg"][k],0,"sky")); SK.append(rec(y["co"][k][:,0],0,"shift x")); SK.append(rec(y["co"][k][:,1],0,"shift y"))
    u,v,wv=t[ok][g],(z["f"][ok]-s)[g],w[g]; tp=gls(u,v,wv,np.arange(1440/90,1440/75,.04),1).max()
    F=np.array([o[3:] for o in Fs]); E=np.array([o[3:] for o in Es]); mg=np.array([o[2] for o in Fs]); fl=10**(-.4*(mg-20.44)); nb=list(bands)
    print("  FIELD STARS %d in %d cutouts, T %.1f-%.1f; EMPTY %d; target power %.3f"%(len(F),len(set(o[0] for o in Fs)),mg.min(),mg.max(),len(E),tp))
    for i,nm in enumerate(nb): print("    max power in %-16s stars: median %.3f 95%% %.3f max %.3f | empty: median %.3f max %.3f"%(nm,*np.nanpercentile(F[:,4+i],[50,95,100]),*np.nanpercentile(E[:,4+i],[50,100])))
    sn=F[:,0]/F[:,1]; sne=E[:,0]/E[:,1]; print("    amplitude/error at the target's period: stars median %.2f max %.2f, empty median %.2f max %.2f (noise alone: 1.18; target %.1f)"%(np.median(sn),sn.max(),np.median(sne),sne.max(),A[0]/e[0]))
    for nm,Q in (("stars",F),("empty",E)):
        wv=1/Q[:,1]**2; cx,cy=(Q[:,2]*wv).sum()/wv.sum(),(Q[:,3]*wv).sum()/wv.sum(); R=np.hypot((Q[:,2]/np.hypot(Q[:,2],Q[:,3])).mean(),(Q[:,3]/np.hypot(Q[:,2],Q[:,3])).mean()); print("    common wave, %s: vector mean %.3f+-%.3f e/s (target %.2f); phase clustering R %.2f, chance %.2f"%(nm,np.hypot(cx,cy),wv.sum()**-.5,Atar,R,np.exp(-len(Q)*R*R)))
    rl=F[:,0]/fl; print("    in units of each star's own light: median %.5f, 95%% %.5f, max %.5f (target %.3f)"%(*np.percentile(rl,[50,95,100]),A[0]/s.mean()))
    top=np.argsort(F[:,4])[::-1][:4]; print("    strongest stars 75-90:",[(Fs[i][0],round(mg[i],1),"P %.1f"%F[i,-1],"pow %.3f"%F[i,4],"amp %.2f e/s"%F[i,0]) for i in top])
    h=np.histogram(F[:,-1],bins=[75,77,79,81,83,85,87,90])[0]; print("    where stars peak inside 75-90 (75,77,..,87,90):",h)
    for o in SK: 
        if o[0]==n or o[8-1]>.15: print("    %s %-8s power 75-90 %.3f (at %.1f), 37.5-45 %.3f, amp/err at P %.1f"%(o[0],o[1],o[7],o[-1],o[8],o[3]/o[4]))
    q0=np.load("clc/%s.npz"%n); qb=q0["q"]; d=q0["t"][(qb&32)>0]; print("    momentum dumps (bit 32):",len(d),"spacing d",np.round(np.diff(d),3)[:12])
    sys.stdout.flush()
np.savez("wave_images.npz",**log)
