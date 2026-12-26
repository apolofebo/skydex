"""Direct three-body integration: eclipse times and tilt of the pair's orbit for a given place of the two orbits on the sky. Fits only the times; the change of the tilt is then a prediction."""
import numpy as np,sys,json
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from ratio import *
from depth import SEC
G=2.9591220828e-4;M1=1.6;CS=173.1446327
sm=np.array([t[(T.sector==s).values].mean() for s in SEC]);tt=t
def rot(i,O,v):   # vector in the orbit plane (angle from its node) -> sky (z away from us)
    x=np.array([np.cos(v),np.sin(v)*np.cos(i),np.sin(v)*np.sin(i)]);return np.array([np.cos(O)*x[0]-np.sin(O)*x[1],np.sin(O)*x[0]+np.cos(O)*x[1],x[2]])
def orbit(i,O,a,ec,om,v,mu):
    r=a*(1-ec*ec)/(1+ec*np.cos(v));h=np.sqrt(mu*a*(1-ec*ec));p=r*rot(i,O,om+v);n=rot(i,O,om+v+np.pi/2);return p,mu/h*ec*np.sin(v)*rot(i,O,om+v)+h/r*n
def sim(par,ts=None,m2=1.02,span=(1560,3600)):
    """par: P,Tp,e,om (pair's own orbit), i1,i2,dO (rad), m3"""
    P,Tp,ec,om,i1,i2,dO,m3,Pin,t0=par;m12=M1+m2;t0e=2600.;ta=t0+Pin*round((t0e-t0)/Pin)
    v2=float(outer(np.array([ta]),P,Tp,ec)[0]);a2=(G*(m12+m3)*(P/(2*np.pi))**2)**(1/3);a1=(G*m12*(Pin/(2*np.pi))**2)**(1/3)
    # pair (centre) moves with angle om+v2 on its own orbit; third star is opposite
    p2,w2=orbit(i2,0.,a2,ec,om+np.pi,v2,G*(m12+m3))     # third star relative to the pair
    p1,w1=orbit(i1,dO,a1,0.,-np.pi/2,0.,G*m12)           # star 2 relative to star 1, star 2 in front (z<0)
    def f(t,y):
        r,R=y[:3],y[6:9];rA=R+m2/m12*r;rB=R-M1/m12*r;a=rA@rA;b=rB@rB;gA=G*m3*rA/a**1.5;gB=G*m3*rB/b**1.5   # rA: third star seen from star 1
        rr=(r@r)**1.5;return np.r_[y[3:6],-G*m12*r/rr+gB-gA,y[9:12],-(M1*gA+m2*gB)/m12*(m12+m3)/m3]
    ev=lambda t,y:y[0]*y[3]+y[1]*y[4]
    out=[]
    for end in span:
        s=solve_ivp(f,(ta,end),np.r_[p1,w1,p2,w2],method='DOP853',rtol=1e-10,atol=1e-12,events=ev);te,ye=s.t_events[0],s.y_events[0];k=ye[:,2]<-.5*a1;out.append((te[k],ye[k]))
    te=np.r_[out[0][0],out[1][0]];ye=np.vstack([out[0][1],out[1][1]]);o=np.argsort(te);te,ye=te[o],ye[o];u=np.r_[True,np.diff(te)>.5];te,ye=te[u],ye[u]
    z=-m3/(m12+m3)*ye[:,8];b=np.hypot(ye[:,0],ye[:,1])/a1       # light time of the pair; projected distance over a
    return te+z/CS,b,ye
def oc(par,**k):
    te,b,ye=sim(par,**k);n=np.round((te-P0)/Pi);return te,(te-P0-n*Pi)*86400,b,ye
def resid(par,w=er,full=False):
    te,o,b,ye=oc(par);m=np.interp(t,te,o);X=np.c_[np.ones(len(t)),sec,(t-3000)/1000];q=np.linalg.lstsq(X/w[:,None],(y-m)/w,rcond=None)[0];r=(y-m-X@q)/w
    return (r,te,o,b,ye,q) if full else r
def start(dO,i1,i2):
    """best analytic fit for this place of the orbits; its parameters go into the simulation"""
    def f(x):c,n=geom(np.radians(i1),np.radians(i2),np.radians(x[4]));return np.r_[lin_fit(x[:4],c,n,.325)[1],PRI(x[:4]),(x[4]-dO)/.5]
    return least_squares(f,[Po,To,.1535,np.radians(63),dO],x_scale=[.4,5,.02,.1,10])
def one(a):
    dO,i1,i2=a;r=start(dO,i1,i2);x=r.x;c,n=geom(np.radians(i1),np.radians(i2),np.radians(x[4]))
    rr,te,o,b,ye,q=resid([x[0],x[1],x[2],x[3],np.radians(i1),np.radians(i2),np.radians(x[4]),1.26,Pi,P0],full=True)
    bs=np.array([b[abs(te-s)<13].mean() for s in sm])/.172;yr=(sm-3000)/365.25;sl=np.polyfit(yr,bs,1)[0]
    # how the measured impact parameters agree with the prediction (free constant)
    return dict(dO=x[4],i1=i1,i2=i2,tilt=float(np.degrees(np.arccos(c))),chi_formula=2*r.cost,chi_sim=float(rr@rr),delay=float(lin_fit(x[:4],c,n,.325)[0][0]),slope=float(sl),b=(bs-bs.mean()).round(5).tolist(),te=te.tolist(),oc=o.tolist(),bt=(b/.172).tolist(),q=q.tolist())
from phys import PRI,geom,lin_fit
if __name__=='__main__':
    from multiprocessing import Pool
    J=[(5,81,76)]+[(d,81,76) for d in(64,73,80,86,280,290)]+[(d,81,104) for d in(244,253,260,266,100)]
    with Pool(6) as p:R=p.map(one,J)
    m=np.array([.0202,.0072,.0062,.0034,.0053,-.0017,-.0028,-.0107,-.0156,-.0115])   # depth.py, SAP light
    for r in R:
        w=np.array(r['b']);z=m-w;z-=z.mean();print('dO %.0f i1 %d i2 %d tilt %.0f | chi2 of times: formula %.0f, simulation %.0f | delay %.1f | impact parameter per year %.4f'%(r['dO'],r['i1'],r['i2'],r['tilt'],r['chi_formula'],r['chi_sim'],r['delay'],r['slope']),'| scatter left %.4f (no change %.4f)'%(z.std(),m.std()),w)
    json.dump([dict(tilt=round(r['tilt'],1),i2=r['i2'],dO=round(r['dO']),chi_sim=round(r['chi_sim'],1),slope=round(r['slope'],5),t=[round(x,1) for x in r['te'][::12]],b=[round(x,5) for x in r['bt'][::12]]) for r in R],open('nbody.json','w'))
