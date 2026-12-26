"""Three stars under gravity: do the 63 TESS eclipse times and the changing tilt follow from a third star on Gaia's 340-day orbit?"""
import numpy as np,pandas as pd,json,rebound,sys
from scipy.optimize import least_squares
from multiprocessing import Pool
G=2.959122082855911e-4;AUday=.005775518;T0=2600.
ev=pd.read_csv('events.csv').sort_values('btjd');J=json.load(open('tilt.json'));te=ev.btjd.values;se=ev.second.values;ee=np.hypot(ev.terr.values,.0003);tt=np.array(J['t']);ti=np.array(J['tilt']);ei=np.hypot(J['tilt_err'],.04);oi=np.argsort(tt)
TC=np.array(J['cov']);DT=np.diag(np.r_[np.ones(7),-180/np.pi/np.sin(np.radians(ti))]);TC=DT@TC@DT;CT=TC[7:,7:]+np.eye(15)*.04**2;LT=np.linalg.inv(np.linalg.cholesky(CT))   # tilts in degrees with their shared errors (the size ratio moves all of them together)
TP=2457936.875-2457000-9.16722  # Gaia DR4 periastron time, BTJD (counted from J2017.5, the DR4 reference epoch)
# parameters: P1,phase time,ecosw1,esinw1,tilt1,node1-node3 | mu=m3/(m1+m2), P3,e3,i3,w3(photocentre),Tp3 | q
NM=['P1','tc','ecw1','esw1','i1','dnode','mu','P3','e3','i3','w3','Tp3'];M12=5.;Q=.95
GP=[(7,340.408,2.146),(8,.442,.147),(9,74.96,5.81),(10,354.3,15.4),(11,TP,12.98)]
def sim(p,flip=0,M=M12,exact=False):
    P1,tc,h,k,i1,dn,mu,P3,e3,i3,w3,tp=p;m1=M/(1+Q);m2=M-m1;m3=mu*M;d=np.pi/180;s=rebound.Simulation();s.G=G;s.t=T0;s.integrator='ias15'
    e=np.hypot(h,k);w=np.arctan2(k,h);s.add(m=m1)   # star 2 in front of star 1 (hidden) at tc: star 2 relative to star 1 towards observer (+z) at w+f=90 deg
    f0=np.pi/2-w;E0=2*np.arctan2((1-e)**.5*np.sin(f0/2),(1+e)**.5*np.cos(f0/2));M0=E0-e*np.sin(E0)+2*np.pi*(T0-tc)/P1;s.add(m=m2,P=P1,e=e,omega=w,inc=i1*d,Omega=dn*d,M=M0)
    n=round((T0-tp)/P3);s.add(m=m3,P=P3,e=min(max(e3,0),.95),omega=(w3+180+180*flip)*d,inc=i3*d,Omega=0.,M=2*np.pi*((T0-tp)/P3-n));s.move_to_com()
    if not exact:s.integrator='whfast';s.dt=.12
    return s
def state(s):
    a,b,c=s.particles[0],s.particles[1],s.particles[2];r=np.array([b.x-a.x,b.y-a.y,b.z-a.z]);v=np.array([b.vx-a.vx,b.vy-a.vy,b.vz-a.vz]);z=(a.m*a.z+b.m*b.z)/(a.m+b.m);return r,v,z
def step(r,v,GM,h):
    a=lambda x:-GM*x/(x[0]*x[0]+x[1]*x[1]+x[2]*x[2])**1.5
    k1=a(r);r2=r+h/2*v;v2=v+h/2*k1;k2=a(r2);r3=r+h/2*v2;v3=v+h/2*k2;k3=a(r3);r4=r+h*v3;v4=v+h*k3;k4=a(r4);return r+h/6*(v+2*v2+2*v3+v4),v+h/6*(k1+2*k2+2*k3+k4)
def conj_fast(s,t):
    s.integrate(t,exact_finish_time=0);r,v,z=state(s);T=s.t;GM=G*(s.particles[0].m+s.particles[1].m);p=s.particles;vz=(p[0].m*p[0].vz+p[1].m*p[1].vz)/(p[0].m+p[1].m);r,v=step(r,v,GM,t-T);T0_=T;T=t
    for _ in range(4):
        dt=np.clip(-(r[0]*v[0]+r[1]*v[1])/(v[0]**2+v[1]**2),-.15,.15);r,v=step(r,v,GM,dt);T+=dt
        if abs(dt)<1e-6:break
    return T-(z+vz*(T-T0_))*AUday,np.hypot(r[0],r[1]),r[2]
def conj(s,t):   # time of smallest sky separation near t, with light travel time
    s.integrate(t)
    for _ in range(4):
        r,v,z=state(s);dt=-(r[0]*v[0]+r[1]*v[1])/(v[0]**2+v[1]**2);dt=np.clip(dt,-.4,.4);s.integrate(s.t+dt)
        if abs(dt)<1e-6:break
    r,v,z=state(s);return s.t-z*AUday,np.hypot(r[0],r[1]),r[2],np.degrees(np.arccos(np.clip(np.cross(r,v)[2]/np.linalg.norm(np.cross(r,v)),-1,1)))
def model(p,flip=0,tq=te,ts=tt,exact=False,M=M12):
    out=np.zeros(len(tq));inc=np.zeros(len(ts));al=sorted([(t,0,i) for i,t in enumerate(tq)]+[(t,1,i) for i,t in enumerate(ts)])
    for sg in(1,-1):
        s=sim(p,flip,M,exact);s.dt=abs(s.dt)*sg
        for t,k,i in (al if sg>0 else al[::-1]):
            if (t-T0)*sg<0 or (t==T0 and sg<0):continue
            if k==0:out[i]=(conj if exact else conj_fast)(s,t)[0]
            else:s.integrate(t,exact_finish_time=int(exact));r,v,_=state(s);h=np.cross(r,v);inc[i]=np.degrees(np.arccos(h[2]/np.linalg.norm(h)))
    return out,inc
def res(p,flip=0,gaia=True,gp=GP):
    try:o,inc=model(p,flip)
    except Exception:return np.full(len(te)+len(tt)+1+(5 if gaia else 0),1e3)
    x=np.minimum(inc,180-inc);r=np.r_[(o-te)/ee,LT@(x-ti),(p[3]+.1024)/.008]
    return np.r_[r,[(p[i]-a)/b for i,a,b in gp]] if gaia else r
XS=np.array([1e-4,.001,.001,.005,.05,3,.02,1,.05,3,8,5]);LO=np.array([4.9,-9e9,-.6,-.6,60,-800,.0,100,0,0,-800,-9e9]);HI=np.array([5.05,9e9,0,.6,120,800,3,900,.9,180,800,9e9])
def fit(p,flip,gaia=True,gp=GP,nf=120,loss='soft_l1'):
    r=least_squares(res,p,args=(flip,gaia,gp),x_scale=XS,bounds=(LO,HI),loss=loss,f_scale=3,max_nfev=nf,diff_step=1e-6);return 2*r.cost,r.x,r
def job(a):
    p,flip,nf=a;c,x,_=fit(np.array(p),flip,nf=nf);return c,flip,x.tolist()
def mutual(p,flip=0):
    d=np.pi/180;return np.degrees(np.arccos(np.cos(p[4]*d)*np.cos(p[9]*d)+np.sin(p[4]*d)*np.sin(p[9]*d)*np.cos(p[5]*d)))
