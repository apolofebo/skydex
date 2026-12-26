# deep place: every chip on a 0.2" grid tied to Gaia; the red star's fit (one star) against red star + second star at the event's place; stacks per filter and period
import numpy as np,glob,sys,warnings; warnings.filterwarnings("ignore")
sys.argv=[sys.argv[0]]; exec(open("code/decam_phot.py").read().split("files=sorted")[0])
from scipy.ndimage import map_coordinates,gaussian_filter
EV=(0.04,-0.02); RS=(-0.71,0.75); files=sorted(glob.glob("decam/c4d*.fits")); n=151; q=.2; gy,gx=np.mgrid[:n,:n]; E=(n//2-gx)*q; N=(gy-n//2)*q; ST=[]
for f in files:
    try:
        h=fits.open(f); im=h[1].data.astype(float); hd=h[1].header; hp=h[0].header; w=WCS(hd); ny,nx=im.shape; b=str(hp.get("FILTER") or hd.get("FILTER"))[0]; mj=float(hp.get("MJD-OBS") or hd["MJD-OBS"])+float(hp["EXPTIME"])/172800; yr=(mj-51544.5)/365.25+2000
        ra=gra+np.nan_to_num(pr)*(yr-2016)/3.6e6/cd; de=gde+np.nan_to_num(pd)*(yr-2016)/3.6e6; x,y=w.all_world2pix(ra,de,0); tx,ty=map(float,w.all_world2pix(TR,TD,0)); k=(gm>16.5)&(gm<20.3)&(x>12)&(x<nx-12)&(y>12)&(y<ny-12)&(np.hypot(x-tx,y-ty)<900); st=[]
        for i in np.where(k)[0]:
            d=np.hypot((ra-ra[i])*cd,de-de[i])*3600
            if ((d<4)&(d>.05)).any(): continue
            s,xx,yy=cut(im,x[i],y[i],8); bg=np.nanmedian(np.r_[s[0],s[-1]]); rn=1.4826*np.nanmedian(abs(np.r_[s[0],s[-1]]-bg))
            if not np.isfinite(s).all() or s.max()>25000: continue
            p,pe,fl,e,c2,_=fit(im,x[i],y[i],3.,max(rn,1),4.,fa=True)
            if fl>25*e and np.hypot(p[0]-x[i],p[1]-y[i])<3: st.append((p[0]-x[i],p[1]-y[i],abs(p[2]),fl,i))
        st=np.array(st); ox,oy,a=np.median(st[:,:3],0); nm={"g":"gmag","r":"rmag","i":"imag","z":"zmag"}[b]; zp=[]
        for o in st:
            i=int(o[4]); d=np.hypot((C["RA_ICRS"]-ra[i])*cd,C["DE_ICRS"]-de[i])*3600; j=np.nanargmin(d)
            if d[j]<.6 and C[nm][j]<19.5: s,xx,yy=cut(im,x[i],y[i],8); p,_,fl,e,_,_=fit(im,x[i],y[i],a,max(1.4826*np.nanmedian(abs(s-np.nanmedian(s))),1),4.); zp.append(C[nm][j]+2.5*np.log10(fl))
        z0=np.median(zp); sc=10**(-.4*(z0-30)); s,xx,yy=cut(im,tx+ox,ty+oy,60); bg=np.nanmedian(s); rn=1.4826*np.nanmedian(abs(s-bg)); ps=.263
        X,Y=w.all_world2pix(TR+E/3600/cd,TD+N/3600,0); J=(map_coordinates(np.nan_to_num(im,nan=bg),[Y+oy,X+ox],order=3)-bg)*sc*(q/ps)**2; fw=2*a*(2**(1/3)-1)**.5*ps
        # joint fit in the native pixels: red star + event place
        P=[w.all_world2pix(TR+v[0]/3600/cd,TD+v[1]/3600,0) for v in(RS,EV)]; s,xx,yy=cut(im,float(P[1][0])+ox,float(P[1][1])+oy,9); m=np.isfinite(s)&(np.hypot(xx-P[1][0]-ox,yy-P[1][1]-oy)<9)
        def lin(pp): A=np.stack([moff(xx,yy,p_[0]+ox,p_[1]+oy,a)[m] for p_ in pp]+[np.ones(m.sum())],1); c,*_=np.linalg.lstsq(A,s[m],rcond=None); return c,np.linalg.pinv(A.T @ A)*rn**2,((s[m]-A @ c)**2).sum()/rn**2
        c,V,x2=lin(P); ST.append((mj,b,J,rn*sc,z0,fw,c[:2]*sc,np.sqrt(np.diag(V))[:2]*sc,x2,len(zp)))
        print(Time(mj,format="mjd").iso[:16],b,"seeing %.2f zp %.2f n%d | red star %s | event place %.1f +- %.1f sigma %.1f %s"%(fw,z0,len(zp),"%.2f"%(30-2.5*np.log10(c[0]*sc)) if c[0]>0 else "-",c[1]*sc,V[1,1]**.5*sc,c[1]/V[1,1]**.5,"mag %.2f"%(30-2.5*np.log10(c[1]*sc)) if c[1]>3*V[1,1]**.5 else "> %.2f (3s)"%(30-2.5*np.log10(3*V[1,1]**.5*sc))),flush=True)
    except Exception as ex: print("FAILED",f[-40:],repr(ex))
fig,ax=plt.subplots(2,7,figsize=(22,6.6)); 
for a_ in ax.ravel(): a_.axis("off")
gr=[("g before the event",lambda v:v[1]=="g" and v[0]<58602),("g 9 June 2019",lambda v:v[1]=="g" and 58612<v[0]<58700),("g 2023+2024",lambda v:v[1]=="g" and v[0]>59000),("g all but June",lambda v:v[1]=="g" and not 58602<v[0]<58700),("r all",lambda v:v[1]=="r"),("i all",lambda v:v[1]=="i"),("z all",lambda v:v[1]=="z")]
def P2(x0,y0,al): return moff(E,N,x0,y0,al)*q*q
for k,(l,se) in enumerate(gr):
    L=[v for v in ST if se(v)]
    if not L: continue
    W=np.array([1/(v[3]**2*v[5]**2) for v in L]); I=(np.array([v[2] for v in L])*W[:,None,None]).sum(0)/W.sum(); fw=np.average([v[5] for v in L],weights=W); al=fw/2/(2**(1/3)-1)**.5
    # width and place of the red star, then with a second star
    m=np.hypot(E,N)<3.2; nz=1.4826*np.median(abs(I-np.median(I)))
    def f1(p): A=np.stack([P2(p[0],p[1],p[2])[m],np.ones(m.sum())],1); c,*_=np.linalg.lstsq(A,I[m],rcond=None); f1.c=c; return (A @ c-I[m])/nz
    r=least_squares(f1,[RS[0],RS[1],al],bounds=([-3,-3,al*.6],[3,3,al*1.6])); f1(r.x); c1=f1.c.copy(); x1=2*r.cost
    def f2(p): A=np.stack([P2(p[0],p[1],p[2])[m],P2(EV[0],EV[1],p[2])[m],np.ones(m.sum())],1); c,*_=np.linalg.lstsq(A,I[m],rcond=None); f2.c=c; return (A @ c-I[m])/nz
    r2=least_squares(f2,[*r.x[:2],al],bounds=([-3,-3,al*.85],[3,3,al*1.15])); f2(r2.x); 
    # scatter of a star fit at the event place's distance from the star, at empty places of the stack
    def f3(p): A=np.stack([P2(*r2.x)[m],P2(p[0],p[1],r2.x[2])[m],np.ones(m.sum())],1); c,*_=np.linalg.lstsq(A,I[m],rcond=None); f3.c=c; return (A @ c-I[m])/nz
    em=[]; rng=np.random.default_rng(1); res=I-c1[0]*P2(*r.x)
    for _ in range(300):
        x0,y0=rng.uniform(-12,12,2); mm=np.hypot(E-x0,N-y0)<2.; A=np.stack([P2(x0,y0,al)[mm],np.ones(mm.sum())],1); c,*_=np.linalg.lstsq(A,I[mm],rcond=None); em.append(c[0])
    e=1.4826*np.median(abs(np.array(em)-np.median(em))); mg=lambda v:30-2.5*np.log10(v)
    print("STACK %-20s n %d seeing %.2f | one star at E %.2f N %.2f mag %.2f width/field %.2f | second star at the event place %.1f +- %.1f (%.1f sigma) %s, red star then %.2f"%(l,len(L),fw,r.x[0],r.x[1],mg(c1[0]),r.x[2]/al,f2.c[1],e,f2.c[1]/e,"mag %.2f"%mg(f2.c[1]) if f2.c[1]>3*e else "> %.2f (3s)"%mg(3*e),mg(f2.c[0]) if f2.c[0]>0 else 99))
    for a_,J,t in ((ax[0,k],I,l+" n=%d"%len(L)),(ax[1,k],res,"red star taken off")): a_.imshow(gaussian_filter(J,1),origin="lower",cmap="gray_r",vmin=-1.5*nz,vmax=5*nz,extent=(15.1,-15.1,-15.1,15.1)); a_.set_xlim(8,-8); a_.set_ylim(-8,8); a_.add_patch(plt.Circle(EV,.5,fill=False,ec="r")); a_.plot(*RS,"+",c="c",ms=5); a_.set_title(t,fontsize=9)
fig.tight_layout(); fig.savefig("fig/decam_deep.png",dpi=65)
