"""Three stars under gravity with Gaia's outer orbit. For each angle between the orbits and both directions: eclipse times at the three TESS visits and the speed at which the pair's orbit tips."""
import numpy as np,rebound,json,sys
from multiprocessing import Pool
from vel import P3,E3,T3,A3,PLX
G=2.959122082855911e-4;AUd=.005775518;P=4.526148;MA,MB=1.95,1.29;R=np.pi/180
m3=.8
for _ in range(100):m3=A3/PLX*(MA+MB+m3)**(2/3)/(P3/365.25)**(2/3)
def ev(a):
    """i1 tilt of the pair, node: turn of the pair's orbit on the sky, sg +1 = direction chosen by the velocities"""
    i1,node,sg,M=a[:4];s0=rebound.Simulation();s0.G=G;s0.add(m=MA);s0.add(m=MB,P=P,e=.003,omega=1.,inc=i1*R,Omega=node*R,M=M)
    # z points to us; Gaia's angle is that of the pair (receding part positive), so the third star has the same angle when sg=+1
    s0.add(m=m3,P=P3,e=E3,omega=(206.061+(0 if sg>0 else 180))*R,inc=97.6176*R,Omega=0.,M=2*np.pi*(-T3/P3));s0.move_to_com();X=[]
    g=lambda p:-((p[1].x-p[0].x)*(p[1].vx-p[0].vx)+(p[1].y-p[0].y)*(p[1].vy-p[0].vy))/((p[1].vx-p[0].vx)**2+(p[1].vy-p[0].vy)**2)
    I=[]
    for d in(1,-1):
        s=s0.copy();s.integrator='whfast';s.dt=.03*d;q=s.particles;b=[]
        for k in range(61):
            s.integrate(d*k*P/60);b.append(((q[1].x-q[0].x)**2+(q[1].y-q[0].y)**2+(9 if q[1].z<q[0].z else 0),s.t))
        t=min(b)[1];s=s0.copy();s.integrator='ias15';q=s.particles;n=0
        while abs(t)<3600:
            for _ in range(5):
                s.integrate(t);h=np.clip(g(q),-.3,.3);t+=h
                if abs(h)<1e-5:break
            z=(q[0].z*MA+q[1].z*MB)/(MA+MB);X.append(t-z*AUd)
            if n%20==0:
                r=np.array([q[1].x-q[0].x,q[1].y-q[0].y,q[1].z-q[0].z]);v=np.array([q[1].vx-q[0].vx,q[1].vy-q[0].vy,q[1].vz-q[0].vz]);h=np.cross(r,v);I.append((t,np.degrees(np.arccos(h[2]/np.linalg.norm(h)))))
            t+=d*P;n+=1
    T=np.array(sorted(X));T=T[np.r_[True,np.diff(T)>P/2]];k=np.arange(len(T));o=(T-np.polyval(np.polyfit(k-k.mean(),T,2),k-k.mean()))*1440;w=np.array([1697,2433,2783])+56999.5-57936.375;sh=[float(o[abs(T-x)<14].mean()) for x in w];I=np.array(sorted(I));m=(I[:,0]>0)&(I[:,0]<2920);r=np.polyfit(I[m,0]/365.25,I[m,1],1)
    ci=lambda i,w:np.array([np.sin(i*R)*np.sin(w*R),-np.sin(i*R)*np.cos(w*R),np.cos(i*R)]);mut=np.degrees(np.arccos(ci(i1,node)@ci(97.6176,0)));return list(a)+[mut]+sh+[float(r[0]),float(np.polyval(r,0)),float(np.std(o))]
def chi(sh,obs=np.array([0.2,.1,-.25]),er=np.array([.9,.35,.45])):
    k=np.array([0,163,240.]);C=np.diag(er**2)+1e4+(3e-6*1440)**2*np.outer(k,k);d=np.array(sh)-obs;return float(d@np.linalg.solve(C,d))-0
if __name__=='__main__':
    print('dark third star %.2f suns'%m3)
    if len(sys.argv)>1:
        for sg in(1,-1):print(sg,np.round(ev((97.5,0,sg,1.)),2))
        sys.exit()
    A=[(i1,n,sg,1.) for sg in(1,-1) for i1 in(82.4,97.6) for n in range(-180,180,6)]
    with Pool(10) as p:Q=p.map(ev,A,chunksize=2)
    json.dump(Q,open('trip.json','w'));Q=np.array(Q);c=np.array([chi(q[5:8]) for q in Q]);fade=np.where(Q[:,0]<90,-1,1)*Q[:,8]   # positive = tipping away from us, eclipses fade
    for sg in(1,-1):
        for i1 in(82.4,97.6):
            m=(Q[:,2]==sg)&(Q[:,0]==i1);print('direction',sg,'pair tilt',i1,'best chi2 of times %.1f'%c[m].min());[print('   node %4d mutual %.0f shifts %s chi2 %.1f fading speed %.3f deg/yr'%(q[1],q[4],q[5:8].round(1),x,f)) for q,x,f in zip(Q[m],c[m],fade[m]) if x<6][:0]
            ok=m&(c<6);print('   allowed by times: mutual angles',sorted(set(Q[ok,4].round().astype(int))),'| also fading at 0.05 to 0.2 deg/yr:',[(int(q[1]),int(round(q[4])),round(f,2)) for q,f in zip(Q[ok],fade[ok]) if .05<f<.2])
