"""contamination-aware outer search: path-averaged brightness of the subtracted moon spikes and stars is turned into an extra error, then peaks are listed for both visits and paired"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from outer4 import *
from scipy.ndimage import uniform_filter,map_coordinates
def contam(js):
    """per exposure: rms (7 px box) of the subtracted moving light at mid-exposure, DN per group"""
    v=visit(js[0]); oc=pickle.load(open(O+'outer_v%d.pkl'%v,'rb')); fn=pickle.load(open(O+'outer_fine_v%d.pkl'%v,'rb')); n=2048; out=[]; Y,X=np.mgrid[:n,:n].astype('f4')
    for g in range(len(js)):
        tot=np.zeros((n,n),'f4')
        for k,A in oc['M'].items():
            vv=0
            for q in (g*30+4,g*30+15,g*30+26):
                x,y=oc['tr'][k][0][q],oc['tr'][k][1][q]; M=A[0]; c=map_coordinates(M.astype('f4'),[(Y-y-A[2])*2,(X-x-A[1])*2],order=1,mode='constant')
                if k in fn: h=520; F=fn[k]; c=c+map_coordinates(F,[(Y-y+h)*4,(X-x+h)*4],order=1,mode='constant')
                vv=vv+uniform_filter(c*c,7)
            tot+=vv/3
        out.append(np.sqrt(np.maximum(tot,0))/3)
    return np.array(out,'f4')
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t0=time.time(); C=contam(js); print('contamination maps %.0f s'%(time.time()-t0),flush=True); N,D,PX,PY,t,a,l,o,te=base(js); E=len(js); n=2048; tau=(t-t.mean())/(np.ptp(t)/2)
    for g in range(E):
        z=N[g]/np.sqrt(np.maximum(D[g],1e-9)); ok=D[g]>0.3*np.median(D[g]); s=1.4826*np.median(np.abs(z[ok])); N[g]/=s*s; D[g]/=s*s; N[g][~ok]=0; D[g][~ok]=0
    dmin=0.35*np.median(D.sum(0)); R=float(sys.argv[2]); V=[(0.,0.)]+[(float(i),float(k)) for i in range(-9,10) for k in range(-9,10) if 0<np.hypot(i,k)<=R]
    # path-averaged contamination for the circular track (nearly the same for the small velocity offsets)
    b1=np.full((n,n),-9.,'f4'); cm=np.zeros((n,n),'f4'); bi=np.zeros((n,n),'i4'); link(C*D,D,PX,PY,tau,0.,0.,b1,cm,bi,0,0,dmin)
    res={}
    for tag,VV in (('circular',V[:1]),('general',V)):
        best=np.full((n,n),-9.,'f4'); fl=np.zeros((n,n),'f4'); bi=np.zeros((n,n),'i4')
        for i,(vx,vy) in enumerate(VV): link(N,D,PX,PY,tau,vx,vy,best,fl,bi,i,0,dmin)
        res[tag]=(best,fl,bi)
    Z,f,_=res['circular']; ok=(Z>-8)&(a>125000); sc=1.4826*np.median(np.abs(Z[ok])); sf=np.abs(f/np.where(np.abs(Z)>1e-3,Z,1e-3))*sc
    print('flux scatter against contamination C:'); 
    for lo,hi in ((0,.1),(.1,.2),(.2,.4),(.4,.8),(.8,1.6),(1.6,3.2),(3.2,6.4),(6.4,13),(13,40)):
        m=ok&(cm>=lo)&(cm<hi)
        if m.sum()>300: s=1.4826*np.median(np.abs(f[m])); s0=np.median(sf[m]); print('  C %.1f-%.1f  px %d  scatter %.3f noise %.3f  excess/C %.4f'%(lo,hi,m.sum(),s,s0,np.sqrt(max(s*s-s0*s0,0))/np.median(cm[m])))
    out={}
    for tag in ('circular','general'):
        Z,f,bi=res[tag]; sf=np.abs(f/np.where(np.abs(Z)>1e-3,Z,1e-3))*sc; ex=0.05*np.maximum(cm-0.25,0)*(1 if tag=='circular' else 1.5); Ze=np.where(Z>-8,f/np.sqrt(sf**2+ex**2),-9); out[tag]=Ze; m=(Ze==maximum_filter(Ze,9))&ok&(Ze>(4.3 if tag=='circular' else 5.2)); iy,ix=np.nonzero(m); od=np.argsort(-Ze[iy,ix]); print(tag,'peaks',len(od),'expected number of independent cells ~%.0f k'%(ok.sum()/7e3))
        for i in od[:16]: y,x=iy[i],ix[i]; print('   Z %.2f (raw %.2f) flux %.2f C %.2f x %d y %d a %.0f lon %.2f dv %s'%(Ze[y,x],Z[y,x]/sc,f[y,x],cm[y,x],x,y,a[y,x],np.degrees(l[y,x])%360,V[bi[y,x]]))
        mn=(-Ze==maximum_filter(-np.where(Ze<-8,0,Ze),9))&ok&(Ze>-8)&(Ze<-4.3) if tag=='circular' else None
        if mn is not None: print('   negative peaks below -4.3:',mn.sum(),'deepest %.2f'%Ze[ok&(Ze>-8)].min())
    np.savez(O+'outer5_v%d.npz'%v,Zc=out['circular'].astype('f4'),Zg=out['general'].astype('f4'),fc=res['circular'][1],fg=res['general'][1],ig=res['general'][2],V=np.array(V),a=a.astype('f4'),l=l.astype('f4'),cm=cm,sc=sc,t=t); print('done %.0f s'%(time.time()-t0))
