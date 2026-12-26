"""Eclipse clock from ASAS-SN alone for one star of the entry. Shape (H harmonics) and period free; the delay is A x the entry's predicted curve."""
import sys,os,json,numpy as np,pandas as pd
sys.path.insert(0,'entry')
from check import predicted
from scipy.optimize import minimize_scalar
CAT=pd.read_csv('entry/catalog.csv').set_index('tic',drop=False);ET=pd.read_csv('entry/eclipse_times.csv')
def curve(tic,t,f=0,**kw):
    o=CAT.loc[tic].to_dict();o['t_periastron_btjd']+=f*o['outer_period_d'];o.update(kw);return predicted(np.asarray(t,float),o)
def period(tic):
    """pair period with the entry's curve removed (TESS times of the entry, main eclipses)"""
    e=ET[(ET.tic==tic)];P=CAT.loc[tic].pair_period_d;y=e.time_btjd.values-curve(tic,e.time_btjd.values);n=e.cycle_index.values;k=e.eclipse_type.values
    X=np.column_stack([np.ones(len(n)),n]+([k] if k.any() else []));q=np.linalg.lstsq(X,y,rcond=None)[0];return q
def load(tic):
    f=f'asassn_{tic}.csv'
    if not os.path.exists(f):
        d=pd.read_csv(f'{tic}/v3.csv',comment='#');d=d[(d.detected==1)&(d.quality==0)&(d.mag<20)].copy();d['set']=pd.factorize(d.camera+d.field.astype(str)+d.band+d.curve.astype(str))[0];d['t']=(d.bjd-2457000).round(5);d['mag']=d.mag.round(4);d=d[['t','mag','set','band']];d=d[d.groupby('set').mag.transform('size')>40];d.to_csv(f,index=False)
    d=pd.read_csv(f);d['z']=d.set.astype(str)+'_'+(d.t//365.25).astype(int).astype(str);d=d[d.groupby('z').mag.transform('size')>15].copy();d['m']=d.mag-d.groupby('z').mag.transform('median');d['s']=d.groupby('set').m.transform(lambda v:1.4826*np.median(abs(v-np.median(v))));return d[(d.s<.15)&(abs(d.m)<1.2)]
class K:
    def __init__(o,tic,H=24,data=None):
        d=load(tic);o.tic=tic;o.H=H;o.t=d.t.values;o.m=d.m.values;o.z=pd.factorize(d.z)[0];o.s=d.s.values;o.w=np.ones(len(d));q=period(tic);o.P=q[1]*(2 if (ET[ET.tic==tic].eclipse_type==1).any() and abs(q[1]*2-CAT.loc[tic].pair_period_d)<.01 else 1);o.T=q[0];o.C=curve(tic,o.t)
        for _ in range(3):
            x=o.best(o.C)[0];r=o.fit(x,o.C)[1];o.s=np.maximum(pd.Series(r).groupby(o.z).transform(lambda v:1.4826*np.median(abs(v))).values,.005);o.w=(abs(r)<4*o.s)*1.;o.w[(r<0)&(r<-4*o.s)]=0
    def fit(o,dp,D):
        a=2*np.pi*np.outer((o.t-D-o.T)/(o.P+dp*1e-6),np.arange(1,o.H+1));B=np.hstack([np.cos(a),np.sin(a)]);W=o.w/o.s;n=o.z.max()+1;sw=np.bincount(o.z,W**2,n)+1e-9;B=B-np.array([np.bincount(o.z,W**2*c,n)/sw for c in B.T]).T[o.z];y=o.m-(np.bincount(o.z,W**2*o.m,n)/sw)[o.z];q=np.linalg.lstsq(B*W[:,None],y*W,rcond=None)[0];r=y-B@q;return ((r*W)**2).sum(),r,q
    def best(o,D,w=60,step=6):
        g=np.arange(-w,w+1,step)*(o.P/3.5)**2;c=[o.fit(p,D)[0] for p in g];p=g[int(np.argmin(c))];r=minimize_scalar(lambda p:o.fit(p,D)[0],bounds=(p-step*1.5,p+step*1.5),method='bounded',options=dict(xatol=.1));return r.x,r.fun
    def size(o,C,g=np.arange(-1.5,2.51,.5)):
        """best size A of curve C"""
        v=np.array([o.best(a*C)[1] for a in g]);j=int(np.clip(v.argmin(),1,len(g)-2));f=np.polyfit(g[j-1:j+2],v[j-1:j+2],2);a=-f[1]/2/f[0];c=min(o.best(a*C)[1],v.min());return a,(v.min()/o.w.sum()/f[0])**.5,c
if __name__=='__main__':
    for tic in [int(a) for a in sys.argv[1:]]:
        k=K(tic);n=k.w.sum();s=k.best(0*k.C)[1];g=k.best(k.C);c=g[1]/n;a=k.size(k.C);q=k.fit(g[0],k.C)[2]
        ph=np.linspace(0,1,201)[:-1];A=2*np.pi*np.outer(ph,np.arange(1,k.H+1));v=np.hstack([np.cos(A),np.sin(A)])@q
        print(tic,'n %d, %.0f to %.0f, scatter %.3f'%(n,k.t.min(),k.t.max(),np.median(k.s)),'P %.7f'%(k.P+g[0]*1e-6),'(TESS %.7f)'%k.P,'depth main %.3f second %.3f'%(max(v[:6].max(),v[-6:].max())-np.median(v),v[90:110].max()-np.median(v)),'curve half-range %.1f min'%(np.ptp(k.C)*720))
        print('   chi2 gain over steady: entry curve %.1f; best size %.2f+-%.2f gain %.1f'%((s-g[1])/c,a[0],a[1],(s-a[2])/c),flush=True)
        F=np.arange(.05,1,.05);mv=np.array([(s-k.best(curve(tic,k.t,f))[1])/c for f in F]);print('   moved phases',mv.round(),'as good %d of %d'%((mv>=(s-g[1])/c).sum(),len(F)),flush=True)
        PO=CAT.loc[tic].outer_period_d;R=[]
        for p in np.r_[PO,PO*np.exp(np.random.default_rng(1).uniform(-.7,.7,60))]:R.append((p,(s-k.best(curve(tic,k.t,outer_period_d=p))[1])/c))
        R=np.array(R);print('   other outer periods (same curve, random): best',R[1:][np.argsort(-R[1:,1])][:4].round(1).tolist(),'as good %d of 60'%(R[1:,1]>=R[0,1]).sum(),flush=True)
