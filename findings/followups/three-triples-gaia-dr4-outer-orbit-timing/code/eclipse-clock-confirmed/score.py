"""Score the parent's outer orbits on TESS sectors that the parent did not use."""
import json,numpy as np,pandas as pd
from tess import C,PI,T0
D=pd.read_csv('tess_times.csv');FIT=json.load(open('zen/fit.json'));rng=np.random.default_rng(1)
def kep(M,e):
    M=np.mod(M+np.pi,2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(40):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def shp(t,P,Tp,e,w):
    E=kep(2*np.pi*(t-Tp)/P,e);v=2*np.arctan2((1+e)**.5*np.sin(E/2),(1-e)**.5*np.cos(E/2));return (1-e*e)/(1+e*np.cos(v))*np.sin(v+w)
def gaia(tic,t,f=0):
    g=C.loc[tic];P=g.outer_period_d;return g.semi_amplitude_kms*P*86400*(1-g.eccentricity**2)**.5/(2*np.pi*299792.458)/60*shp(t,P,g.t_periastron_btjd+f*P,g.eccentricity,np.radians(g.arg_periastron_deg))
SG={302811582:-1,265237996:-1}
if __name__=='__main__':
    for tic in C.index:
        d=D[(D.tic==tic)&(D.rms<.05)];u=d.n_entry>0;t=d.btjd.values;y=d.oc_min.values;x=(t-2800)/1000;J=1.0
        X=np.c_[np.ones(len(t)),x];o=[]
        for nm,m in(('constant',0*t),('Gaia orbit',SG.get(tic,1)*gaia(tic,t))):
            q=np.linalg.lstsq(X[u],(y-m)[u],rcond=None)[0];r=y-m-X@q;N=np.linalg.inv(X[u].T@X[u]);sc=max(J,np.sqrt((r[u]**2).sum()/max(u.sum()-2,1)));ex=sc*np.sqrt(1+np.einsum('ij,jk,ik->i',X,N,X))
            o.append((nm,'used rms %.2f'%np.sqrt((r[u]**2).mean()),[(int(s),round(a,1),round(b,1)) for s,a,b in zip(d.sector[~u],r[~u],ex[~u])]))
        print(tic,*o,sep='\n   ')
        F=FIT.get(str(tic))
        if F:   # published forecast model: residual of my readings, zero point from the shared sectors
            p=np.array(F['params']);dr=rng.multivariate_normal(p,np.array(F['cov']),3000,method='eigh')
            def pr(p,n):
                tt=p[0]+p[1]*n
                for _ in range(3):tt=p[0]+p[1]*n+p[2]*shp(tt,*p[3:])
                return tt
            n0=np.round((t-F['t_ref'])/F['P_in']);obs=T0[tic]+PI[tic]*np.round((t-T0[tic])/PI[tic])+y/1440;n0=np.round((obs-F['t_ref'])/F['P_in'])
            r=(obs-pr(p,n0))*1440;z=r[u].mean();sd=np.array([pr(k,n0) for k in dr]).std(0)*1440;l=(obs-(F['q0'][0]+F['q0'][1]*n0))*1440;zl=(l-0)[u].mean()
            e_off=(d.oc_min-d.entry)[u];print('   published model: zero point %.2f (scatter %.2f)'%(z,r[u].std(ddof=1)),[(int(s),'late vs steady %.1f'%(a),'vs published model %.1f +- %.1f (x1.5)'%(b,1.5*c)) for s,a,b,c in zip(d.sector[~u],l[~u]-e_off.mean(),r[~u]-z,sd[~u])], 'offset me-entry %.2f+-%.2f'%(e_off.mean(),e_off.std(ddof=1)))
