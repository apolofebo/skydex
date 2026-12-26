"""inner chain with fake moons, exposure by exposure (same calls as pass2.job)"""
import sys,os,json,pickle,time,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from pass2 import *; import inj
if __name__=='__main__':
    R=int(sys.argv[1]); C=json.load(open(inj.W+'cat_%d.json'%R))
    for j in [int(a) for a in sys.argv[2:]]:
        t=time.time(); dc=pickle.load(open(O+'decomp_v%d.pkl'%visit(j),'rb')); EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); fx=pickle.load(open(O+'flux_p3.pkl','rb')); f=lambda jj,sh: inj.add(np.zeros(sh,'f4'),jj,C,c0=640)
        r,S,pred,co=process2(j,EP,fx,dc,verbose=False,inject=f); np.save(H+'res2/%02d.npy'%j,r.astype('f4')); np.savez(H+'res2/%02d_s.npz'%j,S=S,pred=pred,co=co); print(j,'%.0f s'%(time.time()-t),flush=True)
