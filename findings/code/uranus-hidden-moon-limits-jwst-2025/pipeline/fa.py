"""false alarms: same planes, same statistic, on orbits that cannot exist (angular speed multiplied by a factor, e.g. -1 = retrograde)"""
import sys,os,json,time,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); import search4; from search4 import *; from scipy.ndimage import maximum_filter
RH=os.path.expanduser('work/data/')
def mapsf(js,AA,dL,F,D,fac,g):
    nL=int(round(2*np.pi/dL)); nA=meanmotion(AA)*fac; wd=wdot(AA); h=np.zeros(2); N=psum(F,g['px'],g['py'],g['pz'],g['xc'],g['yc'],g['ts'],g['ex'].astype('i8'),AA,nA,dL,nL,h,h,wd,24); Dm=psum(D,g['px'],g['py'],g['pz'],g['xi'],g['yi'],g['ti'],g['ei'].astype('i8'),AA,nA,dL,nL,h,h,wd,24)*9; return N,Dm
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t=time.time(); AA=np.arange(54000,140001,75.); dL=np.radians(0.1); F=np.concatenate([np.load(RH+'F2/%02d.npy'%j) for j in js]); D0=np.concatenate([np.load(RH+'F2/D%02d.npy'%j) for j in js]); g=geomv(js)
    for fac in [float(a) for a in sys.argv[2:]]:
        N,D=mapsf(js,AA,dL,F,D0,fac,g); Z,s,m=norm(N,D); ZL,SL=lnorm(N,D,AA,dL); Zm=np.where((Z>-8)&(ZL>-8),np.sign(Z)*np.minimum(np.abs(Z),np.abs(ZL)),0); res=dict(v=v,fac=fac)
        for sg,nm in ((1,'pos'),(-1,'neg')):
            W=sg*Zm; mx=(W==maximum_filter(W,size=(5,15),mode=('nearest','wrap')))&(W>3.0); i,l=np.nonzero(mx); p=np.sort(W[i,l])[::-1]; res[nm]=[round(float(x),3) for x in p[:400]]; res[nm+'_pk']=np.stack([W[i,l],AA[i],l*0.1,sg*(N/np.maximum(D,1e-9))[i,l]],1).round(4).tolist()
        print(v,fac,'max %.2f %.2f'%(res['pos'][0],res['neg'][0]),'n>4 %d %d'%(sum(x>4 for x in res['pos']),sum(x>4 for x in res['neg'])),'n>4.5 %d %d'%(sum(x>4.5 for x in res['pos']),sum(x>4.5 for x in res['neg'])),'%.0f s'%(time.time()-t),flush=True)
        json.dump(res,open(os.path.expanduser('work/wA/out/fa_v%d_%+.2f.json'%(v,fac)),'w'))
