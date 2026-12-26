"""How steady is the clock? Period from the nights of all seasons, phase of the fades by season, and Gaia on the same clock."""
import numpy as np,pandas as pd,json
from per import load,nightly,power
def ph(t,r,P):
    a=np.exp(2j*np.pi*t/P);A=np.c_[a.real,a.imag,np.ones(len(t))];q=np.linalg.lstsq(A,r,rcond=None)[0];return np.angle(q[0]+1j*q[1])/2/np.pi%1,np.hypot(q[0],q[1])
if __name__=='__main__':
    d=load();n=nightly(d)
    g=pd.read_csv('gaia_epoch.csv');g['t']=g.g_obs_time+2455197.5-2457000;g['r']=(g.g_mag.rank()-.5)/len(g)-.5
    F=np.arange(1/1.60,1/1.586,2e-6);p=power(n.t.values,n.r.values,F,2);b=F[p.argmax()];rng=np.random.default_rng(2);B=[]
    for _ in range(60):
        i=rng.integers(0,len(n),len(n));B.append(F[::2][power(n.t.values[i],n.r.values[i],F[::2],2).argmax()])
    P=1/b;print('ZTF period %.5f +- %.5f'%(P,np.std(1/np.array(B))))
    pg=power(g.t.values,g.r.values,np.arange(.02,2,2e-5),1);FG=np.arange(.02,2,2e-5);i=pg.argsort()[::-1][:1];print('Gaia alone: best',1/FG[i],pg[i],'at ZTF period',power(g.t.values,g.r.values,np.array([b]),1))
    def boot(t,r,P):
        q,a=ph(t,r,P);z=[]
        for _ in range(300):
            i=rng.integers(0,len(t),len(t));z.append((ph(t[i],r[i],P)[0]-q+.5)%1-.5)
        return q,np.std(z),a
    q0=ph(n.t.values,n.r.values,P)[0];O=[]
    for s,x in list(n.groupby('s'))+[('gaia',g)]:
        q,e,a=boot(x.t.values,x.r.values,P);O.append([str(s),float(x.t.mean()),float((q-q0+.5)%1-.5),float(e),float(a),len(x)]);print(O[-1][0],'t %.0f'%O[-1][1],'phase shift of faintest point %.3f +- %.3f'%(O[-1][2],e),'strength %.2f'%a,len(x))
    f=((n.t-q0*P)/P+.5)%1-.5
    print('share of nights >0.5 mag faint by phase from the faintest point',[(round(c,2),round(float((n.y[(f>c-.05)&(f<c+.05)]>.5).mean()),2),round(float(n.y[(f>c-.05)&(f<c+.05)].median()),2)) for c in np.arange(-.45,.5,.1)])
    json.dump(dict(P=P,eP=float(np.std(1/np.array(B))),t0=q0*P,rows=O),open('clock.json','w'))
    # colour of the fades
    r=n[n.filtercode=='zr'].set_index('night');k=n[n.filtercode=='zg'].set_index('night');m=r.join(k,lsuffix='r',rsuffix='g',how='inner');dt=abs(m.tr-m.tg);m=m[dt<.03];print('same-night pairs',len(m))
    for lo,hi in((.2,.6),(.6,1.2),(1.2,3)):
        x=m[(m.yr>lo)&(m.yr<hi)];print('  r fade',lo,hi,len(x),'g/r fade',round(float(np.median(x.yg/x.yr)),2),'+-',round(1.25*float(np.std(x.yg/x.yr))/len(x)**.5,2))
    x=g.dropna(subset=['bp_mag','rp_mag']);z={c:np.percentile(x[c],20) for c in('g_mag','bp_mag','rp_mag')};f=x.rp_mag-z['rp_mag']>.4;print('Gaia BP/RP fade',((x.bp_mag-z['bp_mag'])/(x.rp_mag-z['rp_mag']))[f].round(2).tolist())
