"""Recreate the integrations from the archived osculating elements and DE440s state."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import rebound
HERE=Path(__file__).resolve().parent
P=pd.read_csv(HERE/'DE440.csv',float_precision='round_trip')
GM=P.GM.to_numpy()
PLANETS=P.iloc[:,2:].to_numpy()
OB=np.deg2rad(84381.448/3600)
ROT=np.array([[1,0,0],[0,np.cos(OB),np.sin(OB)],[0,-np.sin(OB),np.cos(OB)]])
def ecliptic(v):
    return (v.reshape(-1,3)@ROT.T).reshape(v.shape)
def start(d):
    M,w,O,i=np.deg2rad(d[['M','w','Om','inc']].to_numpy().T)
    a,e=d.a.to_numpy(),d.e.to_numpy()
    M=(M+np.pi)%(2*np.pi)-np.pi
    E=np.where(M>0,np.pi,-np.pi)
    for _ in range(20):
        E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    c,s=np.cos,np.sin
    X=np.column_stack([c(w)*c(O)-s(w)*s(O)*c(i),c(w)*s(O)+s(w)*c(O)*c(i),s(w)*s(i)])
    Y=np.column_stack([-s(w)*c(O)-c(w)*s(O)*c(i),-s(w)*s(O)+c(w)*c(O)*c(i),c(w)*s(i)])
    x=(a*(c(E)-e))[:,None]*X+(a*np.sqrt(1-e*e)*s(E))[:,None]*Y
    v=np.sqrt(GM[0]/a)[:,None]*(-s(E)[:,None]*X+(np.sqrt(1-e*e)*c(E))[:,None]*Y)/(1-e*c(E))[:,None]
    return np.hstack([x,v])+ecliptic(PLANETS[0])
def axis(st):
    return 1/(2/np.linalg.norm(st[:,:3],axis=1)-np.sum(st[:,3:]**2,axis=1)/GM.sum())
def inputs(kind):
    df=pd.read_csv(HERE/'elements.csv',float_precision='round_trip')
    if kind=='screen':
        df=pd.read_csv(HERE/'screen.csv',float_precision='round_trip')
        df['solution']='MPC'
    if kind=='grid':
        df=df[df.name=='2003 SS422'].copy()
    st=start(df)
    a=axis(st)
    orders=np.rint((a/30.07)**1.5).astype(int)
    labels=[n+' '+s for n,s in zip(df.name,df.solution)]
    if kind=='grid':
        off=np.array([-3.,-2.,-1.,-.5,.25,.5,.75,1.5,2.,3.,4.])
        delta=np.array([-3,-1,-.5,-.25,-.125,-.0625,.0625,.125,.25,.5,1,3])
        scale=1+delta/a[0]
        extra=np.c_[scale[:,None]*st[0,:3],st[0,3:]/np.sqrt(scale[:,None])]
        st=np.vstack([st,st[0]+off[:,None]*(st[1]-st[0]),extra])
        orders=np.repeat(16,len(st))
        labels+=['line '+str(k) for k in off]+['shift '+str(k) for k in delta]
    return st,orders,labels
def integrate(st,orders,dt,years,stride):
    sim=rebound.Simulation()
    sim.G=GM[0]
    def add(s,m=0.):
        x,y,z,vx,vy,vz=s
        sim.add(m=m,x=x,y=y,z=z,vx=vx,vy=vy,vz=vz)
    planets=ecliptic(PLANETS)
    add(np.average(planets[:5],weights=GM[:5],axis=0),GM[:5].sum()/GM[0])
    for i in range(5,9):
        add(planets[i],GM[i]/GM[0])
    for s in st:
        add(s)
    sim.N_active=5
    sim.testparticle_type=0
    sim.move_to_com()
    sim.integrator='whfast'
    sim.dt=dt*365.25
    sim.ri_whfast.safe_mode=0
    primary=rebound.Particle(m=GM.sum()/GM[0])
    times=np.arange(0,years+1,stride)*np.sign(dt)
    a=np.zeros((len(times),len(st)))
    phi=a.copy()
    for i,t in enumerate(times):
        if i:
            sim.steps(round(stride/abs(dt)))
            sim.synchronize()
        o=sim.orbits(primary=primary)
        a[i]=[p.a for p in o[4:]]
        phi[i]=[n*p.l-o[3].l-(n-1)*p.pomega for n,p in zip(orders,o[4:])]
    return times,a,np.rad2deg(np.unwrap(phi,axis=0))
def run(kind,dt,years,stride,dest):
    st,orders,labels=inputs(kind)
    times,a,phi=integrate(st,orders,dt,years,stride)
    path=Path(dest)
    path.mkdir(exist_ok=True,parents=True)
    name=f'{kind}_{dt}_{years}'
    np.savez_compressed(path/(name+'.npz'),times=times,a=a,phi=phi,labels=labels,orders=orders)
    summary=[]
    for j,(label,n) in enumerate(zip(labels,orders)):
        p=phi[:,j]
        span=np.maximum.accumulate(p)-np.minimum.accumulate(p)
        crossing=np.flatnonzero(span>=360)
        summary.append(dict(label=label,N=n,dt=dt,years=years,sample=stride,a0=a[0,j],span=span[-1],
                        min_deg=p.min()%360,max_deg=p.max()%360,first_full_turn_yr=times[crossing[0]] if len(crossing) else '',
                        max_sample_step=np.max(abs(np.diff(p))),delta_a=np.ptp(a[:,j])))
    out=pd.DataFrame(summary)
    out.to_csv(path/(name+'.csv'),index=False,float_format='%.9f')
    print(out[['label','N','dt','span','first_full_turn_yr']].round(1).to_string(index=False),flush=True)
if __name__=='__main__':
    run(sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5])
