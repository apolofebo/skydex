"""do the inward- and outward-type waves of the gamma ring ride at the same radius (one rigid pattern) or at two different radii (free modes at the two edges)? coherence of the 247-day phase advance against radius"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; S6=pickle.load(open(W+'sub6.pkl','rb')); dt=2460955.765057-2460708.5680738916; i=6; n=len(F[1]['r']); s8=1.5*ND[i]/RA[i]*dt; print('drift per km of radius in 247 d: %.3f deg of longitude'%s8)
def fam(k,lo,hi,sn=3.):
    L=[]
    for m in range(lo,hi+1):
        q=np.flatnonzero((F[1]['r']==i)&(F[1]['k']==k)&(F[1]['m']==m))[0]; z=[F[v]['u'][q]-1j*F[v]['u'][n+q] for v in (1,2)]; e=[F[v]['e'][q]*1.4 for v in (1,2)]
        if min(abs(z[0])/e[0],abs(z[1])/e[1])<sn: continue
        L.append((m+k,np.angle(np.conj(z[1]/z[0])*np.exp(-1j*np.radians((m*ND[i]+k*KP[i])*dt))),m))
    return np.array(L)
x=np.arange(-6,6.001,.01)
def coh(L,x): return np.cos(L[:,1][:,None]+np.radians(s8*np.outer(L[:,0],x))).mean(0)
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for nm,lo in (('all waves',(3,1)),('without the published modes and m<4',(7,4))):
        A=fam(-1,lo[0],55); B=fam(1,lo[1],55); a,b=coh(A,x),coh(B,x); print(nm); 
        for lab,L,c in (('inward ',A,a),('outward',B,b)):
            o=np.argmax(c); bs=[x[np.argmax(coh(L[rng.integers(0,len(L),len(L))],x))] for _ in range(300)]; rd=np.array([coh(np.c_[L[:,0],rng.uniform(-np.pi,np.pi,len(L)),L[:,2]],x).max() for _ in range(1000)]); print('  %s: %d waves, best radius %+.2f km (bootstrap 16-84%%: %+.2f..%+.2f), coherence %.2f; random phases: 99%% limit %.2f, max of 1000 %.2f; coherence at the other family radius: %.2f'%(lab,len(L),x[o],*np.percentile(bs,(16,84)),c[o],np.percentile(rd,99),rd.max(),c[np.argmin(abs(x-(-.60 if lab=='inward ' else .44)))]))
        J=np.r_[A,B]; cj=coh(J,x); o=np.argmax(cj); two=(len(A)*a.max()+len(B)*b.max())/len(J); print('  one common radius: best %+.2f km coherence %.2f; two radii: %.2f'%(x[o],cj[o],two))
        # chance that one common pattern (true common radius) gives such a gain: simulate phases with scatter as observed around the common radius
        kapp=None; R=cj[o]; from numpy.random import default_rng; kv=2*R+R**3+5*R**5/6 if R<.53 else -.4+1.39*R+.43/(1-R); g=[]
        for _ in range(1000):
            f=lambda L:np.c_[L[:,0],-np.radians(s8*L[:,0]*x[o])+rng.vonmises(0,kv,len(L)),L[:,2]]; a1,b1=f(A),f(B); g.append((len(A)*coh(a1,x).max()+len(B)*coh(b1,x).max())/len(J)-coh(np.r_[a1,b1],x).max())
        print('  gain from two radii %.3f; one-pattern simulations reach %.3f (99%%), %.3f (max of 1000)'%(two-cj[o],np.percentile(g,99),max(g)))
        for lo2,hi2 in ((2,20),(20,35),(35,56)):
            aa=A[(A[:,0]>=lo2)&(A[:,0]<hi2)]; bb=B[(B[:,0]>=lo2)&(B[:,0]<hi2)]; xs=np.abs(x)<2.0; print('  waves with m%s from %d to %d: inward %+.2f km (%.2f, %d waves), outward %+.2f km (%.2f, %d waves)'%('+k',lo2,hi2-1,x[xs][np.argmax(coh(aa,x[xs]))],coh(aa,x[xs]).max(),len(aa),x[xs][np.argmax(coh(bb,x[xs]))],coh(bb,x[xs]).max(),len(bb)))
