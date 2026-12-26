"""Shift of Gaia's light centre while the inner pair of TIC 339809752 is in eclipse; and the single velocities."""
import numpy as np,pandas as pd
from data import transits
from all import test
from orb import rv
from clock import shp,P0,PO,TP,EO,WO
rng=np.random.default_rng(1)
n=pd.read_csv('nss.csv');n=n[n.solution_type=='Orbital'].iloc[0];o=[n.period,n.t_periastron,n.eccentricity,n.arg_periastron]
B=pd.read_csv('clock.csv');t=B.t.values;T=(B.src=='TESS(entry)').values*1.;X=np.c_[np.ones(len(t)),t/1000,shp(t),T];W=1/np.hypot(B.e,1).values;q=np.linalg.lstsq(X*W[:,None],B.oc.values*W,rcond=None)[0];tm=float(open('tm.txt').read())*P0
ph=lambda t:((t-tm-(q[0]+q[1]*t/1000+q[2]*shp(t))/1440)/P0+.25)%1-.25
AS=-q[2]
if __name__=='__main__':
    d=transits('ast.csv');g=pd.read_csv('gphot.csv');tg=g.t.values+2455197.5-2457000;m=g.m.values;h=ph(tg);w=.075;oo=(abs(h)>.09)&(abs(h-.5)>.09);m0=np.nanmedian(m[oo]);sc=1.4826*np.nanmedian(abs(m[oo]-m0))
    print('scatter',round(sc,4),'main',[(round(a,3),round(b,3)) for a,b in sorted(zip(h,m-m0)) if abs(a)<w],'\nsecond',[(round(a-.5,3),round(b,3)) for a,b in sorted(zip(h,m-m0)) if abs(a-.5)<w])
    tt=d[:,0]+936.875;j=np.array([np.argmin(abs(tg-x)) for x in tt]);dm=np.where(abs(tg[j]-tt)<.02,m[j]-m0,np.nan);hh=ph(tt);win=(abs(hh)<w)|(abs(hh-.5)<w)
    a_sin=AS*60/499.005;si=np.sin(np.radians(n.inclination));a12=a_sin/si;aph=n.semi_major_axis/n.parallax;r=a12/aph;print('timing size %.2f min, pair orbit %.3f AU, light orbit %.3f AU, r %.2f'%(AS,a12,aph,r),'expect +%.2f or %.2f'%(1+r,1-r))
    for nm,use in(('eclipse only',np.where(win&(dm>3*sc),1-10**(-.4*np.nan_to_num(dm)),0)),('all brightness changes',1-10**(-.4*np.nan_to_num(dm)))):
        go,k,res,p,J=test(d,tt,use,o);a=go(use);sh=np.array([go(rng.permutation(use)) for _ in range(3000)]);print(nm,'n',k.sum(),'used',((use>.01)&k).sum(),'shift %.2f+-%.2f'%a,'shuffle sd %.2f, as high %.4f, in SE %.4f'%(sh[:,0].std(),(sh[:,0]>=a[0]).mean(),(sh[:,0]/sh[:,1]>=a[0]/a[1]).mean()),'noise %.3f orbit %.2f'%(J,p.std()))
        if nm[0]=='e':
            for i in np.where((use>0)&k)[0]:print('   %.1f ph %.3f depth %.3f p %.2f res %.2f without %.2f'%(tt[i],hh[i],use[i],p[i],res[i],go(np.where(np.arange(len(use))==i,0,use),k&(np.arange(len(use))!=i))[0]))
    v=pd.read_csv('rv.csv');v=v[v.valid];tv=v.t.values+2455197.5-2457000;hv=ph(tv);y=v.v.values;e=np.hypot(v.e,5).values;S=rv(tv,PO,TP,EO,WO,1.)
    A=np.c_[np.ones(len(y)),S,np.sin(2*np.pi*hv),np.cos(2*np.pi*hv)];f=lambda i,c=slice(None):np.linalg.lstsq((A[i]/e[i,None])[:,c],y[i]/e[i],rcond=None)[0]
    al=np.arange(len(y));b=f(al);bo=np.array([f(rng.integers(0,len(y),len(y))) for _ in range(2000)]);print('velocities: g %.1f outer %.1f inner sin %.1f cos %.1f'%tuple(b),'+-',(1.4826*np.median(abs(bo-np.median(bo,0)),0)).round(1),'rms',(y-A@b).std().round(1),'raw',y.std().round(1))
    for i in np.argsort(hv):print('   %.3f %.1f +- %.1f outer %.2f res %.1f'%(hv[i],y[i],v.e.values[i],S[i],(y-A@b)[i]))
