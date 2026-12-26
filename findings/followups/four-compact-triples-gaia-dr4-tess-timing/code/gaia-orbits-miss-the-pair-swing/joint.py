"""One physical model for velocities and eclipse times together (light time + flat dynamical delay; its size follows from the masses), then a test on ASAS-SN, which is not in the fit."""
from rv2 import *
from clock import K,curve
from scipy.optimize import least_squares
rng=np.random.default_rng(3);OUT={}
for tic in(219406758,192089589):
    q,e,t,y,er=data(tic);te=e.time_btjd.values;s=np.hypot(e.time_error_d,1.2/1440).values;o=CAT.loc[tic];Xl=np.c_[np.ones(len(te)),e.cycle_index.values];P0=o.outer_period_d;js={219406758:7.,192089589:3.}[tic];sv=np.hypot(er,js)
    def parts(x,which='both'):
        a,b,m2,m3=delay(x[:7],te,q[1],x[7]);D=(a+b);u=np.linalg.lstsq(Xl/s[:,None],(te-D)/s,rcond=None)[0];return (y-model(x,t,q))/sv,(te-D-Xl@u)/s
    def res(x,wt=1):
        if x[5]**2+x[6]**2>.8 or x[2]<=0 or x[1]<=0:return np.full(len(y)+len(te)+1,1e3)
        a,b=parts(x);return np.r_[a,b*wt,(x[7]-M1[tic][0])/M1[tic][1]]
    B=None;Bv=None
    for a in np.arange(0,1,.1):
        for w in np.arange(0,2*np.pi,1.05):
            for h in(.3,.6):
                x0=[y.mean(),30 if tic==219406758 else 20,15,P0,o.t_periastron_btjd+a*P0,h*np.cos(w),h*np.sin(w),M1[tic][0]]
                for wt in(1,0):
                    try:r=least_squares(res,x0,x_scale=[5,5,5,.1,10,.2,.2,.1],kwargs=dict(wt=wt),max_nfev=150)
                    except Exception:continue
                    if wt and(B is None or r.cost<B.cost):B=r
                    if not wt and(Bv is None or r.cost<Bv.cost):Bv=r
    x=B.x;a,b=parts(x);av=parts(Bv.x)[0];J=B.jac;N=np.linalg.pinv(J.T@J)*max(1,(b**2).sum()/len(b));sd=np.diag(N)**.5;ee=x[5]**2+x[6]**2;_,_,m2,m3=delay(x[:7],te,q[1],x[7])
    dr=rng.multivariate_normal(x,N,2000);M=np.array([delay(z[:7],te[:1],q[1],z[7])[2:] for z in dr])
    print('\n##',tic,'joint: timing chi2 %.0f (n %d; steady %.0f, entry %.0f); velocities chi2 %.0f (alone %.0f, n %d)'%((b**2).sum(),len(b),lin(tic,e,0*te)[0],lin(tic,e,curve(tic,te))[0],(a**2).sum(),(av**2).sum(),len(a)))
    print('   K pair %.1f+-%.1f K outer %.1f+-%.1f P %.3f+-%.3f T %.1f+-%.1f'%(x[1],sd[1],x[2],sd[2],x[3],sd[3],x[4],sd[4]),'e %.3f+-%.3f w %.0f+-%.0f'%(ee,np.std(dr[:,5]**2+dr[:,6]**2),np.degrees(np.arctan2(x[6],x[5])),np.degrees(np.std(np.angle(np.exp(1j*(np.arctan2(dr[:,6],dr[:,5])-np.arctan2(x[6],x[5]))))))),'masses %.2f + %.2f+-%.2f + %.2f+-%.2f'%(x[7],m2,np.nanstd(M[:,0]),m3,np.nanstd(M[:,1])))
    l,d,*_=delay(x[:7],np.linspace(x[4],x[4]+x[3],400),q[1],x[7]);print('   half ranges: light time %.2f, dynamical %.2f, total %.2f min'%(np.ptp(l)*720,np.ptp(d)*720,np.ptp(l+d)*720))
    # tilt: half-period terms
    v,_=anom(te,x[3],x[4],ee);D=sum(delay(x[:7],te,q[1],x[7])[:2]);X=np.c_[Xl,np.cos(2*v),np.sin(2*v)];u=np.linalg.lstsq(X/s[:,None],(te-D)/s,rcond=None)[0];c=(((te-D-X@u)/s)**2).sum();Nn=np.linalg.pinv((X/s[:,None]).T@(X/s[:,None]));H=np.hypot(u[2],u[3])*1440;pre=q[1]**2/(2*np.pi*x[3])*m3/(x[7]+m2+m3)*(1-ee**2)**-1.5*.75*1440
    print('   half-period wave %.2f+-%.2f min, timing chi2 %.0f -> %.0f; tilt sin^2 = %.3f (%.0f deg)'%(H,Nn[2,2]**.5*1440,(b**2).sum(),c,H/pre,np.degrees(np.arcsin(min(1,H/pre)**.5))))
    # ASAS-SN
    k=K(tic);f=lambda z,tt:sum(delay(z[:7],tt,q[1],z[7])[:2]);C=f(x,k.t);C2=C;k0=k.best(0*C)[1];kj=k.best(C)[1];cc=kj/k.w.sum();ke=k.best(curve(tic,k.t))[1];mv=[]
    for sft in np.arange(.05,1,.05):z=x.copy();z[4]+=sft*z[3];mv.append((k0-k.best(f(z,k.t))[1])/cc)
    sz=k.size(C);print('   ASAS-SN gain over steady: joint model %.1f, entry curve %.1f; size %.2f+-%.2f'%((k0-kj)/cc,(k0-ke)/cc,sz[0],sz[1]),'moved phases as good %d of 19, best %.1f'%((np.array(mv)>=(k0-kj)/cc).sum(),max(mv)),flush=True)
    g=np.linspace(0,1,120);tm=x[4]+g*x[3];yy=f(x,tm)*1440;D=sum(delay(x[:7],te,q[1],x[7])[:2]);u=np.linalg.lstsq(Xl/s[:,None],(te-D)/s,rcond=None)[0];oc=(te-Xl@u)*1440
    en=curve(tic,tm)*1440;OUT[str(tic)]=dict(x=x.tolist(),obs=np.c_[((te-x[4])/x[3])%1,oc-yy.mean(),s*1440].round(3).tolist(),mod=np.c_[g,yy-yy.mean()].round(3).tolist(),entry=np.c_[g,en-en.mean()].round(3).tolist())
json.dump(OUT,open('joint.json','w'))
