"""k=+-2 waves of gamma as products of k=+-1 waves; own code. field f_k(lam)=sum_m z_m e^{i m lam}, a cos psi + b sin psi=Re[(a-ib)e^{i psi}]; use c=a-ib; at k family phase e^{i(m lam - k kappa t)} two-sided: c(-m,-k)=conj c(m,k)"""
import numpy as np,pickle
from data import load,NAME
rng=np.random.default_rng(8); I0=pickle.load(open('work/wC/fine_v1.pkl','rb'))['I0'][6]
D=load(ks=(-2,-1,1,2),M=60); M=60
def spec(j,k,mm=60):
    z=np.zeros(2*M+1,complex); e=np.full(2*M+1,np.nan)
    for m in range(-mm,mm+1):
        q=(m,k) if m>0 or (m==0 and k>0) else (-m,-k)
        if q in D and D[q][j,0]==D[q][j,0]:
            c=np.conj(D[q][j,0])/I0; z[m+M]=c if q==(m,k) else np.conj(c); e[m+M]=D[q][j,1].real/I0
    return z,e
def coh(y,x,w): return abs((w*np.conj(x)*y).sum())/np.sqrt((w*abs(x)**2).sum()*(w*abs(y)**2).sum())
for j,nm in enumerate(NAME):
    for K in (-2,2):
        z1,_=spec(j,K//2,50); y,e=spec(j,K); x=np.convolve(z1,z1)[M:3*M+1]; ms=np.arange(-M,M+1)
        z0=z1.copy(); z0[M+(6 if K<0 else 0)]=0; 
        o=[]
        for lo,hi in ((3,40),(3,15),(16,40)):
            g=(ms>=lo)&(ms<=hi)&np.isfinite(e)
            if g.sum()<5: continue
            for wn in ('flat','ivar'):
                w=1/(e[g]**2+(.3*np.median(abs(y[g])))**2) if wn=='ivar' else np.ones(g.sum()); c=coh(y[g],x[g],w); 
                r=np.array([coh(y[g]*np.exp(2j*np.pi*rng.random(g.sum())),x[g],w) for _ in range(3000)])
                # stricter null: randomise the phases of the k=+-1 waves, keep everything else
                r2=[]
                for _ in range(1500):
                    ph=rng.uniform(0,2*np.pi,2*M+1); q=z1*np.exp(1j*ph); r2.append(coh(y[g],np.convolve(q,q)[M:3*M+1][g],w))
                B=(w*np.conj(x[g])*y[g]).sum()/(w*abs(x[g])**2).sum(); o.append('%d-%d %s coh %.2f (p %.4f, 99.9%% %.2f; phase-random z1 p %.4f max %.2f) B %.2f@%+.0f'%(lo,hi,wn,c,(r>=c).mean(),np.percentile(r,99.9),(np.array(r2)>=c).mean(),max(r2),abs(B),np.degrees(np.angle(B))))
                if lo==3 and hi==40 and wn=='ivar':
                    # drop the strongest pair-contributor each time; and top y
                    t=[]
                    for q in np.argsort(-abs(z1))[:6]:
                        u=z1.copy(); u[q]=0; t.append('%d:%.2f'%(ms[q],coh(y[g],np.convolve(u,u)[M:3*M+1][g],w)))
                    o.append('   without z1(m): '+' '.join(t)); s=np.argsort(-w*abs(y[g])**2)[:5]; keep=np.ones(g.sum(),bool); keep[s]=False; o.append('without 5 strongest targets %.2f'%coh(y[g][keep],x[g][keep],w[keep]))
        print(nm,K,'\n   '+'\n   '.join(o),flush=True)
