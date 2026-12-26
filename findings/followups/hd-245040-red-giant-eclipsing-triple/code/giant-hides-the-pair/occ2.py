"""Start of sector 98: single eclipses in four versions of the light, and planted eclipses."""
import numpy as np,sys
from clock import *
from occ import q,s,bins,giantx
from astropy.io import fits
D=np.load('s98.npz');g=(D['t']>0)&np.isfinite(D['t']);t,Q,F=D['t'][g],D['q'][g],D['F'][g];yy,xx=np.indices((15,15));r=np.hypot(xx-7,yy-7)
def light(ap,bg):
    b=np.nanpercentile(F.reshape(len(F),-1),bg,axis=1) if bg<100 else np.nanmedian(F[:,(r>5.5)],1);A=r<=ap;f=np.nansum(F[:,A],1)-b*A.sum();return f/np.median(f),b
def plane(ap):
    B=(r>4.5)&(np.nanmedian(F[Q==0],0)<np.nanpercentile(np.nanmedian(F[Q==0],0),50));X=np.c_[np.ones(B.sum()),xx[B]-7,yy[B]-7];c=np.linalg.lstsq(X,F[:,B].T,rcond=None)[0];A=r<=ap;f=np.nansum(F[:,A],1)-(np.c_[np.ones(A.sum()),xx[A]-7,yy[A]-7]@c).sum(0);return f/np.median(f),c[0]
def one(t,f,c,k):
    j=abs(t-c)<.26
    if j.sum()<30 or (abs(t[j]-c)<.08).sum()<8 or (t[j]<c-.08).sum()<5 or (t[j]>c+.08).sum()<5:return None
    X=np.c_[har(t[j]-s,1/144)@q,np.ones(j.sum()),t[j]-c,(t[j]-c)**2,(t[j]-c)**3];p,*_=np.linalg.lstsq(X,f[j],rcond=None);r=f[j]-X@p;return p[0],np.sqrt(np.linalg.inv(X.T@X)[0,0]*r.var()*2),r.std()
C=[(T0+n*P/2+s,int(n)%2) for n in range(int((3989-T0)/P*2),int((3999.5-T0)/P*2))]
if __name__=='__main__':
    V={'my light, 1.5 px':light(1.5,20)[0],'my light, 2.3 px':light(2.3,20)[0],'outer ring background':light(1.5,100)[0],'tilted background':plane(1.5)[0]}
    a=fits.getdata('qlp/436009284_98_QLP.fits',1);tq=a['TIME'].astype(float);V={k:(t,v) for k,v in V.items()}
    fq=a['SAP_FLUX'].astype(float);j=np.isfinite(tq)&np.isfinite(fq);V['QLP light']=(tq[j],fq[j]/np.median(fq[j]))
    b=light(1.5,20)[1];print('QLP flags at the start:',[(round(x,1),int((a['QUALITY'][(tq>x)&(tq<x+1)]!=0).sum())) for x in np.arange(3988,3998)])
    print('day    '+' '.join('%7.2f%s'%(c,'PS'[k]) for c,k in C));print('backgr '+' '.join('%8.0f'%np.median(b[abs(t-c)<.1]) if (abs(t-c)<.1).any() else '       -' for c,_ in C))
    for n,(x,f) in V.items():
        X=bins(x,f);R=[one(*X,c,k) for c,k in C];print('%-22s'%n);print('       '+' '.join('%8.2f'%z[0] if z else '       -' for z in R));print('   +-  '+' '.join('%8.2f'%z[1] if z else '       -' for z in R))
    # planted eclipses at full depth over the empty stretch
    x,f=V['my light, 1.5 px'];X=bins(x,f*(1+har(x-s,0)@q));print('planted full eclipses added to my light');print('       '+' '.join('%8.2f'%z[0] if z else '       -' for z in [one(*X,c,k) for c,k in C]))
    for n in('my light, 1.5 px','tilted background','QLP light'):
        x,f=V[n];print(n,'light every 0.25 d from 3989:',[round(float(np.median(f[(x>=k)&(x<k+.25)])),4) if ((x>=k)&(x<k+.25)).sum()>5 else None for k in np.arange(3989,3999,.25)])
