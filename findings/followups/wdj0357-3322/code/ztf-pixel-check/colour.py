"""Colour of each change: against normal dust and cooling (WDJ2057), and g against r in the same season (WDJ0357). Run after audit.py"""
import json,numpy as np
from ztfpix import STARS
R=json.load(open('results.json'));out={};rng=np.random.default_rng(4)
# effective wavelengths of ZTF g, r, i (micron); Cardelli et al. 1989 optical law
L=np.array([.4746,.6366,.7829])
def ccm(l,Rv):
    y=1/l-1.82;a=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.7753*y**6+.32999*y**7;b=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.3026*y**6-2.09002*y**7;return a+b/Rv
d=R['wdj2057'];v=np.array([d[k]['change_mag'] for k in ('zg','zr','zi')]);e=np.array([np.hypot(d[k]['err'],d[k]['control_sd']) for k in ('zg','zr','zi')])
def chi(s):
    k=(v*s/e**2).sum()/(s*s/e**2).sum();return float((((v-k*s)/e)**2).sum()),float(k)
out['grey']=chi(np.ones(3))
for q in (3.1,5.0):out[f'dust_Rv{q}']=chi(ccm(L,q)/ccm(L,q)[0])
B=lambda T:1/np.expm1(14387.77/(L*T));T0=13000;best=min(((((v+2.5*np.log10(B(T)/B(T0)))/e)**2).sum(),T) for T in np.arange(8000,13001,20));out['cooling_blackbody']=[float(x) for x in best];print('WDJ2057 change g,r,i',v.round(3),e.round(3));print({k:np.round(x,2).tolist() for k,x in out.items()},'(chi2, scale; 2 degrees of freedom)')
rows=[]
for n,(ra,de,a,b) in STARS.items():
    LC={}
    for f in ('zg','zr','zi'):
        try:z=np.load(f'{n}_{f}.npz')
        except FileNotFoundError:continue
        y,F,g,i0=z['year'],z['F'],z['g'],int(z['i0']);ns=np.isfinite(F).sum(0);cal=(g>15.5)&(g<18.6)&(ns>=.9*len(y));cal[i0]=False;zp=np.ones(len(y))
        for _ in range(15):
            m=np.nanmedian(F/zp[:,None],0);q=F/zp[:,None]/m;sd=1.4826*np.nanmedian(abs(q-np.nanmedian(q,0)),0);c=cal&(sd<2.5*np.nanmedian(sd[cal]));zp*=np.nanmedian(q[:,c],1)
        k=np.isfinite(F[:,i0])&(abs(np.log(zp/np.median(zp)))<.6);t=(F[:,i0]/zp)[k];y=y[k];mag=-2.5*np.log10(np.maximum(t,1e-9)/np.median(t[y<a]));LC[f]=(y,mag)
        for u in np.unique(np.floor((y-.3)*2)):   # half-year bins
            w=np.floor((y-.3)*2)==u
            if w.sum()>=3:rows.append((n,f,y[w].mean(),np.median(mag[w]),1.2533*np.std(mag[w])/w.sum()**.5,w.sum()))
    if n=='wdj0357':
        for nm,s0,s1 in (('2023-24',2023.5,2024.35),('early 2023',2023.1,2023.35),('2025-26',2025.5,2026.35),('late 2026',2026.4,2027)):
            r={}
            for f,(y,m) in LC.items():
                w=(y>s0)&(y<s1);x=m[w];r[f]=(float(np.median(x)) if len(x) else None,float(np.std([np.median(rng.choice(x,len(x))) for _ in range(500)])) if len(x)>2 else None,int(w.sum()))
            out['wdj0357 '+nm]=r;print('WDJ0357',nm,r)
open('lightcurves.csv','w').write('star,filter,year,mag_change,err,n\n'+'\n'.join('%s,%s,%.3f,%.3f,%.3f,%d'%r for r in rows)+'\n');json.dump(out,open('colour.json','w'),indent=1,default=float)
