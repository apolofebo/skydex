"""Odd against even eclipses in TESS and ZTF together, and a search for a weaker eclipse at every other phase."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
import ztffit as Z
from tess import one,PS
P,T0=19.2342207,2458652.0326-2457000;O={};A=np.genfromtxt('tess_dips.csv',delimiter=',',names=True);sh=lambda u,w,q:np.exp(-(abs(u/w))**q)
E=[]
for n in np.unique(A['n']):
    a=A[(A['n']==n)&(abs(A['days'])<2.6)];g=lambda p:(p[2]+p[3]*a['days']-p[0]*sh(a['days']-p[1],p[4],2.)-a['flux_eps'])/1.;r=least_squares(g,[8,.03,0,0,.27],loss='soft_l1');s2=2*r.cost/(len(a)-5);e=np.sqrt(np.diag(np.linalg.inv(r.jac.T@r.jac))*s2);E.append((int(n),r.x[0],e[0],r.x[1],e[1],r.x[4],e[4]));print('n',int(n),'depth e/s %.2f+-%.2f time %.3f+-%.3f d width %.3f+-%.3f'%tuple(E[-1][1:]))
E=np.array(E);odd=E[:,0]%2==1;wm=lambda v,e:(np.sum(v/e**2)/np.sum(1/e**2),np.sum(1/e**2)**-.5)
for i,nm in((1,'depth'),(3,'time_d'),(5,'width_d')):
    a,b=wm(E[odd,i],E[odd,i+1]),wm(E[~odd,i],E[~odd,i+1]);O['tess_'+nm]=dict(odd=a,even=b,diff=(a[0]-b[0],np.hypot(a[1],b[1])));print(nm,O['tess_'+nm])
O['tess_pairs_depth_ratio']=[float(E[i+1,1]/E[i,1]) if not odd[i] else float(E[i,1]/E[i+1,1]) for i in(0,2,4)]
zt=json.load(open('ztffit.json'));d=[(zt['odd_minus_even'][0],zt['err'][0]*zt['scale']**.0),O['tess_time_d']['diff']];O['time_diff_both']=wm(np.array([x[0] for x in d]),np.array([x[1] for x in d]));print('odd-even time, both',O['time_diff_both'],'hours',24*O['time_diff_both'][0],24*O['time_diff_both'][1])
# weaker eclipse at any phase of 19.234 d in ZTF r (box of 0.5 d) with field-by-field zero points
z=pd.read_csv('ztf.csv');z=z[(z.catflags==0)&(z.filtercode=='zr')].copy();z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));z['ph']=((z.hjd-2457000-T0)/P)%1;out=[]
for c in np.arange(.05,.951,.005):
    u=abs(z.ph-c)*P;i=(u<.22);o=(u>.6)&(u<2.2)&(abs((z.ph+.5)%1-.5)*P>.7);ni=z[i].hjd.round().nunique()
    if ni<5:continue
    m=z[i].groupby(z.hjd.round()).f.median();b=z[o].groupby(z.hjd.round()).f.median();out.append((c,b.median()-m.mean(),1.25*b.std()/ni**.5,ni))
out=np.array(out);np.savetxt('second_search.csv',out,'%.4f',',',header='phase,depth,err,nights',comments='');i=out[:,1].argmax();O['second']=dict(deepest=out[i].tolist(),median_err=float(np.median(out[:,2])),scatter=float(out[:,1].std()),upper95=float((out[:,1]+1.645*out[:,2]).max()),at_half=out[abs(out[:,0]-.5).argmin()].tolist(),nights_min=float(out[:,3].min()));print(O['second'])
# what a missing second eclipse would mean for 19.234 d
l=np.linspace(560,720,200);B=lambda T:(1/l**4/(np.exp(1.4388e7/l/T)-1)).sum();from scipy.optimize import brentq
dep=zt['shared'][2];lim=O['second']['upper95'];O['primary_depth_r']=dep;O['max_surface_ratio']=lim/dep;O['T_max_companion']=brentq(lambda T:B(T)/B(5660)-lim/dep,1500,5660);print('primary depth',dep,'max surface ratio',lim/dep,'T2 <',O['T_max_companion'])
O['events']=E.tolist();json.dump(O,open('decide.json','w'),indent=1,default=float)
