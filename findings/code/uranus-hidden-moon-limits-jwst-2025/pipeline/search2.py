"""blind search over circular equatorial orbits, one visit; maps of N and D on a common (a, longitude) grid"""
import sys,numpy as np,os,time
sys.path.insert(0,os.path.expanduser('work/wA/code')); from epsf import *; from psum2 import *
c0=640
def geomv(js,ch='sw',FT=None):
    F0=fits(ch); Q=F0[visit(js[0])]; o_=dict(xc=[],yc=[],ts=[],ex=[],px=[],py=[],pz=[],xi=[],yi=[],ti=[],ei=[])
    for g,j in enumerate(js):
        q,m,o,cam,T,co=setup(ch,j,F0); cen=q['cen'][j]; t=(o.emit(T)-Q['epoch'])*86400
        o_['xc'].append(cen[0]-co[...,0].ravel()-c0); o_['yc'].append(cen[1]-co[...,1].ravel()-c0); o_['ts'].append(t.ravel()); o_['ex'].append(np.full(t.size,g)); o_['xi'].append(cen[0]-co[...,0].mean(1)-c0); o_['yi'].append(cen[1]-co[...,1].mean(1)-c0); o_['ti'].append(t.mean(1)); o_['ei'].append(np.full(len(t),g))
        a,b,c=poly_uv(o,cam,cen); o_['px'].append(a); o_['py'].append(b); o_['pz'].append(c)
    return {k:(np.concatenate(v) if k in ('xc','yc','ts','ex','xi','yi','ti','ei') else np.array(v)) for k,v in o_.items()}
def maps(js,AA,dL,FT=None,hk=(0.,0.),pq=(0.,0.),g=None,F=None,D=None,blk=24):
    g=g or geomv(js); nL=int(round(2*np.pi/dL)); nA=meanmotion(AA); wd=wdot(AA); h=np.array(hk,float); p=np.array(pq,float)
    if F is None: F=np.concatenate([np.load(H+'F/%02d.npy'%j) for j in js]); D=np.concatenate([np.load(H+'F/D%02d.npy'%j) for j in js])
    N=psum(F,g['px'],g['py'],g['pz'],g['xc'],g['yc'],g['ts'],g['ex'].astype('i8'),AA,nA,dL,nL,h,p,wd,blk)
    Dm=psum(D,g['px'],g['py'],g['pz'],g['xi'],g['yi'],g['ti'],g['ei'].astype('i8'),AA,nA,dL,nL,h,p,wd,blk)*9
    return N,Dm,g
def norm(N,D,dmin=0.25):
    """empirical S/N per radius: N/sqrt(D) scaled to unit robust scatter; positions with little coverage are masked"""
    z=N/np.sqrt(np.maximum(D,1e-9)); med=np.median(D,1,keepdims=True); bad=D<dmin*med; z[bad]=np.nan; s=np.empty(len(z)); m=np.empty(len(z))
    for i in range(len(z)): v=z[i][np.isfinite(z[i])]; m[i]=np.median(v); s[i]=1.4826*np.median(np.abs(v-m[i]))
    return np.nan_to_num((z-m[:,None])/s[:,None],nan=-9),s,m
def peaks(Z,N,D,AA,dL,thr=5.0,kmax=60,rexcl=1500.):
    W=Z.copy(); L=np.arange(Z.shape[1])*dL; X=np.multiply.outer(AA,np.cos(L)); Y=np.multiply.outer(AA,np.sin(L)); out=[]
    for k in range(kmax):
        i,l=np.unravel_index(np.argmax(W),W.shape); v=W[i,l]
        if v<thr: break
        near=min(SEMI,key=lambda n:abs(SEMI[n]-AA[i])); out.append((float(v),float(AA[i]),float(np.degrees(L[l])),float(N[i,l]/D[i,l]),near,float(AA[i]-SEMI[near])))
        W[np.hypot(X-X[i,l],Y-Y[i,l])<max(rexcl,min(9000,45*v))]=-99
    return out
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t=time.time(); AA=np.arange(27000,140001,75.); dL=np.radians(0.1)
    N,D,g=maps(js,AA,dL); print('summed %.0f s'%(time.time()-t)); Z,s,m=norm(N,D); np.savez(O+'map2_v%d.npz'%v,AA=AA,dL=dL,N=N,D=D,Z=Z.astype('f4'),s=s)
    for a in (28000,30000,35000,40000,45000,48000,50000,51000,53000,56000,60000,70000,80000,90000,100000,120000,135000): i=np.argmin(abs(AA-a)); print(a,'scatter of N/sqrt(D) %.2f'%s[i],'5-sigma flux (peak DN/group) %.2f'%(5*s[i]/np.sqrt(np.median(D[i]))))
    for k,p in enumerate(peaks(Z,N,D,AA,dL)): print('%2d S/N %6.1f  a %6.0f  lon %6.1f  flux %.2f   nearest %s %+.0f'%((k+1,)+p))
