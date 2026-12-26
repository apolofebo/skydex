"""Gaia DR4 positions of TIC 134813099, one per transit (own reduction from the CCD centroids)."""
import csv,numpy as np
arr=lambda s:np.array([float(x) if x.strip() not in('','null','NaN','nan') else np.nan for x in str(s).replace('true','1').replace('false','0').strip('[](){}"').split(',')])
def transits(f='ast.csv',verbose=False):
    o=[]
    for r in csv.DictReader(open(f)):
        if 'true' in(r['multipeak'].lower(),r['blended'].lower()):continue
        al,er,th,tn=(arr(r[k]) for k in('centroid_pos_al','centroid_pos_error_al','scan_pos_angle','obs_time_tcb'));fl=np.nan_to_num(arr(r['ccd_proc_flags'])).astype(int)
        g=(arr(r['used_by_agis_al'])>.5)&np.isfinite(al)&np.isfinite(er)&((fl&0x50)==0);g[0]=False
        if g.sum()<3:continue
        g&=abs(al-np.median(al[g]))<5*np.maximum(er,.05)
        if g.sum()<3:continue
        w=1/er[g]**2;m=w@al[g]/w.sum();sc=np.std(al[g],ddof=1)/g.sum()**.5
        o.append(((tn[g].mean()+float(r['obs_time_bary_corr']))/86400e9+55197-57936.375,np.radians(th[g].mean()),float(r['parallax_factor_al']),m,w.sum()**-.5,sc,g.sum(),float(np.nanmean(arr(r['colour_factor_al'])[1:])),float(r['zeta'])))
    return np.array(sorted(o))   # days from J2017.5, angle, parallax factor, position (mas), formal error, error from scatter, n, colour factor, zeta (sign = field of view)
def base(d,acc=2):
    t=d[:,0]/365.25;s,c=np.sin(d[:,1]),np.cos(d[:,1]);A=[s,c,s*t,c*t,d[:,2],d[:,7]]
    if acc>0:A+=[s*t*t/2,c*t*t/2]
    if acc>1:A+=[s*t**3/6,c*t**3/6]
    return np.array(A).T
def solve(A,y,w):
    b=np.linalg.lstsq(A*w[:,None],y*w,rcond=None)[0];return b,(((y-A@b)*w)**2).sum()
if __name__=='__main__':
    d=transits();print(len(d),'transits; formal error median %.3f, scatter error %.3f mas; span %.0f to %.0f'%(np.median(d[:,4]),np.median(d[:,5]),d[0,0],d[-1,0]))
    for a in(0,1,2):
        A=base(d,a);w=np.ones(len(d));b,_=solve(A,d[:,3],w);r=d[:,3]-A@b
        for _ in range(20):w=1/np.maximum(abs(r),1e-3)/1;w=np.minimum(w,1/np.std(r));b,_=solve(A,d[:,3],w**.5*1);r=d[:,3]-A@b
        print('acc',a,b.round(3),'rms %.4f mad-sigma %.4f'%(np.std(r),1.4826*np.median(abs(r-np.median(r)))),'worst',np.sort(abs(r))[-6:].round(2))
    p=[(d[i,0]) for i in range(1,len(d)) if d[i,0]-d[i-1,0]<.12];q=[(i-1,i) for i in range(1,len(d)) if d[i,0]-d[i-1,0]<.12];print('pairs of close transits',len(q),'difference/√2 rms',np.std([r[j]-r[i] for i,j in q])/2**.5)
