"""Reconstruct two principal orbital uncertainty directions and resolve the selected state."""
import eph as E
from eph import *
q=pd.read_csv('trk.csv')
nom=pred(q.mjd.values,'W84')
F=(nom[-12:-6]-nom[-6:])*np.array([3598.8,3600.])[None,None,:]/2
U,S,V=np.linalg.svd(F.reshape(6,-1),full_matrices=False)
for i in range(2):
 direct=q[[f'pc{i}a',f'pc{i}d']].values.ravel()
 sign=np.sign(direct@V[i]);V[i]*=sign;U[:,i]*=sign
 assert np.max(abs(direct-S[i]*V[i]))<.005
s0=z[0];Apc=(L@U[:,:2])
def shift(u,v):return s0+Apc@np.array([u,v])
p1,p2=.40,-1.80
alt=shift(p1,p2)
center=np.array([p1,p2])
def reproject(m,site):
 return pred(m,site)[:2]
def setup():
 E.states=np.vstack((s0,alt));v=np.array(state(E.states)).ravel()
 E.s1=solve_ivp(motion,(t0,50210.),v,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
 E.s2=solve_ivp(motion,(t0,61990.),v,method='DOP853',rtol=4e-12,atol=3e-15,dense_output=True,max_step=92.)
if __name__=='__main__':
 setup();states=E.states
 print('singular values',S, 'retained fraction',np.sum(S[:2]**2)/np.sum(S**2))
 chi=((residual(states)/arc.d.sigma.values[None,:,None])**2).sum(axis=(1,2))
 print('chi',chi,'delta',chi[1]-chi[0])
 df=pd.DataFrame(np.column_stack([states,elements(states),chi]),columns=['east','north','range','vE','vN','vR','a','e','q','i','r','chi2'])
 print(df.to_string(index=False));df.to_csv('solutions.csv',index=False)
 pd.DataFrame(np.c_[s0,Apc],columns=['nominal','pc0','pc1']).to_csv('axes.csv',index=False)
 b=pred(q.mjd.values,'W84')
 expected=q[['pc0a','pc0d']].values*p1+q[['pc1a','pc1d']].values*p2
 dv=(b[1]-b[0])*np.column_stack([3600*np.cos(np.deg2rad(b[0,:,1])),3600+0*b[0,:,0]])
 arcsec=norm(dv-expected)
 print('linear error',np.max(arcsec),np.median(arcsec))
 d=pd.DataFrame(dict(key=q.key,nominal_ra=b[0,:,0],nominal_dec=b[0,:,1],alternate_ra=b[1,:,0],alternate_dec=b[1,:,1],shift_east=dv[:,0],shift_north=dv[:,1],linear_error=arcsec))
 d.to_csv('exact.csv',index=False)
 m=Time('2026-12-26T06:00:00').mjd+np.arange(0,147,2.)
 ft=[]
 for site in ['W84','T09','500']:
  pts=pred(np.hstack([m,m+1/24]),site);n=len(m)
  x=pts[0,:n];y=pts[1,:n]
  scale=np.column_stack([3600*np.cos(np.deg2rad(y[:,1])),3600+0*m])
  offset=(y-x)*scale;rate=(pts[1,n:]-y)*scale
  f=pd.DataFrame(dict(utc=Time(m,format='mjd').isot,site=site,nominal_ra=x[:,0],nominal_dec=x[:,1],candidate_ra=y[:,0],candidate_dec=y[:,1],shift_arcsec=norm(offset),rate_e=rate[:,0],rate_n=rate[:,1]))
  ft.append(f)
 print(ft[0].iloc[::15].round(5).to_string(index=False));pd.concat(ft).to_csv('forecast.csv',index=False)
