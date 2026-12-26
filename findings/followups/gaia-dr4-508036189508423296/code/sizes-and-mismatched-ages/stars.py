"""Temperatures of both stars and the dust, from each star's share of the light plus the total brightness in 14 filters. Castelli-Kurucz spectra (in ck/), Fitzpatrick 1999 dust. Then sizes, distance and mass. Usage: stars.py Rv"""
import numpy as np,json,os,sys,requests
from astropy.io import fits
from scipy.interpolate import RegularGridInterpolator
from dust_extinction.parameter_averages import F99
import astropy.units as u
rng=np.random.default_rng(2);W=np.arange(3200.,24500.,20.);PCT=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).tolist()
FL=['ZTF.g','ZTF.r','ZTF.i','PS1.g','PS1.r','PS1.i','PS1.z','PS1.y','2MASS.J','2MASS.H','2MASS.Ks','GAIA3.G','GAIA3.Gbp','GAIA3.Grp']
SV={'ZTF':'Palomar/','PS1':'PAN-STARRS/','2MA':'2MASS/','GAI':'GAIA/'}
AB=dict(zip(FL,[0]*8+[.91,1.39,1.85,.1136,.0155,.3561]))      # AB minus Vega
MAG=dict(zip(FL,[19.000,17.363,16.387,18.901,17.549,16.596,15.960,15.505,13.968,13.092,12.770,17.164,np.nan,np.nan]))
z=json.load(open('orbit.json'));SHARE={'ZTF.g':'L_zg','ZTF.r':'L_zr','ZTF.i':'L_zi','GAIA3.G':'L_g','GAIA3.Gbp':'L_bp','GAIA3.Grp':'L_rp'}
os.makedirs('ck',exist_ok=True)
def get(p,url):
    if not os.path.exists(p):open(p,'wb').write(requests.get(url,timeout=120).content)
    return p
Q={}
for f in FL:a=np.loadtxt(get(f'ck/{f}.dat',f'https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id={SV[f[:3]]}{f}'));Q[f]=np.interp(W,a[:,0],a[:,1],left=0,right=0)
TC=[3500,3750,4000,4250,4500,4750,5000,5250,5500];TH=[6000,6500,7000,7500,8000,8500,9000,9500,10000,10500,11000,11500,12000,13000,14000,15000,17000,20000]
def sp(T,m,g):
    h=fits.open(get(f'ck/{m}_{T}.fits',f'https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ck{m}/ck{m}_{T}.fits'))[1].data;return np.interp(W,h['WAVELENGTH'],h[g])
E=np.arange(.4,3.6,.05);ext=F99(Rv=float(sys.argv[1]));x=W*u.AA;TR=np.array([ext.extinguish(x,Ebv=e) for e in E])
def band(S):  # photon-weighted AB flux through each filter for each dust amount
    return np.array([[np.sum(S*t*Q[f]*W)/np.sum(Q[f]/W)/2.998e18 for f in FL] for t in TR])*1.
def run(m,gc='g25',gh='g40',syst=.05,n=60000):
    C=np.log(np.array([band(sp(T,m,gc)) for T in TC]));H=np.log(np.array([band(sp(T,m,gh)) for T in TH]));ic=RegularGridInterpolator((TC,E),C,bounds_error=False,fill_value=None);ih=RegularGridInterpolator((TH,E),H,bounds_error=False,fill_value=None)
    lab=[SHARE[f] for f in SHARE];L0=np.array([z[a][2] for a in lab]);Ls=np.hypot([(z[a][3]-z[a][1])/2 for a in lab],.007);iL=[FL.index(f) for f in SHARE];M=np.array([MAG[f] for f in FL]);ok=np.isfinite(M);ab=np.array([AB[f] for f in FL])
    def pred(p):
        tc,th,e,lr,k=p;c,h=np.exp(ic((tc,e))),k*k*np.exp(ih((th,e)));tot=c+h;return h/tot,-2.5*np.log10(tot)-48.6-ab-5*lr   # lr = log10(Rc/d)
    def lnp(p):
        tc,th,e,lr,k=p
        if not(3500<tc<5500 and 6000<th<20000 and E[0]<e<E[-1] and .25<k<.45):return -np.inf
        s,mg=pred(p);return -.5*(((s[iL]-L0)/Ls)**2).sum()-.5*(((mg-M)[ok]/syst)**2).sum()-.5*((k-.335)/.012)**2
    import emcee
    best=None
    from scipy.optimize import minimize
    for tc in(4300,4900):
        for th in(8000,11000):
            for e in(1.,1.6):
                _,mg=pred([tc,th,e,0,.33]);lr=np.nanmean((mg-M)[ok])/5
                r=minimize(lambda y:-lnp([y[0]*1000,y[1]*1000,y[2],y[3],y[4]]) if np.isfinite(lnp([y[0]*1000,y[1]*1000,y[2],y[3],y[4]])) else 1e9,[tc/1e3,th/1e3,e,lr,.33],method='Nelder-Mead',options=dict(maxiter=6000,xatol=1e-4,fatol=1e-3))
                if best is None or r.fun<best.fun:best=r
    p=best.x*np.array([1e3,1e3,1,1,1]);s,mg=pred(p);print(m,'chi2',round(2*best.fun,1),p.round(4));print('  shares obs/model',dict(zip(SHARE,zip(L0.round(3),s[iL].round(3)))));print('  mags obs-model',dict(zip(FL,(M-mg).round(3))))
    S=emcee.EnsembleSampler(32,5,lnp);S.run_mcmc(p+rng.normal(size=(32,5))*np.array([20,60,.01,.002,.003]),5000);c=S.get_chain(discard=1500,thin=10,flat=True);return 2*best.fun,c
O={}
ch=np.genfromtxt('chain.csv',delimiter=',',names=True);rc=ch['s']/(1+ch['k'])
for m in('p00','m05'):
    x2,c=run(m);n=len(c);r=rng.choice(rc,n);plx=rng.normal(.2751+.035,.0681,n)
    d=1e3/plx;g=(plx>.12);RcS=10**c[:,3]*d*4.4353e7;Rh=RcS*c[:,4]
    # given a total mass, the orbit fixes the size and so the distance
    o=dict(chi2=x2,Tc=PCT(c[:,0]),Th=PCT(c[:,1]),EBV=PCT(c[:,2]),k=PCT(c[:,4]),RcR_parallax=PCT(RcS[g]),Mtot_parallax=PCT((RcS[g]/r[g]/43.366)**3))
    for M in(3,4,5,6):Rc=43.366*M**(1/3)*r;D=Rc/(10**c[:,3]*4.4353e7);Lc=Rc**2*(c[:,0]/5772)**4;Lh=(Rc*c[:,4])**2*(c[:,1]/5772)**4;o[f'M{M}']=dict(Rc=PCT(Rc),Rh=PCT(Rc*c[:,4]),d_kpc=PCT(D/1e3),plx_mas=PCT(1e3/D),logLc=PCT(np.log10(Lc)),logLh=PCT(np.log10(Lh)))
    O[m]=o
    for k,v in o.items():print('  ',k,{a:np.round(b,3) for a,b in v.items()} if isinstance(v,dict) else np.round(v,3))
json.dump(O,open(f'stars_rv{sys.argv[1]}.json','w'),indent=1)
