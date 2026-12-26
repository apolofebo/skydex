# Suzaku XIS0+3: N_H of the shell in Doroshenko's regions; absorbed power law + unvignetted background (smooth + fixed lines) + hard sky component; 1.25-9 keV
import sys,glob; sys.path.insert(0,'work/absorption_map/scripts')
from geom import *; from astropy.io import fits; from fit import sg; from scipy.optimize import nnls
C='work/othertel/data/cal/'; B='work/break_wall/data/suz/'
lo,hi=float(sys.argv[1]),9.; bb=np.r_[np.arange(lo,3,.05),np.arange(3,hi+.01,.15)]; mid=(bb[1:]+bb[:-1])/2
def resp(x):
    r=fits.open(C+f'ae_xi{x}_20060213.rmf'); mn='MATRIX' if 'MATRIX' in r else 'SPECRESP MATRIX'; m=r[mn].data; eb=r['EBOUNDS'].data; a=fits.open(C+f'ae_xi{x}_xisnom6_20060615.arf')[1].data
    El,Eh=m['ENERG_LO'],m['ENERG_HI']; E=(El+Eh)/2; k=np.where((E>lo-.2)&(E<11))[0]; c=(eb['E_MIN']+eb['E_MAX'])/2; ch=np.digitize(c,bb)-1; ch[(c<bb[0])|(c>=bb[-1])]=-1; first=int(eb['CHANNEL'][0]); M=np.zeros((len(k),len(mid)))
    for q,i in enumerate(k):
        row=m[i]; mat=np.atleast_1d(row['MATRIX']); s=0
        for f,n in zip(np.atleast_1d(row['F_CHAN'])[:row['N_GRP']],np.atleast_1d(row['N_CHAN'])[:row['N_GRP']]):
            j=ch[f-first:f-first+n]; o=j>=0; np.add.at(M[q],j[o],mat[s:s+n][o]); s+=n
    ar=np.interp(E[k],(a['ENERG_LO']+a['ENERG_HI'])/2,a['SPECRESP'])*np.exp(-{0:.248,3:.386}[x]*E[k]**-2.9); return E[k],(Eh-El)[k],ar,M
RS={x:resp(x) for x in (0,3)}
def spec(o,x,regs,rmask=4.):
    O=np.zeros(len(mid)); 
    for f in glob.glob(B+f'ae{o}xi{x}_*_cl.evt.gz'):
        e=fits.open(f)['EVENTS']; H=e.header; d=e.data; X=(d['X']-H['TCRPX10'])*H['TCDLT10']*60; Y=(d['Y']-H['TCRPX11'])*H['TCDLT11']*60; cx,cy=tan(H['TCRVL10'],H['TCRVL11']); X,Y=X+cx,Y+cy
        det=(abs(d['DETX']-512.5)<470)&(abs(d['DETY']-512.5)<470); cal=((d['DETY']<150)|(d['DETY']>875))&((d['DETX']<200)|(d['DETX']>820)); L=np.full(len(X),-1); q=np.c_[X,Y]; 
        for r in regs: L[Path(polys[r]).contains_points(q)]=r
        x0,y0=tan(263.01421,-34.75461); s=(L>=0)&det&~cal&(np.hypot(X-x0,Y-y0)>rmask); O+=np.histogram(d['PI'][s]*.00365,bb)[0]
    return O
def fit(o,regs,gp=(2.6,.2),show=True):
    NH=np.arange(0,6.01,.1); G=np.arange(1.8,3.41,.1); T=np.zeros((len(NH),len(G))); inf=[]; nb=0
    for x in (0,3):
        O=spec(o,x,regs); E,dE,ar,M=RS[x]; base=[mid**0*np.diff(bb),mid**-1*np.diff(bb),mid**1*np.diff(bb)]+[np.exp(-.5*((mid-l)/.05)**2)*np.diff(bb) for l in (1.49,1.74,2.13)]+[np.exp(-.5*((mid-6.55)/.18)**2)*np.diff(bb),np.exp(-.5*((mid-7.47)/.08)**2)*np.diff(bb),np.exp(-.5*((mid-5.9)/.08)**2)*np.diff(bb),(ar*dE*np.exp(-2.5*sg(E))*E**-1.5)@M]
        for i,nh in enumerate(NH):
            for j,g in enumerate(G):
                A=np.array([(ar*dE*np.exp(-nh*sg(E))*E**-g)@M]+base).T; A=A/A.sum(0)*O.sum(); w=1/np.sqrt(np.maximum(O,5.)); 
                if i==0 and j==0: pass
                s,rn=nnls(A*w[:,None],O*w); mo=A@s; w=1/np.sqrt(np.maximum(mo,3)); s,rn=nnls(A*w[:,None],O*w); T[i,j]+=rn**2
                if j==8 and i==25: fr=(A[:,0]*s[0])[mid<5].sum()/O[mid<5].sum()
        inf.append((int(O[mid<5].sum()),round(fr,2))); nb+=len(mid)
    out=[]
    for gpp in (gp,(2.6,.02),(2.6,5.)):
        c=T/max(1,T.min()/nb)+((G-gpp[0])/gpp[1])**2; P=np.exp(-.5*(c-c.min())); pn=P.sum(1)/P.sum(); m=(pn*NH).sum(); out.append((round(m,2),round(float(np.sqrt((pn*(NH-m)**2).sum())),2)))
    print(o,'regions',regs,'counts<5keV, source share',inf,'chi2 %.0f/%d'%(T.min(),nb),'NH(slope prior 2.6+-.2 / fixed 2.6 / free)',out,'slope free',round(float((np.exp(-.5*(T-T.min())).sum(0)*G).sum()/np.exp(-.5*(T-T.min())).sum()),2),'| Doroshenko x1.45',[round(TAB[r][1]*1.45,2) for r in regs],flush=True); return out
if __name__=='__main__':
    for o,rs in (('504032010',[(14,),(19,),(14,19),(14,19,20),(20,),(21,),(8,)]),('401099010',[(3,4,16,17),(4,),(5,),(7,),(20,),(6,)]),('504031010',[(10,),(11,),(12,),(6,)])):
        for r in rs: fit(o,r)
