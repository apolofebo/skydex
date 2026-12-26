from photometry import *
import glob
rng=np.random.default_rng(1);SE={'S1-13':(1,13),'S27-39':(27,39),'S62-69':(62,69),'S87-98':(87,98)}
def fold(R,P_,T,sel=None,par=None):
    """nearest grid test to every predicted transit; returns weighted mean, err, n"""
    k=np.round((R[:,1]-T)/P_);dt=abs(R[:,1]-T-k*P_);m=dt<=.0101
    if sel is not None:m&=sel
    if par is not None:m&=(k%2==par)
    r=R[m];kk=k[m];_,i=np.unique(kk*200+r[:,0],return_index=True);r=r[i];w=r[:,3]**-2
    return (w*r[:,2]).sum()/w.sum(),w.sum()**-.5,len(r)
out={}
for f in sorted(glob.glob('R_*.npy')):
    R=np.load(f);sd=1.4826*np.median(abs(R[:,2]-np.median(R[:,2])));
    # inflate errors per sector to the observed scatter
    for s in np.unique(R[:,0]):
        m=R[:,0]==s;z=R[m,2]/R[m,3];R[m,3]*=max(1,1.4826*np.median(abs(z-np.median(z))))
    N=[]
    for i in range(4000):
        p=rng.uniform(3.6,4.4);t=T0+rng.uniform(0,p)
        if abs(p/P-1)<2e-3:continue
        a=fold(R,p,t);N.append((a[0],a[0]/a[1]))
    N=np.array(N);d=fold(R,P,T0);o=dict(depth=d,null_sd=N[:,0].std(),null_mean=N[:,0].mean(),null_snr_sd=N[:,1].std(),frac=(N[:,0]>=d[0]).mean(),n=len(N))
    for n,(a,b) in SE.items():o[n]=fold(R,P,T0,(R[:,0]>=a)&(R[:,0]<=b))
    e,q=fold(R,P,T0,None,0),fold(R,P,T0,None,1);o['even'],o['odd']=e,q;o['oe_sig']=(q[0]-e[0])/np.hypot(q[1],e[1])/N[:,1].std()
    o['half']=fold(R,P,T0+P/2);out[f]=o;print(f,{k:(tuple(round(float(x),2) for x in v) if isinstance(v,tuple) else round(float(v),4)) for k,v in o.items()},flush=True)
json.dump(out,open('controls.json','w'),indent=1,default=float)
# injections into the light curve at other phases
z=np.load(C+'l375.npz');L=[(s,z['t'][z['s']==s],z['y'][z['s']==s]) for s in np.unique(z['s'])]
rec=[]
R0=np.load('R_base.npy')
for j in range(4):
    T=T0+P*(.17+.2*j);LL=[(s,t,y*(1-1100e-6*(abs((t-T+P/2)%P-P/2)<D/2))) for s,t,y in L]
    LL=[(s,t,y) for s,t,y in LL];R1=tests(LL);rec.append(fold(R1,P,T)[0]-fold(R0,P,T)[0])
print('injected 1100 ppm recovered',np.round(rec))
