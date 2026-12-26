"""Fit Gaia's single velocities with BOTH motions (eclipse period, circular, phase fixed by the eclipses; outer Kepler orbit), then predict the eclipse times without using them."""
import sys,json,numpy as np,pandas as pd,emcee
from clock import CAT,ET,period
from orb import kep
V=pd.read_csv('rv.csv');M1={192089589:(1.40,.12),219406758:(1.05,.10)}   # brighter star of the pair (Gaia masses)
C=299792.458
def anom(t,P,T,e):
    M=np.mod(2*np.pi*(t-T)/P+np.pi,2*np.pi)-np.pi;E=kep(M,e);v=2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2));return v,M
def m2of(f,m):
    x=np.full_like(np.asarray(m,float),.5)
    for _ in range(60):x=(f*(m+x)**2)**(1/3)
    return x
def data(tic):
    q=period(tic);e=ET[ET.tic==tic];v=V[(V.tic==tic)&V.valid];return q,e,v.t.values+2455197.5-2457000,v.v.values,v.e.values
def model(x,t,q):
    g,Ki,K,P,T,h,k=x[:7];e=h*h+k*k;w=np.arctan2(k,h);v,_=anom(t,P,T,e);return g-Ki*np.sin(2*np.pi*(t-q[0])/q[1])+K*(np.cos(v+w)+e*np.cos(w))
def delay(x,t,Pe,m1,coplanar=1.):
    g,Ki,K,P,T,h,k=x[:7];e=h*h+k*k;w=np.arctan2(k,h);v,M=anom(t,P,T,e);lt=K*P*(1-e*e)**.5/(2*np.pi*C)*(1-e*e)/(1+e*np.cos(v))*np.sin(v+w)
    m2=m2of(1.0361e-7*Ki**3*Pe,m1);m12=m1+m2;m3=m2of(1.0361e-7*K**3*P*(1-e*e)**1.5,m12);d=(v-M+np.pi)%(2*np.pi)-np.pi
    return lt,Pe**2/(2*np.pi*P)*m3/(m12+m3)*(1-e*e)**-1.5*(d+e*np.sin(v)),m2,m3
def lnp(x,t,y,er,q,Pg):
    g,Ki,K,P,T,h,k,j=x;e=h*h+k*k
    if not(0<Ki<150 and 0<K<80 and e<.9 and 0<j<40 and abs(T-T0)<P/2):return -np.inf
    s=er**2+j*j;return -.5*((y-model(x,t,q))**2/s+np.log(s)).sum()-.5*((P-Pg[0])/Pg[1])**2-np.log(j+.5)
def lin(tic,e,D):
    t=e.time_btjd.values;s=np.hypot(e.time_error_d,1.2/1440).values;X=np.c_[np.ones(len(t)),e.cycle_index.values];q=np.linalg.lstsq(X/s[:,None],(t-D)/s,rcond=None)[0];return (((t-D-X@q)/s)**2).sum(),t-X@q
if __name__=='__main__':
    np.random.seed(7)
    for tic in(192089589,219406758):
        q,e,t,y,er=data(tic);o=CAT.loc[tic];te=e.time_btjd.values;Pg=(o.outer_period_d,3*max(o.outer_period_error_d,.2));rng=np.random.default_rng(1);best=None
        from scipy.optimize import least_squares
        for a in np.arange(0,1,.1):
            for w in np.arange(0,2*np.pi,.8):
                T0=o.t_periastron_btjd+a*o.outer_period_d;r=least_squares(lambda x:np.r_[(y-model(x,t,q))/np.hypot(er,2),(x[3]-Pg[0])/Pg[1]],[y.mean(),30,o.k1_kms,Pg[0],T0,.5*np.cos(w),.5*np.sin(w)],x_scale=[5,5,5,.2,10,.2,.2])
                if best is None or r.cost<best.cost:best=r
        x=best.x;T0=x[4];rms=(y-model(x,t,q)).std();p=np.r_[x,max(2,rms*.7)]
        if p[1]<0 or p[2]<0:print('sign!',p)
        S=emcee.EnsembleSampler(40,8,lnp,args=(t,y,er,q,Pg));S.run_mcmc(p+rng.normal(size=(40,8))*[.3,.3,.3,.05,.5,.02,.02,.1],6000);c=S.get_chain(discard=2000,thin=20,flat=True);ec=c[:,5]**2+c[:,6]**2;w=np.degrees(np.arctan2(c[:,6],c[:,5]))%360
        f=lambda a:'%.2f +%.2f -%.2f'%(np.median(a),*np.diff(np.percentile(a,[50,84])),*np.diff(np.percentile(a,[16,50])))
        print('\n##',tic,'rms %.2f'%rms,'(Gaia: K %.1f e %.3f w %.1f T %.1f)'%(o.k1_kms,o.eccentricity,o.arg_periastron_deg,o.t_periastron_btjd));[print('  ',n,f(a)) for n,a in(('K pair',c[:,1]),('K outer',c[:,2]),('P',c[:,3]),('T',c[:,4]),('e',ec),('w',(w+180)%360-180 if np.std(w)>90 else w),('jitter',c[:,7]))]
        m1=rng.normal(*M1[tic],len(c)).clip(.6);R=[];D=[]
        for z,m in zip(c[::4],m1[::4]):a,b,m2,m3=delay(z,te,q[1],m);R.append((lin(tic,e,a+b)[0],lin(tic,e,a)[0],m2,m3,np.ptp(a)*720,np.ptp(b)*720));D.append(a+b)
        R=np.array(R);D=np.array(D)
        from clock import curve
        print('   masses: second star',f(R[:,2]),' third',f(R[:,3]),'half ranges light time',f(R[:,4]),'dynamical',f(R[:,5]))
        md=np.median(D-D.mean(1,keepdims=True),0);print('   eclipse times (not used in the fit): steady %.0f, entry curve %.0f, median prediction %.0f, draws'%(lin(tic,e,0*te)[0],lin(tic,e,curve(tic,te))[0],lin(tic,e,md)[0]),np.percentile(R[:,0],[2.5,16,50,84,97.5]).round(),'n',len(te),'share better than steady %.3f, better than entry %.3f'%((R[:,0]<lin(tic,e,0*te)[0]).mean(),(R[:,0]<lin(tic,e,curve(tic,te))[0]).mean()))
        # joint: importance weights from timing
        i=R[:,0].argmin();print('   best draw chi2 %.0f'%R[i,0],'pars',c[::4][i].round(3))
        np.savez(f'post_{tic}.npz',c=c[::4],m1=m1[::4],R=R)
        # control: same prediction with the outer orbit moved in phase
        z=np.median(c,0);z=c[::4][np.argsort(abs(R[:,0]-np.median(R[:,0])))[0]];mv=[]
        for s in np.arange(.05,1,.05):zz=z.copy();zz[4]+=s*zz[3];a,b,*_=delay(zz,te,q[1],M1[tic][0]);mv.append(lin(tic,e,a+b)[0])
        print('   moved phases: chi2 min %.0f median %.0f max %.0f'%(min(mv),np.median(mv),max(mv)),flush=True)
