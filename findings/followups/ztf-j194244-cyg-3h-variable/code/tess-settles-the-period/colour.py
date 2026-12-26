"""Height and timing of the wave in each ZTF band at the settled period; is the true cycle twice as long?"""
import numpy as np,pandas as pd,json
from audit import power
from tess2 import wave
f0=json.load(open('tess2.json'))['ztf_freq'];z=pd.read_csv('ztf.csv');z=z[(z.catflags==0)&(z.magerr<.2)];z=z[abs(z.mag-z.groupby('oid').mag.transform('median'))<.6];O={};rng=np.random.default_rng(8)
for b in('zg','zr','zi'):
    d=z[z.filtercode==b];x,y,e,g=d.hjd.values-2457000,d.mag.values,np.hypot(d.magerr,.02).values,d.oid.values;w,C,res=wave(x,y,e,g,f0);s=max(1,np.std(res/e))
    o=np.unique(g,return_inverse=True)[1];pw=lambda f:float(power(x,res,e,np.array([f]),g)[0][0]);ctl=[pw(f) for f in rng.uniform(2,16,1000)]
    O[b]=dict(n=len(d),half_height=float(np.hypot(*w)),err=float(s*np.sqrt(np.trace(C)/2)),max_light_phase_deg=float(np.degrees(np.arctan2(-w[1],-w[0]))%360),phase_err=float(np.degrees(s*np.sqrt(np.trace(C)/2)/np.hypot(*w))),left_at_half_frequency=pw(f0/2),left_at_1p5=pw(1.5*f0),left_at_double=pw(2*f0),control_99=float(np.percentile(ctl,99)));print(b,O[b])
a=np.array([O[b]['half_height'] for b in('zg','zr','zi')]);er=np.array([O[b]['err'] for b in('zg','zr','zi')]);O['g_over_r']=(a[0]/a[1],a[0]/a[1]*np.hypot(er[0]/a[0],er[1]/a[1]));O['i_over_r']=(a[2]/a[1],a[2]/a[1]*np.hypot(er[2]/a[2],er[1]/a[1]));print(O['g_over_r'],O['i_over_r'],'period',1/f0,'+/-',1.2e-5/f0**2)
b,C,_=wave(z[z.filtercode=='zr'].hjd.values-2457000,z[z.filtercode=='zr'].mag.values,np.hypot(z[z.filtercode=='zr'].magerr,.02).values,z[z.filtercode=='zr'].oid.values,f0);mid=np.median(z[z.filtercode=='zr'].hjd)-2457000;ph=np.arctan2(-b[1],-b[0])/(2*np.pi);n=np.round(mid*f0-ph);print('max light HJD',2457000+(n+ph)/f0);O['max_light_hjd']=2457000+(n+ph)/f0;O['period']=1/f0
json.dump(O,open('colour.json','w'),indent=1,default=float)
