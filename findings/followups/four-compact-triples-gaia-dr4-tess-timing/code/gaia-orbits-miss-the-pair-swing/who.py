"""Whose lines and whose light does Gaia see? (1) single velocities against the eclipse period and the outer orbit; (2) shift of the light centre in eclipse; (3) sign of the light-time wave."""
import numpy as np,pandas as pd,sys
from clock import CAT,ET,curve,period
from data import transits
from all import test
from orb import kep,rv
rng=np.random.default_rng(1);V=pd.read_csv('rv.csv')
def anom(t,P,T,e):
    E=kep(2*np.pi*(t-T)/P,e);return 2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2)),np.mod(2*np.pi*(t-T)/P,2*np.pi)
def ltt(o,t):v,_=anom(t,o.outer_period_d,o.t_periastron_btjd,o.eccentricity);return (1-o.eccentricity**2)/(1+o.eccentricity*np.cos(v))*np.sin(v+np.radians(o.arg_periastron_deg))
def dyn(o,t):v,M=anom(t,o.outer_period_d,o.t_periastron_btjd,o.eccentricity);d=np.mod(v,2*np.pi)-M;d=(d+np.pi)%(2*np.pi)-np.pi;return d+o.eccentricity*np.sin(v)
for tic in CAT.index:
    o=CAT.loc[tic];q=period(tic);e=ET[ET.tic==tic];two=e.eclipse_type.any();Pp=o.pair_period_d;Pe=Pp if not two else (q[1]*2 if abs(q[1]*2-Pp)<.05 else q[1]);ph=lambda t:((t-q[0]-0*curve(tic,t))/Pe+.5)%1-.5
    print('\n##',tic,'Pe %.5f'%Pe)
    v=V[(V.tic==tic)&(V.valid)];t=v.t.values+2455197.5-2457000;y=v.v.values;er=np.hypot(v.e,2).values;S=rv(t,o.outer_period_d,o.t_periastron_btjd,o.eccentricity,np.radians(o.arg_periastron_deg),1.)
    def go(p,out=True,y=y):
        a=2*np.pi*ph(t) if p is None else 2*np.pi*(t-q[0])/p;A=np.column_stack([np.ones(len(y))]+([S] if out else [])+([np.sin(a),np.cos(a)] if p!=0 else []));c=np.linalg.lstsq(A/er[:,None],y/er,rcond=None)[0];return c,(((y-A@c)/er)**2).sum(),(y-A@c).std()
    a,b,c=go(0),go(None),go(None,False);Z=np.array([go(Pe*(1+x))[1] for x in rng.uniform(-.15,.15,1000)]);print('velocities n %d: raw sd %.1f; outer only chi2 %.0f rms %.1f K %.1f; + eclipse period chi2 %.0f rms %.1f outer %.1f sin %.1f cos %.1f; random periods as good %.3f'%(len(y),y.std(),a[1],a[2],a[0][1],b[1],b[2],b[0][1],b[0][2],b[0][3],(Z<=b[1]).mean()))
    tt=e.time_btjd.values;s=np.hypot(e.time_error_d,1.2/1440).values;n=e.cycle_index.values;k=e.eclipse_type.values;B=[np.ones(len(tt)),n]+([k] if two else [])
    a1=o.k1_kms*o.outer_period_d*86400*(1-o.eccentricity**2)**.5/(2*np.pi*299792.458)/60
    for nm,X in(('light time',[ltt(o,tt)]),('dynamical',[dyn(o,tt)]),('both',[ltt(o,tt),dyn(o,tt)]),('both + P/2',[ltt(o,tt),dyn(o,tt),np.cos(4*np.pi*tt/o.outer_period_d),np.sin(4*np.pi*tt/o.outer_period_d)])):
        X=np.column_stack(B+X);u=np.linalg.lstsq(X/s[:,None],tt/s,rcond=None)[0];N=np.linalg.pinv((X/s[:,None]).T@(X/s[:,None]));print('   timing %-11s chi2 %.0f'%(nm,(((tt-X@u)/s)**2).sum()),'sizes min',[f'{a*1440:.2f}+-{b*1440:.2f}' for a,b in zip(u[len(B):],np.diag(N)[len(B):]**.5)],'(Gaia line orbit %.2f)'%a1 if nm=='light time' else '')
    # in-eclipse shift
    g=pd.read_csv(f'{tic}/gphot.csv');tg=g.t.values+2455197.5-2457000;m=g.m.values;h=ph(tg);print('   Gaia photometry n %d; faintest:'%len(m),[(round(float(x),3),round(float(z),3)) for x,z in sorted(zip(h,m-np.nanmedian(m)),key=lambda a:-a[1])[:12]],'scatter %.4f'%(1.4826*np.nanmedian(abs(m-np.nanmedian(m)))))
    nss=pd.read_csv(f'{tic}/nss.csv');nss=nss[nss.solution_type.isin(['Orbital','AstroSpectroSB1'])]
    if len(nss):
        z=nss.iloc[0];d=transits(f'{tic}/ast.csv');ta=d[:,0]+936.875;j=np.array([np.argmin(abs(tg-x)) for x in ta]);dm=np.where(abs(tg[j]-ta)<.02,m[j]-np.nanmedian(m),np.nan);sc=1.4826*np.nanmedian(abs(m-np.nanmedian(m)));use=np.where((dm>max(4*sc,.012)),1-10**(-.4*np.nan_to_num(dm)),0)
        go2,kk,r,p,J=test(d,ta,use,[z.period,z.t_periastron,z.eccentricity,z.arg_periastron]);print('   light orbit %.4f AU; shift %.2f+-%.2f'%((z.semi_major_axis/z.parallax,)+go2(use)),'used',((use>0)&kk).sum(),'of',kk.sum(),[(round(float(hh),3),round(float(u),3),round(float(pp),2)) for hh,u,pp in zip(ph(ta)[(use>0)&kk],use[(use>0)&kk],p[(use>0)&kk])],'noise %.3f'%J)
