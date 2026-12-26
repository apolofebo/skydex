"""TIC 138825562 in TESS: transit depth, second eclipse with control phases and injections, five sectors. After get.py."""
import numpy as np,json
P,T0=2.8513392,2459174.4639-2457000;O={};SEC=(5,32,98,109,110);D={}
for s in SEC:
    z=np.load(f's{s}.npz');t,bg=z['t'],z['bg'];k=bg<np.quantile(bg,.9);seg=np.cumsum(np.r_[0,np.diff(t)>.3])
    D[s]={a:(t[k&np.isfinite(z[a])],z[a][k&np.isfinite(z[a])]/np.nanmedian(z[a][k])) for a in('psf','ap1_0','ap1_6')}
T14=2.21/24
def dep(ph,key='ap1_6',hw=.33,inj=0.,each=False):
    """box depth per orbit against a local parabola; +/-0.33 d windows; other transits masked"""
    out=[]
    for s in SEC:
        t,f=D[s][key];dt=np.median(np.diff(t))
        for E in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
            tc=T0+(E+ph)*P;x=t-tc;w=(abs(x)<hw);x=x[w];y=f[w]
            tr=abs(((t[w]-T0)/P+.5)%1-.5)*P<T14/2+.01
            if abs((ph+.5)%1-.5)>.02:x,y=x[~tr],y[~tr]
            i=abs(x)<.4*T14;o=abs(x)>T14/2+.01;n=.6*(hw-T14/2)/dt
            if i.sum()<.6*.8*T14/dt or min((o&(x<0)).sum(),(o&(x>0)).sum())<n:continue
            y=y*(1-inj*(abs(x)<T14/2));A=np.c_[np.ones(len(x)),x,x*x,-i.astype(float)];u=i|o;A,yy=A[u],y[u];g=np.ones(u.sum(),bool)
            for _ in range(3):p=np.linalg.lstsq(A[g],yy[g],rcond=None)[0];r=yy-A@p;g=abs(r)<4*1.4826*np.median(abs(r[g]))
            sd=np.std(r[g])*np.linalg.inv(A[g].T@A[g])[3,3]**.5;out.append((s,E,1e3*p[3]/p[0],1e3*sd))
    a=np.array(out);
    if each:return a
    j=1.;w=1/(a[:,3]**2+j);m=(a[:,2]*w).sum()/w.sum();k=abs(a[:,2]-m)<4*np.sqrt(a[:,3]**2+j);w=w[k];a=a[k];m=(a[:,2]*w).sum()/w.sum();return m,np.sqrt((w**2*(a[:,2]-m)**2).sum())/w.sum(),len(a)
for key in('ap1_6','psf','ap1_0'):
    a,b=dep(0.,key),dep(.5,key);G=np.array([p for p in np.arange(.08,.925,.02) if abs(p-.5)>.045]);C=np.array([dep(p,key)[0] for p in G]);i=dep(.5,key,inj=.0015)[0]-b[0]
    O[key]=dict(transit=a,second=b,controls_scatter=float(C.std()),controls_mean=float(C.mean()),controls_max=float(C.max()),controls_min=float(C.min()),n_controls=len(G),recovered_1p5=float(i));print(key,{k:np.round(v,3) for k,v in O[key].items()})
    if key=='ap1_6':np.savetxt('second_eclipse.csv',np.c_[np.r_[G,.5],np.r_[C,b[0]]],'%.4f',',',header='phase,depth_ppt',comments='')
a=dep(.5,each=True);O['second_by_sector']={int(s):float((a[a[:,0]==s,2]/a[a[:,0]==s,3]**2).sum()/(1/a[a[:,0]==s,3]**2).sum()) for s in SEC};print(O['second_by_sector'])
B=lambda T,l:1/np.expm1(1.4388e7/l/T)/l**5
lam=np.arange(600,1001,10.)
for T in(2400,2600,2800,3000):O[f'expected_star_{T}K']=float(1e3*.156**2*(B(T,lam)*lam).sum()/(B(5200,lam)*lam).sum());print(T,O[f'expected_star_{T}K'])
json.dump(O,open('tess.json','w'),indent=1,default=float)
