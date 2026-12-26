"""joint fit: exposure centres, rotation, scale and six-element orbits of the known moons for one visit"""
import sys,numpy as np,os
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *
from scipy.optimize import least_squares
O=os.path.expanduser('work/out/'); NAMES=list(IDS)
DL0={1:dict(Cordelia=1.55,Ophelia=-.85,Cressida=1.25,Desdemona=-1.45,Perdita=3.2,Cupid=.95),2:dict(Cordelia=3.05,Ophelia=-.85,Cressida=1.4,Desdemona=-1.75,Perdita=2.6,Cupid=.8)}
from astro2 import CEN
def orbit(p,t):
    """p: da(km)/1e3 rel. a0, lam0(rad), h,k (ecc), P,Q (inc), returns ICRF vector at emission-time seconds t (since epoch)"""
    a,l0,h,k,s,c=p; n=meanmotion(a); x=(RE/a)**2; wd=n*1.5*J2*x; Od=-wd; l=l0+n*t
    ph=wd*t; hh=h*np.cos(ph)+k*np.sin(ph); kk=k*np.cos(ph)-h*np.sin(ph)  # e sin, e cos rotating
    ph=Od*t; ss=s*np.cos(ph)+c*np.sin(ph); cc=c*np.cos(ph)-s*np.sin(ph)
    r=a*(1-kk*np.cos(l)-hh*np.sin(l)); th=l+2*(kk*np.sin(l)-hh*np.cos(l)); z=a*(cc*np.sin(l)-ss*np.cos(l))
    return r*(np.multiply.outer(E1,np.cos(th))+np.multiply.outer(E2,np.sin(th)))+np.multiply.outer(N,z)
def run(ch,js,use,verbose=True):
    R=np.load(O+'cent_%s.npy'%ch); R=R[np.isin(R[:,0],js)]; c0=640
    ob={j:Obs(meta(ch,j)) for j in js}; mt={j:meta(ch,j) for j in js}; dr={j:np.load(H+'res/%s_%02d_s.npz'%(ch,j))['co'][:,:2].reshape(-1,9,2) for j in js}
    T0=np.mean([ob[j].t0 for j in js]); epoch=tdb(T0)-ob[js[0]].lt/86400
    use=[NAMES.index(n) for n in use]; R=R[np.isin(R[:,2],use)]
    # approx row for read time
    J=R[:,0].astype(int); I=R[:,1].astype(int); Q=R[:,2].astype(int)
    dt=np.array([dtimes(mt[j],y)[i].mean() for j,i,y in zip(J,I,R[:,5])]); te=np.array([(ob[j].emit(t)-epoch)*86400 for j,t in zip(J,dt)])
    ddx=np.array([dr[j][i,:,0].mean() for j,i in zip(J,I)]); ddy=np.array([dr[j][i,:,1].mean() for j,i in zip(J,I)])
    # start values from ura115
    p0=[]; 
    for q in use:
        r=ob[js[len(js)//2]]; v=seg(7,IDS[NAMES[q]],epoch)-seg(7,799,epoch); p0+= [SEMI[NAMES[q]]/1e4,np.radians(lon(v)+DL0[1 if js[0]<11 else 2].get(NAMES[q],0)),0,0,0,0]
    ne=len(js); pa=mt[js[0]]['ROLL_REF']+(0.34481904 if ch=='sw' else 0.02319705); x0=[]
    for j in js: x0+=list(CEN[j])
    P0=np.array(x0+[0,0]+p0); jj=np.array([js.index(j) for j in J]); idx={q:np.where(Q==q)[0] for q in use}
    def model(P):
        cam=Cam(ch,pa+P[2*ne],1+P[2*ne+1]*1e-3); X=np.zeros(len(R)); Y=np.zeros(len(R))
        for u,q in enumerate(use):
            s=idx[q]; pp=P[2*ne+2+6*u:2*ne+8+6*u]; rv=orbit((pp[0]*1e4,pp[1],pp[2]*.01,pp[3]*.01,pp[4]*.01,pp[5]*.01),te[s])
            for j in js:
                w=s[J[s]==j]; k=np.isin(s,w); xi,eta=ob[j].proj(rv[:,k]); g=js.index(j); x,y=cam.sky2pix(xi,eta,P[2*g],P[2*g+1]); X[w]=x-ddx[w]; Y[w]=y-ddy[w]
        return X,Y
    def f(P):
        X,Y=model(P); reg=[]
        for u in range(len(use)): reg+=list(P[2*ne+4+6*u:2*ne+8+6*u]*0.05)
        reg+=[P[2*ne]/0.01]; return np.concatenate([(R[:,4]-X)/0.015,(R[:,5]-Y)/0.015,reg])
    s=least_squares(f,P0,loss='soft_l1',f_scale=2.0,x_scale='jac',max_nfev=25); P=s.x; X,Y=model(P); ex,ey=R[:,4]-X,R[:,5]-Y
    C=np.linalg.pinv(s.jac.T@s.jac); sg=np.sqrt(np.diag(C))
    if verbose:
        print('rotation %.4f+-%.4f deg  scale %.6f+-%.6f'%(P[2*ne],sg[2*ne],1+P[2*ne+1]*1e-3,sg[2*ne+1]*1e-3)); print('centres',[(round(P[2*g],3),round(P[2*g+1],3)) for g in range(ne)],'err',sg[0].round(4),sg[1].round(4))
        for u,q in enumerate(use):
            pp=P[2*ne+2+6*u:2*ne+8+6*u]; e=sg[2*ne+2+6*u:2*ne+8+6*u]; w=idx[q]; v=seg(7,IDS[NAMES[q]],epoch)-seg(7,799,epoch)
            print('%-10s a %.1f+-%.1f lon %.3f+-%.3f (dlon vs ura115 %+.2f) e %.4f i %.3f deg  rms x %.3f y %.3f'%(NAMES[q],pp[0]*1e4,e[0]*1e4,np.degrees(pp[1])%360,np.degrees(e[1]),(np.degrees(pp[1])-lon(v)+180)%360-180,np.hypot(pp[2],pp[3])*.01,np.degrees(np.hypot(pp[4],pp[5])*.01),1.4826*np.median(abs(ex[w])),1.4826*np.median(abs(ey[w]))))
    return dict(P=P,js=js,use=[NAMES[q] for q in use],T0=T0,epoch=epoch,pa=pa+P[2*ne],scale=1+P[2*ne+1]*1e-3,cen={j:(P[2*g],P[2*g+1]) for g,j in enumerate(js)},orb={NAMES[q]:P[2*ne+2+6*u:2*ne+8+6*u]*np.array([1e4,1,.01,.01,.01,.01]) for u,q in enumerate(use)},sg=sg)
if __name__=='__main__':
    import pickle
    ch=sys.argv[1]; V={1:list(range(1,11)),2:list(range(11,17))}
    for v in [int(x) for x in sys.argv[2:]]:
        print('=== visit',v); q=run(ch,V[v],['Bianca','Cressida','Desdemona','Juliet','Portia','Rosalind','Belinda','Puck','Mab','Cupid']); pickle.dump(q,open(O+'orb_%s_v%d.pkl'%(ch,v),'wb'))
