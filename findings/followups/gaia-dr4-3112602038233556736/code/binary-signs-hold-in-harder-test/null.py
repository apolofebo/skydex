"""At the real period: residuals shuffled, only the main signal kept. How often does a pure sine look like a binary? And each telescope alone."""
from test import *
D=data();rng=np.random.default_rng(5);O={}
R=small(D,F1)
for n,l in(('ZTF only','gr'),('Gaia only','G')):a=ev({k:R[k] for k in l});print(n,'gain %.1f lnB %.2f'%a);O[n]=a
B={}
for k in D:
    t,y,e=D[k];x,C,n=fit(t,y,e,(F2,));a=2*np.pi*F2*(t-T0);m=x[0]*np.cos(a)+x[1]*np.sin(a);r=y-m;B[k]=(t,m,r-np.median(r),e)
z=[]
for i in range(1000):
    S={}
    for k in B:t,m,r,e=B[k];j=rng.permutation(len(t));S[k]=(t,m+r[j],e[j])
    z.append(ev(small(S,F1)))
z=np.array(z);r=ev(R);O['shuffle']=dict(n=len(z),gain_pct=np.percentile(z[:,0],[50,95,99.9]).tolist(),share_gain=float((z[:,0]>=r[0]).mean()),share_lnB=float((z[:,1]>=r[1]).mean()),max=z.max(0).tolist());print(O['shuffle'],r)
x,C=comb(R);sd=C[1,1]**.5*(5.16/4)**.5;O['K']=[abs(x[1])/(1085.7*1.42)*299792,sd/(1085.7*1.42)*299792];print('K',O['K']);json.dump(O,open('null.json','w'),indent=1,default=float)
