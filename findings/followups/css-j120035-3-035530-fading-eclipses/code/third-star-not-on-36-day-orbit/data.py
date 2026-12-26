"""Gaia positions (one per transit, own reduction) and velocities; position of the pair in its 3.17-day orbit."""
import csv,io,numpy as np,pandas as pd
arr=lambda s:np.array([float(x) if x.strip() not in('','null','NaN','nan') else np.nan for x in str(s).replace('true','1').replace('false','0').strip('[](){}"').split(',')])
def transits(f='ast.csv'):
    o=[]
    for r in csv.DictReader(open(f)):
        if 'true' in(r['multipeak'].lower(),r['blended'].lower()):continue
        al,er,th,tn=(arr(r[k]) for k in('centroid_pos_al','centroid_pos_error_al','scan_pos_angle','obs_time_tcb'));g=(arr(r['used_by_agis_al'])>.5)&np.isfinite(al)&np.isfinite(er)&((np.nan_to_num(arr(r['ccd_proc_flags'])).astype(int)&0x50)==0);g[0]=False
        if g.sum()<3:continue
        g&=abs(al-np.median(al[g]))<5*er
        if g.sum()<3:continue
        w=1/er[g]**2;o.append(((tn[g].mean()+float(r['obs_time_bary_corr']))/86400e9+55197-57936.375,np.radians(th[g].mean()),float(r['parallax_factor_al']),w@al[g]/w.sum(),w.sum()**-.5))
    return np.array(sorted(o))   # days from J2017.5, angle, parallax factor, position (mas), error
v=pd.read_csv('rv.csv');v['m']=v.t+55197-0.0;v=v[v.v.notna()]
P1,T1,DR,EC,ES=3.172496,53845.3124,.00485,.06298,.09346;e1=np.hypot(EC,ES);w1=np.arctan2(ES,EC)
def kep(M,e):
    E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def nu(M,e):E=kep(M,e);return 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))
def pair(m):   # velocity shape of the brighter star, 1 = K; it is eclipsed at f+w=90 deg
    f0=np.pi/2-w1;E0=2*np.arctan(np.sqrt((1-e1)/(1+e1))*np.tan(f0/2));M0=E0-e1*np.sin(E0);x=(m-T1-DR*((m-56000)/3652.5)**2)/P1;f=nu(M0+2*np.pi*x,e1);return np.cos(f+w1)+e1*np.cos(w1)
if __name__=='__main__':
    d=transits();q=np.loadtxt('../../../../code/css-j120035-3-035530-fading-eclipses/gaia_transits.csv',delimiter=',',skiprows=1);print(len(d),len(q));i=[abs(q[:,0]-57936.375-t).argmin() for t in d[:,0]];r=d[:,3]-q[i,1];print('own reduction against the entry: rms %.3f mas'%np.std(r),'max time gap',abs(q[i,0]-57936.375-d[:,0]).max(),'errors',np.median(d[:,4]),np.median(q[:,2]))
    for nm,c in(('valid',v.valid),('not valid',~v.valid&(abs(v.v)<200))):
        x=v[c];A=np.c_[np.ones(len(x)),pair(x.m.values)];w=1/x.e.values;b=np.linalg.lstsq(A*w[:,None],x.v*w,rcond=None)[0];z=(x.v-A@b)*w;print(nm,len(x),'mean %.1f K %.1f chi2 %.1f'%(b[0],b[1],(z**2).sum()),'left over km/s',(x.v-A@b).round(1).tolist())
