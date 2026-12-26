import numpy as np
from astropy.table import Table
import astropy.units as u; from astropy.coordinates import SkyCoord
t=Table.read('field_dr4.ecsv').filled(np.nan) if 0 else Table.read('field_dr4.ecsv')
g=lambda c:np.ma.filled(np.ma.asarray(t[c],float),np.nan)
F,B=4824608029990558208,4824608025695037824
i=list(t['source_id']).index(F); j=list(t['source_id']).index(B)
c=SkyCoord(g('ra')*u.deg,g('dec')*u.deg); sep=c.separation(c[i]).arcsec; print('N in 45 arcmin',len(t),'pair sep',sep[j],'PA of bright from faint',c[i].position_angle(c[j]).deg)
def chi(a,pmra,pmdec,ea,ed,rho):  # chi2 of difference
    dx=g('pmra')-pmra; dy=g('pmdec')-pmdec; ex2=g('pmra_error')**2; ey2=g('pmdec_error')**2; cxy=g('pmra_pmdec_corr')*g('pmra_error')*g('pmdec_error')+rho*ea*ed; ex2=ex2+ea**2; ey2=ey2+ed**2
    return (dx*dx*ey2+dy*dy*ex2-2*dx*dy*cxy)/(ex2*ey2-cxy**2)
fp=(g('pmra')[i],g('pmdec')[i],g('pmra_error')[i],g('pmdec_error')[i],g('pmra_pmdec_corr')[i]); bp=(g('pmra')[j],g('pmdec')[j],g('pmra_error')[j],g('pmdec_error')[j],g('pmra_pmdec_corr')[j])
from scipy.stats import chi2
x=chi(0,*bp)[i]; print('faint minus bright pm: %.3f %.3f  total %.3f mas/yr; chi2 %.2f (2 dof) p=%.3f'%(fp[0]-bp[0],fp[1]-bp[1],np.hypot(fp[0]-bp[0],fp[1]-bp[1]),x,chi2.sf(x,2)))
dpx=g('parallax')[i]-g('parallax')[j]; print('parallax difference %.3f +- %.3f'%(dpx,np.hypot(g('parallax_error')[i],g('parallax_error')[j])))
d=1/(g('parallax')[j]-g('tentative_parallax_bias')[j]); s=d*d*g('parallax_error')[j]; print('bright d = %.0f +- %.0f pc; no bias corr %.0f; DM %.2f; projected sep %.0f au'%(d*1e3,s*1e3,1e3/g('parallax')[j],5*np.log10(d*100),sep[j]*d*1e3))
E1=np.hypot(fp[2],bp[2]); E2=np.hypot(fp[3],bp[3]); mu=np.hypot(fp[0]-bp[0],fp[1]-bp[1]); print('dv = %.2f km/s; per axis errors %.2f %.2f km/s'%(4.74*mu*d,4.74*E1*d,4.74*E2*d))
rng=np.random.default_rng(1); C=np.array([[E1**2,fp[4]*fp[2]*fp[3]+bp[4]*bp[2]*bp[3]],[0,E2**2]]); C[1,0]=C[0,1]; S=rng.multivariate_normal([fp[0]-bp[0],fp[1]-bp[1]],C,200000); vv=4.74*d*np.hypot(*S.T); print('dv 95%% range %.1f to %.1f'%tuple(np.percentile(vv,[2.5,97.5])))
for M in (1.5,2.0,2.5): print('escape speed at the projected separation for M=%.1f: %.2f km/s = %.3f mas/yr'%(M,29.785*np.sqrt(2*M/(sep[j]*d*1e3)),29.785*np.sqrt(2*M/(sep[j]*d*1e3))/4.74/d))
# real-field counts
r=sep/60; ok=np.isfinite(g('pmra'))
for name,mask in [('any star',np.ones(len(t),bool)),('G<20.9',g('phot_g_mean_mag')<20.9),('G<16',g('phot_g_mean_mag')<16),('G<19 (as good as the bright star, any colour)',g('phot_g_mean_mag')<19)]:
    for R in (5,15,45):
        m=mask&(r<R)&(sep>5); dens=m.sum()/(np.pi*(R*60)**2); print(f'{name:45s} R={R} arcmin N={m.sum():5d}  expected within 3.74": {dens*np.pi*3.74**2:.5f}')
# companions of the faint star: stars whose motion agrees with the faint star's motion at least as well as the bright star does (chi2 with both errors), and |pm diff| <= actual
cf=chi(0,*fp); dm=np.hypot(g('pmra')-fp[0],g('pmdec')-fp[1])
for lab,m in [('chi2<=%.2f'%x,cf<=x),('|dmu|<=%.3f mas/yr'%mu,dm<=mu),('|dmu|<=%.3f & G<19'%mu,(dm<=mu)&(g('phot_g_mean_mag')<19)),('|dmu|<=1.0',dm<=1.0),('|dmu|<=1.0 & G<19',(dm<=1.0)&(g('phot_g_mean_mag')<19)),('chi2<=9.21 (99%) & G<19',(cf<=9.21)&(g('phot_g_mean_mag')<19)),('chi2<=9.21 (99%) any G',(cf<=9.21))]:
    k=m&ok&(sep>5); print(f'{lab:28s} in 5/15/45 arcmin: {(k&(r<5)).sum()} / {(k&(r<15)).sum()} / {k.sum()}  -> expected within 3.74": {k.sum()/(np.pi*2700**2)*np.pi*3.74**2:.2e}')
# same around the bright star: how many faint stars G 20-21.2
k=(sep>5)&(g('phot_g_mean_mag')>20)&(g('phot_g_mean_mag')<21.2); print('faint G 20-21.2 in 45 arcmin',k.sum(),'with pm',(k&ok).sum())
# local pm distribution of stars at like parallax
