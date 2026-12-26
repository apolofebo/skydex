"""Three stars under gravity: does a third star on Gaia's 1256-day orbit produce the eclipse times? Controls: same orbit, wrong date of closest approach."""
import numpy as np,json,rebound,sys,itertools
from scipy.optimize import least_squares
from multiprocessing import Pool
from two import data,A26,A13
G=2.959122082855911e-4;AUday=.005775518;T0=1602.2163;M12=1.4;Q=.95
TP=2457936.875-2457000+399.5158662   # Gaia DR4 counts from J2017.5
# P1 tc h=ecosw k=esinw i1 dnode mu | P3 e3 i3 w3 Tp3
GP=[(7,1256.11,21.13),(8,.456,.106),(9,87.32,3.63),(10,264.95,10.17),(11,TP,39.19)]
XS=np.array([1e-3,.002,.002,.02,.1,10,.05,15,.05,3,8,25]);LO=np.array([22.0,1601.5,-.3,-.5,88.0,-400,.02,900,.02,45,-300,-1e5]);HI=np.array([22.4,1603,.3,.5,92.,400,1.5,1700,.85,135,800,1e5])
def sim(p,flip=0,M=M12):
    P1,tc,h,k,i1,dn,mu,P3,e3,i3,w3,tp=p;m1=M/(1+Q);m2=M-m1;m3=mu*M;d=np.pi/180;s=rebound.Simulation();s.G=G;s.t=T0
    e=np.hypot(h,k);w=np.arctan2(k,h);s.add(m=m1);f0=np.pi/2-w;E0=2*np.arctan2((1-e)**.5*np.sin(f0/2),(1+e)**.5*np.cos(f0/2));M0=E0-e*np.sin(E0)+2*np.pi*(T0-tc)/P1
    s.add(m=m2,P=P1,e=e,omega=w,inc=i1*d,Omega=dn*d,M=M0);n=round((T0-tp)/P3);s.add(m=m3,P=P3,e=e3,omega=(w3+180+180*flip)*d,inc=i3*d,Omega=0.,M=2*np.pi*((T0-tp)/P3-n));s.move_to_com();s.integrator='whfast';s.dt=.35;return s
def st(s):
    a,b=s.particles[0],s.particles[1];return np.array([b.x-a.x,b.y-a.y,b.z-a.z]),np.array([b.vx-a.vx,b.vy-a.vy,b.vz-a.vz]),(a.m*a.z+b.m*b.z)/(a.m+b.m)
def conj(s0,t):
    s=s0.copy();s.integrator='ias15'
    for _ in range(7):
        s.integrate(t);r,v,z=st(s);dt=np.clip(-(r[0]*v[0]+r[1]*v[1])/(v[0]**2+v[1]**2),-.6,.6);t=t+dt
        if abs(dt)<1e-5:break
    return s.t+dt-z*AUday,np.hypot(r[0],r[1])*215.03,r[2]   # sky distance in solar radii
def model(p,tq,flip=0):
    o=np.zeros((len(tq),3));
    for sg in(1,-1):
        s=sim(p,flip);s.dt*=sg
        for i in np.argsort(tq)[::sg]:
            if (tq[i]-T0)*sg<(-1 if sg>0 else 1):continue
            if abs(tq[i]-T0)>5:s.integrate(tq[i]-sg*2,exact_finish_time=0);o[i]=conj(s,tq[i])
            else:o[i]=conj(sim(p,flip),tq[i])
    return o
DUR=False
def wob(p):   # Gaia sees the pair swing by 0.422 +- 0.034 AU; a third star that shines needs more mass, so only a too light one is punished
    a=(M12*(1+p[6])*(p[7]/365.25)**2)**(1/3)*p[6]/(1+p[6]);return min(0,(a-.422)/.034)
def res(p,d,flip,gp):
    try:o=model(p,d[:,0],flip)
    except Exception:return np.full(len(d)+len(gp)+4,1e3)
    # shape: main eclipse as deep in 2019 as in 2023 to about 5% -> closest approach nearly constant (0.03 suns); eccentricity kept modest
    return np.r_[(o[:,0]-d[:,0])/np.maximum(d[:,1],.0007),[(p[i]-a)/b for i,a,b in gp],(o[2,1]-o[0,1])/.04,(o[1,1]-o[0,1])/.04,(p[3]+(.24 if DUR else 0))/(.04 if DUR else .2),wob(p)]
def job(a):
    x0,flip,d,gp=a
    try:
        r=least_squares(res,x0,args=(d,flip,gp),x_scale=XS,bounds=(LO,HI),loss='linear',max_nfev=60,diff_step=1e-6);return 2*r.cost,flip,r.x.tolist(),res(r.x,d,flip,gp).tolist()
    except Exception as e:return 1e9,flip,list(x0),[]
def mutual(p):
    d=np.pi/180;return np.degrees(np.arccos(np.cos(p[4]*d)*np.cos(p[9]*d)+np.sin(p[4]*d)*np.sin(p[9]*d)*np.cos(p[5]*d)))
def starts(n,rng,gp):
    J=[]
    for _ in range(n):
        g=[a+b*.7*rng.normal() for i,a,b in gp];J.append(np.clip([22.194+.003*rng.normal(),1602.2163,.055,rng.normal()*.12,90+rng.uniform(-.8,.8),rng.choice([0,180])+rng.normal()*25,rng.uniform(.15,.7)]+g,LO+1e-6,HI-1e-6))
    return J
def run(p,gp,rng,n,a26=A26[:1],sd=(-.2,.2)):
    A=[(x,f,np.array(data(a,A13[0])),gp) for a in a26 for f in(0,1) for x in starts(n,rng,gp)];R=p.map(job,A,chunksize=1);return sorted([(r[0],r[1],r[2],r[3],a[2][4,0]) for r,a in zip(R,A)],key=lambda v:v[0])
if __name__=='__main__':
    DUR=len(sys.argv)>1 and sys.argv[1]=='dur';rng=np.random.default_rng(4);O={}
    with Pool(8) as p:
        R=run(p,GP,rng,30);O['real']=[dict(chi2=r[0],flip=r[1],x=r[2],a26=r[4],mutual=mutual(r[2])) for r in R[:25]]
        for r in R[:10]:x=r[2];print('real chi2 %.1f flip %d'%(r[0],r[1]),'mutual %.0f mu %.3f m3 %.2f esinw %.2f ecosw %.3f dnode %.0f'%(mutual(x),x[6],x[6]*M12,x[3],x[2],x[5]),'P3 %.0f e3 %.2f i3 %.1f w3 %.0f'%tuple(x[7:11]),'pulls',np.round(r[3],1).tolist(),flush=True)
        c=[]
        for k in range(int(sys.argv[2]) if len(sys.argv)>2 else 0):
            f=rng.uniform(.15,.85);g=GP[:4]+[(11,TP+f*1256.11,39.19)];r=run(p,g,rng,14)[0];c.append((f,r[0]));print('fake date shift %.2f chi2 %.1f'%c[-1],flush=True)
        O['fake']=c;json.dump(O,open(f"tri_{'dur' if DUR else 'free'}.json",'w'),indent=1)
