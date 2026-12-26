"""Shifts of the eclipses from a third star on each orbit that Gaia's positions allow (three stars under gravity). The long-term clock is taken from many outer orbits; the test uses the shifts inside TESS sector 46."""
import numpy as np,json,rebound,sys
from joint import orbits,W,YR
from data import P1,e1,w1
from multiprocessing import Pool
G=2.959122082855911e-4;AUd=.005775518;TT=json.load(open('times.json'));TX=59567.0-57936.375   # middle of sector 46, days from J2017.5
def sim(P2,e2,w2,i2,M2,m3,ma,mb,i1,node,M1):
    s=rebound.Simulation();s.G=G;s.add(m=ma);s.add(m=mb,P=P1,e=e1,omega=w1+np.pi*0,inc=i1,Omega=node,M=M1);s.add(m=m3,P=P2,e=e2,omega=w2,inc=i2,Omega=0.,M=M2);s.move_to_com();s.integrator='ias15';return s
def ev(a):
    """eclipse shifts (min) over sector 46 for one case"""
    P2,e2,w2,i2,M2,m3,ma,mb,i1,node,M1=a
    try:
        s=sim(*a);span=min(max(14*P2,400),1100);N=int(span/P1);X=[]
        for sg in(1,-1):
            q=s.copy();t0=None;x=[]
            p=q.particles
            def g(q):r=[q.particles[1].x-q.particles[0].x,q.particles[1].y-q.particles[0].y];v=[q.particles[1].vx-q.particles[0].vx,q.particles[1].vy-q.particles[0].vy];return -(r[0]*v[0]+r[1]*v[1])/(v[0]**2+v[1]**2)
            # first conjunction with star 1 behind (star 2 nearer: larger z)
            best=min(((q.integrate(sg*k*P1/40),q.particles[1].x-q.particles[0].x,q.particles[1].y-q.particles[0].y,q.particles[1].z-q.particles[0].z,sg*k*P1/40) for k in range(41)),key=lambda v:v[1]**2+v[2]**2+(9 if v[3]<0 else 0));t=best[4]
            for n in range(N//2):
                for _ in range(5):
                    q.integrate(t);d=np.clip(g(q),-.2,.2);t+=d
                    if abs(d)<2e-5:break
                z=(q.particles[0].z*ma+q.particles[1].z*mb)/(ma+mb);x.append(t-z*AUd);t+=sg*P1*(1 if len(x)<2 else 0)+(abs(x[-1]-x[-2])*sg if len(x)>1 else 0)
            X.append(x)
        T=np.array(sorted(X[1]+X[0]));T=T[np.r_[True,np.diff(T)>P1/2]]
        if np.diff(T).max()>1.2*P1:return None   # an eclipse was lost
        k=np.arange(len(T));z=np.polyfit(k-k.mean(),T,2);R=(T-np.polyval(z,k-k.mean()))*1440;m=abs(T)<14;j=np.where(m)[0][:9];return R[j].tolist(),float(R.std()),T[j].tolist()
    except Exception as E:return None
if __name__=='__main__':
    import joint;O=[];NS=int(sys.argv[1]) if len(sys.argv)>1 else 400
    for iw,(lo,hi) in enumerate(W):
        rng=np.random.default_rng(iw);S=[];L=[]
        for P in rng.uniform(lo,hi,80):
            st=rng.bit_generator.state;jit=.04;e=rng.uniform(0,.6,200);rng.bit_generator.state=st;l,o,K,ap,ci,e_=orbits(P,200,rng,jit,draws=1);assert np.allclose(e,e_);rng.bit_generator.state=st;rng.uniform(0,.6,200);ph=rng.random(200)
            S.append(np.c_[np.full(200,P),e_,ph,ap[:,0],ci[:,0]]);L.append(l)
        S=np.concatenate(S);L=np.concatenate(L);w=np.exp(L-L.max());w/=w.sum();pick=S[rng.choice(len(S),NS,p=w)];A=[];M=[]
        for P,e2,ph,ap,ci in pick:
            ma,mb=abs(rng.normal(.84,.06)),abs(rng.normal(.57,.07));m12=ma+mb;m3=.1
            for _ in range(100):m3=ap*(m12+m3)**(2/3)/(P/YR)**(2/3)
            c1=rng.uniform(.095,.115)*rng.choice([-1,1]);A.append((P,e2,rng.uniform(0,2*np.pi),np.arccos(ci),2*np.pi*(TX/P-ph),m3,ma,mb,np.arccos(c1),rng.uniform(0,2*np.pi),rng.uniform(0,2*np.pi)));M.append(m3)
        with Pool(10) as p:R=p.map(ev,A,chunksize=4)
        ok=[i for i,r in enumerate(R) if r and len(r[0])>=8];F=np.array([R[i][0][:8] for i in ok]);sp=np.array([R[i][1] for i in ok]);res=dict(lo=lo,hi=hi,n=len(ok),of=NS,m3=np.percentile(np.array(M)[ok],[16,50,84]).round(2).tolist(),shift_all=np.percentile(sp,[5,16,50,84,95]).round(2).tolist(),shift_sector=np.percentile(np.ptp(F,axis=1),[5,16,50,84,95]).round(2).tolist())
        res['share with shifts below 15 min in the sector']=float(np.mean(np.ptp(F,axis=1)<15))
        for col,q in TT.items():
            y,e,k=np.array(q['t']),np.array(q['e']),np.array(q['n']);k=k-k[0];B={}
            for x in(0,1.5):
                C=np.diag(e**2+x**2)+1e4+(.05*(k-k.mean()))[:,None]*(.05*(k-k.mean()))[None];Ci=np.linalg.inv(C);ll=lambda d:-.5*np.einsum('...i,ij,...j->...',d,Ci,d)
                H=F[:,np.clip(k,0,7)] if k.max()<8 else np.array([np.interp(k,range(len(R[i][0])),R[i][0]) for i in ok]);l=ll(y-H);B[str(x)]=[round(float(np.log(np.exp(l-ll(y)).mean())),2),round(float((l-ll(y)).max()),2),float(np.mean(l-ll(y)>-4))]
            res['lnB_'+col]=B
        np.savetxt('shifts_%d.csv'%round((lo+hi)/2),F,'%.3f',',');np.savetxt('cases_%d.csv'%round((lo+hi)/2),np.c_[np.array(A)[ok][:,[0,1,2,3,5,8,9]],np.ptp(F,axis=1),sp],'%.4g',',',header='P,e,w,i,m3,i_pair,node,shift_in_sector,scatter_long',comments='')
        O.append(res);print(res,flush=True);json.dump(O,open('body3.json','w'))
