import numpy as np
from data import *
d=transits();y=d[:,3];tt=d[:,0]+936.875   # BTJD
sn,cs=np.sin(d[:,1]),np.cos(d[:,1])
def orbcols(P,e=0,T=0,h=1):
    from orb import kep
    M=2*np.pi*(tt-T)/P;E=kep(M,e);X,Y=np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E);return [sn*X,sn*Y,cs*X,cs*Y]
def fit(cols,acc=0,j=.1):
    A=np.c_[base(d,acc),np.array(cols).T] if cols else base(d,acc);w=1/np.hypot(d[:,4],j);b=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];r=y-A@b
    for _ in range(4):
        g=abs(r)<5*1.4826*np.median(abs(r))+.2;b=np.linalg.lstsq((A*w[:,None])[g],(y*w)[g],rcond=None)[0];r=y-A@b
    return b,r,g
if __name__=='__main__':
    for a in(0,1,2):b,r,g=fit([],a);print('acc',a,'rms %.3f'%r[g].std(),g.sum(),b.round(2)[:6])
    P=1/np.arange(1/4000,1/10,1/2000/8);
    for nm,pre in(('no inner',[]),('with 74.65 d inner',orbcols(74.65,.142,43.7))):
        o=[]
        for p in P:
            b,r,g=fit(pre+orbcols(p));o.append((np.sqrt(np.mean(np.minimum(abs(r),3)**2)),p,np.linalg.norm(b[-4:])/2**.5))
        o.sort();print(nm,'alone' ,fit(pre)[1].std().round(3) if pre else '');s=[]
        for q in o:
            if all(abs(1/q[1]-1/z[1])>1/2000 for z in s):s.append(q)
            if len(s)>7:break
        print([tuple(np.round(q,3)) for q in s])
