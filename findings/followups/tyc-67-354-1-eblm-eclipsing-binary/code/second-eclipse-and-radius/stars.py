"""Share of the second eclipse on the target and on the 36-arcsec neighbour: the primary's difference image is the template, moved to the neighbour. And stellar parameters. Run after audit.py."""
import numpy as np,json
from astropy.io import fits;from astropy.wcs import WCS;from scipy.ndimage import shift
P0,T0=3.580669,2148.09235;O={};rng=np.random.default_rng(2);R=json.load(open('results.json'))
nb=[l.split(',') for l in open('cache/gaia_374827241.csv').read().splitlines()[1:]];ra,de=54.790301,3.093655
d=[((float(r[1])-ra)*3600,(float(r[2])-de)*3600,float(r[6])) for r in nb];n=[x for x in d if 30<np.hypot(*x[:2])<42 and x[2]<12.5][0];print('neighbour offset (arcsec, G)',n)
A1=[];A2=[]
for s in('s0031','s0109'):
    h=fits.open(s+'_tp.fits');D=h[1].data;F=D['FLUX'].astype(float);t=D['TIME'].astype(float);ok=(D['QUALITY']==0)&np.isfinite(t)&(np.isfinite(F).mean((1,2))>.5);F,t=F[ok],t[ok];w=WCS(h[2].header);x0,y0=w.all_world2pix(ra,de,0);x1,y1=w.all_world2pix(ra+n[0]/3600,de+n[1]/3600,0);print(s,'neighbour at',round(float(x1-x0),2),round(float(y1-y0),2),'px')
    def im(ph,off=0):
        I=[]
        for e in range(int((t[0]-T0)/P0)-1,int((t[-1]-T0)/P0)+2):
            x=t-T0-(e+ph)*P0;o=(abs(x)>.085)&(abs(x)<.25);i=abs(x)<.045
            if min((o&(x<0)).sum(),(o&(x>0)).sum(),i.sum())<40:continue
            A=np.stack([np.ones(o.sum()),x[o],x[o]**2],1);c=np.linalg.lstsq(A,F[o].reshape(o.sum(),-1),rcond=None)[0];I.append(c[0]+np.mean(x[i]**2)*c[2]-F[i].reshape(i.sum(),-1).mean(0))
        return np.array(I).reshape((-1,)+F.shape[1:])
    P=np.nan_to_num(im(0.).mean(0));N=shift(P,(float(y1-y0),float(x1-x0)),order=1);yy,xx=np.mgrid[:P.shape[0],:P.shape[1]];m=(np.minimum(np.hypot(xx-x0,yy-y0),np.hypot(xx-x1,yy-y1))<2.6)
    def fit(I):
        z=np.nan_to_num(I);A=np.stack([P[m],N[m],np.ones(m.sum())],1);return np.linalg.lstsq(A,z[m],rcond=None)[0][:2]
    S=im(.5);v=np.array([fit(q) for q in S]);a=fit(S.mean(0));O[s]=dict(target=a[0],neighbour=a[1],each=v.tolist(),err=(v.std(0,ddof=1)/len(v)**.5).tolist());print(s,'second/primary on target, neighbour:',np.round(a,4),'+/-',np.round(v.std(0,ddof=1)/len(v)**.5,4),'n',len(v));A1+=v.tolist()
A1=np.array(A1);O['both']=dict(mean=A1.mean(0).tolist(),err=(A1.std(0,ddof=1)/len(A1)**.5).tolist(),n=len(A1));print('both',O['both'],'expected ratio',R['second']['depth_ppm']/R['primary']['depth_ppm'])
# physical
c=np.load('chain.npy');G_=6.674e-8;Ms,Rs=1.989e33,6.957e10;N_=len(c);K=rng.normal(25.52e5,.86e5,N_);P=(P0+c[:,1]*1e-6)*86400;k,b,rho=c[:,2],c[:,3],np.exp(c[:,4]);e2=c[:,5]**2+c[:,6]**2
M1=rng.normal(1.06,.06,N_);aR=(G_*rho*P**2/3/np.pi)**(1/3)*1.2**(1/3);inc=np.arccos(b/aR*(1+c[:,6])/(1-e2))
R1=(M1*Ms/(4/3*np.pi*rho))**(1/3)/Rs;M2=np.full(N_,.2)
for _ in range(20):M2=(K**3*P*(1-e2)**1.5/(2*np.pi*G_))**(1/3)*((M1+M2)*Ms)**(2/3)/Ms/np.sin(inc)
g2=2*np.pi/P*np.sqrt(1-e2)*K/((k/aR)**2*np.sin(inc))
q=lambda v:(float(np.median(v)),float(np.std(v)));O['stars']=dict(rho1_solar=q(rho/1.41),R1=q(R1),M2=q(M2),R2=q(k*R1),logg2=q(np.log10(g2)),inc=q(np.degrees(inc)),aR=q(aR),M1_assumed=(1.06,.06))
J=c[:,9]*1e-6/k**2;x=14388/.79   # effective wavelength 0.79 micron
O['stars']['surface_ratio']=q(J)
for T1 in(5800,6000,6200):O['stars'][f'T2_blackbody_T1_{T1}']=q(x/np.log(1+(np.exp(x/T1)-1)/J))
ec,om=.0642,np.radians(250.63);O['gaia_orbit']=dict(ecosw=ec*np.cos(om),esinw=ec*np.sin(om),second_eclipse_shift_h=2/np.pi*ec*np.cos(om)*P0*24,measured_shift_h=(2/np.pi*np.median(c[:,5])*P0*24,2/np.pi*np.std(c[:,5])*P0*24))
for T_ in('stars','gaia_orbit'):
    for a,v in O[T_].items():print(a,np.round(v,4))
json.dump(O,open('stars.json','w'),indent=1,default=float)
