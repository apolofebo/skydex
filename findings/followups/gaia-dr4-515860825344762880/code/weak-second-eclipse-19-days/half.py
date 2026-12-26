"""Is there a weak eclipse at mid-cycle (or any phase)? TESS and ZTF r + g, same fixed eclipse shape, control phases."""
import numpy as np,pandas as pd,json,tess
from multiprocessing import Pool
P,T0=tess.P,tess.T0;sh=lambda u:np.exp(-(u/.273)**2)
def ev(c):
    """matched depth (e/s) of a dip of the known shape at phase c in every sector"""
    tess.T0=T0+c*P;o=[]
    for s in tess.PS:
        a=np.array(tess.one(s)[0])
        for n in (np.unique(a[:,1]) if len(a) else []):
            q=a[(a[:,1]==n)];
            if (abs(q[:,2])<.4).sum()<5:continue
            ph=((c+(q[:,2])/P+.5)%1-.5)*P;q=q[abs(ph)>.7] if abs((c+.5)%1-.5)*P>.8 else q       # keep the main eclipse out
            if (abs(q[:,2])<.4).sum()<5 or (q[:,2]>.6).sum()<4 or (q[:,2]<-.6).sum()<4:continue
            M=np.stack([-sh(q[:,2]),np.ones(len(q)),q[:,2],q[:,2]**2],1);k=np.linalg.lstsq(M,q[:,3],rcond=None)[0];r=q[:,3]-M@k;e=np.sqrt(r.var(ddof=4)*np.linalg.inv(M.T@M)[0,0]);o.append((c,s,k[0],e))
    return o
z=pd.read_csv('ztf.csv');z=z[z.catflags==0].copy();z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')))
def zt(c,b):
    q=z[z.filtercode==b];u=((q.hjd-2457000-T0)/P-c+.5)%1-.5;u=u*P;main=abs(((q.hjd-2457000-T0)/P+.5)%1-.5)*P;w=(abs(u)<2.5)&((main>.7)|(abs((c+.5)%1-.5)*P<.8));q=q[w];u=u[w].values;night=q.hjd.round().values;g=pd.DataFrame(dict(n=night,u=u,f=q.f.values)).groupby('n').median();M=np.stack([-sh(g.u.values),np.ones(len(g))],1);y=g.f.values
    for _ in range(3):k=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@k;s=1.4826*np.median(abs(r));m=abs(r)<4*s;M,y=M[m],y[m]
    k=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@k;return k[0],np.sqrt(r.var(ddof=2)*np.linalg.inv(M.T@M)[0,0])
if __name__=='__main__':
    C=np.r_[0,np.arange(.08,.925,.02)];C=np.r_[C,.5]
    with Pool(6) as p:R=p.map(ev,C)
    T={}
    for c,r in zip(C,R):
        r=np.array(r)
        if len(r):w=1/np.maximum(r[:,3],.4)**2;T[round(c,3)]=((r[:,2]*w).sum()/w.sum(),w.sum()**-.5,len(r))
    m=T[0.0];rows=[]
    for c in sorted(T):
        a,b=zt(c,'zr'),zt(c,'zg');rows.append((c,T[c][0]/m[0],T[c][1]/m[0],T[c][2],*a,*b));print('phase %.2f TESS/main %.3f+-%.3f (%d)  r %.3f+-%.3f  g %.3f+-%.3f'%rows[-1])
    R=np.array(rows);np.savetxt('half.csv',R,'%.4f',',',header='phase,tess_depth_over_main,err,events,r_depth,r_err,g_depth,g_err',comments='');i=abs(R[:,0]-.5).argmin();k=(R[:,0]>.05)&(abs(R[:,0]-.5)>.03);O={}
    for nm,j in(('tess_over_main',1),('ztf_r',4),('ztf_g',6)):O[nm]=dict(at_half=float(R[i,j]),formal=float(R[i,j+1]),control_mean=float(R[k,j].mean()),control_scatter=float(R[k,j].std()),control_max=float(R[k,j].max()),max_phase=float(R[k,0][R[k,j].argmax()]))
    print(json.dumps(O,indent=1));json.dump(O,open('half.json','w'),indent=1)
