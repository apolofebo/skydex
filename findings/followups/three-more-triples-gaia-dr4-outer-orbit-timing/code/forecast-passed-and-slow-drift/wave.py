"""TIC 101816646 / 273241608: all eclipse clocks on one time axis; Gaia's outer curve plus a second, longer wave."""
import sys,json
from asn import *
from scipy.optimize import minimize,least_squares
from score import kep
tic=int(sys.argv[1]);A,Q=({101816646:(6.4,3.83),273241608:(5.7,-2.22)})[tic];g=C.loc[tic]
cur=lambda t:shp(t,g.outer_period_d,g.t_periastron_btjd,g.eccentricity,np.radians(g.arg_periastron_deg))
def measure():
    k=Clock(tic);U=lambda t:((t-2000)/1000)**2;S=A*cur(k.t)+Q*U(k.t)
    r=min((minimize(lambda x:k.fit((x[0],1.),S=S)[0],[p],method='Nelder-Mead',options=dict(initial_simplex=[[p-1],[p+1]],xatol=.01,fatol=.05)) for p in(-10,-5,0,5,10)),key=lambda r:r.fun);dP=r.x[0];P=k.P+dP*1e-6;q=k.fit((dP,1.),S=S)[2]
    # reference clock: ASAS-SN shape, zero at t=0, period PR
    PR=k.P;B=[]
    def add(s,t,m,z,e):
        if len(t)<12:return
        base=(t*(P/PR-1))*0
        def f(d):
            # phase = (t - delay)/PR with delay = d + local change of curve only
            loc=A*(cur(t)-cur(np.array([t.mean()]))[0]);a=2*np.pi*np.outer((t-(d+loc)/1440)/PR,np.arange(1,k.H+1));v=np.hstack([np.cos(a),np.sin(a)])@q;W=np.ones(len(t))/e**2;n=z.max()+1
            for _ in range(5):
                c=np.bincount(z,W,n)+1e-12;V=v-(np.bincount(z,W*v,n)/c)[z];y=m-(np.bincount(z,W*m,n)/c)[z];b=np.clip((W*V*y).sum()/(W*V*V).sum(),.6,1.6);rr=(y-b*V)/e;W=1/np.maximum(1,abs(rr)/2)/e**2
            return (np.minimum(rr**2,16)).sum()
        # expected position from the smooth model, search +-60 min (ASAS-3: +-250)
        c0=(t.mean()*(P/PR-1))*1440+0.;c0=((c0+PR*720)%(PR*1440))-PR*720;w=250 if s=='ASAS-3' else 60
        G=np.arange(c0-w,c0+w,1.);c=np.array([f(d) for d in G]);j=c.argmin();gg=G[max(0,j-4):j+5];cc=np.polyfit(gg,c[max(0,j-4):j+5],2);er=(max(c.min()/len(t),1)/max(cc[0],1e-4))**.5;B.append((s,t.mean(),-cc[1]/2/cc[0],er,len(t)));print('  %s %.0f %.1f +- %.1f n=%d'%B[-1],flush=True)
    b=np.floor(k.t/180)
    for y in np.unique(b):
        i=(b==y)&(k.w>0)
        if i.sum()>100:add('ASAS-SN',k.t[i],k.m[i],pd.factorize(k.z[i])[0],k.s[i])
    d=pd.read_csv(f'{tic}/gphot.csv');d=d[d.m.notna()];gt=d.t.values+2455197.5-2457000;gm=d.m.values
    b=np.floor(gt/300)
    for y in np.unique(b):i=b==y;add('Gaia',gt[i],gm[i],np.zeros(i.sum(),int),np.full(i.sum(),.008))
    if tic==101816646:
        x=[l.split() for l in open(f'{tic}/asas.txt') if l[0]!='#' and l.strip()];x=np.array([(float(a[0])-7000,float(a[2])) for a in x if a[11] in'AB' and float(a[2])<20]);x=x[abs(x[:,1]-np.median(x[:,1]))<.8]
        for a,b_ in zip(*(lambda c:(c[:-1],c[1:]))(np.linspace(x[:,0].min(),x[:,0].max()+1,6))):i=(x[:,0]>=a)&(x[:,0]<b_);add('ASAS-3',x[i,0],x[i,1],np.zeros(i.sum(),int),np.full(i.sum(),.08))
    B=pd.DataFrame(B,columns=['src','t','oc','e','n'])
    D=pd.read_csv('tess_times.csv');D=D[(D.tic==tic)];T=pd.DataFrame(dict(src='TESS',t=D.btjd,oc=D.oc_min,e=D.err,n=1));return pd.concat([B,T],ignore_index=True),PR
import os
if os.path.exists(f'clock_{tic}.csv'):B=pd.read_csv(f'clock_{tic}.csv')
else:B,PR=measure();B.to_csv(f'clock_{tic}.csv',index=False)
t,y=B.t.values,B.oc.values;s=np.hypot(B.e,1.);tess=(B.src=='TESS').values*1.
def lin(cols):
    X=np.c_[np.ones(len(t)),t/1000,tess][:, :3];X=np.column_stack([X]+cols);W=1/s.values;q=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0];return (((y-X@q)*W)**2).sum(),q,X@q
def wave(P2,e,T):E=kep(2*np.pi*(t-T)/P2,e);return [np.cos(E)-e,np.sin(E)]
print(tic,'points',len(t));c0=lin([])[0];c1=lin([cur(t)])[0];c2=lin([cur(t),(t/1000-2)**2])
print('steady %.0f | Gaia curve %.0f | + parabola %.0f'%(c0,c1,c2[0]))
S=[]
for P2 in np.exp(np.linspace(np.log(1500),np.log(20000),40)):
    c=lin([cur(t),np.cos(2*np.pi*t/P2),np.sin(2*np.pi*t/P2)]);S.append((P2,c[0],np.hypot(*c[1][-2:]),c[1][3]))
S.sort(key=lambda a:a[1]);print('round second orbit: best (period d, chi2, size min, Gaia-curve size)');[print('   ',*np.round(a,1)) for a in S[:9]]
best=None
for P2,*_ in S[:12:2]:
    for e in(.2,.5):
        for T in np.arange(0,1,.125)*P2:
            f=lambda x:lin([cur(t)]+wave(np.exp(x[0]),min(max(x[1],0),.9),x[2]))[0]+1e3*max(0,x[1]-.85)+1e3*max(0,-x[1]);r=minimize(f,[np.log(P2),e,T],method='Nelder-Mead',options=dict(maxiter=600))
            if best is None or r.fun<best.fun:best=r
x=best.x;c=lin([cur(t)]+wave(np.exp(x[0]),x[1],x[2]));print('oval second orbit: P %.0f d e %.2f T %.0f chi2 %.0f'%(np.exp(x[0]),x[1],x[2],c[0]),'terms',c[1].round(2),'points',len(t),'params 9')
r=y-c[2];print(B.assign(oc=y.round(1),res=r.round(1),e=s.round(1),t=t.round())[['src','t','oc','e','res']].to_string())
json.dump(dict(x=x.tolist(),q=c[1].tolist(),chi2=c[0]),open(f'wave_{tic}.json','w'))
