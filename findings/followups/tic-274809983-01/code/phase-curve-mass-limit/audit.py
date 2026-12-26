"""Out-of-transit phase-curve test of TIC 274809983: does the star show the tidal (ellipsoidal) and Doppler-beaming
signal that a 0.1 Msun companion must raise? Template amplitude s = 1 means 0.1 Msun; a planet gives s ~ 0.
Positive control: KELT-1 (27 MJup brown dwarf). Run: python3 audit.py"""
from tesspix import *
import json
# target: ra, dec, P, T0 (BTJD), T14 [h], R*, M* (R* only sets the starting point of shape.py; main-sequence M*), sectors
TIC, TARGET = ('274809983', (334.237127, 33.350363, 1.7633861, 1740.1827, 2.3, .94, .88, [16, 56, 83]))
KELT = (0.3620995, 39.3837953, 1.2174928, -906.86536, 2.75, 1.471, 1.335, [17, 57, 84])
C = {TIC: TARGET, 'kelt1': KELT}
AR = (6.204, 6.692)   # a/R* from the transit shape: median and 97.5% upper bound (shape.py)
CAL = 0.78   # measured / predicted ellipsoidal amplitude of KELT-1; applied to the target template (weakens the limit)
def amps(P,R,M,m2=.1):
    a=4.2083*((M+m2)*P*P)**(1/3)            # solar radii
    K=212.9*m2/(M+m2)**(2/3)*P**(-1/3)      # km/s
    return 1.3*(m2/M)*(R/a)**3,3.8*K/2.998e5,K
def design(t,bg,knot):
    """slow trend per contiguous segment: linear spline with ~knot-day spacing + background term"""
    seg=np.concatenate([[0],np.cumsum(np.diff(t)>.4)]);cols=[]
    for s in np.unique(seg):
        m=seg==s;a,b=t[m][0],t[m][-1]
        n=max(1,int(round((b-a)/knot)));kn=np.linspace(a,b,n+1)
        for j in range(n+1):
            v=np.zeros(len(t));e=np.zeros(n+1);e[j]=1;v[m]=np.interp(t[m],kn,e);cols.append(v)
        v=np.zeros(len(t));z=bg[m]-bg[m].mean();v[m]=z/(z.std()+1e-9);cols.append(v)
    return np.array(cols).T
def prep(tic,key,inject=0,knot=3.):
    ra,de,P,T0,T14,R,M,S=C[tic];ae,ab,K=amps(P,R,M);D=[]
    for s in S:
        t,o,bg,p=RAW[tic][s];f=o[key].copy();ph=((t-T0)/P)%1
        f=f*(1+inject*(-ae*np.cos(4*np.pi*ph)+ab*np.sin(2*np.pi*ph)))
        k=(bg<np.quantile(bg,.93))&(abs(f-1)<.3);t,f,bg2=t[k],f[k],bg[k]
        b=np.floor(t/(1/48.));u,i=np.unique(b,return_inverse=True);c=np.bincount(i);t,f,bg2=[np.bincount(i,z)/c for z in (t,f,bg2)]
        x=(t-T0+P/2)%P-P/2;ok=(abs(x)>.6*T14/24)&(c>=max(1,.5*np.median(c)));t,f,bg2=t[ok],f[ok],bg2[ok]
        for _ in range(4):
            A=design(t,bg2,knot);r=f-A@np.linalg.lstsq(A,f,rcond=None)[0];sd=1.4826*np.median(abs(r));g=abs(r)<4*sd
            if g.all():break
            t,f,bg2=t[g],f[g],bg2[g]
        D.append((t,f,design(t,bg2,knot),sd,s))
    return D
def fit(D,P,T0,ae,ab,sect=None):
    """per-sector projection, joint fit of template s and free cos(phi) reflection term"""
    N=np.zeros((2,2));B=np.zeros(2);N4=np.zeros((3,3));B4=np.zeros(3)
    for t,f,A,sd,s in D:
        if sect and s not in sect:continue
        ph=((t-T0)/P)%1;H=np.stack([np.cos(4*np.pi*ph),np.sin(2*np.pi*ph),np.cos(2*np.pi*ph)],1)
        Q=QR.setdefault((id(A)),np.linalg.qr(A+1e-12)[0]) if len(QR)<400 else np.linalg.qr(A)[0]
        pr=lambda v:v-Q@(Q.T@v)
        Hp=pr(H);fp=pr(f);T=np.stack([-ae*Hp[:,0]+ab*Hp[:,1],Hp[:,2]],1)
        N+=T.T@T/sd**2;B+=T.T@fp/sd**2;N4+=Hp.T@Hp/sd**2;B4+=Hp.T@fp/sd**2
    c=np.linalg.inv(N);c4=np.linalg.inv(N4);return (c@B)[0],c[0,0]**.5,c4@B4*1e6,np.diag(c4)**.5*1e6
QR={};RAW={}
def controls(D, P, T0, ae, ab, n, rng, what=0):
    c = []
    while len(c) < n:
        p = P*rng.uniform(.8, 1.25)
        if min(abs(p/P-1), abs(p/P-.5), abs(p/P-2)) < .02: continue
        c.append(fit(D, p, T0+rng.uniform(0, p), ae, ab)[what])
    return np.array(c)
if __name__ == '__main__':
    out = {}
    for k, v in C.items(): RAW[k] = {s: extract(k, s, v[0], v[1]) for s in v[7]}
    ra, de, P, T0, T14, R, M, S = KELT; ae, ab, K = amps(P, R, M, .0260); rng = np.random.default_rng(6)
    for key in ('psf', 'ap1.0', 'ap1.6', 'ap2.3'):
        QR.clear(); D = prep('kelt1', key); s, e, h, he = fit(D, P, T0, ae, ab); c = np.std(controls(D, P, T0, ae, ab, 400, rng, 2), 0)
        print(f'KELT-1 {key}: ellipsoidal {-h[0]:.0f}+-{c[0]:.0f} ppm (formula {ae*1e6:.0f}), beaming {h[1]:.0f}+-{c[1]:.0f} ppm (formula {ab*1e6:.0f})')
        out['kelt1_'+key] = dict(ell=-h[0], ell_sd=c[0], formula=ae*1e6)
    ra, de, P, T0, T14, R, M, S = TARGET
    for lab, fR in (('measured a/R*', AR[0]), ('a/R* at its 97.5% upper bound', AR[1])):
        for key in ('psf', 'ap1.0', 'ap1.6'):
            ae, ab, K = amps(P, 4.2083*((M+.1)*P*P)**(1/3)/fR, M); ae *= CAL; rng = np.random.default_rng(11)
            QR.clear(); D = prep(TIC, key); s, e, h, he = fit(D, P, T0, ae, ab); c = controls(D, P, T0, ae, ab, 1500, rng)
            per = [fit(D, P, T0, ae, ab, [q])[0] for q in S]; QR.clear()
            sd = c.std(); lim = .1*(max(s, 0)+1.645*sd)
            r = dict(s=s, sd=sd, ell_ppm=ae*1e6, beam_ppm=ab*1e6, excl_0p10=(1-s)/sd, excl_0p08=(.8-s)/sd, n_controls_as_low=int((c <= s-1).sum()), M2_95_MJup=lim*1047.6, per_sector=per)
            print(f"{lab} {key}: s={s:+.2f}+-{sd:.2f} (template ell {ae*1e6:.0f}, beam {ab*1e6:.0f} ppm) 0.10 Msun out at {r['excl_0p10']:.1f} sd, 0.08 at {r['excl_0p08']:.1f} sd, {r['n_controls_as_low']}/1500 controls; 95% M2<{r['M2_95_MJup']:.0f} MJup; sectors", [round(float(x), 2) for x in per])
            out[lab+' '+key] = r
            if fR == AR[0] and key == 'psf':
                # out-of-transit curve, trends removed, folded into 20 bins
                X = []; Y = []; Wt = []
                for t, f, A, sdv, _ in D:
                    X.append(((t-T0)/P) % 1); Y.append(f-A@np.linalg.lstsq(A, f, rcond=None)[0]); Wt.append(np.full(len(t), sdv**-2))
                X, Y, Wt = map(np.concatenate, (X, Y, Wt)); b = np.floor(X*20); rows = []
                for j in range(20):
                    m = b == j
                    if m.sum() > 20: rows.append((round(float((Wt[m]*X[m]).sum()/Wt[m].sum()), 4), round(float((Wt[m]*Y[m]).sum()/Wt[m].sum()*1e6), 1), round(float(Wt[m].sum()**-.5*1e6), 1)))
                open('folded.csv', 'w').write('phase,residual_ppm,err_ppm\n'+'\n'.join(','.join(map(str, r)) for r in rows)+'\n')
    json.dump(out, open('results.json', 'w'), indent=1, default=float)
