"""Which way does the light centre move while the pair is in eclipse?"""
from pos import *
tt=d[:,0]+936.875;q=np.load('pos.npz');G=json.load(open('ground.json'))['B']
from ground import model,z
el=(1-10**(-.4*np.array(model(G[:7],tt,G[7]*z(tt)))));dm=q['dm'];used=np.where(np.isfinite(dm)&(el>.005),1-10**(-.4*np.nan_to_num(dm)),el);print('in eclipse',[(round(a,1),round(b,3),round(c,3),round(e_,3)) for a,b,c,e_ in zip(tt,el,dm,d[:,4]) if b>.005])
M=2*np.pi*(tt-TP_)/P if 0 else 2*np.pi*(tt-(Tp+936.875))/P;E=kep(M,e0);X,Y=np.cos(E)-e0,np.sqrt(1-e0**2)*np.sin(E);s,c=np.sin(d[:,1]),np.cos(d[:,1])
A0=base(d,0);O=np.array([s*X,s*Y,c*X,c*Y]).T
def go(dep,j=.05,ret=False,mask=None):
    y=d[:,3];w=1/np.hypot(d[:,4],j);k=np.ones(len(y),bool) if mask is None else mask
    A=np.c_[A0,O]
    for _ in range(5):b=np.linalg.lstsq(A[k]*w[k,None],y[k]*w[k],rcond=None)[0];r=y-A@b;k=k&(abs(r)<5*1.4826*np.median(abs(r[k])))
    p=O@b[-4:]
    A=np.c_[A0,O,p*dep]
    C=np.linalg.pinv((A[k]*w[k,None]).T@(A[k]*w[k,None]));b2=C@((A[k]*w[k,None]).T@(y[k]*w[k]));r2=y-A@b2
    if ret:return b,r,k,p
    return b2[-1],C[-1,-1]**.5,(((y-A0@b2[:6]-O@b2[6:10])*w)[k]**2).sum()*0+((r*w)[k]**2).sum()-((r2*w)[k]**2).sum(),r[k].std()
b,r,k,p=go(used,ret=True);print('n',k.sum(),'rms %.3f mas'%r[k].std(),'parallax',b[4].round(3),'a0',np.hypot(np.hypot(*b[-4:-2]),np.hypot(*b[-2:])).round(3)/1.3)
for j in(.03,.05,.1):print(j,'coefficient',go(used,j))
rng=np.random.default_rng(3);n=[go(rng.permutation(used))[0] for _ in range(1000)];print('shuffled sd %.2f'%np.std(n),'95%',np.percentile(n,[2.5,97.5]).round(2));print([(round(tt[i],1),round(used[i],3),round(p[i],2),round(r[i],3)) for i in np.where(used>.005)[0]])
