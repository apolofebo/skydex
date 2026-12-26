"""TESS brightness changes of the star (e/s) around each eclipse, from difference images in 30-minute steps, and a first timing."""
import numpy as np
from scipy.optimize import least_squares
from tesspix import scene,img
RA,DE=11.81768867,58.05028551;P,T0=19.34847,1740.92;out=[]
for s in(17,18,24,58,85):
    t,F,X,Y,R,i0,G=scene('a',s,RA,DE);yy,xx=np.mgrid[:15,:15];b=np.floor(t*48);U,n=np.unique(b,return_counts=True);U=U[n>=.5*np.median(n)]
    Z=np.array([F[b==u].mean(0) for u in U]);T=np.array([t[b==u].mean() for u in U]);B=np.median(Z,(1,2));k=B<900;Z,T,B=Z[k],T[k],B[k]
    ph=((T-T0)/P)%1;q=(np.minimum(ph,1-ph)>.05)&(abs(ph-.507)>.05)&(B<np.percentile(B,80));ref=np.median(Z[q],0)
    kk=[j for j in range(len(R)) if R[j]>.01 and -2<X[j]<17 and -2<Y[j]<17];w0=np.hypot(xx-7,yy-7)<4.5
    f=lambda a:((a[0]*sum(R[j]*img(X[j]+a[2],Y[j]+a[3],a[1]) for j in kk)+a[4]+a[5]*(xx-7)+a[6]*(yy-7)-ref)/np.sqrt(np.maximum(ref,20)))[w0]
    a=least_squares(f,[150,.7,0,0,np.percentile(ref,10),0,0],bounds=([1,.4,-1,-1,-1e4,-1e3,-1e3],[1e4,1.2,1,1,1e5,1e3,1e3])).x;print(s,'flux %.1f sigma %.2f shift %.2f %.2f'%tuple(a[:4]))
    w=np.hypot(xx-X[i0]-a[2],yy-Y[i0]-a[3])<2.6;gy,gx=np.gradient(ref);M=np.stack([img(X[i0]+a[2],Y[i0]+a[3],a[1]),np.ones((15,15)),(xx-7)/7,(yy-7)/7,gx,gy],-1)[w];W=1/np.sqrt(ref[w]);y0=np.linalg.lstsq(M*W[:,None],((Z-ref)[:,w]*W).T,rcond=None)[0][0]/a[0]
    for m in range(0,100):
        for h in(0,1):
            c=T0+(m+.507*h)*P;v=abs(T-c)<2.2
            if (v&(abs(T-c)<.6)).sum()<20 or (v&(T-c>.7)).sum()<5 or (v&(T-c<-.7)).sum()<5:continue
            x,y=T[v]-c,y0[v];g=lambda p:p[0]+p[1]*x-p[2]*np.exp(-(abs((x-p[3])/p[4]))**2)-y;z=least_squares(g,[0,0,.2,0,.25],loss='soft_l1',f_scale=.01);sd=np.std(g(z.x));e=np.sqrt(np.diag(np.linalg.inv(z.jac.T@z.jac)))*sd
            out+=[(s,m,h,A,Y,sd) for A,Y in zip(T[v],y)];print(s,m+h*.5,f'depth {z.x[2]:.3f}+-{e[2]:.3f} t {c+z.x[3]:.4f} ({z.x[3]:+.4f}+-{e[3]:.4f}) w {z.x[4]:.3f}+-{e[4]:.3f} sd {sd:.4f} n {len(x)}')
np.savetxt('tess.csv',np.array(out),'%.8g',',',header='sector,cycle,second,btjd,change,noise',comments='')
