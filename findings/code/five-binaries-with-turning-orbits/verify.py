"""Measures every eclipse time again from the photometry in this folder, repeats the straight-line fits and compares them
with the tables and with the numbers in the entry. Standard library, a few seconds. Exit code 1 on any difference."""
import sys,os,math; sys.dont_write_bytecode=True
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from turning import *
bad=n=0
def eq(what,a,b,tol):
    global bad,n; n+=1
    if abs(float(a)-float(b))>tol: bad+=1; print('DIFFERENT',what,a,b)
T={(r['star'],r['survey'],r['season']):r for r in rows('eclipse_times.csv')}; R={r['key']:r for r in rows('results.csv')}; ST={r['key']:r for r in rows('stars.csv')}; seen=0; I={}; N={}
for s in SH:
    S0=interval(s); r=R[s]
    for lab,Z in (('ZTF',ztf(s)),('TESS',tess(s))):
        X=[]; M=[]
        for k in sorted({k for e,k in Z}):
            t=T[s,lab,str(k)]; seen+=1; a,b=Z.get(('main',k)),Z.get(('second',k))
            for e,v in (('main',a),('second',b)):
                if v: eq((s,lab,k,e),v[0],t[e+'_min'],.06); eq((s,lab,k,e,'error'),v[1],t[e+'_error'],.06)
                else: n+=1; bad+=t[e+'_min']!=''
            if a and b: d=(a[3]+b[3])/2; X.append((d,S0+b[0]-a[0],math.hypot(a[1],b[1]))); M.append((d,(a[0]+b[0])/2,math.hypot(a[1],b[1])/2)); eq((s,lab,k,'interval'),X[-1][1],t['interval_min'],.06)
        b,e,c,c0,m,_=trend(X); mb,_,mc,_,_,ma=trend(M); far=max(abs(q[1]-ma-mb*(q[0]-TREF)/365.25) for q in M); I[s,lab]=X; N[s,lab]=(b,e,c0,m,far,c)
        for k,v,tol in ((lab+'_rate',b,.006),(lab+'_rate_error',e,.006),(lab+'_chi2_line',c,.06),(lab+'_chi2_no_change',c0,.06),(lab+'_common_max',far,.06),(lab+'_common_chi2',mc,.06)): eq((s,k),v,r[k],tol)
    g=gaia(s); t=T[s,'Gaia','2014-2020']; seen+=1; eq((s,'Gaia interval'),S0+g['second'][0]-g['main'][0],t['interval_min'],.06); N[s,'Gaia']=(g['second'][2]-g['main'][2],math.hypot(g['main'][3],g['second'][3])); eq((s,'Gaia rate'),N[s,'Gaia'][0],r['Gaia_rate'],.006); eq((s,'Gaia rate error'),N[s,'Gaia'][1],r['Gaia_rate_error'],.006)
n+=1; bad+=seen!=len(T)
# ordinary binaries
Q={}; 
for r in rows('comparison_times.csv'): Q.setdefault(r['name'],[]).append(((float(r['year'])-2000)*365.25+51544.5,float(r['interval_min']),float(r['interval_error'])))
cmp_=rows('comparison_stars.csv')
for r in cmp_: b,e,*_=trend(Q[r['name']]); eq((r['name'],'rate'),b,r['rate_min_per_year'],.03); eq((r['name'],'error'),e,r['rate_error'],.03); n+=1; bad+=abs(b)>2*e   # the text: always within twice the error
def half(s,e):
    c,w,g,k=par(s,e); lo,hi=0,6*w
    for _ in range(40): m=(lo+hi)/2; lo,hi=(m,hi) if shape(m,w,g)>.5 else (lo,m)
    return 2*lo
print('star, interval change ZTF / TESS (min), period of main minus second eclipses (s), width at half depth main / second (min)')
for s in SH:
    b=N[s,'ZTF'][0]; dP=-b*60*float(SH[s]['period_d'])/365.25; X,Y=I[s,'ZTF'],I[s,'TESS']; N[s,'x']=(X[0][1]-X[-1][1],Y[0][1]-Y[-1][1],dP,half(s,'main'),half(s,'second')); print(' ',SH[s]['name'],'%.0f / %.0f'%N[s,'x'][:2],'%.1f'%dP,'%.0f / %.0f'%N[s,'x'][3:]); n+=1; bad+=not N[s,'x'][3]<N[s,'x'][4]
# numbers in the text
f=D+'../../five-binaries-with-turning-orbits.md'
if os.path.exists(f):
    text=open(f,encoding='utf-8').read(); u=lambda x,y:'\u2212%.1f ± %.1f'%(-x,y); want=[]
    for s in SH:
        q=u(*N[s,'ZTF'][:2])+' | '+u(*N[s,'TESS'][:2])+' | '; want.append(q+(u(*N[s,'Gaia']) if s!='j2202' else 'too few visits')+' |'); want.append('(%.1f, %.4f)'%(float(ST[s]['G_mag']),float(SH[s]['period_d'])))
    x=[N[s,'x'] for s in SH]; z=[N[s,v][4] for s in SH for v in ('ZTF','TESS') if s!='j1937']; h=[abs(float(r['rate_min_per_year'])) for r in cmp_]
    want+=['by %.0f to %.0f minutes'%(min(a[0] for a in x),max(a[0] for a in x)),'%.0f to %.0f seconds'%(min(a[2] for a in x),max(a[2] for a in x)),'at most %.0f minutes'%max(z),'%.0f in ZTF, %.0f in TESS'%(N['j1937','ZTF'][4],N['j1937','TESS'][4]),'from %.1f to %.1f hours'%(I['g2005','ZTF'][0][1]/60,I['g2005','ZTF'][-1][1]/60),'%s ordinary binaries'%('five six seven eight nine ten'.split()[len(cmp_)-5]),'%.2f to %.2f magnitudes'%(min(float(SH[s]['depth_%s_r'%e]) for s in SH for e in ('main','second')),max(float(SH[s]['depth_%s_r'%e]) for s in SH for e in ('main','second'))),'at most %.1f minutes per year'%max(h),
        '%.0f to %.0f minutes sooner'%(min(-N[s,v][0] for s in SH for v in ('ZTF','TESS')),max(-N[s,v][0] for s in SH for v in ('ZTF','TESS')))]
    for w in want:
        n+=1
        if w not in text: bad+=1; print('NOT IN THE TEXT:',w)
else: print('entry text not found next to this folder: numbers in the text not compared')
print(n,'checks,',bad,'different'); sys.exit(1 if bad else 0)
