"""TIC 7907570 outside the transit: is the claimed second eclipse at phase 0.563 an eclipse, or the tidal wave?
Joint fit of slow trends, boosting (sin), reflection (cos), tide (cos 2) and a box-shaped dip at any phase."""
import numpy as np,json
from astropy.io import fits
P,T0=1.9481411,2460705.770811-2457000;T14=3.21/24;O={}
L={}
for s in(8,34,61,88):
    d=fits.open(f'q{s}.fits')[1].data;t,f=d['TIME'].astype(float),d['SAP_FLUX'].astype(float);g=np.isfinite(t)&np.isfinite(f)&((d['QUALITY']&(1|2|4|8|16|32|128|2048|4096|16384))==0);t,f=t[g],f[g]
    dt=np.median(np.diff(t));n=max(1,int(round(1800/86400/dt)))    # half-hour bins
    b=np.floor(t/(n*dt));u,i,c=np.unique(b,return_inverse=True,return_counts=True);t=np.bincount(i,t)/c;f=np.bincount(i,f)/c;k=c>=n*.6;L[s]=(t[k],f[k]/np.median(f[k]))
phase=lambda t,Q=P:((t-T0)/Q)%1
def basis(t,deg):
    seg=np.cumsum(np.r_[0,np.diff(t)>.5]);C=[]
    for s in np.unique(seg):
        w=seg==s
        if np.ptp(t[w])<2:continue
        x=np.zeros(len(t));x[w]=2*(t[w]-t[w].min())/np.ptp(t[w])-1;m=max(1,int(round(np.ptp(t[w])/deg)));C+=[np.where(w,np.polynomial.legendre.Legendre.basis(j)(x),0) for j in range(m+1)]
    C=np.array(C).T;return C,(C!=0).any(1)
def dip(ph,c,w=T14):return -(abs((ph-c+.5)%1-.5)*P<w/2).astype(float)
def prep(sec,deg=3.):
    Z=[]
    for s in sec:
        t,y=L[s];B,ok=basis(t,deg);tr=abs((phase(t)+.5)%1-.5)*P>.6*T14;k=ok&tr;Z.append((s,t,y,B,k))
    return Z
def fit(Z,cols,Q=P,clip=4):
    """shared wave columns, own trend for each sector; returns coefficients, chi-square, covariance (noise from residuals)"""
    XX=0;Xy=0;yy=0;n=0;R=[]
    for s,t,y,B,k in Z:
        ph=phase(t,Q);A=np.stack([c(ph) for c in cols],1);k=k.copy()
        for _ in range(4):
            q=np.linalg.lstsq(np.c_[A,B][k],y[k],rcond=None)[0];r=y-np.c_[A,B]@q;sg=1.4826*np.median(abs(r[k]));k&=abs(r)<clip*sg
        q,_=np.linalg.qr(B[k]);a=A[k]-q@(q.T@A[k]);z=y[k]-q@(q.T@y[k]);XX=XX+a.T@a/sg**2;Xy=Xy+a.T@z/sg**2;yy+=z@z/sg**2;n+=k.sum()
    c=np.linalg.solve(XX,Xy);return c*1e6,yy-c@Xy,np.linalg.inv(XX)**1*1e12,n
W=[lambda p:np.sin(2*np.pi*p),lambda p:np.cos(2*np.pi*p),lambda p:np.sin(4*np.pi*p),lambda p:np.cos(4*np.pi*p)]
if __name__=='__main__':
    Qs=np.r_[np.linspace(1.55,1.85,15),np.linspace(2.05,2.5,15)]
    for deg in(2.,3.,4.5):
        for sec in([8,34,61,88],[8],[34],[61],[88]):
            Z=prep(sec,deg);c,x,V,n=fit(Z,W);C=np.array([fit(Z,W,Q)[0] for Q in Qs]);O[f'wave_{deg}_{"all" if len(sec)>1 else sec[0]}']=dict(sin1=c[0],cos1=c[1],sin2=c[2],cos2=c[3],control_rms=((C**2).mean(0)**.5).tolist());print(deg,sec,'sin1 cos1 sin2 cos2',np.round(c),'control rms',np.round((C**2).mean(0)**.5))
    Z=prep([8,34,61,88]);x0=fit(Z,W)[1];n=fit(Z,W)[3];print('n',n,'waves only chi2',x0)
    xn=fit(Z,[W[0]])[1];xb=fit(Z,[lambda p:dip(p,.563)]);xw=fit(Z,W);xt=fit(Z,[W[3]])
    print('chi2: nothing-ish(sin1)',xn,'dip .563 only',xb[1],xb[0],'tide cos2 only',xt[1],xt[0],'waves',xw[1])
    O['models']=dict(dip_only_chi2=xb[1],dip_only_depth=xb[0][0],tide_only_chi2=xt[1],tide_only=xt[0][0],waves_chi2=xw[1],n=int(n),red=xw[1]/n)
    scan=[]
    for c0 in np.arange(.12,.881,.01):
        a=fit(Z,W+[lambda p:dip(p,c0)]);b=fit(Z,[lambda p:dip(p,c0)]);scan.append((c0,b[0][0],a[0][4],a[2][4,4]**.5,x0-a[1]))
    scan=np.array(scan);print(np.round(scan[::3],3));far=(abs(scan[:,0]-.5)>.1);O['scatter_of_dips_with_waves']=float(scan[far,2].std())
    for c0 in(.5,.563):
        a=fit(Z,W+[lambda p:dip(p,c0)]);O[f'dip_with_waves_{c0}']=dict(depth=a[0][4],err=a[2][4,4]**.5,cos2=a[0][3],cos1=a[0][1]);print(c0,'dip with waves',a[0].round(),a[2][4,4]**.5)
        for s in L:
            q=fit(prep([s]),W+[lambda p:dip(p,c0)]);print('   sector',s,q[0][4].round(),(q[2][4,4]**.5).round())
    np.savetxt('dip_scan.csv',scan,'%.4f',',',header='phase,dip_alone_ppm,dip_with_waves_ppm,err,chi2_gain',comments='')
    # injection: a real 685 ppm eclipse at .563 (and .5)
    for c0 in(.5,.563):
        J=[(s,t,y+685e-6*dip(phase(t),c0),B,k) for s,t,y,B,k in Z];a=fit(J,W+[lambda p:dip(p,c0)]);O[f'inject_{c0}']=a[0][4];print('injected 685 at',c0,'recovered total',a[0][4])
    # folded curve
    F=[]
    for s,t,y,B,k in prep([8,34,61,88]):
        A=np.stack([c(phase(t)) for c in W],1);q=np.linalg.lstsq(np.c_[A,B][k],y[k],rcond=None)[0];F+=list(zip(phase(t)[k|True],(y-B@q[4:])))
    F=np.array(F);F=F[np.isfinite(F[:,1])&(abs(F[:,1])<.02)];rows=[]
    for c0 in np.arange(.02,1,.02):
        w=abs(F[:,0]-c0)<.01;m=np.median(F[w,1]);z=F[w,1];z=z[abs(z-m)<4*1.4826*np.median(abs(z-m))];rows.append((c0,1e6*z.mean(),1e6*z.std()/len(z)**.5,sum(xw[0][i]*W[i](c0) for i in range(4))))
    np.savetxt('fold.csv',np.array(rows),'%.3f',',',header='phase,flux_ppm,err,waves_model_ppm',comments='');print(np.round(rows,2)[::2])
    json.dump(O,open('waves.json','w'),indent=1,default=float)
