#!/usr/bin/env python3
"""Fit carbon monoxide emission to the SPHEREx spectra of the knots in MSH 15-52 and Cassiopeia A.

    python3 fit_co.py        needs numpy and scipy; reads knot_spectra.csv next to this file; about a minute

Model: the fundamental band of CO (v = 1 to 0), optically thin, one temperature, smoothed to a
resolving power of 115, plus a constant. It is compared with a constant and with a smooth curve
(second-order polynomial) over 4.2 to 5.0 microns. An error of 7 per cent of the peak is added to
every channel. Hotter bands (v = 2 to 1 and so on) are left out, so temperatures are rough.
"""
import csv, os
import numpy as np
from scipy.optimize import nnls

nu0,B1,B0,D=2143.271,1.905026,1.922529,6.12e-6; c=299792.458; k=0.6950348
def lines(T,Jm=90):
    J=np.arange(0,Jm+1); Eu=B1*J*(J+1)-D*(J*(J+1))**2; L=[]
    # upper level J'=J: R line from J''=J-1 (S=J), P line from J''=J+1 (S=J+1)
    El=lambda j:B0*j*(j+1)-D*(j*(j+1))**2
    w=np.exp(-Eu/(k*T)); R=(J>=1); nuR=nu0+Eu[R]-El(J[R]-1.); nuP=nu0+Eu-El(J+1.)
    nu=np.r_[nuR,nuP]; I=np.r_[J[R]*w[R],(J+1)*w]*nu**4; return nu,I
def model(wl,T,v,R=115.):
    nu,I=lines(T); l=1e4/nu*(1+v/c); s=l/R/2.355; m=(I[None]*np.exp(-(wl[:,None]-l[None])**2/2/s[None]**2)/s[None]).sum(1)*wl**2  # to per-Hz units
    return m/m.max()
def fit(w,f,e):
    g=(w>4.2)&np.isfinite(f)&(e>0); w,f,e=w[g],f[g],np.hypot(e[g],0.07*np.nanmax(f[g])); best=None; grid=[]
    for T in np.r_[np.arange(200,1000,50),np.arange(1000,4001,200)]:
        for v in np.arange(-9000,9001,500):
            m=model(w,T,v); A=np.stack([m,np.ones_like(m)],1)/e[:,None]; q,*_=np.linalg.lstsq(A,f/e,rcond=None); x=((f/e-A@q)**2).sum(); grid.append((x,T,v)); 
            if best is None or x<best[0]: best=(x,T,v,q)
    G=np.array(grid); ok=G[G[:,0]<best[0]+2.3*max(best[0]/(len(w)-4),1)]; f0=((f-np.average(f,weights=1/e**2))**2/e**2).sum()
    # comparison: smooth quadratic (dust-like)
    P=np.stack([np.ones_like(w),w-4.6,(w-4.6)**2],1)/e[:,None]; q=np.linalg.lstsq(P,f/e,rcond=None)[0]; xq=((f/e-P@q)**2).sum()
    return best,(ok[:,1].min(),ok[:,1].max()),(ok[:,2].min(),ok[:,2].max()),f0,xq,len(w),(w,f,e)


LINES = {"[Mg IV]": 4.4867, "[Ar VI]": 4.5295, "[K III]": 4.618, "H I Pf-beta": 4.6538, "[Fe II] a": 4.6725,
         "H2 0-0 S(9)": 4.6946, "[Fe II] b": 4.8891, "[Ca V]": 4.1585, "H I Br-alpha": 4.0523}


def lines_only(w, f, e):
    """chi-square of nine narrow lines with free, positive strengths and one common speed, plus a constant"""
    out = []
    for v in range(-6000, 6001, 500):
        A = [np.exp(-(w - l * (1 + v / c)) ** 2 / 2 / (l / 115 / 2.355) ** 2) for l in LINES.values()]
        out.append(nnls(np.stack(A + [np.ones_like(w)], 1) / e[:, None], f / e)[1] ** 2)
    return min(out)


if __name__ == "__main__":
    data = {}
    for q in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "knot_spectra.csv"))):
        data.setdefault(q["knot"], []).append([float(q[k]) for k in ("wavelength_micron", "flux_microjansky", "error")])
    for n, d in data.items():
        best, Tr, vr, flat, smooth, nch, used = fit(*np.array(d).T)
        print(f"knot {n:5s} chi-square: CO {best[0]:4.0f}, smooth curve {smooth:4.0f}, nine lines {lines_only(*used):4.0f}, constant {flat:4.0f} ({nch} channels);  T {best[1]:.0f} K ({Tr[0]:.0f} to {Tr[1]:.0f}), velocity {best[2]:+.0f} km/s ({vr[0]:.0f} to {vr[1]:.0f})")
