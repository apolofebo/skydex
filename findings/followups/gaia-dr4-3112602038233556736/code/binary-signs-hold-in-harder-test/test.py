"""Binary or pulsating star? Joint fit of ZTF (two filters) and Gaia G. Controls: made-up periods; recovery of an added binary signal."""
import numpy as np,pandas as pd,json,sys
F2=28.515324;F1=F2/2;T0=2458543.09266;PR=json.load(open('pred.json'))
s=pd.read_csv('star.csv');p=pd.read_csv('par.csv');g=p[(p.band=='Gaia_G')&(p.outlier_flag==0)]
def data(col='cor',flags=True):
    D={}
    for b,k in(('zg','g'),('zr','r')):
        q=s[(s.filtercode==b)&(s.catflags.isin([0,32768]) if flags else s.catflags==0)];m=q[col].values*1e3;m=m-np.median(m);j=abs(m)<250;D[k]=(q.bjd.values[j],m[j],np.hypot(q.magerr.values[j]*1e3,q.eoff.fillna(.0).values[j]*1e3 if col=='cor' else 0))
    m=g.mag.values*1e3;D['G']=(g.bjd_tdb.values,m-np.median(m),g.mag_err.values*1e3);return D
def fit(t,y,e,fs):
    A=[np.ones_like(t)]
    for f in fs:a=2*np.pi*f*(t-T0);A+=[np.cos(a),np.sin(a)]
    A=np.stack(A,1);w0=1/e
    for it in range(6):
        w=w0 if it==0 else w0*(abs(r*w0)<4)+1e-9;x=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];r=y-A@x
        lo,hi=0,200.                                # extra scatter so that the residuals match the errors
        for _ in range(30):
            j=(lo+hi)/2;c=np.median(abs(r)/np.hypot(e,j));lo,hi=(j,hi) if c>.6745 else (lo,j)
        w0=1/np.hypot(e,lo)
    k=w>1e-6;C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]))*max(1,(r[k]*w[k]@(r[k]*w[k]))/(k.sum()-A.shape[1]));return x[1:],C[1:,1:],int(k.sum())
def small(D,f1):   # cos1 sin1 cos3 sin3 (at f1, 3 f1) and the harmonic at 4 F1; main signal always fitted at F2
    R={}
    for k in D:x,C,n=fit(*D[k],(F2,f1,3*f1,2*F2));R[k]=(x[2:],C[2:,2:],n,x[:2],C[:2,:2])
    return R
def ev(R,use4=False):
    """chi2 gain and mean likelihood ratio of the binary models over no signal, both orientations"""
    ix=[0,1,2,3]+([4,5] if use4 else []);best=[];
    for m in PR:
        for sg in(1,-1):
            d=0
            for k in R:
                v=m[k];t=np.array([sg*v[0],sg*v[1],sg*v[3],0,v[4],0])[ix];x=R[k][0][ix];H=np.linalg.inv(R[k][1][np.ix_(ix,ix)]);d+=x@H@x-(x-t)@H@(x-t)
            best.append(d)
    b=np.array(best);return b.max(),np.log(np.mean(np.exp(b/2-b.max()/2)))+b.max()/2
def comb(R):
    P=sum(np.linalg.inv(R[k][1]) for k in R);C=np.linalg.inv(P);x=C@sum(np.linalg.inv(R[k][1])@R[k][0] for k in R);return x,C
if __name__=='__main__':
    O={}
    for nm,kw in(('corrected, all',{}),('corrected, clean flags',dict(flags=False)),('raw, clean flags',dict(col='mag',flags=False))):
        D=data(**kw);R=small(D,F1);x,C=comb(R);c=x[:4]@np.linalg.inv(C[:4,:4])@x[:4];a=ev(R);b=ev(R,True)
        print(nm,{k:R[k][2] for k in R});[print('  ',k,'main',np.hypot(*R[k][3]).round(2),'+-',(R[k][4][0,0]**.5).round(2),'small',R[k][0].round(2),'+-',(R[k][1].diagonal()**.5).round(2)) for k in R]
        print('   joint cos1 sin1 cos3 sin3 cos4 sin4',x.round(2),'+-',(C.diagonal()**.5).round(2),'chi2(4) %.1f'%c,'best gain %.1f lnB %.2f'%a,'with 4th %.1f %.2f'%b)
        ag,ar=[np.hypot(*R[k][3]) for k in 'gr'];eg,er=[R[k][4][0,0]**.5 for k in 'gr'];print('   g/r %.3f +- %.3f'%(ag/ar,ag/ar*np.hypot(eg/ag,er/ar)));O[nm]=dict(joint=x.tolist(),err=(C.diagonal()**.5).tolist(),chi2=c,gain=a,gain4=b,ratio=[ag/ar,ag/ar*np.hypot(eg/ag,er/ar)],n={k:R[k][2] for k in R},main={k:[float(np.hypot(*R[k][3])),float(R[k][4][0,0]**.5)] for k in R},bands={k:[R[k][0].tolist(),(R[k][1].diagonal()**.5).tolist()] for k in R})
    D=data();rng=np.random.default_rng(2);z=[];y=[]
    for i in range(1500):
        f=F1+rng.uniform(-4,4)
        if min(abs(f-F1-np.arange(-4,5)*1.0027))<.01:continue
        R=small(D,f);x,C=comb(R);z.append((x[:4]@np.linalg.inv(C[:4,:4])@x[:4],*ev(R)))
    z=np.array(z);r=O['corrected, all'];O['controls']=dict(n=len(z),chi2_mean=z[:,0].mean(),share_chi2=float((z[:,0]>=r['chi2']).mean()),share_gain=float((z[:,1]>=r['gain'][0]).mean()),share_lnB=float((z[:,2]>=r['gain'][1]).mean()),lnB_pct=np.percentile(z[:,2],[5,50,95,99]).tolist(),gain_pct=np.percentile(z[:,1],[5,50,95,99]).tolist())
    # add a typical binary signal at made-up periods
    m=min(PR,key=lambda v:abs(v['inc']-60)+20*abs(v['M1']*v['q']-.8)+abs(v['T']-32000)/1e4+10*abs(v['M1']-.47));q=[]
    for i in range(120):
        f=F1+rng.uniform(-4,4);D2={}
        for k in D:t,yy,e=D[k];a=2*np.pi*f*(t-T0);D2[k]=(t,yy+m[k][0]*np.cos(a)+m[k][1]*np.sin(a)+m[k][3]*np.cos(3*a),e)
        q.append(ev(small(D2,f)))
    q=np.array(q);O['injected']=dict(model=m,gain_pct=np.percentile(q[:,0],[5,16,50,84,95]).tolist(),lnB_pct=np.percentile(q[:,1],[5,16,50,84,95]).tolist());print(O['controls'],O['injected']);json.dump(O,open('test.json','w'),indent=1,default=float)
