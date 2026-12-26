"""Period search in ZTF: string-free, order-based. Brightness ranks within each filter/field so that single deep fades do not rule. Controls: nights shuffled within each season."""
import numpy as np,pandas as pd,json
def load():
    d=pd.read_csv('ztf.csv');d=d[(d.catflags==0)&(d.magerr<.15)].copy();d['t']=d.hjd-2457000;d['y']=0.
    for o,g in d.groupby('oid'):d.loc[g.index,'y']=g.mag-np.percentile(g.mag,20)
    d['night']=np.floor(d.t).astype(int);return d.sort_values('t')
def nightly(d):
    g=d.groupby(['filtercode','night']).agg(t=('t','mean'),y=('y','median')).reset_index();g['s']=np.floor((g.t+100)/365.25).astype(int)
    g['r']=0.
    for (f,s),x in g.groupby(['filtercode','s']):g.loc[x.index,'r']=(x.y.rank()-.5)/len(x)-.5
    return g
def power(t,r,F,nh=2):
    """share of the scatter taken by a sine and its harmonics"""
    out=np.empty(len(F));r=r-r.mean();S=(r**2).sum()
    for i in range(0,len(F),800):
        f=F[i:i+800];C=[]
        for h in range(1,nh+1):
            a=2*np.pi*h*np.outer(f,t);C+=[np.cos(a),np.sin(a)]
        A=np.stack(C,-1);A=A-A.mean(1,keepdims=True);N=np.einsum('fti,ftj->fij',A,A);b=np.einsum('fti,t->fi',A,r);out[i:i+800]=np.einsum('fi,fi->f',b,np.linalg.solve(N,b[...,None])[...,0])/S
    return out
if __name__=='__main__':
    d=load();g=nightly(d);print(len(d),len(g),g.groupby(['filtercode','s']).size().unstack());F=np.arange(.02,2.,2e-5)
    rng=np.random.default_rng(1);O={}
    for flt in('zr','zg','all'):
        x=g if flt=='all' else g[g.filtercode==flt];t,r=x.t.values,x.r.values;p=power(t,r,F,1);i=np.argsort(p)[::-1];L=[]
        for j in i:
            if all(abs(F[j]-F[k])>1e-3 for k in L):L.append(j)
            if len(L)>6:break
        print(flt,len(x),[(round(1/F[j],4),round(p[j],3)) for j in L])
        M=[]
        for _ in range(40):
            y=r.copy()
            for s in x.s.unique():m=np.where(x.s==s)[0];y[m]=y[rng.permutation(m)]
            M.append(power(t,y,F[::2],1).max())
        print('   shuffled nights: highest %.3f median %.3f'%(max(M),np.median(M)),flush=True);O[flt]=dict(best=[(1/F[j],p[j]) for j in L],shuffled=M)
    json.dump(O,open('per.json','w'))
