# same test, with 3,000 wrong periods (0.3 to 8 % away) at random phases as the null
import numpy as np,pandas as pd,json,sys,glob

def tmpl(x,D,h,ex):   # mean depth of a trapezoid eclipse (half width D at half light, half crossing h) over an exposure ex
    u=np.linspace(-.5,.5,41)*ex;X=abs(x[:,None]+u[None]);return np.clip((D+h-X)/(2*h),0,1).mean(1)
rng=np.random.default_rng(2)
def run(s,P,T0,D,h,A,N=1500):
    tot=0;w=0;Zn=np.zeros(N);Wn=np.zeros(N)
    dP=(rng.uniform(.003,.08,N)*rng.choice([-1,1],N));ph=rng.random(N)
    for f in sorted(glob.glob(f'tcx/{s}_*.parquet'),key=lambda f:int(f.split('_')[-1][:-8])):
        q=pd.read_parquet(f);sec=int(f.split('_')[-1][:-8]);ex=round(q.dt.iloc[0]*86400);W=max(5,int(2/24/q.dt.iloc[0])|1)
        if ex>1000:W=5 if P<3 else 9
        y=q.f.values-pd.Series(q.f.values).rolling(W,center=True,min_periods=max(2,W//3)).median().values;e=np.maximum(q.e.values,1.4826*np.median(abs(y)));k=abs(y)<6*e;y=y[k];e=e[k];t=q.t.values[k]*86400;w1=1/e**2
        g=np.linspace(0,D+h+ex/2+1,60);tb=tmpl(g,D,h,ex)
        def amp(T0s,Ps):
            x=(t-T0s)/Ps;x=abs(x-np.round(x))*Ps;m=np.interp(x,g,tb,right=0);m=m-(m*w1).sum()/w1.sum();S=(m*m*w1).sum();return -(m*y*w1).sum()/S,S
        a,S=amp(T0*86400,P*3600);n=np.array([amp(T0*86400+r*P*3600,P*3600*(1+d)) for r,d in zip(ph,dP)]);z=n[:,0]*np.sqrt(n[:,1]);print(s,'sector',sec,f'{ex} s','depth %.2f +- %.2f'%(a,S**-.5),'z %.2f'%(a*S**.5),'null sd %.2f max %.2f chance %.4f'%(z.std(),z.max(),(z>=a*S**.5).mean()),'expected %.2f'%A,flush=True)
        c=z.std()**2;tot+=a*S/c;w+=S/c;Zn+=n[:,0]*n[:,1]/c;Wn+=n[:,1]/c
    print(s,'ALL unseen sectors: depth %.2f +- %.2f, z %.2f'%(tot/w,w**-.5,tot/w**.5),'null sd %.2f max %.2f'%((Zn/Wn**.5).std(),(Zn/Wn**.5).max()),flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:
        if s=='1831493390690161536':run(int(s),5.245968,57015.41199,320.,40.,3.);continue
        j=json.load(open(f'ef_{s}.json'));run(int(s),j['P_h'],j['Tm'],j['D'][2],j['h'][2],j['A'][2])
