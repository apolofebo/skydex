"""TESS test of the two periods. Each pixel: 30-minute bins, slow trend removed, the common signals of far pixels removed. Then the light inside a radius of 1.5 pixels is added up. Sector 40 is left out: its central pixel is almost always empty there.
Controls: the same measurement at other positions, and artificial waves put into the pixels."""
import numpy as np,json,sys
from scipy.ndimage import median_filter
from audit import power,peaks
from tess import get
F1,F2=1/.1412227,1/.1645207;SEC=(14,41,54,55,74,75,81);yy,xx=np.mgrid[:15,:15];O={}
gau=lambda x,y,s=.75:np.exp(-((xx-x)**2+(yy-y)**2)/2/s/s)/(2*np.pi*s*s)
D={}
for s in SEC:
    t,F,x,y=get(s);b=np.percentile(F,20,axis=(1,2));ok=(abs(F[:,7,7])>1e-6)&(b<np.quantile(b,.85));t,F=t[ok],F[ok].astype(float)
    n=np.floor(t*48);_,i=np.unique(n,return_inverse=True);c=np.bincount(i);t=np.bincount(i,t)/c;P=np.zeros((len(c),225));np.add.at(P,i,F.reshape(len(F),-1));P/=c[:,None]
    seg=np.cumsum(np.r_[0,np.diff(t)>.2]);k=np.zeros(len(t),bool)
    for u in np.unique(seg):
        w=np.where(seg==u)[0]
        if len(w)>60:P[w]-=median_filter(P[w],(25,1),mode='nearest');k[w[3:-3]]=True
    t,P=t[k],P[k];sc=1.4826*np.median(abs(P),0)+1e-9;q=np.max(abs(P)/sc,1)<12;t,P=t[q],P[q];D[s]=(t,P,x,y)
def series(s,dx=0,dy=0,inj=None,npc=4,r=1.5):
    t,P,x,y=D[s];x,y=x+dx,y+dy;rr=np.hypot(xx-x,yy-y).ravel();far=rr>3.5
    if inj:P=P+inj[0]*np.cos(2*np.pi*(inj[1]*t+inj[2]))[:,None]*gau(x,y).ravel()
    if npc:Z=P[:,far]/P[:,far].std(0);U=np.linalg.svd(Z-Z.mean(0),full_matrices=False)[0][:,:npc];P=P-U@(U.T@P)
    f=P[:,rr<r].sum(1);sd=1.4826*np.median(abs(f-np.median(f)));g=abs(f-np.median(f))<4*sd;return t[g],f[g],sd
def allp(F,**k):
    X=[series(s,**k) for s in SEC];t=np.concatenate([a[0] for a in X]);f=np.concatenate([a[1] for a in X]);e=np.concatenate([np.full(len(a[0]),a[2]) for a in X]);g=np.concatenate([np.full(len(a[0]),i) for i,a in enumerate(X)]);return power(t,f,e,F,g)[0],(t,f,e,g)
def wave(x,y,e,g,f0):
    """best sine at frequency f0 with one offset per group: coefficients (cos, sin) and covariance"""
    w=1/e**2;U=np.unique(g);A=np.c_[np.cos(2*np.pi*f0*x),np.sin(2*np.pi*f0*x),np.array([(g==u) for u in U],float).T];C=np.linalg.inv((A.T*w)@A);b=C@((A.T*w)@y);return b[:2],C[:2,:2],y-A@b
if __name__=='__main__':
    import pandas as pd
    nb=lambda p,f0,F:float(p[abs(F-f0)<.002].max());rng=np.random.default_rng(4);F=np.arange(3,16,2e-4);p,(t,f,e,g)=allp(F);O.update(n=len(t),peaks=peaks(F,p,6,.02),aliases={k:nb(p,F1+k*1.0027379,F) for k in range(-4,5)});print(O)
    O['variants']={f'{n} common signals, radius {r}':(lambda q:[nb(q,F1,F),nb(q,F2,F),F[q.argmax()]])(allp(F,npc=n,r=r)[0]) for n in(0,2,4,8) for r in(1.1,1.5,2.0)};[print(k,np.round(v,3)) for k,v in O['variants'].items()]
    O['per_sector']={s:[float(power(*(lambda a:(a[0],a[1],np.full(len(a[0]),a[2])))(series(s)),np.array([f0]))[0][0]) for f0 in(F1,F2)] for s in SEC};print(O['per_sector'])
    m=np.arange(-.002,.002,2e-4);Fs=np.r_[F1+m,F2+m];n=len(m);R=[]
    for dx in(-4,-2.5,0,2.5,4):
        for dy in(-4,-2.5,0,2.5,4):q=allp(Fs,dx=dx,dy=dy)[0];R.append((dx,dy,q[:n].max(),q[n:].max()))
    O['positions']=np.round(R,1).tolist();print(np.round([r[2] for r in R],0).reshape(5,5))
    # ZTF: refined clock, and does TESS follow it?
    z=pd.read_csv('ztf.csv');z=z[(z.catflags==0)&(z.magerr<.2)];z=z[abs(z.mag-z.groupby('oid').mag.transform('median'))<.6];r=z[z.filtercode=='zr'];x,y,er,gr=r.hjd.values-2457000,r.mag.values,np.hypot(r.magerr,.02).values,r.oid.values
    G=np.arange(F1-.0015,F1+.0015,2e-6);pp=power(x,y,er,G,gr)[0];fz=G[pp.argmax()];h=pp>pp.max()-1.7;O['ztf_freq']=fz;O['ztf_freq_err']=float(np.ptp(G[h])/2);T=p[(abs(F-fz)<.003)];FF=np.arange(fz-.002,fz+.002,1e-5);pt=allp(FF)[0];O['tess_freq']=float(FF[pt.argmax()]);O['tess_freq_err']=float(np.ptp(FF[pt>pt.max()-1])/2);print('ZTF freq',fz,O['ztf_freq_err'],'TESS',O['tess_freq'],O['tess_freq_err'])
    bz,cz,rz=wave(x,y,er,gr,fz);bt,ct,_=wave(t,f,e,g,fz);ph=lambda b:np.degrees(np.arctan2(b[1],b[0]))%360;dz=(ph(-bz)-ph(bt)+180)%360-180;O['phase_diff_deg']=float(dz);O['phase_err_tess']=float(np.degrees(np.sqrt(np.trace(ct)/2)/np.hypot(*bt)));O['tess_amp']=float(np.hypot(*bt));O['tess_amp_err']=float(np.sqrt(np.trace(ct)/2));O['ztf_r_amp_mag']=float(np.hypot(*bz));print('TESS minus ZTF phase',dz,'+/-',O['phase_err_tess'],'amp',O['tess_amp'],O['tess_amp_err'],'ztf amp',O['ztf_r_amp_mag'])
    # a wave of the same height at P2 instead of P1
    I=[]
    for j in range(40):
        u=rng.uniform();base=(-O['tess_amp'],fz,-ph(bt)/360);q=None
        S=[]
        for s in SEC:
            a=D[s];D[s]=(a[0],a[1]-(O['tess_amp']/.62*np.cos(2*np.pi*fz*a[0]-np.radians(ph(bt))))[:,None]*gau(a[2],a[3]).ravel(),a[2],a[3]);S.append(a)
        q=allp(Fs,inj=(O['tess_amp']/.62,F2,u))[0]
        for s,a in zip(SEC,S):D[s]=a
        I.append((q[:n].max(),q[n:].max()))
    I=np.array(I);O['if_P2_true']=dict(P1_power=I[:,0].tolist(),P2_power=I[:,1].tolist());real=[nb(p,F1,F),nb(p,F2,F)];print('real P1-P2',real[0]-real[1],'if P2 true: P1-P2 max',(I[:,0]-I[:,1]).max(),'mean P2 power',I[:,1].mean())
    # ZTF alone: data made with each period, noise = shuffled residuals (r band, six harmonics not needed)
    d=[]
    for f0 in(F1,F2):
        G0=f0+np.arange(-1.5e-3,1.5e-3,2e-5);fb=G0[power(x,y,er,G0,gr)[0].argmax()];b,_,res=wave(x,y,er,gr,fb);mod=np.cos(2*np.pi*fb*x)*b[0]+np.sin(2*np.pi*fb*x)*b[1];w=[]
        for j in range(200):
            ys=mod+res[rng.permutation(len(res))] ;q=power(x,ys,er,np.r_[F1+np.arange(-2e-4,2.1e-4,2e-5),F2+np.arange(-2e-4,2.1e-4,2e-5)],gr)[0];w.append(q[:21].max()-q[21:].max())
        d.append(w);print('ZTF r made with',f0,'P1-P2 power: mean',np.mean(w),'range',min(w),max(w))
    q=power(x,y,er,np.r_[F1+np.arange(-2e-4,2.1e-4,2e-5),F2+np.arange(-2e-4,2.1e-4,2e-5)],gr)[0];O['ztf_real_diff']=float(q[:21].max()-q[21:].max());O['ztf_made_with']={'P1':[float(np.mean(d[0])),min(d[0]),max(d[0])],'P2':[float(np.mean(d[1])),min(d[1]),max(d[1])]};print('real',O['ztf_real_diff'])
    k=abs(F-0)>0;w=abs(F-F1)<.4;np.savetxt('tess_periodogram.csv',np.c_[F,p][::1],'%.4f,%.3f',header='frequency_per_day,power',comments='')
    json.dump(O,open('tess2.json','w'),indent=1,default=float)
