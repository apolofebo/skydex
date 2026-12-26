"""What the ultraviolet excess means: position, chance of an unrelated source, and white-dwarf temperatures. Run after uvphot.py, active.py, audit.py."""
import numpy as np,json,glob,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from scipy.optimize import brentq
from astropy.table import Table
U=json.load(open('uv.json'));R=json.load(open('results.json'));A=json.load(open('active_out.json'));O={};T=U['target'];ra0,de0=183.426297,-47.460401
for b,z in(('fd',18.82),('nd',20.08)):
    c=np.array([T[k]['cps'] for k in T if k.endswith(b)]);e=np.array([T[k]['err'] for k in T if k.endswith(b)]);w=1/e**2;m=(c*w).sum()/w.sum();O[b]=dict(cps=m,err=w.sum()**-.5,mag=z-2.5*np.log10(m),counts=sum(T[k]['counts'] for k in T if k.endswith(b)),spread_chi2=float((((c-m)/e)**2).sum()))
cen=np.array([T[k]['centroid_arcsec'] for k in T if k.endswith('fd')]);O['fuv_centroid_mean_arcsec']=cen.mean(0).tolist()
G=Table.read('cache/gaia_22213761.csv');d=np.hypot((G['ra']-ra0)*.676,G['dec']-de0)*3600;O['neighbours']=[(round(float(d[i]),1),float(G['g'][i]),float(G['bp_rp'][i])) for i in np.argsort(d)[1:5]]
n=[]   # sky density of far-ultraviolet sources this bright, from the pipeline source lists
for f in sorted(glob.glob('uv/AIS_434_0001*mcat*')):
    m=fits.open(f)[1].data;q=np.hypot((m['alpha_j2000_merged']-ra0)*.676,m['delta_j2000_merged']-de0)*3600;i=np.argmin(q);k=(m['fuv_mag']>0)&(m['fuv_mag']<19.2);r=m['fov_radius'] if 'fov_radius' in m.names else None;n.append(k.sum()/(np.pi*.6**2));print(f,'pipeline source at',round(float(q[i]),1),'arcsec: FUV',m['fuv_mag'][i],'+/-',m['fuv_magerr'][i],'NUV',m['nuv_mag'][i])
    O.setdefault('pipeline',[]).append((float(q[i]),float(m['fuv_mag'][i]),float(m['fuv_magerr'][i]),float(m['nuv_mag'][i])))
O['density_per_deg2']=float(np.mean(n));O['chance_within_3arcsec']=float(np.mean(n)*np.pi*(3/3600)**2)
s=np.array([(t[2],t[3]) for t in A['stars']]);tg=O['fd']['mag']-11.832;O['target_FUV_minus_G']=tg;O['target_FUV_minus_NUV']=O['fd']['mag']-O['nd']['mag'];o=s[s[:,1]>2];O['active']=dict(detected=len(s),not_detected=A['n_not_detected'],bluer=int((s[:,0]<tg).sum()),bluer_FUV_NUV=s[s[:,0]<tg][:,1].tolist(),ordinary_n=len(o),ordinary_median=float(np.median(o[:,0])),ordinary_sd=float(1.4826*np.median(abs(o[:,0]-np.median(o[:,0])))),ordinary_bluest=np.sort(o[:,0])[:4].tolist())
C=np.array(U['controls_table']);ids={c[2] for c in U['controls'] if c[1]=='fd'};O['local']=dict(measurements=len(C),stars=len(ids),median_ratio=float(np.median(C[:,6])),max_ratio=float(C[:,6].max()),target_ratio=O['fd']['cps']/O['nd']['cps'])
# temperatures: a black body of white-dwarf size at 357 pc giving the light left after the median active star is taken away
h,k,cc=6.626e-27,1.381e-16,2.998e10;B=lambda nu,T:2*h*nu**3/cc**2/np.expm1(h*nu/k/T);nF,nN=cc/1.539e-5,cc/2.316e-5;dist=356.6*3.086e18;Rs=6.957e10
fAB=3631e-23*10**(-.4*O['fd']['mag']);act=10**(-.4*(O['active']['ordinary_median']-tg));O['share_from_activity']=float(act)
for nm,r,num in(('one, 1.2 Msun (0.0057 Rsun)',.0057,1),('one, 1.3 Msun (0.0045 Rsun)',.0045,1),('two of 0.61 Msun (0.0125 Rsun each)',.0125,2)):
    row={}
    for ebv in(0.,.1):
        f=fAB*(1-act)*10**(.4*8.0*ebv);Tw=brentq(lambda T:num*np.pi*B(nF,T)*(r*Rs/dist)**2-f,5e3,3e5);row[f'EBV{ebv}']=Tw;x=cc/.79e-4;row[f'TESS_share_ppm{ebv}']=1e6*num*(r/1.19)**2*B(x,Tw)/B(x,6249);row[f'NUV_share{ebv}']=num*np.pi*B(nN,Tw)*(r*Rs/dist)**2*10**(-.4*8*ebv)/(3631e-23*10**(-.4*O['nd']['mag']))
    O[nm]=row
a=4.2083*(1.0097**2*(1.123+1.229))**(1/3);O['geometry']=dict(a_Rsun=a,R1_over_a=1.19/a,eclipse_if_i_above=float(np.degrees(np.arccos(1.19/a))));O['eclipse_limit_3sigma_ppm']=3*R['eclipse']['0.067']['controls_scatter']/(R['eclipse']['full_chain_injection_2000ppm_recovered']/2000)
for q,v in O.items():print(q,v)
json.dump(O,open('wd.json','w'),indent=1,default=float)
np.savetxt('fuv_colours.csv',np.array([(t[0],t[2],t[3],t[1]) for t in A['stars']]),'%.3f',',',header='bp_rp,FUV_minus_G,FUV_minus_NUV,relative_xray_activity_dex',comments='')
