"""Eclipse clock from ASAS-SN alone (2012-2026, no TESS). Shape, period and zero are free; the size A of Gaia's light-time curve is free."""
import sys,json,numpy as np,pandas as pd
from tess import C,PI
from score import shp
def load(tic):
    d=pd.read_csv(f'asassn_{tic}.csv');d['bjd']=d.t+2457000;d['z']=d.set.astype(str)+'_'
    d['yr']=((d.bjd-2450000)//365.25).astype(int);d['z2']=d.z+d.yr.astype(str);d=d[d.groupby('z2').mag.transform('size')>15];d['m']=d.mag-d.groupby('z2').mag.transform('median')
    d['s']=d.groupby('z').m.transform(lambda v:1.4826*np.median(abs(v-np.median(v))));return d[(d.s<.15)&(abs(d.m)<1.2)]
class Clock:
    def __init__(o,tic,H=16):
        d=load(tic);o.tic=tic;o.t=d.bjd.values-2457000;o.m=d.m.values;o.z=pd.factorize(d.z2)[0];o.H=H;o.b=(d.band=='V').values;o.P=PI[tic];g=C.loc[tic];o.g=g
        o.A0=g.semi_amplitude_kms*g.outer_period_d*86400*(1-g.eccentricity**2)**.5/(2*np.pi*299792.458)/60
        o.w=np.ones(len(o.t));o.sig(d.s.values)
        for _ in range(3):
            r=o.fit(o.best()[0])[1];s=pd.Series(r).groupby(o.z).transform(lambda v:1.4826*np.median(abs(v))).values;o.sig(np.maximum(s,.008));o.w[:]=1;o.w[abs(r)>4*s]=0
    def sig(o,s):o.s=s
    def shape(o,f=0,P=None):g=o.g;P=P or g.outer_period_d;return shp(o.t,P,g.t_periastron_btjd+f*g.outer_period_d,g.eccentricity,np.radians(g.arg_periastron_deg))
    def fit(o,x,f=0,S=None):
        """x = (period offset, delay size in min)"""
        S=o.shape(f) if S is None else S;a=2*np.pi*np.outer((o.t-x[1]*S/1440)/(o.P+x[0]*1e-6),np.arange(1,o.H+1));B=np.hstack([np.cos(a),np.sin(a)])
        W=o.w/o.s;n=o.z.max()+1;sw=np.bincount(o.z,W**2,n)+1e-9
        B=B-np.array([np.bincount(o.z,W**2*c,n)/sw for c in B.T]).T[o.z];y=o.m-(np.bincount(o.z,W**2*o.m,n)/sw)[o.z];q=np.linalg.lstsq(B*W[:,None],y*W,rcond=None)[0];r=y-B@q;return ((r*W)**2).sum(),r,q
    def best(o,f=0,A=None,S=None,x0=None):
        """scan of period offset, then parabola; A fixed or free"""
        from scipy.optimize import minimize
        S=o.shape(f) if S is None else S
        if x0 is None:
            c=[(o.fit((p,A or 0),S=S)[0],p) for p in np.arange(-24,24.1,2)*(o.P/1.)**2];x0=min(c)[1]
        if A is not None:
            r=minimize(lambda x:o.fit((x[0],A),S=S)[0],[x0],method='Nelder-Mead',options=dict(initial_simplex=[[x0-1],[x0+1]],xatol=.01,fatol=.05));return (r.x[0],A),r.fun
        b=None
        for a in(0,):
            r=minimize(lambda x:o.fit(x,S=S)[0],[x0,a],method='Nelder-Mead',options=dict(initial_simplex=[[x0,a-4],[x0+1,a+4],[x0-1,a+4]],xatol=.02,fatol=.05))
            if b is None or r.fun<b[1]:b=(r.x,r.fun)
        return b
if __name__=='__main__':
    R={}
    for tic in ([int(sys.argv[1])] if len(sys.argv)>1 else C.index):
        k=Clock(tic);x0,c0=k.best(A=0.);x,c=k.best(x0=x0[0]);n=k.w.sum();sc=c/n
        # error of A from the curve of chi2
        h=2.;e=h*np.sqrt(sc/max((min(k.fit((p,x[1]+h))[0] for p in np.arange(-3,3.1,.25)+x[0])-c),.1))
        F=np.arange(.04,1,.04);cs=[];As=[]
        for f in F:q=k.best(f,x0=x0[0]);cs.append((c0-q[1])/sc);As.append(q[0][1])
        cs=np.array(cs);d=(c0-c)/sc;R[tic]=dict(n=int(n),span=[k.t.min(),k.t.max()],A0=k.A0,A=x[1],e=e,drop=d,P=k.P+x[0]*1e-6,shift=F.tolist(),shift_drop=cs.tolist(),shift_A=As,sc=sc)
        print(tic,'n %d %.0f-%.0f sig %.3f'%(n,k.t.min(),k.t.max(),np.median(k.s)),'Gaia size %.1f; ASAS-SN size %.1f +- %.1f min; drop %.1f; P %.7f (TESS %.7f)'%(k.A0,x[1],e,d,R[tic]['P'],k.P),'| moved phases as good: %d/%d best %.1f'%((cs>=d).sum(),len(cs),cs.max()),flush=True)
    json.dump({str(a):b for a,b in R.items()},open('asn%s.json'%(sys.argv[1] if len(sys.argv)>1 else ''),'w'))
