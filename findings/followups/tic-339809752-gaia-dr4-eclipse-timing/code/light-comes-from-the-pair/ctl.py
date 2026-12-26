"""Controls: planted shifts, random inner periods for the velocities, sign of the outer velocity, 2025-26 test of the published forecast model, masses."""
import json
from pos import *
rng=np.random.default_rng(4)
d=transits('ast.csv');g=pd.read_csv('gphot.csv');tg=g.t.values+2455197.5-2457000;m=g.m.values;h=ph(tg);oo=(abs(h)>.09)&(abs(h-.5)>.09);m0=np.nanmedian(m[oo]);sc=1.4826*np.nanmedian(abs(m[oo]-m0));tt=d[:,0]+936.875;j=np.array([np.argmin(abs(tg-x)) for x in tt]);dm=np.where(abs(tg[j]-tt)<.02,m[j]-m0,np.nan);hh=ph(tt);win=(abs(hh)<.075)|(abs(hh-.5)<.075);use=np.where(win&(dm>3*sc),1-10**(-.4*np.nan_to_num(dm)),0)
go,k,r,p,J=test(d,tt,use,o);a=go(use);r2=2.87
for nm,c in(('pair',1-r2),('third star',1+r2),('none',0)):
    y0=d[:,3]-r;G=[]
    for _ in range(600):
        D=d.copy();D[:,3]=y0+c*p*use+r[k][rng.integers(0,k.sum(),len(d))];G.append(test(D,tt,use,o)[0](use)[0])
    print('planted',nm,round(c,2),'->',np.percentile(G,[2.5,50,97.5]).round(2),'share at or below real value',(np.array(G)<=a[0]).mean())
for nm,w in(('main eclipses only',abs(hh)<.075),('second eclipses only',abs(hh-.5)<.075)):
    u=np.where(w,use,0);kk=k&((use==0)|w);print(nm,(u[k]>0).sum(),'shift %.2f+-%.2f'%test(d,tt,u,o)[0](u,kk))
v=pd.read_csv('rv.csv');v=v[v.valid];tv=v.t.values+2455197.5-2457000;y=v.v.values;e=np.hypot(v.e,5).values;S=rv(tv,PO,TP,EO,WO,1.)
def chi(P,c=True):
    a=2*np.pi*(tv-tm)/P;A=np.c_[np.ones(len(y)),S]+0. if not c else np.c_[np.ones(len(y)),S,np.sin(a),np.cos(a)];q=np.linalg.lstsq(A/e[:,None],y/e,rcond=None)[0];z=y-A@q;return 1.4826*np.median(abs(z)),z.std()
P1=P0+q[1]*0/1;true=chi(P0-1.3e-5);Z=np.array([chi(P0*(1+x))[1] for x in rng.uniform(-.1,.1,2000)]);print('velocity scatter without pair %.1f, with pair %.1f; random periods as good %.4f'%(chi(P0,False)[1],true[1],(Z<=true[1]).mean()))
print('pair speed on the outer orbit %.1f km/s'%(2*np.pi*AS*60*299792.458/(PO*86400)/(1-EO**2)**.5))
# published model against ASAS-SN after the last TESS season
F=json.load(open('zen/fit.json'))['339809752'];x=F['params'];C=pd.read_csv('clock.csv')
abs_=lambda t,oc:tm+P0*np.round((t-tm-oc/1440)/P0)+oc/1440;tb=abs_(C.t.values,C.oc.values);n=np.round((tb-F['t_ref'])/F['P_in']);mod=x[0]+x[1]*n
for _ in range(3):mod=x[0]+x[1]*n+x[2]*shp(mod,*x[3:])
lin=F['q0'][0]+F['q0'][1]*n;R=pd.DataFrame(dict(src=C.src,t=C.t,mod=(tb-mod)*1440,lin=(tb-lin)*1440,e=C.e));s=(R.src=='ASAS-SN');cal=s&(R.t>1500)&(R.t<3600);new=s&(R.t>3600)
for c in('mod','lin'):z=np.average(R[c][cal],weights=1/(R.e[cal]**2+1));print(c,'zero %.1f'%z,'calibration scatter %.1f'%(R[c][cal]-z).std(),'2025-26:',[(round(a),round(b-z,1),round(f,1)) for a,b,f in zip(R.t[new],R[c][new],R.e[new])])
print('published model amplitude',F['amp_min'],F['outer'])
r_=AS*60/499.005/np.sin(np.radians(n_i:=141.93))/(.7448167/1.558194);a12=r_*(.7448167/1.558194);mf=a12**3/(1465/365.25)**2;print('r %.2f mf %.3f'%(r_,mf))
for B in(.3,.35,.4,.45,.5):print(' B %.2f third %.2f pair %.2f light pair side %.2f, third side %.2f'%(B,mf/B**2,mf/B**2*(1/B-1),B*(1-1/r_),B*(1+1/r_)))
