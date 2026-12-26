"""Can any two normal stars of one age (MIST v1.2 isochrones) make this binary? Sizes relative to the orbit, light shares, total colours; dust amount, dust law and distance free."""
import numpy as np,json,glob
from scipy.interpolate import RegularGridInterpolator
import astropy.units as u
from dust_extinction.parameter_averages import F99
import os
import stars_lib as L
z=json.load(open('orbit.json'));ch=np.genfromtxt('chain.csv',delimiter=',',names=True);rcS=ch['s']/(1+ch['k']);mu=np.array([np.median(rcS),np.median(ch['k'])]);Ci=np.linalg.inv(np.cov(rcS,ch['k'])*1.5+np.diag([.002,.005])**2)
SH=np.array([z[L.SHARE[f]][2] for f in L.SHARE]);SE=np.hypot([(z[L.SHARE[f]][3]-z[L.SHARE[f]][1])/2 for f in L.SHARE],.007);iL=[L.FL.index(f) for f in L.SHARE];M=np.array([L.MAG[f] for f in L.FL]);ok=np.isfinite(M);ab=np.array([L.AB[f] for f in L.FL])
LOOSE=os.environ.get('LOOSE')=='1'
if LOOSE:SE=np.hypot(SE,.04);Ci=Ci/4
SM=.12 if LOOSE else .05
RVS=(2.7,3.1,3.5,3.9);EB=np.arange(.8,2.21,.05);LT=np.log10(L.TC+[5750]+L.TH) if 0 else np.log10(np.array(L.TC+L.TH))
G={}
for rv in RVS:
    ext=F99(Rv=rv);TR=np.array([ext.extinguish(L.x,Ebv=e) for e in EB]);A=[]
    for T in L.TC+L.TH:S=L.sp(T,'p00','g25' if T<6000 else 'g40');A.append(np.log(np.array([[np.sum(S*t*L.Q[f]*L.W)/np.sum(L.Q[f]/L.W)/2.998e18 for f in L.FL] for t in TR])))
    G[rv]=RegularGridInterpolator((LT,),np.array(A))   # -> (EB, filters)
def phot(lTc,lTh,k):  # best chi2 over dust and distance, vectorised over pairs
    b=np.full(len(lTc),np.inf);arg=np.zeros((len(lTc),2))
    for rv in RVS:
        c=np.exp(G[rv](lTc[:,None]));h=(k**2)[:,None,None]*np.exp(G[rv](lTh[:,None]));t=c+h;s=h/t;m=-2.5*np.log10(t)-48.6-ab;d=(m-M)[...,ok];d=d-d.mean(-1,keepdims=True);x=(((s[...,iL]-SH)/SE)**2).sum(-1)+((d/SM)**2).sum(-1)+((rv-3.1)/.3)**2
        j=x.argmin(1);v=x[np.arange(len(x)),j];q=v<b;b[q]=v[q];arg[q]=np.c_[np.full(q.sum(),rv),EB[j[q]]]
    return b,arg
def shares(b):
    c,h=[np.exp(G[b[11]](np.array([[np.log10(T)]]))[0]) for T in b[8:10]];j=abs(EB-b[12]).argmin();h=h*(b[7]/b[6])**2;return (h/(c+h))[j,iL].tolist()
def iso(f):
    a=[l.split() for l in open(f) if l.strip()];hd=[r for r in a if r[0]=='#' and 'log10_isochrone_age_yr' in r][0][1:];D=np.array([r for r in a if r[0]!='#'],float);return {n:D[:,hd.index(n)] for n in('log10_isochrone_age_yr','star_mass','log_Teff','log_R','phase','initial_mass')}
def dense(i,n=6):   # finer steps along each isochrone
    x=np.arange(len(i['log_R']));y=np.linspace(0,x[-1],n*x[-1]+1);return {k:np.interp(y,x,v) if k!='phase' else v[np.minimum(np.round(y).astype(int),x[-1])] for k,v in i.items()}
if __name__=='__main__':
    if not os.path.isdir('mist'):   # 217 MB, public
        import subprocess;os.makedirs('mist');subprocess.run('curl -sfL https://waps.cfa.harvard.edu/MIST/data/tarballs_v1.2/MIST_v1.2_vvcrit0.0_basic_isos.txz | tar xJ -C mist',shell=True,check=True)
    O={}
    for fe in('m0.50','m0.25','p0.00','p0.25'):
        D=iso(f'mist/MIST_v1.2_vvcrit0.0_basic_isos/MIST_v1.2_feh_{fe}_afe_p0.0_vvcrit0.0_basic.iso');best=[];free=[]
        H_=[];C_=[]
        for a in np.unique(D['log10_isochrone_age_yr']):
            if not 7.8<a<10.2:continue
            I=dense({k:v[D['log10_isochrone_age_yr']==a] for k,v in D.items()});T=I['log_Teff'];r=10**I['log_R']
            c=np.where((T<np.log10(5500))&(T>np.log10(3500))&(r>2)&(r<20))[0];h=np.where((T>np.log10(6000))&(T<np.log10(20000))&(r<8))[0]
            if len(h):s=h[::max(1,len(h)//60)];H_+=[(I['star_mass'][j],T[j],r[j],a) for j in s]
            if len(c):s=c[::max(1,len(c)//80)];C_+=[(I['star_mass'][j],T[j],r[j],a) for j in s]
            if not len(c) or not len(h):continue
            cc,hh=np.meshgrid(c,h);cc,hh=cc.ravel(),hh.ravel();ax=43.366*(I['star_mass'][cc]+I['star_mass'][hh])**(1/3);v=np.c_[r[cc]/ax-mu[0],r[hh]/r[cc]-mu[1]];g=np.einsum('ij,jk,ik->i',v,Ci,v);o=np.argsort(g)[:6000];o=o[g[o]<60]
            if not len(o):continue
            x,arg=phot(T[cc[o]],T[hh[o]],r[hh[o]]/r[cc[o]]);t=x+g[o];j=t.argmin();best.append((t[j],g[o][j],x[j],a,I['star_mass'][cc[o][j]],I['star_mass'][hh[o][j]],r[cc[o][j]],r[hh[o][j]],10**T[cc[o][j]],10**T[hh[o][j]],I['phase'][cc[o][j]],*arg[j]))
        best=np.array(best);b=best[best[:,0].argmin()];nm=['chi2','geometry','light','logage','Mc','Mh','Rc','Rh','Tc','Th','phase','Rv','EBV'];O[fe]=dict(zip(nm,b));O[fe]['shares']=shares(b);print(fe,'same age:',{n:round(float(v),3) for n,v in O[fe].items() if n!='shares'},dict(zip(L.SHARE,np.round(O[fe]['shares'],3))))
        # control: the same two stars allowed to have different ages (giant must still be normal)
        C_,H_=np.array(C_),np.array(H_);cc,hh=np.meshgrid(np.arange(len(C_)),np.arange(len(H_)));cc,hh=cc.ravel(),hh.ravel();ax=43.366*(C_[cc,0]+H_[hh,0])**(1/3);v=np.c_[C_[cc,2]/ax-mu[0],H_[hh,2]/C_[cc,2]-mu[1]];g=np.einsum('ij,jk,ik->i',v,Ci,v);o=np.where(g<9)[0]
        if len(o)>60000:o=np.random.default_rng(1).choice(o,60000,replace=False)
        x=np.concatenate([phot(C_[cc[p],1],H_[hh[p],1],H_[hh[p],2]/C_[cc[p],2])[0] for p in np.array_split(o,30)]);t=x+g[o];j=t.argmin();O[fe+'_free']=dict(chi2=t[j],giant=C_[cc[o[j]]].tolist(),hot=H_[hh[o[j]]].tolist());print('   any ages:',round(t[j],1),'giant M,logT,R,age',C_[cc[o[j]]].round(3),'hot',H_[hh[o[j]]].round(3))
        w=np.exp(-.5*(t-t.min()));mc,mh=C_[cc[o],0],H_[hh[o],0];print('   weighted giant mass',np.average(mc,weights=w).round(2),'hot',np.average(mh,weights=w).round(2),'share giant heavier',(w[mc>mh].sum()/w.sum()).round(4),'share age within .1 dex',(w[abs(C_[cc[o],3]-H_[hh[o],3])<.1].sum()/w.sum()).round(4))
    json.dump(O,open('coeval_loose.json' if LOOSE else 'coeval.json','w'),indent=1,default=float)
