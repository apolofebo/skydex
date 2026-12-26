"""Is the failed hold-out (train S1-39) a timing problem? And the plotted dip profile."""
from hold import *
out={}
for f in sorted(glob.glob('R_*.npy')):
    R=prep(f);S=R[:,0];tr,te=S<40,S>60;c=R[tr,1].mean();Tc=T0+np.round((c-T0)/P)*P;h=np.ptp(R[tr,1])/2;g=[]
    for p in P+np.arange(-.0012,.0012,.02*P/h/2):
        for d in np.arange(-.12,.121,.01):
            a=fold(R,p,Tc+d,tr);b=fold(R,p,Tc+d,te);g.append((a[0]/a[1],b[0],b[0]/b[1],p,d))
    g=np.array(g);i=g[:,0].argmax();a=fold(R,P,T0,tr);ok=(g[i,0]**2-g[:,0]**2)<6.2   # 2-parameter 95% region
    q=[fold(R,P,T0,None,) for _ in (0,)][0]
    out[f[2:-4]]=dict(best=g[i,0],published_eph_snr=a[0]/a[1],dchi2=g[i,0]**2-(a[0]/a[1])**2,n_allowed=int(ok.sum()),late_depth_range=[g[ok,1].min(),g[ok,1].max()],late_depth_published=fold(R,P,T0,te)[:2]);print(f,out[f[2:-4]])
R=prep('R_base.npy');rows=[(x*24,)+fold(R,P,T0+x)[:2] for x in np.arange(-.5,.501,.02)]
open('profile.csv','w').write('hours,depth_ppm,err_ppm\n'+'\n'.join('%.2f,%.0f,%.0f'%r for r in rows)+'\n');print(rows[25],max(r[1]/r[2] for r in rows if abs(r[0])>3))
json.dump(out,open('extra.json','w'),indent=1,default=float)
