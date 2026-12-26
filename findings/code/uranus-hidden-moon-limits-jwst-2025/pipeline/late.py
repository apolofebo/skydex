"""fake outer moons added at the residual stage (after static scene and moon light were removed); used for visit 1 and, for comparison with the full chain, visit 2"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); import outer3; from outer3 import *; import inj
RH=os.path.expanduser('work/data/'); W=os.path.expanduser('work/wA/')
def fake3(j,C,n=2048,h=25):
    """sums of three group differences of all fakes, temporal mean removed (what the static subtraction would do)"""
    v=visit(j); EP=np.load(O+'epsf_sw2_v%d.npy'%v); F0=fits('sw'); r=np.zeros((30,n,n),'f4')
    for c in C:
        x,y=inj.track(j,c,F0); f=c['q']*inj.FU[v]
        for k in range(90):
            ix,iy=int(round(x[k])),int(round(y[k])); a0,a1,b0,b1=iy-h,iy+h+1,ix-h,ix+h+1; s0,s1,t0,t1=max(a0,0),min(a1,n),max(b0,0),min(b1,n)
            if s0>=s1 or t0>=t1: continue
            r[k//3][s0:s1,t0:t1]+=(f*stampP(EP,x[k]-ix,y[k]-iy,h)[s0-a0:s1-a0,t0-b0:t1-b0]).astype('f4')
    r-=r.mean(0)[None]; return r
if __name__=='__main__':
    R=sys.argv[1]; C=json.load(open(W+'ocat_%s.json'%R)); os.makedirs(H+'os',exist_ok=True)
    for j in [int(a) for a in sys.argv[2:]]:
        r=np.load(RH+'oc/swf_%02d.npy'%j).astype('f4'); z=r==0; r+=fake3(j,C); r[z]=0; outer3.one(j,save=True,r=r)
