"""Line fits with numpy and scipy. Spectra: wave (vacuum, observed, Angstrom), flux (1e-17 erg/s/cm2/A), err.
python3 refit_lines.py fits H alpha (three spectra) and [O III] of J0139 and writes them to results.json, section "fits_by_refit_lines".
verify.py (standard Python only) reads the velocities and widths from there and recomputes the fluxes."""
import csv, json, os
import numpy as np
from scipy.optimize import curve_fit, least_squares
C=299792.458
vac=lambda a:a*(1+5.792105e-2/(238.0185-(1e4/a)**2)+1.67917e-3/(57.362-(1e4/a)**2))   # air to vacuum
AIR={'[O III] 5007':5006.8,'[Fe VII] 5721':5720.7,'[Fe VII] 6087':6087.0,'[O I] 6300':6300.3,'[Fe X] 6375':6374.5,'[Fe XI] 7892':7891.8}
LINES=[3758.9,4685.7,4861.3,4958.9,5006.8,5158.9,5302.9,5720.7,5875.6,5890.0,5896.0,6087.0,6300.3,6317.0,6363.8,6374.5,6548.0,6562.8,6583.5,6716.4,6730.8,7891.8]
def gauss(w,l0,v,s): c=l0*(1+v/C); d=c*s/C; return np.exp(-.5*((w-c)/d)**2)/(d*np.sqrt(2*np.pi))
def fixed(w,f,e,line,z,v,s,at=0.):
    """flux of a Gaussian with velocity v and width s (km/s, both held) on a smooth continuum within 60 A; at = shift in rest Angstrom"""
    l0=vac(AIR[line]+at)*(1+z); k=(np.abs(w-l0*(1+v/C))<60*(1+z))&np.isfinite(f)&np.isfinite(e)&(e>0)&(e<50)
    if line=='[Fe X] 6375': k&=np.abs(w-vac(6300.3)*(1+z))>5*(1+z)
    if k.sum()<30: return np.nan,np.nan
    x=w[k]-l0; A=np.c_[gauss(w[k],l0,v,s),np.ones(k.sum()),x/50,(x/50)**2]/e[k][:,None]; y=f[k]/e[k]
    cov=np.linalg.inv(A.T@A); c=cov@A.T@y; r=y-A@c
    return c[0],max(1.,1.4826*np.median(np.abs(r-np.median(r))))*cov[0,0]**.5
def scatter(w,f,e,line,z,s):
    """scatter of the same measurement at 20 to 110 A from the line, away from other lines"""
    a0=AIR[line]; o=[]
    for d in list(range(-110,-19,5))+list(range(20,111,5)):
        if min(abs(a0+d-t) for t in LINES)<9: continue
        a,_=fixed(w,f,e,line,z,0,s,at=d)
        if np.isfinite(a): o.append(a)
    o=np.array(o); return 1.4826*np.median(np.abs(o-np.median(o)))
def measure(w,f,e,line,z,v,s):
    """flux and the larger of the two errors"""
    a,e1=fixed(w,f,e,line,z,v,s); return a,max(e1,scatter(w,f,e,line,z,s))
def without_oi(w,f,e,z,s=120):
    """spectrum minus [O I] 6364, taken as a third of [O I] 6300"""
    a,_=fixed(w,f,e,'[O I] 6300',z,0,s); return f-a/3.03*gauss(w,vac(6363.8)*(1+z),0,s),a
def free(w,f,e,line,z,s0=130):
    l0=vac(AIR[line])*(1+z); k=(np.abs(w-l0)<45*(1+z))&np.isfinite(f)&np.isfinite(e)&(e>0)&(e<50); x,y,q=w[k],f[k],e[k]
    p,cv=curve_fit(lambda x,A,v,s,b,g:A*gauss(x,l0,v,s)+b+g*(x-l0)/50,x,y,p0=[20,0,s0,np.median(y),0],sigma=q,absolute_sigma=True,bounds=([-500,-500,45,-99,-99],[5000,500,900,999,99])); d=np.sqrt(np.diag(cv)); return p[0],d[0],p[1],d[1],p[2],d[2]
def halpha(w,f,e,z):
    """H alpha, [N II], [S II] with one narrow width, plus one broad H alpha"""
    k=(w/(1+z)>6400)&(w/(1+z)<6850)&np.isfinite(f)&np.isfinite(e)&(e>0)&(e<50); x,y,q=w[k],f[k],e[k]; g=lambda a,v,s:gauss(x,vac(a)*(1+z),v,s)
    def m(x,b,t,n,n2,s1,s2,v,sn,B,vb,sb): return b+t*(x/(1+z)-6563)/100+n*g(6562.8,v,sn)+n2*(g(6583.5,v,sn)+g(6548.0,v,sn)/2.96)+s1*g(6716.4,v,sn)+s2*g(6730.8,v,sn)+B*g(6562.8,vb,sb)
    p,cv=curve_fit(m,x,y,p0=[np.median(y),0,200,100,50,50,0,110,300,0,1000],sigma=q,absolute_sigma=True,maxfev=40000); d=np.sqrt(np.diag(cv))
    return dict(narrow=(p[2],d[2]),nii=(p[3],d[3]),broad=(p[8],d[8]),fwhm=(2.3548*abs(p[10]),2.3548*d[10]),velocities=(p[6],p[9]),widths=(abs(p[7]),abs(p[10])))
def halpha_two(A,B,z,same_width):
    """H alpha of two spectra at once: the narrow lines are the same in both, broad H alpha is free in each (same_width: with one common velocity and width)"""
    S=[]
    for w,f,e in (A,B): k=(w/(1+z)>6400)&(w/(1+z)<6850)&np.isfinite(f)&np.isfinite(e)&(e>0)&(e<50); S.append((w[k],f[k],e[k]))
    g=lambda x,a,v,s:gauss(x,vac(a)*(1+z),v,s)
    def left(p,i):
        x,y,q=S[i]; n,n2,s1,s2,v,sn=p[4:10]; F=p[10+i]; vb,sb=p[12:14] if same_width or i==0 else p[14:16]
        return (y-p[2*i]-p[2*i+1]*(x/(1+z)-6563)/100-n*g(x,6562.8,v,sn)-n2*(g(x,6583.5,v,sn)+g(x,6548.0,v,sn)/2.96)-s1*g(x,6716.4,v,sn)-s2*g(x,6730.8,v,sn)-F*g(x,6562.8,vb,sb))/q
    r=least_squares(lambda p:np.r_[left(p,0),left(p,1)],[10,0,10,0,100,60,20,20,0,120,900,330,0,800]+([] if same_width else [0,1000])); p=r.x; b=p[12:14] if same_width else p[14:16]
    return dict(velocity_narrow=p[8],width_narrow=abs(p[9]),velocity_broad=[p[12],b[0]],width_broad=[abs(p[13]),abs(b[1])],ratio=p[10]/p[11])


if __name__=='__main__':
    D=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(D,'results.json')
    def spec(n): r=list(csv.DictReader(open(os.path.join(D,'spectrum_'+n+'.csv')))); return tuple(np.array([float(x[k]) for x in r]) for k in ('wavelength_vacuum_A','flux','err'))
    num=lambda x:float(f'{x:.7g}'); out={'units':'km/s (width = standard deviation of the Gaussian), 1e-17 erg/s/cm2','[O III] 5007':{},'H alpha':{}}
    q=free(*spec('j0139_desi'),'[O III] 5007',.1196); out['[O III] 5007']['j0139_desi']=dict(velocity=num(q[2]),width=num(q[4]))
    for n,z in (('j0139_desi',.1196),('j0216_desi',.1609),('j0216_sdss',.1609)):
        h=halpha(*spec(n),z); out['H alpha'][n]=dict(redshift=z,velocity_narrow=num(h['velocities'][0]),width_narrow=num(h['widths'][0]),velocity_broad=num(h['velocities'][1]),width_broad=num(h['widths'][1]),
            broad_flux=num(h['broad'][0]),broad_flux_error=num(h['broad'][1]),broad_fwhm=num(h['fwhm'][0]),broad_fwhm_error=num(h['fwhm'][1]))
    key='J0216 H alpha, DESI and SDSS fitted together'; out[key]={'redshift':.1609}
    for t,m in (('same narrow lines',False),('same narrow lines and same broad width',True)): out[key][t]={k:([num(x) for x in v] if isinstance(v,list) else num(v)) for k,v in halpha_two(spec('j0216_desi'),spec('j0216_sdss'),.1609,m).items()}
    j=json.load(open(R)); j['fits_by_refit_lines']=out; json.dump(j,open(R,'w'),indent=1,ensure_ascii=False); print(json.dumps(out,indent=1))
