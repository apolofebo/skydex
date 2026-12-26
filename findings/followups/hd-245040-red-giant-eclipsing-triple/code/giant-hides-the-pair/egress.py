"""The pair comes out from behind the giant (sector 98, days 3993 to 3999): model of two stars crossing the giant's edge."""
import numpy as np,json
from clock import *
from predict import g,orbit
from scipy.optimize import least_squares
K,Po,e,w,T=[g[k] for k in('K','P','e','w','T')];AU=215.03
D=np.load('s98.npz');u=(D['t']>3992.9)&(D['t']<4000.6)&np.isfinite(D['t'])&(D['q']==0);t,F=D['t'][u],D['F'][u];y,x=np.indices((15,15));r=np.hypot(x-7,y-7);A=r<=1.5;b=np.nanpercentile(F.reshape(len(F),-1),20,axis=1);f=np.nansum(F[:,A],1)-b*A.sum()
k,i,c=np.unique(np.floor(t*96).astype(int),return_inverse=True,return_counts=True);t=np.bincount(i,t)/c;f=np.bincount(i,f)/c;f/=np.median(f[t>3997])
s=(orbit([3997.])[0]-steady([3997.])[0])[0]        # eclipse delay of the published orbit
ph=2*np.pi*(t-T0-s)/P;M1,M2,R1,R2=1.28,.97,1.45,.97;ap=((M1+M2)*(P/365.25)**2)**(1/3)*AU;a1,a2=ap*M2/(M1+M2),ap*M1/(M1+M2)
def shown(d,R):
    """share of a disc (radius R) that is outside a straight edge at distance d"""
    z=np.clip(d/R,-1,1);return 1-(np.arccos(z)-z*np.sqrt(1-z*z))/np.pi
def ecl(kind,z):       # light lost in the pair's own eclipses: template dips, split between the two stars
    m=har(t-s,1/144)@Q0;m=m-np.median(har(T0+np.linspace(.12,.38,50)*P,0)@Q0);p=((t-T0-s)/P+.25)%1-.25;return np.where((abs(p)<.1) if kind==0 else (abs(p-.5)<.1),np.minimum(m,0),0)
L=[lc(71),lc(72)];sh=[0,0]
for _ in range(4):Q0=template(L,1.5,sh);sh=[scan(l,Q0,1.5)[0]/1440 for l in L]
E1,E2=ecl(0,0),ecl(1,0)
def model(z,out=False):
    tl,v,c,l1,l2=z[:5];o=c*np.sin(ph)      # position along the direction of the motion across the edge, primary behind at phase 0
    s1=shown(v*(t-tl)+a1*o,R1);s2=shown(v*(t-tl)-a2*o,R2);m=l1*s1+l2*s2+E1*s1+E2*s2
    return (m,s1,s2) if out else m
BASE=np.vander((t-3996.5)/4,5)
def res(z,full=False,step=True):
    m=model(z) if step else 0*t+E1+E2;q=np.linalg.lstsq(BASE,f-m,rcond=None)[0];r=(f-m-BASE@q)/.0006;return (r,m,q) if full else r
if __name__=='__main__':
    B=[]
    for tl in np.arange(3995,3996.4,.2):
        for v in(2.,4.,5.5):
            for c in(-.9,-.4,.4,.9):B.append(least_squares(res,[tl,v,c,.02,.009],x_scale=[.1,1,.3,.005,.005],bounds=([3994,.3,-1,0,0],[3997,6.5,1,.06,.06]),loss='soft_l1'))
    B.sort(key=lambda o:o.cost);seen=[]
    for o in B:
        if all(abs(o.cost-p.cost)>1 for p in seen):seen.append(o)
        if len(seen)>3:break
    r0=least_squares(lambda z:res(z,step=False),[0.],loss='soft_l1').cost
    print('points',len(t),'cost without a step, eclipses always on: %.0f'%r0)
    # one star only / no eclipses hidden: how much worse?
    for o in seen:print('cost %.0f edge time %.3f speed %.2f R/d direction %.2f light %.4f %.4f'%(o.cost,*o.x))
    z=seen[0].x;J=seen[0].jac;er=np.sqrt(np.diag(np.linalg.pinv(J.T@J))*2*seen[0].cost/len(t));print('formal errors',er.round(4))
    # geometry of the outer orbit at the crossing
    nu=np.radians(-90)-w;rr=lambda aa:aa*(1-e*e)/(1+e*np.cos(nu));E_=2*np.arctan2((1-e)**.5*np.sin(nu/2),(1+e)**.5*np.cos(nu/2));Mm=E_-e*np.sin(E_);tc=T+Mm/(2*np.pi)*Po;tc+=Po*np.round((3992-tc)/Po)
    nu2=np.radians(90)-w;E2_=2*np.arctan2((1-e)**.5*np.sin(nu2/2),(1+e)**.5*np.cos(nu2/2));t2=T+(E2_-e*np.sin(E2_))/(2*np.pi)*Po;print('pair behind giant: expected',tc.round(1),'every',Po,'| pair in front of giant:',[round(t2+k*Po,1) for k in range(0,7)])
    Mt=2.25+1.9;aa=(Mt*(Po/365.25)**2)**(1/3);d=rr(aa);vt=2*np.pi*aa**2*np.sqrt(1-e*e)/(Po*d)*AU;rng=np.random.default_rng(1);inc=rng.normal(87.73,.349,20000);bb=d*AU*abs(np.cos(np.radians(inc)));print('distance %.2f au speed %.2f R/d, impact %.1f +- %.1f R'%(d,vt,bb.mean(),bb.std()))
    for R in(18,21,24,27,30):
        h=np.sqrt(np.maximum(R*R-bb**2,0))/vt;ok=h>0;print('  giant radius %d: half length %.1f d (68%% %.1f..%.1f), missed %.2f, middle at %.1f, speed across the edge %.2f'%(R,np.median(h[ok]),*np.percentile(h[ok],[16,84]),(~ok).mean(),z[0]-np.median(h[ok]),vt*np.median(h[ok])*vt/R))
    r,m,q=res(z,True);np.savetxt('egress.csv',np.c_[t,f-BASE@q,m],delimiter=',',header='btjd,light_minus_giant,model',fmt='%.5f',comments='')
