"""Times of both eclipses of five binaries from the tables in this folder (standard library only).
Shape of an eclipse: 1-(1-exp(1-cosh(u/width)))^power. Its width and power come from all ZTF points of the star
(shapes.csv) and stay fixed; every time is the shift that fits best, with free depth and free normal level."""
import csv,math,os
D=os.path.dirname(os.path.abspath(__file__))+os.sep; TREF=59500.0
def rows(f): return list(csv.DictReader(open(D+f,encoding='utf-8')))
def shape(u,d,g):
    x=abs(u/d)
    return 0.0 if x>12 else 1-(1-math.exp(1-math.cosh(x)))**g
def wrap(x): return (x+.5)%1-.5
def year(m): return 2000+(m-51544.5)/365.25
def line(T,Y,W):
    """weighted straight fit y = a + b*t"""
    s=sx=sy=sxx=sxy=0.0
    for t,y,w in zip(T,Y,W): s+=w; sx+=w*t; sy+=w*y; sxx+=w*t*t; sxy+=w*t*y
    d=s*sxx-sx*sx
    if d<=1e-12*max(s*sxx,1e-30): return sy/s,0.0,9e9
    b=(s*sxy-sx*sy)/d; return (sy-b*sx)/s,b,math.sqrt(s/d)
def cost(T,Y,S):
    """level and depth free; points more than 2.5 sigma off count less"""
    W=[1/s**2 for s in S]
    for _ in range(3):
        a,b,_e=line(T,Y,W); W=[1/s**2*min(1,2.5/max(abs(y-a-b*t)/s,1e-9)) for t,y,s in zip(T,Y,S)]
    c=0.0
    for t,y,s in zip(T,Y,S): r=abs(y-a-b*t)/s; c+=r*r if r<2.5 else 5*r-6.25
    return (c if b>0 else 9e9),b
def when(U,Y,S,F):
    """U minutes from the fixed clock, F(minutes, index) expected shape -> shift, error, depth"""
    f=lambda q: cost([F(u-q,i) for i,u in enumerate(U)],Y,S)
    q=min(range(-90,91,5),key=lambda z:f(z)[0]); q=min((q+z for z in range(-6,7)),key=lambda z:f(z)[0]); q=min((q+.1*z for z in range(-12,13)),key=lambda z:f(z)[0])
    c,b=f(q); k=max(1.0,c/max(len(U)-3,1)); d=3.0; up=(f(q+d)[0]+f(q-d)[0])/2-c
    return q,d*math.sqrt(k/max(up,1e-6)),b
SH={r['key']:r for r in rows('shapes.csv')}
def par(s,e):
    r=SH[s]; return float(r[e+'_phase']),float(r['width_%s_min'%e]),float(r['power_'+e]),float(r['depth_%s_g'%e])/float(r['depth_%s_r'%e])
def ztf(s,ph=None):
    """{(eclipse,year): (shift, error, points inside, mean date)}"""
    ph=ph or [r for r in rows('eclipse_photometry.csv') if r['star']==s and r['survey']!='Gaia G']; P=float(SH[s]['period_d']); out={}
    for e in ('main','second'):
        c,w,g,k=par(s,e); L=[]
        for r in ph:
            m=float(r['mjd']); u=wrap((m-TREF)/P-c)*P*1440
            if abs(u)<max(4.5*w,.07*P*1440): L.append((int(year(m)),u,float(r['mag_below_normal']),float(r['error']),k if r['survey']=='ZTF g' else 1.0,m))
        for y in sorted({l[0] for l in L}):
            q=[l for l in L if l[0]==y]; n=sum(abs(l[1])<1.5*w for l in q)
            if n<5: continue
            t,er,b=when([l[1] for l in q],[l[2] for l in q],[l[3] for l in q],lambda u,i:q[i][4]*shape(u,w,g)); out[e,y]=(t,er,n,sum(l[5] for l in q)/len(q),b)
    return out
def tess(s,tb=None):
    tb=tb or [r for r in rows('tess_eclipses.csv') if r['star']==s]; out={}
    for e in ('main','second'):
        c,w,g,k=par(s,e); h=float(SH[s]['depth_%s_r'%e])
        for sec in sorted({int(r['sector']) for r in tb}):
            q=[r for r in tb if int(r['sector'])==sec and r['eclipse']==e]; x=float(q[0]['exposure_min'])
            F=lambda u,i:sum(1-10**(-.4*h*shape(u+(j-3)/6*math.hypot(x,10),w,g)) for j in range(7))/7   # smoothed by exposure and 10-minute bins
            t,er,b=when([float(r['minutes']) for r in q],[float(r['light_lost']) for r in q],[float(r['error']) for r in q],F); out[e,sec]=(t,er,sum(abs(float(r['minutes']))<1.5*w for r in q),float(q[0]['mjd']),b)
    return out
def gaia(s,ph=None):
    """Gaia alone: shift at its mean date and drift in minutes per year, for each eclipse"""
    ph=ph or [r for r in rows('eclipse_photometry.csv') if r['star']==s and r['survey']=='Gaia G']; P=float(SH[s]['period_d']); M=[float(r['mjd']) for r in ph]; t0=sum(M)/len(M); out={'date':t0}
    Y=[float(r['mag_below_normal']) for r in ph]
    for e in ('main','second'):
        c,w,g,k=par(s,e); L=[(wrap((m-TREF)/P-c)*P*1440,(m-t0)/365.25,y) for m,y in zip(M,Y)]; L=[l for l in L if abs(l[0])<5*w]
        def f(q,r):
            T=[shape(u-q-r*x,w,g) for u,x,_ in L]; a=0.0; W=[1.0]*len(L)
            for _ in range(2):
                b=sum(z*t*l[2] for z,t,l in zip(W,T,L))/max(sum(z*t*t for z,t in zip(W,T)),1e-9); W=[min(1,.015/max(abs(l[2]-b*t),1e-9)) for t,l in zip(T,L)]
            v=[abs(l[2]-b*t)/.006 for t,l in zip(T,L)]; return sum(r*r if r<2.5 else 5*r-6.25 for r in v) if b>0 else 9e9
        c0,q,r=min((f(q,r),q,r) for q in range(-60,61,4) for r in range(-30,31,2))
        for st in (2,.5,.1): c0,q,r=min((f(q+i*st,r+j*st/2),q+i*st,r+j*st/2) for i in range(-4,5) for j in range(-4,5))
        k=max(1.0,c0/max(len(L)-3,1)); h=2.0; A=(f(q+h,r)+f(q-h,r)-2*c0)/2/h**2; B=(f(q,r+h)+f(q,r-h)-2*c0)/2/h**2; C=(f(q+h,r+h)+f(q-h,r-h)-f(q+h,r-h)-f(q-h,r+h))/8/h**2; d=max(A*B-C*C,1e-9)
        out[e]=(q,math.sqrt(k*B/d),r,math.sqrt(k*A/d),sum(abs(l[0]-q-r*l[1])<1.5*w for l in L),c0/max(len(L)-3,1))
    return out
def interval(s):
    """minutes from the main to the next second eclipse on the fixed clock"""
    r=SH[s]; return ((float(r['second_phase'])-float(r['main_phase']))%1)*float(r['period_d'])*1440
def trend(X):
    """X list of (date, value, error): slope per year, error (scaled by scatter), chi2 of the line, chi2 of no change"""
    T=[(x[0]-TREF)/365.25 for x in X]; Y=[x[1] for x in X]; W=[1/x[2]**2 for x in X]; a,b,e=line(T,Y,W); c=sum(w*(y-a-b*t)**2 for t,y,w in zip(T,Y,W)); m=sum(w*y for y,w in zip(Y,W))/sum(W); c0=sum(w*(y-m)**2 for y,w in zip(Y,W)); n=len(X)
    return b,e*max(1,math.sqrt(c/max(n-2,1))),c,c0,n,a
