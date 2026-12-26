"""how well does a visit-2-like time coverage (6 exposures, 0.158 d) return the phases? fit 6 consecutive visit-1 exposures with the visit-2 prior and compare with the full visit-1 fit"""
import sys; sys.path.insert(0,'work/wC'); from refine import *
f1=pickle.load(open(W+'fine_v1.pkl','rb')); f2=pickle.load(open(W+'fine_v2.pkl','rb')); r,m,k,w=[f1[x] for x in('r','m','k','w')]; n=len(r); z1=f1['u'][:n]-1j*f1['u'][n:]; out={}
for js in ((1,2,3,4,5,6),(3,4,5,6,7,8),(5,6,7,8,9,10)):
    t=time.time(); R=Red(list(js)); print(js,'span %.3f'%(R.tg[-1].max()-R.tg[0].min()),'t0 offset %.4f'%np.mean([x.mean() for x in R.tg]),flush=True)
    N,h=normal2(R,r,m,w,np.zeros(n,bool)); u,L,g=solve(N,h,f2['sig']); s2=(R.c2-g)/R.np; Li=np.linalg.inv(L); e=np.sqrt(np.einsum('ij,ij->j',Li,Li)*max(s2,1)); e=np.hypot(e[:n],e[n:])/np.sqrt(2); z=u[:n]-1j*u[n:]; out[js]=(z,e,s2); print('chi2/dof %.4f'%s2,'%.0f s'%(time.time()-t),flush=True)
pickle.dump(dict(out=out,z1=z1,r=r,m=m,k=k),open(W+'sub6.pkl','wb'))
print('phase error (deg) of the 6-exposure fits against the full visit-1 fit; amplitude ratio')
for ring,k0,ms in (('gamma',1,range(0,9)),('gamma',-1,range(2,13)),('gamma',0,range(1,7)),('delta',-1,(2,23)),('5',-1,(7,8,9,10,12)),('epsilon',-1,(14,16)),('epsilon',1,(24,))):
    for mm in ms:
        q=np.flatnonzero((r==RN.index(ring))&(m==mm)&(k==k0))[0]; print('%-8s m=%2d k=%+d '%(ring,mm,k0)+' | '.join('%+6.1f (formal %4.1f) x%.2f'%(-np.degrees(np.angle(z[q]/z1[q])),np.degrees(e[q]/abs(z[q])),abs(z[q]/z1[q])) for z,e,s in out.values()))
