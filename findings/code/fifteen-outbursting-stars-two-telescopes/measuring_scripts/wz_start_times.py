"""start of four outbursts: first point above N sigma that stays above (3 in a row), and fitted starts F=a(t-t0)^n. 30-min points."""
import numpy as np,os,warnings; warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rng=np.random.default_rng(8)
W=[('AT 2025hop','at2025hop',91,3776.0,3779.4,3780.96,226.008235,-27.829864,'2025-04-18 11:20:51.6'),('AT 2019rj','at2019rj',6,1479.0,1484.0,1485.55,86.066,-23.50139,'2019-01-05 05:31:45'),('AT 2019box','at2019box',9,1544.6,1545.9,1547.40,156.484828,-46.635523,'2019-03-05 10:19:12'),('AT 2019sbx','at2019sbx',16,1753.0,1756.4,1757.71,328.06883,53.88361,'2019-10-05 19:24:57')]
geo=EarthLocation.from_geocentric(0,0,0,unit='m')
for n,c,s,q0,q1,tp,ra,de,disc in W:
    z=np.load(f'{B}/{c}/out/lc_{s:04d}.npz'); t,y=z['t'],z['tgt']; C=np.array([z[f'c{i}'] for i in range(12)]); k=(t>q0-.01)&(t<tp+.1); t,y,C=t[k],y[k],C[:,k]
    if s==91:
        b=np.floor((t-q0)/(1/48)); U=np.unique(b); m=[b==v for v in U]; m=[i for i in m if i.sum()>=5]; T=np.array([t[i].mean() for i in m]); Y=np.array([y[i].mean() for i in m]); C=np.array([[c_[i].mean() for i in m] for c_ in C])
    else: T,Y=t,y
    qk=T<q1; p1=np.polyfit(T[qk],Y[qk],1); p0=np.median(Y[qk]); out={}
    sc=SkyCoord(ra*u.deg,de*u.deg)
    def utc(x): 
        g=Time(x+2457000,format='jd',scale='tdb',location=geo); return (g-g.light_travel_time(sc,'barycentric')).utc
    D=Time(disc); lead=lambda x:(D-utc(x)).to_value('day')
    print(f'\n{n} S{s}: {qk.sum()} quiet points {q0}-{q1}; discovery {disc}')
    for nm,base in (('level',np.full(len(T),p0)),('line',np.polyval(p1,T))):
        R=Y-base; sg=1.4826*np.median(abs(R[qk]-np.median(R[qk]))); sd=R[qk].std(); sg=max(sg,sd); pk=np.median(R[(T>tp-.06)&(T<tp+.06)]); row=[]
        for N in (3,5,10):
            i=[i for i in range(len(T)-2) if (R[i:i+3]>N*sg).all()]; row.append((N,T[i[0]] if i else np.nan))
        print(f'  baseline {nm}: noise {sg:.2f} e-/s per point, peak {pk:.1f}; '+'; '.join(f'{N}s: {x:.3f} = {utc(x).iso[:16]}, lead {lead(x):.2f} d (T {20.44-2.5*np.log10(N*sg):.1f})' for N,x in row)); out[nm]=(R,sg,pk)
    fits=[]
    for nm in out:
        R,sg,pk=out[nm]
        for top in (.2,.35,.5):
            j=np.argmax(R>top*pk); e=np.arange(len(T))<j
            def f(p,TT,RR,fx=None): 
                nn=p[2] if fx is None else fx; d=np.clip(TT-p[0],0,None); return (p[1]*d**nn-RR)/sg
            best=None
            for t00 in np.arange(q1-.3,T[j]-.1,.1):
                for n0 in (1.5,2.5,4):
                    r=least_squares(f,[t00,pk*.5,n0],args=(T[e],R[e]),bounds=([q1-1.5,0,.7],[T[j],1e4,8]))
                    if best is None or r.cost<best.cost: best=r
            bs=[]
            mod=R[e]+f(best.x,T[e],R[e])*sg; res=R[e]-mod
            for _ in range(60):
                rr=least_squares(f,best.x,args=(T[e],mod+rng.choice(res,e.sum())),bounds=([q1-1.5,0,.7],[T[j],1e4,8])); bs.append(rr.x[0])
            r2=least_squares(lambda p:f(p,T[e],R[e],2.),[best.x[0],pk*.5,2.],bounds=([q1-1.5,0,.7],[T[j],1e4,8]))
            fits.append((best.x[0],np.std(bs),best.x[2],2*best.cost/(e.sum()-3),r2.x[0],2*r2.cost/(e.sum()-2)))
            print(f'  fit {nm}, up to {100*top:.0f}% of peak: t0 {best.x[0]:.3f} +- {np.std(bs):.3f}, n {best.x[2]:.1f}, chi2r {fits[-1][3]:.2f}; with n=2: t0 {r2.x[0]:.3f}, chi2r {fits[-1][5]:.2f}')
    a=np.array(fits); lo=(a[:,0]-a[:,1]).min(); hi=np.max(np.r_[(a[:,0]+a[:,1]),a[:,4]]); md=np.median(a[:,0]); print(f'  FITTED START median {md:.2f} = {utc(md).iso[:16]}, lead {lead(md):.2f} d; range {lo:.2f} to {hi:.2f} = lead {lead(lo):.2f} to {lead(hi):.2f} d')
    dt=np.diff(T); print('  largest gap between points in the rise %.2f d'%dt[(T[1:]>q1)].max())
