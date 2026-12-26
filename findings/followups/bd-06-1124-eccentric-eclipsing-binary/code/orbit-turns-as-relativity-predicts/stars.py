"""Masses and sizes: both stars on one MIST isochrone, tied to the Gaia velocity swing, the relative sizes from the eclipses, the magnitudes and the parallax."""
import numpy as np,json,os,requests,pandas as pd,sys
from scipy.interpolate import RegularGridInterpolator
from astropy.io import fits
from dust_extinction.parameter_averages import F99
import astropy.units as u
W=np.arange(3200.,24500.,20.);os.makedirs('ck',exist_ok=True);d=pd.read_csv('src_gaiadr3.csv').iloc[0]
MAG={'GAIA/GAIA3.G':(d.phot_g_mean_mag,.1136),'GAIA/GAIA3.Gbp':(d.phot_bp_mean_mag,.0155),'GAIA/GAIA3.Grp':(d.phot_rp_mean_mag,.3561),'2MASS/2MASS.J':(9.748,.91),'2MASS/2MASS.H':(9.571,1.39),'2MASS/2MASS.Ks':(9.476,1.85),'TESS/TESS.Red':(0,0)}
FL=list(MAG);M=np.array([MAG[f][0]+MAG[f][1] for f in FL])[:6];SM=np.array([.03]*6)
def get(p,url):
    if not os.path.exists(p):open(p,'wb').write(requests.get(url,timeout=120).content)
    return p
Q=[]
for f in FL:a=np.loadtxt(get('ck/'+f.split('/')[1]+'.dat','https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id='+f));Q.append(np.interp(W,a[:,0],a[:,1],left=0,right=0))
TG=[4500,4750,5000,5250,5500,5750,6000,6250,6500,6750,7000,7250,7500,7750];MG=['m05','p00','p05'];EB=np.arange(0,.31,.05)
def sp(T,m,g):h=fits.open(get(f'ck/{m}_{T}.fits',f'https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/ck04models/ck{m}/ck{m}_{T}.fits'))[1].data;return np.interp(W,h['WAVELENGTH'],h[g])
tr=[F99(Rv=3.1).extinguish(W*u.AA,Ebv=e) if e else 1+0*W for e in EB]
A=np.array([[[[-2.5*np.log10(np.sum(sp(T,m,'g40' if T>5900 else 'g45')*t*q*W)/np.sum(q/W)/2.998e18)-48.6 for q in Q] for t in tr] for T in TG] for m in MG]);IP=RegularGridInterpolator(([-.5,0.,.5],np.log10(TG),EB),A)
def iso(f):
    a=[l.split() for l in open(f) if l.strip()];hd=[r for r in a if r[0]=='#' and 'log10_isochrone_age_yr' in r][0][1:];D=np.array([r for r in a if r[0]!='#'],float);return {n:D[:,hd.index(n)] for n in('log10_isochrone_age_yr','star_mass','log_Teff','log_R','phase','initial_mass')}
J=json.load(open('joint_ap2.3.json'))['x'];e0=np.hypot(J[3],J[4]);P=6.516494;fm=1.036149e-7*J[12]**3*P*(1-e0**2)**1.5/(1-J[2]**2)**1.5
PLX,EPL=2.894+.03,.025;R1,S1,R2,S2=.0861,.0007,.0452,.0005;JT,SJ=J[5],.03
def m2(m):
    x=.6*m
    for _ in range(40):x=(fm*(m+x)**2)**(1/3)
    return x
def run(useJ):
    base='mist/MIST_v1.2_vvcrit0.0_basic_isos/MIST_v1.2_feh_%s_afe_p0.0_vvcrit0.0_basic.iso';g=np.array([-.5,-.25,0,.25,.5]);I=[iso(base%n) for n in('m0.50','m0.25','p0.00','p0.25','p0.50')];out=[]
    for fe in np.arange(-.5,.4,.05).round(3):
        j=min(int((fe+.5)/.25+1e-6),3);w=(fe-g[j])/.25
        for a in np.unique(I[0]['log10_isochrone_age_yr']):
            if not 8.5<a<9.9:continue
            s=[{k:v[(i['log10_isochrone_age_yr']==a)&(i['phase']<=2)] for k,v in i.items()} for i in(I[j],I[j+1])];n=min(len(s[0]['log_R']),len(s[1]['log_R']));x=np.linspace(0,n-1,6*n)
            v={k:(1-w)*np.interp(x,np.arange(len(s[0][k])),s[0][k])+w*np.interp(x,np.arange(len(s[1][k])),s[1][k]) for k in s[0]};T=v['log_Teff'];r=10**v['log_R'];m=v['star_mass'];k=np.where((T>np.log10(6000))&(T<np.log10(7700))&(m>1)&(m<2.2))[0]
            if len(k)<3:continue
            b=m2(m[k]);o=np.argsort(m[:k[-1]]);T2=np.interp(b,m[:k[-1]][o],T[:k[-1]][o]);rb=10**np.interp(b,m[:k[-1]][o],v['log_R'][:k[-1]][o]);ok=(T2>np.log10(4510));sm=(m[k]+b)**(1/3)*(P/365.25)**(2/3)*215.03
            dm=np.maximum(np.gradient(v['initial_mass']),0)*v['initial_mass']**-2.35*10**a
            for E in np.arange(0,.29,.02):
                q=k[ok];n_=len(q)
                if n_<1:continue
                A1=IP(np.c_[np.full(n_,fe),T[q],np.full(n_,E)]);A2=IP(np.c_[np.full(n_,fe),T2[ok],np.full(n_,E)]);D1=A1-5*np.log10(r[q]*2.25461e-11*PLX)[:,None];D2=A2-5*np.log10(rb[ok]*2.25461e-11*PLX)[:,None]
                D=-2.5*np.log10(10**(-.4*D1)+10**(-.4*D2));sj=10**(-.4*(A2-A1)[:,6]);z=M-D[:,:6];x2=((z/SM)**2).sum(1);S=(1/SM**2).sum();c=(z/SM**2).sum(1)/S;x2=x2-S*c**2+c**2/(1/S+(2.17*EPL/PLX)**2)
                x2+=((r[q]/sm[ok]-R1)/S1)**2+((rb[ok]/sm[ok]-R2)/S2)**2+(fe/.25)**2+(((sj-JT)/SJ)**2 if useJ else 0)
                out.append(np.c_[np.full(n_,fe),np.full(n_,10**a/1e9),np.full(n_,E),m[q],b[ok],r[q],rb[ok],10**T[q],10**T2[ok],sj,sm[ok],x2,dm[q]])
    o=np.concatenate(out);w=np.exp(-.5*(o[:,11]-o[:,11].min()))*o[:,12];return o,w/w.sum()
def q(v,w):i=v.argsort();return np.interp([.025,.16,.5,.84,.975],np.cumsum(w[i]),v[i]).round(4).tolist()
if __name__=='__main__':
    O={}
    for useJ in(1,0):
        o,w=run(useJ);O['J' if useJ else 'noJ']=r={n:q(o[:,i],w) for i,n in enumerate('MH age EBV M1 M2 R1 R2 T1 T2 J a'.split())};r['misfit']=o[:,11].min();print(useJ,r);print(o[o[:,11].argmin()].round(3))
        if useJ:i=np.random.default_rng(1).choice(len(o),4000,p=w);np.savetxt('stars.csv',o[i][:,:11],'%.5g',',',header='MH,age,EBV,M1,M2,R1,R2,T1,T2,J,a',comments='')
    json.dump(O,open('stars.json','w'),indent=1)
