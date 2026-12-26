"""For eight triples: does the light centre move toward the third star (r+1) or not (1-r) while the inner pair is in eclipse? And which way do the lines move?"""
import numpy as np,pandas as pd,csv,os
from data import transits,base
from orb import kep,rv
# TIC: inner period, time of a deep eclipse (BTJD), ratio of timing amplitude to the light-centre orbit and error, sign of the timing against the Gaia orbit
S={134813099:(2.9294165,None,2.284,.062,-1),158631654:(1.787043,None,1.046,.009,1),2232963:(.943431,1818.282,1.057,.049,1),268944177:(1.959232,None,3.555,.492,1),326639768:(2.776914,None,1.535,.037,1),355797947:(1.45799033,1518.63327,1.370,.045,1),366972961:(2.51269268,1768.57076,1.034,.028,-1),88459227:(1.053206,None,95/152,.03,1)}
def load(T):
    d=transits(f'{T}/ast.csv');g=pd.read_csv(f'{T}/gphot.csv');tg=g.t.values+197.5+2455000-2457000;m=(g.m-g.m.median()).values;tt=d[:,0]+936.875
    j=np.array([np.argmin(abs(tg-x)) for x in tt]);dm=np.where(abs(tg[j]-tt)<.02,m[j],np.nan)
    n=[r for r in csv.DictReader(open(f'{T}/nss.csv')) if r['solution_type']=='Orbital'][0];o=[float(n[k]) for k in('period','t_periastron','eccentricity','arg_periastron')];return d,tt,dm,tg,m,o
def fold(tg,m,P0):
    """Gaia's own eclipse phase: scan reference time (and small period change) for two dips half a period apart"""
    b=None
    for P in P0*(1+np.linspace(-3e-5,3e-5,13)):
        ph=(tg/P)%1
        for c in np.arange(0,1,.004):
            q=abs((ph-c+.25)%.5-.25)<.035
            if 2<q.sum()<len(m)*.4:
                v=np.nansum(m[q])-q.sum()*np.nanmean(m)
                if b is None or v>b[0]:b=(v,P,c)
    return b[1:]
def test(d,tt,use,o,j=.05,floor=None):
    P,Tp,e0,w=o;E=kep(2*np.pi*(tt-Tp-936.875)/P,e0);X,Y=np.cos(E)-e0,np.sqrt(1-e0**2)*np.sin(E);s,c=np.sin(d[:,1]),np.cos(d[:,1]);A0=base(d,0);O=np.array([s*X,s*Y,c*X,c*Y]).T;y=d[:,3];A=np.c_[A0,O]
    k=np.ones(len(y),bool);J=j
    for _ in range(8):
        w_=1/np.hypot(d[:,4],J);b=np.linalg.lstsq(A[k]*w_[k,None],y[k]*w_[k],rcond=None)[0];r=y-A@b;k=abs(r)<5*1.4826*np.median(abs(r[k]))
        if floor is None:J=np.sqrt(max(1e-4,np.var(r[k])-np.median(d[k,4])**2))
    w_=1/np.hypot(d[:,4],J);p=O@b[-4:]
    def go(u,mk=k):
        B=np.c_[A,p*u];C=np.linalg.pinv((B[mk]*w_[mk,None]).T@(B[mk]*w_[mk,None]));q=C@((B[mk]*w_[mk,None]).T@(y[mk]*w_[mk]));return q[-1],C[-1,-1]**.5
    return go,k,r,p,J
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for T,(Pi,t0,ra,er,sg) in S.items():
        if not os.path.exists(f'{T}/ast.csv'):continue   # only this star's data are attached; fetch.py gets the others
        d,tt,dm,tg,m,o=load(T);Pb,c=fold(tg,m,Pi);q=abs((tt/Pb-c+.25)%.5-.25)*Pb;sc=1.4826*np.nanmedian(abs(m));lim=max(.012,4*sc);inn=(q<.09*Pb)&(dm>lim);use=np.where(inn,1-10**(-.4*np.nan_to_num(dm)),0)
        go,k,r,p,J=test(d,tt,use,o);a=go(use);sh=np.array([go(rng.permutation(use))[0] for _ in range(1000)]);n=(inn&k).sum()
        jk=[go(np.where(np.arange(len(use))==i,0,use),k&(np.arange(len(use))!=i))[0] for i in np.where(inn&k)[0]]
        v=pd.read_csv(f'{T}/rv.csv');v=v[v.valid.astype(str).str.lower()=='true'];rvs=''
        if len(v)>8:
            tv=v.t.values+2455197.5-2457000;ev=np.hypot(v.e.values,5);A=np.array([np.ones(len(tv)),np.cos(2*np.pi*tv/Pi),np.sin(2*np.pi*tv/Pi),rv(tv,o[0],o[1]+936.875,o[2],np.radians(o[3]),1.)]).T
            f=lambda i:np.linalg.lstsq(A[i]/ev[i,None],v.v.values[i]/ev[i],rcond=None)[0];b=f(np.arange(len(tv)));re=v.v.values-A@b;B=np.array([f(rng.integers(0,len(tv),len(tv)))[3] for _ in range(1000)]);rvs='lines: outer %.1f+-%.1f inner %.1f rms %.1f n %d'%(b[3],1.4826*np.median(abs(B-np.median(B))),np.hypot(b[1],b[2]),re.std(),len(tv))
        print(T,'n',k.sum(),'in eclipse',n,'depths',np.sort(use[inn&k]).round(2),'extra noise %.3f'%J,'orbit',np.std(p).round(2),'\n   shift %.2f+-%.2f'%a,'shuffled sd %.2f'%sh.std(),'expect third side %.2f, entry %.2f'%(ra+1,1-ra),'leave one out %.2f..%.2f'%(min(jk or[0]),max(jk or[0])),'timing sign',sg,rvs,flush=True)
