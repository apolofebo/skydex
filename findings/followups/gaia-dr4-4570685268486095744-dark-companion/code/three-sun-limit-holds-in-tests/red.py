"""Gaia DR4 epoch astrometry file -> one along-scan position per transit (year, scan angle, parallax factor, position, error)."""
import csv,sys,numpy as np
csv.field_size_limit(10**9)
def arr(s):return np.array([np.nan if v.strip() in('NaN','null','') else 1. if v.strip()=='true' else 0. if v.strip()=='false' else float(v) for v in s[1:-1].split(',')])
def read(f,err=1.05):
    o=[]
    for r in csv.DictReader(open(f)):
        if 'true' in(r['multipeak'].lower(),r['blended'].lower()):continue
        x,e,th,t=(arr(r[k]) for k in('centroid_pos_al','centroid_pos_error_al','scan_pos_angle','obs_time_tcb'));g=(arr(r['used_by_agis_al'])>.5)&np.isfinite(x)&np.isfinite(e)&((np.nan_to_num(arr(r['ccd_proc_flags'])).astype(int)&0x50)==0);g[0]=False
        if g.sum()<3:continue
        g&=abs(x-np.median(x[g]))<5*e
        if g.sum()<3:continue
        w=1/e[g]**2;o.append((2010+(t[g].mean()+float(r['obs_time_bary_corr']))/(365.25*86400e9),np.radians(th[g].mean()),float(r['parallax_factor_al']),w@x[g]/w.sum(),err*w.sum()**-.5))
    return np.array(sorted(o))
