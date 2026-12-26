"""Companion mass and tilt with every input uncertainty carried through: brightness wave alone, spin alone, both. Run after audit.py."""
import numpy as np,json
R=json.load(open('results.json'));rng=np.random.default_rng(11);N=400000;O={}
P,K=R['orbit']['P'],rng.normal(R['orbit']['K'],R['orbit']['K_err'],N);fm=1.0361e-7*K**3*P
C2=-R['mean']['cos2'][0]*1e-3
def m2(m1,f,si):
    lo,hi=np.full(len(m1),.05),np.full(len(m1),60.)
    for _ in range(50):
        m=.5*(lo+hi);k=(m*si)**3/(m1+m)**2<f;lo=np.where(k,m,lo);hi=np.where(k,hi,m)
    return m
def wave(m1,m,r,si,u,g):
    """first-order tidal wave (Morris & Naftilan 1993)"""
    a=4.2083*(P**2*(m1+m))**(1/3);return .15*(15+u)*(1+g)/(3-u)*(m/m1)*(r/a)**3*si**2
def run(fR,fM,sg,sth,sv,svs,label,eclipse=True):
    """fR,fM: fractional errors of radius and mass; sg: gravity-darkening spread; sth: fractional error of the first-order wave formula; sv: error of the measured broadening (km/s); svs: departure from tidal locking (fraction)"""
    m1=1.33*(1+fM*rng.normal(size=N));r=1.494*(1+fR*rng.normal(size=N));ci=rng.uniform(0,1,N);si=np.sqrt(1-ci**2);u=rng.normal(.35,.05,N);g=rng.normal(.30,sg,N);th=1+sth*rng.normal(size=N);M=m2(m1,fm,si)
    a=4.2083*(P**2*(m1+M))**(1/3);w=wave(m1,M,r,si,u,g)*th;v=50.6*r/P*si*(1+svs*rng.normal(size=N));Lw=np.exp(-.5*((w-C2)/(.0002))**2);Lv=np.exp(-.5*((v-45.48)/sv)**2);ne=ci>r/a if eclipse else True
    o={}
    for k,L in(('wave',Lw),('spin',Lv),('both',Lw*Lv)):
        L=L;c=rng.choice(N,40000,p=L/L.sum());q=M[c];i=np.degrees(np.arccos(ci[c]));o[k]=dict(M2=[float(x) for x in np.percentile(q,[2.5,16,50,84,97.5])],i=[float(x) for x in np.percentile(i,[2.5,16,50,84,97.5])],above_1p38=float((q>1.38).mean()),edge_on_eclipsing=float((ci[c]<r[c]/a[c]).mean()),n_eff=float(L.sum()**2/(L**2).sum()))
    if label=='realistic':
        b=np.arange(.9,2.21,.05);H=[]
        for k,L in(('wave',Lw),('spin',Lv),('both',Lw*Lv)):H.append(np.histogram(M,b,weights=L)[0]/L.sum()*100)
        np.savetxt('mass_chances.csv',np.c_[(b[1:]+b[:-1])/2,np.array(H).T],'%.3f',',',header='companion_mass,wave,spin,both',comments='')
    O[label]=o;print(label)
    for k,v in o.items():print('  ',k,'M2',np.round(v['M2'],2),'i',np.round(v['i'],0),'P(>1.38) %.2f  P(i high enough to eclipse) %.2f  neff %.0f'%(v['above_1p38'],v['edge_on_eclipsing'],v['n_eff']))
run(.023,.015,.05,.03,2.1,.0,'catalogue errors only')
run(.04,.05,.08,.05,4.0,.05,'realistic')
run(.06,.07,.10,.08,6.0,.10,'cautious')
# what each input does to the wave mass on its own
def solve(m1=1.33,r=1.494,u=.35,g=.30,c2=C2,f=None):
    f=fm.mean() if f is None else f;S=np.sin(np.radians(np.linspace(30,90,6001)));M=m2(np.full(6001,m1),f,S);w=wave(m1,M,r,S,u,g);k=np.argmin(abs(w-c2));return float(M[k]),float(np.degrees(np.arcsin(S[k]))),float(w.max())
O['one_at_a_time']={k:solve(**a) for k,a in dict(centre={},R_minus4=dict(r=1.494*.96),R_plus4=dict(r=1.494*1.04),M1_minus5=dict(m1=1.33*.95),M1_plus5=dict(m1=1.33*1.05),g_020=dict(g=.2),g_040=dict(g=.4),u_025=dict(u=.25),u_045=dict(u=.45)).items()}
for k,v in O['one_at_a_time'].items():print(k,np.round(v,4))
# Doppler boosting: s1 = A (K1 - f K2)/c ; f = companion's share relative to the star in the TESS band
s,es=R['mean']['sin1'];A=R['boost_expected_ppt'];q=1.33/1.35;f=[(1-x/ (A*(1+.07*z)))/q for x,z in zip(rng.normal(s,es,N),rng.normal(size=N))];O['companion_light_from_boosting']=(float(np.mean(f)),float(np.std(f)),float(np.percentile(f,95)));print('light of companion / star from boosting',O['companion_light_from_boosting'])
h,kB,cc=6.626e-27,1.381e-16,2.998e10;nu=cc/1.539e-5
from scipy.optimize import brentq
for nm,rw in(('1.35 Msun',.0028),('1.2 Msun',.0057),('1.0 Msun',.0081)):
    F=3631e-23*10**(-.4*(20.13-.17));O['hottest_WD_'+nm]=brentq(lambda T:np.pi*2*h*nu**3/cc**2/np.expm1(h*nu/kB/T)*(rw*6.957e10/(430.5*3.0857e18))**2-F,5e3,3e5);print('hottest white dwarf allowed by GALEX FUV',nm,O['hottest_WD_'+nm])
json.dump(O,open('mass.json','w'),indent=1)
