"""The host star: magnitudes + Gaia parallax against MIST isochrones (optionally with the density from the eclipses)."""
import numpy as np,json,sys,os,requests
from scipy.interpolate import RegularGridInterpolator
from astropy.io import fits
from dust_extinction.parameter_averages import F99
import astropy.units as u
W=np.arange(3200.,24500.,20.);os.makedirs('ck',exist_ok=True)
MAG={'GAIA/GAIA3.G':(12.4962,.1136),'GAIA/GAIA3.Gbp':(12.6828,.0155),'GAIA/GAIA3.Grp':(12.1775,.3561),'2MASS/2MASS.J':(11.805,.91),'2MASS/2MASS.H':(11.702,1.39),'2MASS/2MASS.Ks':(11.663,1.85)}
FL=list(MAG);M=np.array([MAG[f][0]+MAG[f][1] for f in FL]);SM=np.array([.02,.03,.03,.03,.03,.03])
def get(p,url):
    if not os.path.exists(p):open(p,'wb').write(requests.get(url,timeout=120).content)
    return p
Q=[]
for f in FL:a=np.loadtxt(get('ck/'+f.split('/')[1]+'.dat','https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id='+f));Q.append(np.interp(W,a[:,0],a[:,1],left=0,right=0))
TG=[6500,6750,7000,7250,7500,7750,8000,8250,8500,8750,9000,9250,9500];MG=['m05','p00','p05'];EB=np.array([0,.05,.1,.15,.2,.25,.3,.35])
def sp(T,m,g):h=fits.open(get(f'ck/{m}_{T}.fits',f'https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ck{m}/ck{m}_{T}.fits'))[1].data;return np.interp(W,h['WAVELENGTH'],h[g])
tr=[F99(Rv=3.1).extinguish(W*u.AA,Ebv=e) if e else 1+0*W for e in EB]
A=np.array([[[[-2.5*np.log10(np.sum(sp(T,m,'g40')*t*q*W)/np.sum(q/W)/2.998e18)-48.6 for q in Q] for t in tr] for T in TG] for m in MG]);IP=RegularGridInterpolator(([-.5,0.,.5],np.log10(TG),EB),A)
def iso(f):
    a=[l.split() for l in open(f) if l.strip()];hd=[r for r in a if r[0]=='#' and 'log10_isochrone_age_yr' in r][0][1:];D=np.array([r for r in a if r[0]!='#'],float);return {n:D[:,hd.index(n)] for n in('log10_isochrone_age_yr','star_mass','log_Teff','log_R','phase','initial_mass')}
PLX,EPL=1.155,.02   # Gaia DR4 1.112 +- 0.006 with a zero-point correction of 0.03 to 0.06
_f=json.load(open('fit.json'))['rho'];RHO=_f[2];SR=float(np.hypot(.03,np.log(_f[3]/_f[1])/2))+.05
def run(rho=None,spec=True):
    MH,SF=0.,.2;out=[]
    base='mist/MIST_v1.2_vvcrit0.0_basic_isos/MIST_v1.2_feh_%s_afe_p0.0_vvcrit0.0_basic.iso'
    I=[iso(base%n) for n in('m0.50','m0.25','p0.00','p0.25')];g=np.array([-.5,-.25,0,.25]);ages=[a for a in np.unique(I[0]['log10_isochrone_age_yr']) if 7.6<a<9.6]
    for fe in np.arange(-.5,.251,.05).round(4):
        j=min(int((fe+.5)/.25),2);w=(fe-g[j])/.25
        for a in ages:
            s=[{k:v[(i['log10_isochrone_age_yr']==a)&(i['phase']<=2)] for k,v in i.items()} for i in(I[j],I[j+1])];n=min(len(s[0]['log_R']),len(s[1]['log_R']));x=np.linspace(0,n-1,6*n)
            v={k:(1-w)*np.interp(x,np.arange(len(s[0][k])),s[0][k])+w*np.interp(x,np.arange(len(s[1][k])),s[1][k]) for k in('star_mass','log_Teff','log_R','initial_mass')};dm=np.gradient(v['initial_mass'])*v['initial_mass']**-2.35*10**a;k=(v['log_Teff']>np.log10(6510))&(v['log_Teff']<np.log10(9490))&(v['log_R']>-.1)&(v['log_R']<.7)
            for e in np.arange(0,.341,.02):
                if not k.any():continue
                m=IP(np.c_[np.full(k.sum(),fe),v['log_Teff'][k],np.full(k.sum(),e)]);r=10**v['log_R'][k];d=M-(m-5*np.log10(r*2.25461e-11*PLX)[:,None]);
                x2=((d/SM)**2).sum(1);S=(1/SM**2).sum();b=(d/SM**2).sum(1)/S;x2=x2-S*b**2+b**2/(1/S+(2.17*EPL/PLX)**2);T=10**v['log_Teff'][k]
                x2=x2+0+((fe-MH)/SF)**2
                if spec:x2=x2+((T-TE)/ST)**2
                lr=np.log(v['star_mass'][k]/r**3)
                if rho:x2=x2+((lr-rho[0])/rho[1])**2
                out.append(np.c_[np.full(k.sum(),fe),np.full(k.sum(),10**a/1e9),np.full(k.sum(),e),v['star_mass'][k],r,T,lr,x2,np.maximum(dm[k],0)])
    o=np.concatenate(out);w=np.exp(-.5*(o[:,7]-o[:,7].min()))*o[:,8];w/=w.sum();return o,w
def q(v,w):i=v.argsort();return np.interp([.025,.16,.5,.84,.975],np.cumsum(w[i]),v[i]).tolist()
if __name__=='__main__':
    O={}
    for tag,kw in(('light',dict(spec=False)),('light_density',dict(spec=False,rho=(np.log(RHO/1.41),SR)))):
        o,w=run(**kw);O[tag]={n:q(o[:,i],w) for i,n in enumerate(['MH','age','EBV','M','R','T','lnrho'])};O[tag]['misfit']=o[:,7].min();print(tag,{k:np.round(v,3).tolist() for k,v in O[tag].items()});i=np.random.default_rng(1).choice(len(o),6000,p=w);np.savetxt(f'host_{tag}.csv',o[i][:,:7],'%.5g',',',header='MH,age,EBV,M,R,T,lnrho',comments='')
        j=o[:,7].argmin();print('best',o[j].round(3))
    json.dump(O,open('host.json','w'),indent=1)
