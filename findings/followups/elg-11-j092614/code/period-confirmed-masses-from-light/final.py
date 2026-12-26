"""Eclipse lengths and flat floor, other shapes tested, Gaia velocities, masses from star models, dates, plotted points."""
import numpy as np,json,csv,pandas as pd,os
from scipy.optimize import least_squares
from astropy.time import Time
import shape as s
P,TA,TB=s.P,s.TA,s.TB;J=json.load(open('shape.json'));p=np.array(J['best']);O={}
q=p.copy();q[9:]=1;t=np.arange(-.4,.4,.0005)
for nm,c in(('narrow',TA),('wide',TB)):
    z=s.sepn(c+t,p[3],p[4],p[2],TA+p[7]);r1=p[0]/(1+p[1]);r2=p[0]-r1;full=24*(z<p[0]).sum()*.0005;flat=24*(z<abs(r1-r2)).sum()*.0005;O[nm]=dict(full_h=full,one_inside_other_h=flat);print(nm,O[nm])
# observed floor of the wide eclipse, sector 60
sec,tt,f,sg,_,_=s.X[3];u=(tt-TB)*24;O['floor']=[(float(a),float(np.mean(f[(u>=a)&(u<a+.25)])),float(np.std(f[(u>=a)&(u<a+.25)])/((u>=a)&(u<a+.25)).sum()**.5)) for a in np.arange(-1.25,1.25,.25)];print('floor',[(a,round(b,3),round(c,3)) for a,b,c in O['floor']])
# best fit with eccentricity forced to the entry's values
sc=np.array([.002,.1,.003,.01,.02,.05,.05,.001,.005,.02,.02,.05])
def mis(e):
    best=9e9;free=[0,1,2,3,5,6,7,8,9,10,11]
    for h0 in(-.41,-.44,-.39):
        def full(y):x=p.copy();x[3]=h0;x[free]+=y*sc[free];x[4]=np.sqrt(max(e*e-x[3]**2,1e-6));return x
        b=p.copy();b[3]=h0;fn=lambda y:np.r_[np.concatenate([(s.X[i][2]-s.model(full(y),i))/s.X[i][3] for i in range(4)]),s.pri(full(y))]
        r=least_squares(fn,np.zeros(11),loss='soft_l1',f_scale=3,bounds=((s.lo-1e-6-b)[free]/sc[free],(s.hi+1e-6-b)[free]/sc[free]));best=min(best,2*r.cost)
    return best
O['misfit_at_e']={str(e):mis(e) for e in(.6436,.6734,p[4] and float(np.hypot(p[3],p[4])))};print('misfit by eccentricity',O['misfit_at_e'])
# Gaia velocities
d=pd.read_csv('rv.csv');v=d.v[np.isfinite(d.v)];O['gaia_v']=dict(rows=len(d),valid=int(d.valid.astype(str).str.lower().eq('true').sum()),with_value=len(v),beyond_100=int((abs(v)>100).sum()),vmin=float(v.min()),vmax=float(v.max()));print(O['gaia_v'])
# masses: the eclipses fix (R1+R2)/a, so each mass predicts a size; star models give another; they cross at one mass
def iso(f):
    a=[l.split() for l in open(f) if l.strip()];hd=[r for r in a if r[0]=='#' and 'log10_isochrone_age_yr' in r][0][1:];D=np.array([r for r in a if r[0]!='#'],float);return {n:D[:,hd.index(n)] for n in('log10_isochrone_age_yr','star_mass','log_Teff','log_R','log_L','phase')}
if not os.path.isdir('mist'):
    import subprocess;os.makedirs('mist');subprocess.run('curl -sfL https://waps.cfa.harvard.edu/MIST/data/tarballs_v1.2/MIST_v1.2_vvcrit0.0_basic_isos.txz | tar xJ -C mist',shell=True,check=True)
O['models']=[]
for fe in('m0.50','m0.25','p0.00','p0.25'):
    D=iso(f'mist/MIST_v1.2_vvcrit0.0_basic_isos/MIST_v1.2_feh_{fe}_afe_p0.0_vvcrit0.0_basic.iso')
    for age in(9.,9.5,9.7,10.):
        w=(abs(D['log10_isochrone_age_yr']-age)<.01)&(D['phase']<1);m=D['star_mass'][w];R=10**D['log_R'][w];g=np.linspace(.45,.95,2001);r=np.interp(g,m,R);need=.5*J['s'][2]*4.2083*P**(2/3)*(2*g)**(1/3);i=abs(r-need)[(g>.45)].argmin();L=10**np.interp(g[i],m,D['log_L'][w]);T=10**np.interp(g[i],m,D['log_Teff'][w]);O['models'].append((fe,round(10**(age-9),1),g[i],r[i],T,2*L,g[i+20]-g[i],(r-need)[i]));print(fe,'%.1f Gyr: mass %.3f radius %.3f T %.0f total L %.3f'%(10**(age-9),g[i],r[i],T,2*L))
a=4.2083*P**(2/3)*1.44**(1/3);e=J['e'][2];O['for_0.72']=dict(a=a,R1=a*J['s'][2]/(1+J['ratio'][2]),R2=a*J['s'][2]*J['ratio'][2]/(1+J['ratio'][2]),closest=a*(1-e),K=212.9*.72/1.44**(2/3)*P**(-1/3)/np.sqrt(1-e*e));print(O['for_0.72'])
f=lambda j:Time(j+2457000,format='jd').iso[:16];O['next']=[(n,f(TA+n*P),f(TB+n*P)) for n in range(70,77)];print(O['next'])
R=[]
for i,(sec,tt,ff,sg,ex,S_) in enumerate(s.X):
    if S_==40 and sec:continue
    c=(TB if sec else TA);k=p[9+i] if i<3 else 1;R+=[(int(sec),S_,round(24*(x-c),3),round(1-(1-y)/k,4)) for x,y in zip(tt,ff)]
R=[r for r in R if r[0]==0]+[r for r in R if r[0]==1][::2];csv.writer(open('folded.csv','w')).writerows([('wide','sector','hours','light')]+R)
json.dump(O,open('final.json','w'),indent=1,default=float)
