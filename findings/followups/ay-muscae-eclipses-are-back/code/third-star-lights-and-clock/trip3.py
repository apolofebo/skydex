"""Which third star can swing the orbit once per ~138 years? Draw swings from the depth history (mc_1.npy), solve for the mass at each outer period, then integrate three stars under gravity through the TESS weeks of 2026 and compare with the eclipse times."""
import numpy as np,rebound,json,pandas as pd
from multiprocessing import Pool
G=2.959122082855911e-4;AUd=.005775518;P1=3.205606;R=np.pi/180
q=pd.read_csv('../../../../code/ay-muscae-eclipses-are-back/tess_eclipses.csv',comment='#');q=q[(q.sector>=99)&(q.photometry=='own, 1.5 px')&(q.mid_err<.001)];TE=q.mid_mjd_bjdtdb.values;EE=np.hypot(q.mid_err.values,1.5e-4);N=q.cycle.values;S=q.eclipse.values==2
W=1/EE;A0=np.c_[np.ones(len(N)),N,S];Q0,_=np.linalg.qr(A0*W[:,None])
def chi(y):z=y*W;z=z-Q0@(Q0.T@z);return z@z
sma=lambda m,p:(G*m*p*p/4/np.pi**2)**(1/3)
def geo(al,m3,p2,e2,m12=5.,q1=.9):
    ma,mb=m12/(1+q1),m12*q1/(1+q1);g1=ma*mb/m12*np.sqrt(G*m12*sma(m12,P1));M=m12+m3;g2=m12*m3/M*np.sqrt(G*M*sma(M,p2)*(1-e2*e2));sb=g1/g2*np.sin(al);im=al+np.arcsin(np.clip(sb,-1,1));gt=g1*np.cos(al)+g2*np.cos(np.arcsin(np.clip(sb,-1,1)))
    om=.75*2*np.pi*P1/p2**2*(m3/M)*(1-e2*e2)**-1.5*np.cos(im)*gt/g2;return om,im,np.arcsin(np.clip(sb,-1,1)),ma,mb
def ev(a):
    i,p2,e2,w2,M2,k=a;ct,ca,lg,ph,L,_=F[k];al=np.arccos(abs(ca));th=np.arccos(ct*np.sign(ca));cyc=np.exp(lg)*365.25;want=2*np.pi/cyc
    ms=np.linspace(.1,12,240);om=np.array([geo(al,m,p2,e2)[0] for m in ms])
    j=np.where((om[:-1]-want)*(om[1:]-want)<0)[0]
    if not len(j):return None
    m3=ms[j[0]]+(ms[1]-ms[0])*(want-om[j[0]])/(om[j[0]+1]-om[j[0]]);_,im,be,ma,mb=geo(al,m3,p2,e2)
    J=np.array([np.sin(th),0,np.cos(th)]);ex=np.array([-np.cos(th),0,np.sin(th)]);ey=np.cross(J,ex);sg=1   # ex: towards the line of sight, so cos i = ct*ca + st*sa*cos(ph)
    u=np.cos(ph)*ex+np.sin(ph)*ey;g1=np.cos(al)*J+np.sin(al)*u;g2=np.cos(be)*J-np.sin(be)*u
    def orb(g):i=np.arccos(np.clip(g[2],-1,1));return dict(inc=i,Omega=np.arctan2(g[0],-g[1]))
    s=rebound.Simulation();s.G=G;s.add(m=ma);s.add(m=mb,P=P1,e=0,f=1.,**orb(g1));s.add(m=m3,P=p2,e=e2,omega=w2,M=M2,**orb(g2));s.move_to_com();s.integrator='ias15';b=s.particles
    f=lambda:-((b[1].x-b[0].x)*(b[1].vx-b[0].vx)+(b[1].y-b[0].y)*(b[1].vy-b[0].vy))/((b[1].vx-b[0].vx)**2+(b[1].vy-b[0].vy)**2)
    s.integrate(-30.);t=min((((b[1].x-b[0].x)**2+(b[1].y-b[0].y)**2,s.t) for x in np.linspace(-30,-28.35,60) if s.integrate(x) is None))[1];o={}
    h0=None
    for n in range(-2,36):
        for _ in range(6):
            s.integrate(t);h=np.clip(f(),-.3,.3);t+=h
            if abs(h)<1e-6:break
        z=(b[0].z*ma+b[1].z*mb)/(ma+mb);o[n]=(t-z*AUd,b[1].z>b[0].z);t+=P1/2
        H=np.cross(np.array([b[1].x-b[0].x,b[1].y-b[0].y,b[1].z-b[0].z]),np.array([b[1].vx-b[0].vx,b[1].vy-b[0].vy,b[1].vz-b[0].vz]));c=H[2]/np.linalg.norm(H)
        if h0 is None:h0=(t,c)
    rate=(np.degrees(np.arccos(c))-np.degrees(np.arccos(h0[1])))/(t-h0[0])*365.25
    y=np.array([o[2*n+s2][0]-(2*n+s2)*P1/2 for n,s2 in zip(N.astype(int),S.astype(int)) ]) if N.min()*2>=-2 else None
    M=ma+mb+m3;a2=sma(M,p2);inc2=np.arccos(g2[2]);K3=2*np.pi*a2*(ma+mb)/M*np.sin(inc2)/p2/np.sqrt(1-e2*e2)*1731.46
    D=(TE-61050.0728-P1*(N+S/2));return [p2,e2,m3,np.degrees(im),L,chi(D-(y-y[0])),chi(y-y[0]),rate,a2,m3/M,K3,np.degrees(inc2),np.exp(lg)]
F=np.load('mc_1.npy');base=None
if __name__=='__main__':
    print('straight line chi2 %.1f for %d eclipses'%(chi(TE-61050.0728-P1*(N+S/2)),len(N)));g=np.random.default_rng(0);n=12000
    e=np.where(g.random(n)<.3,0,g.uniform(0,.6,n));A=list(zip(range(n),np.exp(g.uniform(np.log(25),np.log(1500),n)),e,g.uniform(0,2*np.pi,n),g.uniform(0,2*np.pi,n),g.integers(0,len(F),n)))
    with Pool(10) as p:Z=[z for z in p.imap_unordered(ev,A,chunksize=20) if z]
    Z=np.array(Z);np.save('trip3.npy',Z);print(len(Z),'draws with a possible mass')
    for a,b in zip([25,40,60,80,100,130,170,220,300,400,600],[40,60,80,100,130,170,220,300,400,600,1500]):
        m=(Z[:,0]>=a)&(Z[:,0]<b)
        if m.sum()<5:print(a,b,m.sum());continue
        z=Z[m];ok=z[:,5]<36;print('P2 %d-%d n %d mass %.1f-%.1f tilt %.0f-%.0f | times ok %.2f | typical bend chi2 %.0f | ok and mass 1-6: %.2f'%(a,b,m.sum(),*np.percentile(z[:,2],[10,90]),*np.percentile(z[:,3],[10,90]),ok.mean(),np.median(z[:,6]),(ok&(z[:,2]>1)&(z[:,2]<6)).mean()))
