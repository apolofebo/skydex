"""second pass: all known small moons (ePSF x flux) and the moving light of the five large moons/sky (first-pass components) are taken out of the group differences BEFORE the static scene and the per-pixel drift regression are computed"""
import sys,time,numpy as np,os,json,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from step2 import *; from epsf import *; from prep import stampP; from decomp import addmodel
from scipy.ndimage import uniform_filter,binary_dilation
SM=['Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca','Mab','Cupid','Ophelia','Perdita','Cordelia','U28']

@nb.njit(parallel=True,cache=True)
def pixridge(D,zone,A,sig,tau,out,co):
    """per-pixel robust ridge regression: constant free, other terms with zero-mean priors of width tau[i,y,x]"""
    Q,h,wd=D.shape; p=A.shape[1]
    for y in nb.prange(h):
        for x in range(wd):
            if not zone[y,x]: continue
            v=D[:,y,x]; ok=np.isfinite(v); s=sig[y,x]
            if ok.sum()<30 or not np.isfinite(s):
                for q in range(Q): out[q,y,x]=np.nan
                continue
            med=np.median(v[ok]); use=ok.copy()
            for q in range(Q):
                if ok[q] and abs(v[q]-med)>6*s+0.1*abs(med): use[q]=False
            c=np.zeros(p)
            for it in range(4):
                M=np.zeros((p,p)); b=np.zeros(p)
                for q in range(Q):
                    if use[q]:
                        for i in range(p):
                            b[i]+=A[q,i]*(v[q]-med)
                            for j in range(p): M[i,j]+=A[q,i]*A[q,j]
                for i in range(1,p): M[i,i]+=s*s/max(tau[i,y,x],1e-6)**2
                M[0,0]+=1e-9
                c=np.linalg.solve(M,b)
                for q in range(Q):
                    if ok[q]:
                        e=v[q]-med
                        for i in range(p): e-=A[q,i]*c[i]
                        use[q]=abs(e)<3.5*s
                if use.sum()<25: break
            for q in range(Q):
                if ok[q]:
                    e=v[q]-med
                    for i in range(p): e-=A[q,i]*c[i]
                    out[q,y,x]=e
                else: out[q,y,x]=np.nan
            for i in range(p): co[i,y,x]=c[i]
def smallmodel(shape,j,EP,fx,F0=None,h=25,c0=640,only=None):
    q,m,o,cam,T,co=setup('sw',j,F0); n=shape[1]; M=np.zeros(shape,'f4')
    for a in (only or SM):
        x,y=moontrack(q,o,cam,T,co,j,a); f=fx[(j,a)]
        for k in range(len(x)):
            ix,iy=int(round(x[k])),int(round(y[k])); a0,a1,b0,b1=iy-h-c0,iy+h+1-c0,ix-h-c0,ix+h+1-c0
            if a0<0 or b0<0 or a1>n or b1>n: continue
            fk=f[k] if np.ndim(f) else f; M[k][a0:a1,b0:b1]+=fk*stampP(EP,x[k]-ix,y[k]-iy,h)
    return M
def bigmodel(shape,j,dc):
    v=visit(j); g=j-1 if v==1 else j-11; sl=slice(g*90,(g+1)*90); M=np.ones(shape,'f4')
    for k,(A,gx0,gy0,ov) in dc['M'].items(): x,y=dc['tr'][k]; addmodel(M,A.astype('f4'),x[sl]-640,y[sl]-640,gx0,gy0,ov,1.0)
    return M-1
def process2(j,EP,fx,dc,c0=640,c1=1400,cx=1018.5,cy=1020.2,verbose=True,inject=None):
    t=time.time(); ch='sw'; d=load(ch,j,c0,c1); ni,nk,n,_=d.shape; D=d.reshape(ni*nk,n,n); 
    if inject is not None: D+=inject(j,D.shape)
    D-=smallmodel(D.shape,j,EP,fx)
    if dc is not None: D-=bigmodel(D.shape,j,dc)
    S=med0(D); G=GAIN[ch]; rn=RNC[ch]/np.sqrt(2); yy,xx=np.mgrid[c0:c1,c0:c1]; R=np.hypot(xx-cx,yy-cy); pred=np.sqrt(np.clip(S,5,None)/G+2*rn**2); r=D-S[None]
    Sf=np.where(np.isfinite(S),S,0); gy,gx=np.gradient(Sf); z=(R>64)&(R<150)&np.isfinite(S)&(S<4000); A=np.stack([gx[z],gy[z],Sf[z]/np.median(Sf[z]),np.ones(z.sum())],1); w=1/pred[z]; co=np.zeros((len(r),4))
    for q in range(len(r)):
        y=r[q][z]; ok=np.isfinite(y); W=w*ok; y=np.where(ok,y,0)
        for it in range(3): c=np.linalg.lstsq(A*W[:,None],y*W,rcond=None)[0]; e=np.abs(y-A@c)*w; W=w*ok*(e<4)
        co[q]=c
    zone=(R<190)
    for q in range(len(r)): r[q]-=np.where(zone,co[q,0]*gx+co[q,1]*gy+co[q,2]*Sf/np.median(Sf[z]),0)
    tt=np.linspace(-1,1,len(r)); kk=np.tile(np.arange(nk)-4.,ni)/4; hp=lambda u:(u-u.mean())/max(u.std(),1e-4)
    du,dv=co[:,0]-co[:,0].mean(),co[:,1]-co[:,1].mean(); su,sv=max(du.std(),1e-4),max(dv.std(),1e-4); u,v=du/su,dv/sv
    A2=np.stack([np.ones(len(r)),u,v,tt,kk,kk**2-np.mean(kk**2),u*u-1,v*v-1,u*v-np.mean(u*v)],1).astype('f8'); z2=zone&np.isfinite(S)
    # prior widths: how wrong the smooth gradient model can be (undersampled scene), and slow changes proportional to the light level
    from scipy.ndimage import maximum_filter
    gg=maximum_filter(np.hypot(gx,gy),3); cu=maximum_filter(np.abs(np.gradient(gx,axis=1))+np.abs(np.gradient(gy,axis=0)),3); Sm=np.maximum(Sf,0)
    tau=np.stack([np.full_like(Sf,1e6),0.5*gg*su,0.5*gg*sv,0.004*Sm+0.05*gg*0,0.006*Sm,0.006*Sm,0.5*cu*su**2,0.5*cu*sv**2,0.5*cu*su*sv]).astype('f8')
    cp=np.zeros((A2.shape[1],n,n)); r2=r.copy(); pixridge(r,z2,A2,pred.astype('f8'),tau,r2,cp); r=r2
    if verbose:
        for lo,hi in ((62,75),(75,100),(100,115),(115,125),(125,140),(140,190)):
            m=(R>=lo)&(R<hi)&z2; print('     terms rms/noise %d-%d:'%(lo,hi),' '.join('%.3f/%.3f'%(np.sqrt(np.mean((cp[i][m]/pred[m])**2)),np.median(tau[i][m]/pred[m])) for i in range(1,9)))
    rr=r.reshape(ni,nk,n,n)
    for k in range(nk): m=med0(np.ascontiguousarray(rr[:,k])); m=np.nan_to_num(m); m=np.where(zone,0,np.median(m[~zone])); rr[:,k]-=m[None]
    amp=np.arange(c0,c1)//512
    for q in range(len(r)):
        f=r[q]; g=np.where((np.abs(f)<4*pred)&(S<400),f,np.nan)
        for a in np.unique(amp):
            s=amp==a
            if s.sum()<60: continue
            m=np.nanmedian(g[:,s],1); f[:,s]-=np.nan_to_num(m)[:,None]
    fl=~np.isfinite(r); sn=r/pred[None]; r[~np.isfinite(r)]=0
    if verbose:
        fl|=np.abs(np.nan_to_num(sn))>6; s=''
        for lo,hi in ((62,75),(75,100),(100,115),(115,125),(125,140),(140,180),(180,250),(250,350)):
            m=(R>=lo)&(R<hi); vv=(r/pred[None])[:,m][~fl[:,m]]; a=(np.where(fl,0,r)/pred[None]).reshape(ni,nk,n,n)[:,:,m]; s+=' %d-%d %.3f/%.3f'%(lo,hi,mad(vv),np.mean(a[:,:-1]*a[:,1:])/np.mean(a*a))
        print(j,'rng %.2f %.2f'%(np.ptp(co[:,0]),np.ptp(co[:,1])),s,'%.0f s'%(time.time()-t),flush=True)
    return r,S,pred,co
def fluxes(j,r,pred,EP,fx,F0=None,h=3,c0=640,names=None,full=False):
    """refit one flux per moon and exposure on residual + model; iterative clipping around the fit, never around zero"""
    q,m,o,cam,T,co=setup('sw',j,F0); out={}; n=r.shape[1]
    for a in (names or SM):
        x,y=moontrack(q,o,cam,T,co,j,a); f0=fx[(j,a)]; P=[];B=[];V=[]
        for k in range(len(x)):
            ix,iy=int(round(x[k])),int(round(y[k])); s=(slice(iy-h-c0,iy+h+1-c0),slice(ix-h-c0,ix+h+1-c0)); b=np.array(r[k][s]); v=pred[s]
            if b.shape!=(2*h+1,)*2: continue
            p=stampP(EP,x[k]-ix,y[k]-iy,h); P.append(p); B.append(np.where(b!=0,b+f0*p,np.nan)); V.append(v)
        P,B,V=np.array(P),np.array(B),np.array(V); f=f0; 
        for it in range(6):
            e=np.sqrt(V**2+(0.05*f*P)**2); w=np.isfinite(B)&np.isfinite(e); 
            if it>0: w&=np.abs(B-f*P)<(8 if it<3 else 5)*e
            f=np.sum((P*B/e**2)[w])/max(np.sum((P*P/e**2)[w]),1e-12)
        out[(j,a)]=(float(f),float(1/np.sqrt(np.sum((P*P/e**2)[w])))) if full else float(f)
    return out
def job(a):
    j,tag=a; F0=fits('sw'); dc=pickle.load(open(O+'decomp_v%d.pkl'%visit(j),'rb')); EP=np.load(O+('epsf_sw2_v%d.npy'%visit(j) if tag>1 else 'epsf_sw.npy')); fp=O+'flux_p%d.pkl'%(tag-1); fx=pickle.load(open(fp,'rb')) if os.path.exists(fp) else {(jj,a):dc['fx'].get((jj,a),0.) for jj in range(1,17) for a in SM}
    r,S,pred,co=process2(j,EP,fx,dc); np.save(H+'res2/%02d.npy'%j,r.astype('f4')); np.savez(H+'res2/%02d_s.npz'%j,S=S,pred=pred,co=co); return fluxes(j,r,pred,EP,fx)
if __name__=='__main__':
    os.makedirs(H+'res2',exist_ok=True); tag=int(sys.argv[1])
    if sys.argv[2]=='merge':
        fx={}; js=range(1,17)
        for j in js: fx.update(pickle.load(open(O+'fl_%d_%02d.pkl'%(tag,j),'rb')))
        pickle.dump(fx,open(O+'flux_p%d.pkl'%tag,'wb'))
        for a in SM: v1=[fx[(j,a)] for j in js if j<11]; v2=[fx[(j,a)] for j in js if j>10]; print('%-10s'%a,'visit1 %.2f +- %.2f'%(np.median(v1),np.std(v1)),'visit2 %.2f +- %.2f'%(np.median(v2),np.std(v2)))
    else:
        for j in [int(x) for x in sys.argv[2:]]: pickle.dump(job((j,tag)),open(O+'fl_%d_%02d.pkl'%(tag,j),'wb'))
