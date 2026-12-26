import sys; sys.path.insert(0,'work/wC')
import numpy as np,pickle
from wf import ND,KP
N0=ND[6];K0=KP[6]
EP=np.array([2460192.45,2460346.7,2460708.568074,2460955.765057,2460955.765057,2461321.6055])
NAME=['f23','f24','v1','f162','v2','f140']; INF=np.array([1.5,1.3,1,1.3,1.6,1.3])
F={'f140':'work/x/amp_f140.npz','f162':'work/x/amp_f162.npz','f24':'work/xW/amp_f24.npz','f23':'work/xW/amp_f23.npz'}
def load(ks=(-1,1),M=60,ring=6):
    N0=ND[ring];K0=KP[ring]; out={}
    for j,nm in enumerate(NAME):
        if nm in('v1','v2'):
            d=pickle.load(open('work/wC/fine_%s.pkl'%nm,'rb'));n=len(d['r']);r,m,k=d['r'],d['m'],d['k'];a,b=d['u'][:n],d['u'][n:];e=d['e']*1.4;w=d['w']
        else:
            z=np.load(F[nm]);r,m,w,a,b,e=[z[q] for q in 'rmwabe'];k=np.rint((w-m*ND[r])/KP[r]).astype(int)
        for i in np.flatnonzero(r==ring):
            if k[i] in ks and m[i]<=M:
                dw=w[i]-(m[i]*N0+k[i]*K0)
                if abs(dw)>1e-3: print('w mismatch',nm,m[i],k[i],dw)
                A=out.setdefault((int(m[i]),int(k[i])),np.full((6,2),np.nan,complex))
                if A[j,0]==A[j,0] : print('dup',nm,m[i],k[i])
                A[j]=[a[i]+1j*b[i],e[i]*INF[j]]
    return out
if __name__=='__main__':
    print(N0,K0,N0-K0); D=load()
    for key in sorted(D,key=lambda q:(q[1],q[0])):
        v=D[key]; print(key,' '.join('%6.1f/%4.1f'%(abs(x[0]),abs(x[0])/x[1].real) if x[0]==x[0] else '  --  ' for x in v))
