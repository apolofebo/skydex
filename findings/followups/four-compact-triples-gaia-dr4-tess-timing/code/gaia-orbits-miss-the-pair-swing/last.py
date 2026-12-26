"""Is the outer motion still in the velocities once the pair swing is taken out? Free outer period, circular; and the entry's periods."""
from rv2 import *
for tic,j in((219406758,7.),(192089589,3.)):
    q,e,t,y,er=data(tic);s=np.hypot(er,j);a=2*np.pi*(t-q[0])/q[1]
    def f(p=None):
        A=np.column_stack([np.ones(len(t)),np.sin(a)]+([np.cos(2*np.pi*t/p),np.sin(2*np.pi*t/p)] if p else []));c=np.linalg.lstsq(A/s[:,None],y/s,rcond=None)[0];return (((y-A@c)/s)**2).sum(),np.hypot(*c[2:4]) if p else 0
    P=1/np.arange(1/500,1/20,1/20000);S=np.array([f(p)[0] for p in P]);i=np.argsort(S);o=[]
    for k in i:
        if all(abs(1/P[k]-1/x[0])>.0006 for x in o):o.append((P[k],S[k]))
        if len(o)==5:break
    print(tic,'no outer motion %.0f; best outer periods'%f()[0],np.round(o,1).tolist(),'at Gaia period %.0f K %.1f'%f(CAT.loc[tic].outer_period_d))
