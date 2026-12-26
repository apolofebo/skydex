"""writes eclipse_times.csv and results.csv from the photometry tables (standard library, about a minute)"""
import csv,math
from turning import *
tt=[]; res=[]
for s in SH:
    S0=interval(s); r=dict(key=s,name=SH[s]['name'],period_d=SH[s]['period_d'])
    for lab,Z in (('ZTF',ztf(s)),('TESS',tess(s))):
        X=[]; M=[]
        for k in sorted({k for e,k in Z}):
            a,b=Z.get(('main',k)),Z.get(('second',k)); d=(a or b)[3]; 
            if a and b: d=(a[3]+b[3])/2; X.append((d,S0+b[0]-a[0],math.hypot(a[1],b[1]))); M.append((d,(a[0]+b[0])/2,math.hypot(a[1],b[1])/2))
            tt.append((s,lab,k,'%.2f'%year(d),*(['%.1f'%a[0],'%.1f'%a[1],a[2]] if a else ['','',0]),*(['%.1f'%b[0],'%.1f'%b[1],b[2]] if b else ['','',0]),*(['%.1f'%X[-1][1],'%.1f'%X[-1][2]] if a and b else ['',''])))
        b,e,c,c0,n,a0=trend(X); mb,me,mc,mc0,_,ma=trend(M); r.update({lab+'_rate':'%.2f'%b,lab+'_rate_error':'%.2f'%e,lab+'_chi2_line':'%.1f'%c,lab+'_chi2_no_change':'%.1f'%c0,lab+'_n':n,lab+'_common_max':'%.1f'%max(abs(m[1]-ma-mb*(m[0]-TREF)/365.25) for m in M),lab+'_common_chi2':'%.1f'%mc})
    g=gaia(s); q=S0+g['second'][0]-g['main'][0]; e=math.hypot(g['main'][1],g['second'][1]); tt.append((s,'Gaia','2014-2020','%.2f'%year(g['date']),'%.1f'%g['main'][0],'%.1f'%g['main'][1],g['main'][4],'%.1f'%g['second'][0],'%.1f'%g['second'][1],g['second'][4],'%.1f'%q,'%.1f'%e))
    r.update(Gaia_rate='%.2f'%(g['second'][2]-g['main'][2]),Gaia_rate_error='%.2f'%math.hypot(g['main'][3],g['second'][3]),Gaia_redchi_main='%.2f'%g['main'][5],Gaia_redchi_second='%.2f'%g['second'][5]); res.append(r); print(r)
w=csv.writer(open(D+'eclipse_times.csv','w',newline='')); w.writerow('star survey season year main_min main_error main_points second_min second_error second_points interval_min interval_error'.split()); w.writerows(tt)
w=csv.DictWriter(open(D+'results.csv','w',newline=''),fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
