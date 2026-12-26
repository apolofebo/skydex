"""peaks in both visits at the same distance from Uranus; known moons and their halos excluded"""
import sys,os,numpy as np,pickle
sys.path.insert(0,os.path.expanduser('work/wA/code')); from geom import *; from scipy.ndimage import maximum_filter
O=os.path.expanduser('work/wA/out/')
def load(v,f='map4_v%d.npz'):
    z=np.load(O+f%v); Z=np.minimum(z['Z'],z['ZL']); return Z,z['AA'],float(z['dL']),z['N'],z['D']
def exclude(Z,AA,dL,v,ra=2500.,rl=9.):
    q=pickle.load(open(O+'orb_sw_v%d.pkl'%v,'rb')); L=np.arange(Z.shape[1])*dL; M=np.zeros(Z.shape,bool); big=dict(Puck=(3500,12),Portia=(3000,14),Juliet=(2500,12),Belinda=(2500,11),Cressida=(2000,10),Desdemona=(2000,10),Rosalind=(2000,10),Bianca=(1500,8))
    for a,o in q['orb'].items():
        da,dl=big.get(a,(800,2.5)); d=np.abs((np.degrees(L-o[1])+180)%360-180); M|=(np.abs(AA[:,None]-o[0])<da)&(d[None]<dl)
    return M
def locmax(Z,AA,dL,thr):
    m=(Z==maximum_filter(Z,size=(5,15),mode=('nearest','wrap')))&(Z>thr); i,l=np.nonzero(m); return i,l
if __name__=='__main__':
    P={}
    for v in (1,2):
        Z,AA,dL,N,D=load(v); M=exclude(Z,AA,dL,v); Z=np.where(M,-9,Z); i,l=locmax(Z,AA,dL,3.0); s=(AA[i]>52500)|(AA[i]<41000); i,l=i[s],l[s]; P[v]=(Z[i,l],AA[i],np.degrees(l*dL),(N/np.maximum(D,1e-9))[i,l]); print('visit',v,'peaks >3: %d, >3.5: %d, >4: %d, >4.5: %d, >5: %d'%tuple((P[v][0]>t).sum() for t in (3,3.5,4,4.5,5)), ' negative control:',*[int((locmaxn>0).sum()) for locmaxn in [np.array([1])]]) 
        Zn=np.where(M,-9,-np.where(Z<-8,9,load(v)[0])); i2,l2=locmax(Zn,AA,dL,3.0); s=(AA[i2]>52500)|(AA[i2]<41000); zz=Zn[i2,l2][s]; print('   negative peaks: >3 %d >3.5 %d >4 %d >4.5 %d >5 %d'%tuple((zz>t).sum() for t in (3,3.5,4,4.5,5)))
    z1,a1,l1,f1=P[1]; z2,a2,l2,f2=P[2]; R=[]
    for k in np.argsort(-z1):
        c=np.where((np.abs(a2-a1[k])<260)&(f2/f1[k]>0.5)&(f2/f1[k]<2.2))[0]
        for m in c: R.append((np.hypot(z1[k],z2[m]),z1[k],z2[m],a1[k],a2[m],l1[k],l2[m],f1[k],f2[m]))
    R=np.array(R); R=R[np.argsort(-R[:,0])]; print('pairs',len(R)); print('  Zc   Z1   Z2     a1     a2     lon1   lon2   f1   f2')
    for r in R[:25]: print('%5.2f %4.1f %4.1f %7.0f %7.0f %6.1f %6.1f %5.2f %5.2f'%tuple(r))
