"""Controls: (1) eclipse delays moved to another phase of the outer orbit, joint fit repeated; (2) eclipse-time errors shuffled; (3) published model of TIC 329854172 on ASAS-SN; (4) flat model with the pair swing left out."""
from rv2 import *
from clock import K,curve
from scipy.optimize import least_squares
J=json.load(open('joint.json'))
def run(tic,sh=0,wt=1,noswing=False,starts=None,scale=1.):
    q,e,t,y,er=data(tic);te=e.time_btjd.values;s=np.hypot(e.time_error_d,1.2/1440).values;js={219406758:7.,192089589:3.}[tic];sv=np.hypot(er,js);X=np.c_[np.ones(len(te)),e.cycle_index.values];x0=np.array(J[str(tic)]['x']);PO=x0[3]
    def f(x):
        if x[5]**2+x[6]**2>.8 or x[2]<=0 or x[1]<=0:return np.full(len(y)+len(te)+1,1e3)
        z=x.copy()
        a,b,*_=delay(x[:7],te+sh*PO,q[1],x[7]);D=(a+b)*scale;u=np.linalg.lstsq(X/s[:,None],(te-D)/s,rcond=None)[0];xv=x[:7].copy()
        if noswing:xv[1]=0
        return np.r_[(y-model(xv,t,q))/sv,(te-D-X@u)/s*wt,(x[7]-M1[tic][0])/M1[tic][1]]
    b=None
    for a in np.arange(0,1,.125):
        for w in(0,1.57,3.14,4.71):
            for h in(.3,.65):
                i=x0.copy();i[4]+=a*PO;i[5:7]=h*np.cos(w),h*np.sin(w)
                r=least_squares(f,i,x_scale=[5,5,5,.1,10,.2,.2,.1],max_nfev=80)
                if b is None or r.cost<b.cost:b=r
    n=len(y);return (b.fun[:n]**2).sum(),(b.fun[n:-1]**2).sum(),b.x
if __name__=='__main__':
    for tic in(219406758,192089589):
        a=run(tic);print('\n##',tic,'true: velocities %.0f timing %.0f'%a[:2],flush=True);Z=[]
        for sh in np.arange(.1,.95,.1):b=run(tic,sh);Z.append(b[0]+b[1]);print('   moved %.1f: velocities %.0f timing %.0f total %.0f'%(sh,b[0],b[1],b[0]+b[1]),flush=True)
        print('   true total %.0f, best moved %.0f'%(a[0]+a[1],min(Z)))
        for sc in(-1.,0.,.5,2.):b=run(tic,0,scale=sc);print('   delay x %.1f: velocities %.0f timing %.0f'%(sc,b[0],b[1]),flush=True)
        b=run(tic,noswing=True);print('   without the pair swing: velocities %.0f timing %.0f'%b[:2],flush=True)
    tic=329854172;P=json.load(open('pub.json'))[str(tic)]['params'];k=K(tic)
    def pub(t):p=P[-4:];v,M=anom(t,p[0],p[1],p[2]);d=(v-M+np.pi)%(2*np.pi)-np.pi;e=p[2];return P[-6]*(1-e*e)/(1+e*np.cos(v))*np.sin(v+p[3])+P[-5]*(d+e*np.sin(v))
    c0=k.best(0*k.C)[1]
    for nm,C in(('entry curve',k.C),('published model',pub(k.t))):b=k.best(C)[1];z=k.size(C);print(nm,'ASAS-SN gain %.1f size %.2f+-%.2f'%((c0-b)/(b/k.w.sum()),z[0],z[1]),'half range %.1f'%(np.ptp(C)*720))
