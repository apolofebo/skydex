"""Newtonian copies of the 36 pairs: how often does the published method give Gamma of 0.10 or more, and how far apart do sky and line of sight land?

  python3 simulate.py [number of sets]    250 sets take about 5 minutes on 4 cores
Companions follow the usual period and mass-ratio distributions of Sun-like stars and are dropped where Gaia DR4 would have flagged them.
"""
import os
import sys
import numpy as np
import pandas as pd
import mixture
from engine import orbits, summary, _like

def companions(n,M,d,rng,fc,src):
    """velocity kick (3 comps, km/s) of one star per row by an unresolved companion that DR4 would not flag"""
    K=np.zeros((n,3)); todo=np.where(rng.random(n)<fc)[0]
    for i in todo:
        for _ in range(200):
            q=rng.uniform(.05,1); P=10**rng.normal(5.03,2.28)/365.25; 
            if not 1e-3<P<1e4: continue
            m=M[i]; Mt=m*(1+q); a=(Mt*P*P)**(1/3); e=rng.uniform(0,.8) if P>.03 else 0.; fl=q**4
            th=a/d[i]; 
            if th>.7 and q>.3: continue                # resolved by Gaia
            if th>.15 and q>.6: continue               # multiple peaks
            t=np.linspace(-2.75,2.75,34); ph=rng.uniform(0,2*np.pi)+2*np.pi*t/P; E=ph+e*np.sin(ph)
            for _k in range(8): E=E-(E-e*np.sin(E)-ph)/(1-e*np.cos(E))
            x=np.c_[np.cos(E)-e,np.sqrt(1-e*e)*np.sin(E),0*E]*a
            w=rng.uniform(0,2*np.pi); O=rng.uniform(0,2*np.pi); ci=rng.uniform(-1,1); si=np.sqrt(1-ci*ci)
            R=np.array([[np.cos(w),-np.sin(w),0],[np.sin(w)*ci,np.cos(w)*ci,-si],[np.sin(w)*si,np.cos(w)*si,ci]]); x=x@R.T
            x[:,:2]=x[:,:2]@np.array([[np.cos(O),np.sin(O)],[-np.sin(O),np.cos(O)]])
            ph_=x*(q/(1+q)-fl/(1+fl)); c=np.polyfit(t,ph_[:,:2],1); res=(ph_[:,:2]-(t[:,None]*c[0]+c[1]))/d[i]*1000
            if np.sqrt((res**2).mean()*1)>.08: continue  # RUWE or acceleration solution (mas)
            vz=np.gradient(x[:,2]*q/(1+q),t) if P>1 else None
            if vz is None:
                kz=29.78*(m*q/np.sqrt(Mt*a))/np.sqrt(1-e*e)*si; 
                if kz>.5: continue
                v=kz*np.cos(rng.uniform(0,6.28))*(1 if src[i]!='G' else .15)
            else:
                v=vz.mean()*4.7405 if src[i]=='G' else vz[rng.integers(34)]*4.7405
                if np.ptp(vz)*4.7405>1.5: continue
            K[i]=np.r_[c[0]*4.7405,v]; break
    return K


C = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pairs36.csv'))
C = C[C.clean36 == 1]
vc = C.vc_kms.values
e = C[['dr4sky_ex', 'dr4sky_ey', 'dr4sky_ez']].values * vc[:, None]
M, D = C.mass_msun.values / 2, C.distance_pc.values
GAM = np.round(np.arange(-.36, .601, .06), 3)
mixture.GG = GAM
rng = np.random.default_rng(9)
orb = orbits(50_000, np.random.default_rng(8))
src = np.array(['H'] * 36)


def run(n, share, gamma):
    V = []
    for _ in range(n):
        u = orbits(36, rng)
        v = np.stack(u[:3], 1) * (vc * rng.choice([-1, 1], 36) * 10**gamma)[:, None] + rng.standard_normal((36, 3)) * e
        if share:
            v += companions(36, M, D, rng, share / 2, src) - companions(36, M, D, rng, share / 2, src)
        V.append(v)
    V, v = np.concatenate(V), np.tile(vc, n)[:, None]
    S = np.tile(e, (n, 1)) / v
    S[:, :2] = np.hypot(S[:, :2], .05)
    O, S = np.c_[V / v, np.zeros(len(V))], np.c_[S, np.ones(len(V))]
    k = 10.0**GAM
    L = _like(*orb, O, S, 3, k), _like(*[z[:15_000] for z in orb], O, S, 1, k), mixture.los1d(orb, O[:, 2], S[:, 2])
    return np.array([[summary(t[36 * j:36 * j + 36], gam=GAM)['med'] for t in L] for j in range(n)])


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 250
    for share, gamma in ((0, 0), (.05, 0), (.10, 0), (.20, 0), (0, .036)):
        r = run(n, share, gamma)
        d = r[:, 2] - r[:, 1]
        print(f'pairs with a companion {share:.0%}, true Gamma {gamma}: all directions {r[:, 0].mean():.3f} (scatter {r[:, 0].std():.3f}), line of sight minus sky {d.mean():.3f} (scatter {d.std():.3f}), '
              f'chance of Gamma >= 0.10 {np.mean(r[:, 0] >= .10):.3f}, chance of difference >= 0.17 {np.mean(d >= .17):.3f}', flush=True)
