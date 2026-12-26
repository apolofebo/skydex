"""Control: the same rise in light, moved to other cycles of the pair. How large a false rise does the giant's own flicker give?"""
import numpy as np,egress as G
from clock import *
D=np.load('s98.npz');u=(D['t']>3992.9)&np.isfinite(D['t'])&(D['q']==0);t,F=D['t'][u],D['F'][u];A=G.A;b=np.nanpercentile(F.reshape(len(F),-1),20,axis=1);f=np.nansum(F[:,A],1)-b*A.sum()
k,i,c=np.unique(np.floor(t*96).astype(int),return_inverse=True,return_counts=True);t=np.bincount(i,t)/c;f=np.bincount(i,f)/c;f/=np.median(f)
z=[3995.656,3.07,-.46,.0143,.0168];m0=G.model(np.array(z));rise=lambda x:np.interp(x,G.t,m0-G.E1*1-G.E2*1)      # smooth rise
s1=G.model(np.array(z),True);R0=z[3]*s1[1]+z[4]*s1[2];tem=har(t-G.s,1/144)@G.Q0;O=[]
for n in range(0,40):
    x=t-n*P;j=(x>3992.9)&(x<4000.6);gap=np.diff(np.r_[3992.9,x[j],4000.6]).max() if j.any() else 9
    if gap>1.2:continue
    r=np.interp(x[j],G.t,R0)/R0.max();X=np.c_[r,tem[j]*(r if n==0 else 1),np.vander((x[j]-3996.5)/4,5)];q=np.linalg.lstsq(X,f[j],rcond=None)[0];O.append((n,3995.66+n*P,q[0],q[1]))
O=np.array(O);print('true place: rise %.4f'%O[0,2]);print('other places, n',len(O)-1,'rise',O[1:,2].round(4),'scatter %.4f largest %.4f'%(O[1:,2].std(),abs(O[1:,2]).max()))
