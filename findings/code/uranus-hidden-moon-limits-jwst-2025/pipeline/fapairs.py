"""chance level of the two-visit pair statistic: the real peak lists of both visits paired at deliberately wrong distances (visit 2 radii shifted)"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); import pairs; from pairs import *
pairs.O=os.path.expanduser('work/out/'); P={}
def plist(v,sg=1,lo=54500):
    Z,AA,dL,N,D=load(v); M=exclude(Z,AA,dL,v); W=np.where(M|(Z<-8),-9,sg*Z); i,l=locmax(W,AA,dL,3.0); s=(AA[i]>lo); i,l=i[s],l[s]; return W[i,l],AA[i],np.degrees(l*dL),(sg*N/np.maximum(D,1e-9))[i,l]
def best(p,q,sh=0.,n=1,lo=54500,hi=140000):
    z1,a1,l1,f1=p; z2,a2,l2,f2=q; a2=(a2-lo+sh)%(hi-lo)+lo; o=np.argsort(a2); a2,z2,f2,l2=a2[o],z2[o],f2[o],l2[o]; i0=np.searchsorted(a2,a1-260); i1=np.searchsorted(a2,a1+260); R=[]
    for k in range(len(a1)):
        s=slice(i0[k],i1[k]); m=(f2[s]/f1[k]>0.5)&(f2[s]/f1[k]<2.2)
        if m.any(): j=np.argmax(np.where(m,z2[s],0)); R.append((np.hypot(z1[k],z2[s][j]),z1[k],z2[s][j],a1[k],a2[s][j]))
    R.sort(reverse=True); return R[:n]
if __name__=='__main__':
    p,q=plist(1),plist(2); print('peaks>3',len(p[0]),len(q[0]),'visit 1 top',np.sort(p[0])[::-1][:6].round(2),'visit 2 top',np.sort(q[0])[::-1][:6].round(2)); pn,qn=plist(1,-1),plist(2,-1); print('negative: ',len(pn[0]),len(qn[0]),np.sort(pn[0])[::-1][:6].round(2),np.sort(qn[0])[::-1][:6].round(2))
    print('true pairing'); 
    for r in best(p,q,0,6): print('   Zc %.2f (%.2f %.2f) a %.0f %.0f'%r)
    rng=np.random.default_rng(3); S=rng.uniform(1500,82000,600); B=np.array([best(p,q,s)[0][0] for s in S]); Bn=np.array([best(pn,qn,s)[0][0] for s in S]); print('scrambled: best Zc median %.2f 90%% %.2f 95%% %.2f 99%% %.2f max %.2f'%tuple(np.percentile(B,[50,90,95,99,100]))); print('scrambled negative: median %.2f 90%% %.2f 95%% %.2f 99%% %.2f max %.2f'%tuple(np.percentile(Bn,[50,90,95,99,100])))
    json.dump(dict(B=B.tolist(),Bn=Bn.tolist(),top1=np.sort(p[0])[::-1][:200].tolist(),top2=np.sort(q[0])[::-1][:200].tolist(),neg1=np.sort(pn[0])[::-1][:200].tolist(),neg2=np.sort(qn[0])[::-1][:200].tolist(),true=[list(map(float,r)) for r in best(p,q,0,20)]),open(os.path.expanduser('work/wA/out/fapairs.json'),'w'))
