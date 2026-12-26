"""Which pairs of normal stars of one age (MIST v1.2) make this binary? Uses the size profile, light shares, total colours and Gaia parallax. Dust amount, dust law free."""
import numpy as np,json,os,sys
from scipy.interpolate import RegularGridInterpolator,interp1d
from dust_extinction.parameter_averages import F99
import stars_lib as L
if not os.path.isdir('mist'):   # 217 MB, public
    import subprocess;os.makedirs('mist');subprocess.run('curl -sfL https://waps.cfa.harvard.edu/MIST/data/tarballs_v1.2/MIST_v1.2_vvcrit0.0_basic_isos.txz | tar xJ -C mist',shell=True,check=True)
LOOSE=os.environ.get('LOOSE')=='1';p=json.load(open('profile.json'));R=np.array(p['rows']);K=R[:,0];m=(K>=.6)&(K<=2.1);K=K[m];R=R[m];sha=['ZTF.g','ZTF.r','ZTF.i','GAIA3.G','GAIA3.Gbp','GAIA3.Grp'];iL=[L.FL.index(f) for f in sha]
CV=np.array(p['cov'])[m];CI=np.array([np.linalg.inv(c[:7,:7]*(4 if LOOSE else 1)+np.diag(np.r_[.0015,np.full(6,.03 if LOOSE else .01)])**2) for c in CV])
chi=interp1d(K,R[:,1]-R[:,1].min(),bounds_error=False,fill_value=1e3);mean=interp1d(K,R[:,[2]+list(range(6,12))],axis=0,bounds_error=False,fill_value='extrapolate');SM=.12 if LOOSE else .07
ab=np.array([L.AB[f] for f in L.FL]);M=np.array([L.MAG[f] for f in L.FL]);ok=np.isfinite(M);PLX,EP=.271+.033,.035
RVS=(2.7,3.1,3.5);EB=np.arange(.0,1.6,.04);TT=[3500,3750,4000,4250,4500,4750,5000,5250,5500,6000,6500,7000,7500,8000,8500,9000];LT=np.log10(TT);G={}
for rv in RVS:
    ext=F99(Rv=rv);TR=np.array([ext.extinguish(L.x,Ebv=e) if e>0 else np.ones(len(L.W)) for e in EB]);A=[]
    for T in TT:S=L.sp(T,'p00','g35');A.append(np.log(np.array([[np.sum(S*t*L.Q[f]*L.W)/np.sum(L.Q[f]/L.W)/2.998e18 for f in L.FL] for t in TR])))
    G[rv]=RegularGridInterpolator((LT,),np.array(A))
def score(M1,T1,R1,M2,T2,R2):   # star 1 = eclipsed at the deep eclipse
    k=R2/R1;s=(R1+R2)/(4.2083*19.3489**(2/3)*(M1+M2)**(1/3));mu=mean(np.clip(k,K[0],K[-1]));best=np.full(len(k),np.inf);arg=np.zeros((len(k),3));j=abs(k[:,None]-K).argmin(1)
    for rv in RVS:
        a=R1[:,None,None]**2*np.exp(G[rv](T1[:,None]));b=R2[:,None,None]**2*np.exp(G[rv](T2[:,None]));t=a+b;sh=a/t;D=np.concatenate([np.broadcast_to((s-mu[:,0])[:,None,None],sh.shape[:2]+(1,)),sh[...,iL]-mu[:,None,1:]],-1)
        x=np.einsum('nei,nij,nej->ne',D,CI[j],D);mg=-2.5*np.log10(t)-48.6-ab;d=(M-mg)[...,ok];off=d.mean(-1);x=x+(((d-off[...,None])/SM)**2).sum(-1)+((rv-3.1)/.2)**2;dist=10**(off/5)/4.4353e7;x=x+((1e3/dist-PLX)/EP)**2;q=x.argmin(1);v=x[np.arange(len(k)),q];w=v<best;best[w]=v[w];arg[w]=np.c_[np.full(w.sum(),rv),EB[q[w]],dist[np.arange(len(k)),q][w]]
    return best+chi(k),arg,k,s
def iso(f):
    a=[l.split() for l in open(f) if l.strip()];hd=[r for r in a if r[0]=='#' and 'log10_isochrone_age_yr' in r][0][1:];D=np.array([r for r in a if r[0]!='#'],float);return {n:D[:,hd.index(n)] for n in('log10_isochrone_age_yr','star_mass','log_Teff','log_R','phase')}
if __name__=='__main__':
    O={};rng=np.random.default_rng(1)
    for fe in('m0.50','m0.25','p0.00','p0.25'):
        D=iso(f'mist/MIST_v1.2_vvcrit0.0_basic_isos/MIST_v1.2_feh_{fe}_afe_p0.0_vvcrit0.0_basic.iso');same=[];pool=[]
        for a in np.unique(D['log10_isochrone_age_yr']):
            if not 8.<a<10.2:continue
            w=D['log10_isochrone_age_yr']==a;I={k:v[w] for k,v in D.items()};n=len(I['log_R']);y=np.linspace(0,n-1,8*(n-1)+1);I={k:np.interp(y,np.arange(n),v) for k,v in I.items()};r=10**I['log_R'];T=I['log_Teff'];g=np.where((r>.8)&(r<9)&(T>LT[0])&(T<LT[-1])&(I['phase']<3.5))[0]
            if len(g)<2:continue
            u,v=np.meshgrid(g,g);u,v=u.ravel(),v.ravel();k=r[v]/r[u];s=(r[u]+r[v])/(30.329*(I['star_mass'][u]+I['star_mass'][v])**(1/3));z=(T[u]>T[v])&(k>.6)&(k<2.1)&(abs(s-.152)<.012);u,v=u[z],v[z]
            q=g[::max(1,len(g)//40)];pool+=[(I['star_mass'][i],T[i],r[i],a) for i in q]
            if not len(u):continue
            if len(u)>12000:q=rng.choice(len(u),12000,replace=False);u,v=u[q],v[q]
            for q in np.array_split(np.arange(len(u)),1+len(u)//4000):
                x,arg,k,s=score(I['star_mass'][u[q]],T[u[q]],r[u[q]],I['star_mass'][v[q]],T[v[q]],r[v[q]]);same.append(np.c_[x,np.full(len(x),a),I['star_mass'][u[q]],10**T[u[q]],r[u[q]],I['star_mass'][v[q]],10**T[v[q]],r[v[q]],arg,I['phase'][u[q]],I['phase'][v[q]]])
        S=np.concatenate(same);b=S[S[:,0].argsort()][:3];nm=['chi2','logage','M1','T1','R1','M2','T2','R2','Rv','EBV','dist_pc','phase1','phase2'];print(fe,'same age:',dict(zip(nm,b[0].round(3).tolist())))
        W=np.exp(-.5*(S[:,0]-S[:,0].min()));avg=lambda c:(np.average(c,weights=W),np.sqrt(np.average((c-np.average(c,weights=W))**2,weights=W)));O[fe]=dict(best=dict(zip(nm,b[0].tolist())),mean={n:avg(S[:,i]) for i,n in enumerate(nm) if i})
        for n in('logage','M1','T1','R1','M2','T2','R2','dist_pc'):print('   ',n,'%.3f+-%.3f'%O[fe]['mean'][n],end='')
        A=np.array(pool);u,v=rng.integers(0,len(A),(2,3000000));k=A[v,2]/A[u,2];s=(A[u,2]+A[v,2])/(30.329*(A[u,0]+A[v,0])**(1/3));z=(A[u,1]>A[v,1])&(k>.6)&(k<2.1)&(abs(s-.152)<.008);u,v=u[z][:80000],v[z][:80000];x=np.concatenate([score(A[u[q],0],A[u[q],1],A[u[q],2],A[v[q],0],A[v[q],1],A[v[q],2])[0] for q in np.array_split(np.arange(len(u)),20)]);j=x.argmin();O[fe]['any_age']=dict(chi2=x[j],star1=A[u[j]].tolist(),star2=A[v[j]].tolist());print('\n   any ages',len(u),x[j].round(1),A[u[j]].round(3),A[v[j]].round(3))
    json.dump(O,open('coeval_loose.json' if LOOSE else 'coeval.json','w'),indent=1,default=float)
