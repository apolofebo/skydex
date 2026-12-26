"""Signals at the supposed orbital period (twice the visible one) in ZTF, Gaia and TESS; errors from scatter; controls at periods nearby."""
import numpy as np,pandas as pd,json
F2=28.515324;F1=F2/2;T0=2458543.09266
d=pd.read_csv('par.csv');d=d[d.outlier_flag==0];KEY='psf'
def tess(s,key):
    z=np.load(f's{s}.npz');t=z['t']+2457000;f=z[key];bg=z['bg'];k=np.isfinite(f)&(bg<np.quantile(bg,.9));t,f=t[k],f[k]
    ex={7:1800,33:600}.get(s,200)/86400;seg=np.floor(t/.5);o=[]     # trend: line per half day, together with nothing else
    for u in np.unique(seg):
        m=seg==u
        if m.sum()<15*(1 if s==7 else 2):continue
        x=t[m]-t[m].mean();c=np.polyfit(x,f[m],1);r=f[m]-np.polyval(c,x);o.append((t[m],r))
    t=np.concatenate([a for a,_ in o]);r=np.concatenate([b for _,b in o]);sd=1.4826*np.median(abs(r-np.median(r)));k=abs(r)<4*sd;return t[k],-1085.7*r[k],ex
def sets(key='psf'):
    S={}
    for b,q in d.groupby('band'):
        m=q.mag.values*1e3;S[b]=(q.bjd_tdb.values,m-np.median(m),q.mag_err.values*1e3,0.)
    for s in(7,33,87,111):t,y,ex=tess(s,key);S[f'TESS{s}']=(t,y,np.ones(len(t)),ex)
    return S
sinc=lambda f,ex:np.sinc(f*ex)
def fit(t,y,e,ex,f1=F1,freqs=(1,2,3,4),own=True):
    """cos and sin at multiples of f1; the strong signal always at 2 F1. Errors rescaled to the real scatter."""
    A=[np.ones_like(t)];a=2*np.pi*F2*(t-T0)
    for g in((F1*2,F1*4) if not own else ()):A+=[np.cos(2*np.pi*g*(t-T0))*sinc(g,ex),np.sin(2*np.pi*g*(t-T0))*sinc(g,ex)]
    for k in freqs:A+=[np.cos(2*np.pi*k*f1*(t-T0))*sinc(k*f1,ex),np.sin(2*np.pi*k*f1*(t-T0))*sinc(k*f1,ex)]
    A=np.stack(A,1);w=1/e
    for it in range(4):
        x,*_=np.linalg.lstsq(A*w[:,None],y*w,rcond=None);r=y-A@x
        if it==0:s2=max(np.median((r*w)**2)/.455,1e-9);w0=1/np.sqrt(e*e*s2)
        w=w0*(abs(r*w0)<4)+1e-9
    C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))*max(1,((r*w)[w>1e-6]**2).mean());return x,C,int((w>1e-6).sum())
def joint(S,names,**k):
    P=0;b=0
    for n in names:x,C,_=fit(*S[n],**k);H=np.linalg.inv(C[1:,1:]);P=P+H;b=b+H@x[1:]
    C=np.linalg.inv(P);return C@b,C
if __name__=='__main__':
    S=sets();O={}
    print('cos1 sin1 cos2 sin2 cos3 sin3 cos4 sin4 (mmag)')
    for n in S:x,C,N=fit(*S[n]);print(n,N,np.round(x[1:],2),'+-',np.round(C.diagonal()[1:]**.5,2));O[n]=[x[1:].tolist(),(C.diagonal()[1:]**.5).tolist(),N]
    for key in('psf','ap1.0','ap1.6'):
        x,C=joint(sets(key),['TESS7','TESS33','TESS87','TESS111']);print('TESS',key,np.round(x,2),'+-',np.round(C.diagonal()**.5,2));O['TESS '+key]=[x.tolist(),(C.diagonal()**.5).tolist()]
    G=[n for n in S if 'TESS' not in n]
    for nm,l in(('ground+Gaia',G),('all',list(S))):x,C=joint(S,l);print(nm,np.round(x,2),'+-',np.round(C.diagonal()**.5,2));O[nm]=[x.tolist(),(C.diagonal()**.5).tolist()]
    json.dump(O,open('harm.json','w'),indent=1)
