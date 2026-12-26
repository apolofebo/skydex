"""The 2016 thesis velocities on their own, and against the orbits that the entry published before."""
import sys,csv,numpy as np
from scipy.optimize import least_squares
sys.path.insert(0,'../../../../code/bd-29-2346-brown-dwarf-mass');from fit_orbit import velocity,AU_YR,YR
q=np.genfromtxt('quinn_points.csv',delimiter=',',skip_header=1);ph=np.where(q[:,0]<.5,q[:,0],q[:,0]-1);PU=1161.8/(ph.max()-ph.min());tt=ph*PU;vt=q[:,1]/1e3;et=np.where(np.isfinite(q[:,2]),q[:,2],22)/1e3   # days from the phase zero of the plot
def shape(P,e,w,K,Tp,t=tt):return velocity(t[None],*[np.array([[z]]) for z in(P,e,Tp,w,K)])[0]
def fit(P=None,floor=.01):
    s=np.hypot(et,floor);b=None
    for e0 in(.75,.83,.9):
        for w0 in(4.8,5.3):
            f=lambda x:(shape(P or x[5],x[0],x[1],x[2],x[3])+x[4]-vt)/s
            z=least_squares(f,[e0,w0,1.55,0,1.]+([] if P else [2650.]),x_scale=[.01,.1,.05,1,.05]+([] if P else [100]))
            if b is None or z.cost<b.cost:b=z
    C=np.linalg.inv(b.jac.T@b.jac)**1 if True else 0;return b,np.sqrt(np.diag(C))
if __name__=='__main__':
    print('period used in the plot %.1f d'%PU)
    for P in(None,2497,2550,2606,2660,2724.5,2800):
        b,s=fit(P);print('P',P,'chi2 %.1f/%d'%(2*b.cost,len(vt)-len(b.x)),'e %.4f+-%.4f w %.2f+-%.2f deg K %.4f+-%.4f Tp %.2f+-%.2f'%(b.x[0],s[0],np.degrees(b.x[1]),np.degrees(s[1]),b.x[2],s[2],b.x[3],s[3]),'P' if P is None else '',b.x[5:].round(0),s[5:].round(0),'rms m/s %.1f'%(np.std(b.fun*np.hypot(et,.01))*1e3))
    print('leftover',(b.fun*np.hypot(et,.01)*1e3).round(0).tolist())
    for n in('gaia_only','gaia_apogee','joint','joint_wide'):
        d=np.genfromtxt(f'../../../../code/bd-29-2346-brown-dwarf-mass/draws_{n}.csv',delimiter=',',skip_header=1)[:150];K=d[:,7]*AU_YR*d[:,5]/d[:,6]*np.sin(np.radians(d[:,4]))/(d[:,0]/YR)/np.sqrt(1-d[:,1]**2);c=[];sw=[];B=[]
        for r,k in zip(d,K):
            s=np.hypot(et,.01);f=lambda x:(shape(r[0],r[1],np.radians(r[3]),k,x[0])+x[1]-vt)/s;z=least_squares(f,[0.,1.]);c.append(2*z.cost);m=shape(r[0],r[1],np.radians(r[3]),k,z.x[0]);sw.append(m[52:].max()-m[:47].min())
        i=np.argmin(c);print(n,'chi2 of the prediction: best %.0f median %.0f'%(min(c),np.median(c)),'swing seen %.3f'%(vt[52:].max()-vt[:47].min()),'predicted',np.percentile(sw,[2.5,16,50,84,97.5]).round(2),'best draw P e w K',d[i,:4].round(3),K[i].round(3))
