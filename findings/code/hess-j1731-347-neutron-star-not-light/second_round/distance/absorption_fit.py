# N_H per region: linear model at each (N_H, slope), Poisson-weighted least squares with priors, marginal over slope
import sys,glob,numpy as np; sys.path.insert(0,'work/absorption_map/scripts')
from geom import *; from astropy.io import fits; from scipy.optimize import lsq_linear
R='work/red/'; CC='work/ccf/'
Z=np.load(N+'data/xs.npz'); ec=(Z['e'][1:]+Z['e'][:-1])/2
sg=lambda E:np.exp(np.interp(np.log(E),np.log(ec),np.log(Z['sig']))); sgw=lambda E:np.exp(np.interp(np.log(E),np.log(ec),np.log(Z['sigw'])))
def setup(lo,hi):
    b=[x for x in np.r_[np.arange(1000,3000,40),np.arange(3000,8001,100)] if lo<=x<=hi]; return np.array(b)
def resp(ob,ins,bb):
    if ob=='0722090101' and ins=='mos1': ob='0694030101'
    r=fits.open(R+f'{ob}/spec/{ins}_a.rmf'); m=r['MATRIX'].data; eb=r['EBOUNDS'].data; a=fits.open(R+f'{ob}/spec/{ins}_a.arf')[1].data['SPECRESP']
    El,Eh=m['ENERG_LO'],m['ENERG_HI']; k=(El>1.0)&(El<9.5); c=(eb['E_MIN']+eb['E_MAX'])/2*1e3; ch=np.searchsorted(bb,c,'right')-1; ch[(c<bb[0])|(c>=bb[-1])]=-1; first=int(eb['CHANNEL'][0])
    M=np.zeros((k.sum(),len(bb)-1))
    for q,i in enumerate(np.where(k)[0]):
        row=m[i]; mat=np.asarray(row['MATRIX']); s=0
        for f,n in zip(np.atleast_1d(row['F_CHAN'])[:row['N_GRP']],np.atleast_1d(row['N_CHAN'])[:row['N_GRP']]):
            j=ch[f-first:f-first+n]; o=j>=0; np.add.at(M[q],j[o],mat[s:s+n][o]); s+=n
    return ((El+Eh)/2)[k].astype(float),(Eh-El)[k].astype(float),a[k].astype(float),M
def vig(ins,E,th):
    f={'mos1':'XRT1','mos2':'XRT2','pn':'XRT3'}[ins]; h=fits.open(sorted(glob.glob(CC+f+'_XAREAEF_*'))[-1])['VIGNETTING']; t=np.arange(27)*h.header['D_THETA']*60; e=h.data['ENERGY']/1e3; V=h.data['VIGNETTING_FACTOR']
    V=np.array([np.interp(E,e,V[:,j]) for j in range(27)]); w=np.array([np.interp(x,t,np.arange(27)) for x in np.arange(.25,18,.5)]); i=np.minimum(w.astype(int),25); VV=V[i]*(1-(w-i))[:,None]+V[i+1]*(w-i)[:,None]; return (VV*th[:,None]).sum(0)/th.sum()
def thetastar(ob):
    p={'0405680201':(263.099125,-34.62783),'0694030101':(262.83133,-34.77303),'0722090101':(263.10758,-34.89208)}[ob]; return np.hypot(*(np.array(tan(*p))-np.array(tan(263.01421,-34.75461))))
class D: pass
def load(insts,lo,hi,obs=('0405680201','0694030101','0722090101')):
    bb=setup(lo,hi); out=[]
    for ob in obs:
        for ins in insts:
            z=np.load(N+f'data/sp_{ob}_{ins}.npz'); x=D(); x.ob,x.ins=ob,ins; x.E,x.dE,x.arf,x.M=resp(ob,ins,bb); b=z['bins'][:-1]; j=np.searchsorted(bb,b,'right')-1; j[(b<bb[0])|(b>=bb[-1])]=-1
            g=lambda a:np.bincount(j[j>=0],weights=a[j>=0],minlength=len(bb)-1); t0=np.zeros(36); t0[int(thetastar(ob)/.5)]=1; x.v0=vig(ins,x.E,t0)
            x.r={k:dict(o=g(z[f'o{k}']),b=g(z[f'b{k}']),v=g(z[f'v{k}']),A=float(z[f'A{k}']),V=vig(ins,x.E,z[f't{k}'])/x.v0) for k in range(22) if f'o{k}' in z}
            ext={'0405680201':0,'0694030101':2,'0722090101':1}[ob]; q=x.r[ext]; x.ext=(q['o']-q['b'])/q['A']; x.extV=(q['V']*x.arf*x.E**-2*x.dE).sum(); x.extv=(q['o']+q['v'])/q['A']**2; out.append(x)
    x.bb=bb; return bb,out
def fitreg(k,data,bb,NH,G,abs_='tb',gpri=(2.6,.2),extpri=(1.,.4),ret=False,qs=.05,minA=5):
    S=sg if abs_=='tb' else sgw; use=[x for x in data if k in x.r and x.r[k]['A']>minA]; C=np.full((len(NH),len(G)),np.nan); mid=(bb[:-1]+bb[1:])/2; lines=[1487,1740] if use and use[0].ins!='pn' else [1487]
    tot=np.zeros((len(NH),len(G))); nb=0; best=None
    for x in use:
        q=x.r[k]; o=q['o']; T0=x.arf*q['V']*x.dE; vr=(q['V']*x.arf*x.E**-2*x.dE).sum()/x.extV
        base=[q['b'],x.ext*q['A']*vr]+[(x.arf*q['V']*x.dE*np.exp(-2.5*sg(x.E))*x.E**-1.5)@x.M]
        for l in lines: g=np.exp(-.5*((mid-l)/45)**2); base.append(g)
        # soft/hard bases normalised to counts
        base=[b if i<2 else b/b.sum()*o.sum()*.1 for i,b in enumerate(base)]; nb+=(len(o))
        w0=np.maximum(o,4.)
        for i,nh in enumerate(NH):
            for j,ga in enumerate(G):
                p=(T0*np.exp(-nh*S(x.E))*x.E**-ga)@x.M; p=p/p.sum()*o.sum(); B=np.array([p]+base).T; w=w0+q['v']
                for it in range(2):
                    sw=1/np.sqrt(w); A=np.vstack([B*sw[:,None],[0,1/qs]+[0]*(B.shape[1]-2),[0,0,1/extpri[1]]+[0]*(B.shape[1]-3)]); y=np.r_[o*sw,1/qs,extpri[0]/extpri[1]]
                    s,_,_,_=np.linalg.lstsq(A,y,rcond=None)
                    if (s<0).any(): s=lsq_linear(A,y,bounds=(0,np.inf)).x
                    w=np.maximum(B@s,2.)+q['v']*s[1]**2+x.extv*(q['A']*vr*s[2])**2
                m=B@s; tot[i,j]+=((o-m)**2/w).sum()+((s[1]-1)/qs)**2+((s[2]-extpri[0])/extpri[1])**2+np.log(w).sum()*0
                if ret and i==ret[0] and j==ret[1]: C=s; print(x.ob,x.ins,'cts',int(o.sum()),'chi2',round(((o-m)**2/w).sum(),1),len(o),'src frac',round((B[:,0]*s[0]).sum()/o.sum(),2),'ext amp',s[2].round(2),'hard frac',(B[:,3]*s[3]).sum().round(0)/o.sum().round(2),'qpb',s[1].round(2))
    return tot,nb
def summary(tot,NH,G,gpri=(2.6,.2),infl=1.):
    c=tot/infl+((G-gpri[0])/gpri[1])**2; P=np.exp(-.5*(c-c.min())); pn=P.sum(1); pn/=pn.sum(); cd=np.cumsum(pn); m=(pn*NH).sum(); s=np.sqrt((pn*(NH-m)**2).sum()); pg=P.sum(0)/P.sum(); i,j=np.unravel_index(c.argmin(),c.shape); return m,s,(pg*G).sum(),tot.min(),(i,j)
if __name__=='__main__':
    NH=np.arange(.4,5.01,.1); G=np.arange(1.8,3.41,.2); tag=sys.argv[1]; insts=tag.split('_')[0].split('+'); lo=float(sys.argv[2]); hi=float(sys.argv[3]); ab=sys.argv[4]
    bb,data=load(insts,lo,hi); res={}
    for k in range(3,22):
        tot,nb=fitreg(k,data,bb,NH,G,ab)
        if nb==0: continue
        infl=max(1,tot.min()/nb); m,s,g,c,ij=summary(tot,NH,G,infl=infl); res[k]=(m,s,g,c,nb); print(tag,k,'NH %.2f +- %.2f slope %.2f chi2 %.0f/%d  pub %.2f'%(m,s,g,c,nb,TAB[k][1]),flush=True)
    np.savez(N+f'data/nh_{tag}_{ab}_{int(lo)}.npz',k=list(res),v=np.array(list(res.values())))
