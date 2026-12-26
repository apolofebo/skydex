import sys,os,time,pickle,numpy as np
sys.path.insert(0,'work/wD'); sys.path.insert(0,'work/code'); os.environ.setdefault('MF','120')
from red90 import cut,nuis,zone,AMIN,AMAX,WD; from ringfit import *; from epsf import orbit
from fit90 import RN,RA,ND,WP,OC,OO,OX,phases
from scipy import sparse
MR=dict(zip(RN,[80,80,80,200,200,200,250,200,250,200])); OFF=np.cumsum([0]+[2*MR[r]+1 for r in RN]); KT=int(OFF[-1])
KL={'6':{0:80,-1:80,1:80},'5':{0:80,-1:80,1:80},'4':{0:80,-1:80,1:80},'alpha':{0:200,-1:60,1:60},'beta':{0:200,-1:60,1:60},'eta':{0:200,-1:200,1:150,-2:60,2:60},'gamma':{0:250,-1:250,1:250,-2:120,2:120},'delta':{0:200,-1:150,1:150,-2:60,2:60},'lambda':{0:250,1:250,-1:120},'epsilon':{0:200,-1:200,1:200,-2:120,2:120}}
# rms amplitude (DN/deg) of real ring structure measured in visit 1, at the centres of the m bins below
MB=np.array([1.5,4,7,10.5,15.5,23,34,48,63,78,93]); SP={('6',-1):[5,.7,.32,.26,.24,.14,.05,.05,.03,.02,.02],('6',0):[3,1.5,.86,.5,.39,.15,.06,.04,.03,.03,.03],('6',1):[1,.5,.2,.1,.08,.08,.05,.03,.03,.02,.02],('5',-1):[8,1.5,1.4,1.7,.4,.24,.1,.06,.06,.04,.03],('5',0):[7,3,1.1,.95,.45,.22,.16,.09,.06,.06,.05],('5',1):[4,1,.6,.3,.12,.12,.06,.05,.04,.03,.03],('4',-1):[6,1,.5,.3,.15,.09,.05,.04,.03,.03,.03],('4',0):[6,1,.5,.35,.25,.1,.08,.04,.03,.03,.03],('4',1):[3,.5,.15,.12,.12,.06,.04,.04,.04,.03,.03],
 ('alpha',-1):[20,1.3,.4,.25,.15,.08,.08,.06,.04,.04,.03],('alpha',0):[8,.8,.5,.45,.29,.21,.17,.13,.09,.08,.075],('alpha',1):[2,.4,.2,.11,.1,.06,.06,.05,.04,.04,.03],('beta',-1):[16,.4,.2,.15,.1,.07,.04,.03,.03,.03,.03],('beta',0):[4,.3,.25,.25,.14,.08,.08,.055,.06,.05,.05],('beta',1):[1.5,.2,.1,.1,.08,.06,.03,.03,.03,.03,.03],
 ('eta',-2):[12,3,.7,.9,.4,.25,.2,.15,.14,.12,.1],('eta',-1):[12,5,2,1.7,1.3,.8,.5,.36,.2,.19,.16],('eta',0):[10,8,2.5,3,1.7,1.2,.6,.4,.3,.2,.2],('eta',1):[5,3,1.5,1.2,.7,.6,.36,.2,.15,.15,.15],('eta',2):[2,1,.5,.5,.3,.25,.15,.12,.09,.07,.06],
 ('gamma',-2):[15,5,4,4.7,2.8,1.3,1.1,.7,.5,.4,.4],('gamma',-1):[20,22,20,22,14,7,5.6,4.4,2.4,1.7,1.5],('gamma',0):[12,8,5,4,3,2,1.5,1.1,.9,.7,.5],('gamma',1):[60,13,9,9.5,6,4,3.2,1.8,1.6,1.4,.8],('gamma',2):[6,2.5,2,1.8,1.3,.9,.8,.5,.4,.4,.25],
 ('delta',-2):[25,3,1,.5,.4,.2,.15,.15,.1,.08,.06],('delta',-1):[60,2,2,1.2,.9,.5,.3,.15,.12,.1,.08],('delta',0):[6,2,1.5,.6,.5,.35,.25,.2,.1,.08,.08],('delta',1):[5,1.5,1.5,.6,.5,.25,.2,.14,.1,.08,.08],('delta',2):[2,.8,.6,.3,.25,.15,.13,.11,.08,.06,.05],
 ('lambda',-1):[2,1,.4,.45,.45,.35,.25,.2,.17,.19,.17],('lambda',0):[9,2.5,1.4,1.2,1.4,1.4,1.05,.95,.83,.68,.55],('lambda',1):[3,.6,.3,.4,.45,.4,.35,.5,.6,.8,.9],
 ('epsilon',-2):[600,9,4,3,3,2.5,2,1.8,1.5,1.5,1.5],('epsilon',-1):[700,15,14,12,12,11,6.5,5,3.5,3,2.5],('epsilon',0):[75,22,12,12,12,10,5,5,3,3,2.2],('epsilon',1):[40,14,8,9,6,8,3.5,4,2.5,2,1.8],('epsilon',2):[5,4,3,3,2,2.5,2,3,1.7,1.7,1.7]}
def sigma(nme,k,m):
    s=np.array(SP[(nme,k)],float); lm=np.log(MB); sl=np.clip(np.polyfit(np.log(MB[-6:]),np.log(s[-6:]),1)[0],-2.5,0.); 
    if (nme,k)==('lambda',1): sl=-0.5
    return np.where(m<=93,np.exp(np.interp(np.log(np.maximum(m,1)),lm,np.log(s))),s[-1]*(np.maximum(m,1)/93.)**sl)/np.sqrt(2)*1.4
def modes(kl=KL,scale=1.):
    L=[];S=[]
    for r,nme in enumerate(RN):
        ka=ND[r]-WP[r]
        for k,M in kl[nme].items():
            for m in range(0,M+1):
                if m==0 and k<=0: continue
                L.append((r,m,m*ND[r]+k*ka)); S.append(float(sigma(nme,k,np.array(float(m))))*scale)
    I0=dict(zip(RN,[50,105,130,455,340,230,400,500,20,6000]))
    # forced waves of the known moons and their side bands from the ring shapes (epsilon: m=1 shape, delta: m=2 shape)
    e,d,g,h=[RN.index(q) for q in ('epsilon','delta','gamma','eta')]
    for a in (-2,-1,0,1,2): 
        for m,o in ((24,OC),(14,OO),(48,OC),(28,OO)): L.append((e,m+a,m*o)); S.append(0.01*I0['epsilon'])
    for a in (-4,-2,0,2,4): L.append((d,23+a,23*OC+a*562.516)); S.append(0.03*I0['delta'])
    for a in (-1,0,1): L.append((g,6+a,6*OO)); S.append(0.05*I0['gamma'])
    L.append((h,3,3*OX)); S.append(0.02*I0['eta'])
    return L,np.array(S)
def cidx(L): ri=np.array([q[0] for q in L]); m=np.array([q[1] for q in L]); om=np.array([q[2] for q in L],float); return OFF[ri]+m,OFF[ri]+np.array([MR[RN[r]] for r in ri])+m,m,om
def fullbasis(E,z):
    keep=z[E['z']]; out=[]
    for r in RN: Hm=harm(E['lam'],MR[r]).astype('f4'); out.append((E['P'][r].astype('f4')@Hm)[keep])
    return np.concatenate(out,1)*(360/len(E['lam']))
def srcimg(j,G,el,EP,zi,npix,h=5,d=None):
    """sparse (90 x pixels in zone) image of a unit source on orbit el=[a,lam,h,k,p,q]; G=(q,o,cam,T,co) from setup; zi: 351x351 -> zone index"""
    q,m,o,cam,T,co=G; te=(o.emit(T.ravel())-q['epoch'])*86400; rv=orbit(np.asarray(el,float),te); xi,eta=o.proj(rv); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); x=x-co[...,0].ravel()-845; y=y-co[...,1].ravel()-845; ix=np.rint(x).astype(int); iy=np.rint(y).astype(int); g=np.arange(-h,h+1); R=[];C=[];V=[]
    for k in range(len(x)):
        st=stampP(EP,x[k]-ix[k],y[k]-iy[k],h); Y,X=np.meshgrid(iy[k]+g,ix[k]+g,indexing='ij'); ok=(X>=0)&(Y>=0)&(X<351)&(Y<351); c=np.where(ok,zi[np.clip(Y,0,350),np.clip(X,0,350)],-1); ok=c>=0; R.append(np.full(ok.sum(),k)); C.append(c[ok]); V.append(st[ok])
    return sparse.csr_matrix((np.concatenate(V).astype('f4'),(np.concatenate(R),np.concatenate(C))),shape=(len(x),npix))
def special(v,q):
    """moons fitted together with the rings: Cordelia and Ophelia, each with flux, longitude and radius derivative"""
    Lc={1:352.25,2:291.0}[v]; return {'Cordelia':np.array([49752.,np.radians(Lc),0,0,0,0]),'Ophelia':np.asarray(q['orb']['Ophelia'],float).copy()}
def specimgs(j,v,G,EP,zi,npix):
    out=[]
    for nme,el in special(v,G[0]).items():
        s=srcimg(j,G,el,EP,zi,npix,h=25); dl=np.radians(0.1); e1=el.copy(); e1[1]+=dl; e0=el.copy(); e0[1]-=dl; e2=el.copy(); e2[0]+=30; e3=el.copy(); e3[0]-=30
        out+= [s,(srcimg(j,G,e1,EP,zi,npix,25)-srcimg(j,G,e0,EP,zi,npix,25))*5.,(srcimg(j,G,e2,EP,zi,npix,25)-srcimg(j,G,e3,EP,zi,npix,25))/60.*50.]   # per unit flux; longitude step 1 deg, radius step 50 km
    return out
def gridsrc():
    """(a, longitude) list used for the sensitivity table"""
    L=[(a,l) for a in np.arange(41000.,54501.,150.) for l in (40.,220.)]; L+=[(a,l) for a in (44813.,44825.,44847.,45734.,45738.,45746.,47376.,47476.,47776.,47876.) for l in (40.,130.,220.,310.)]; return L
def schur(d): Nn=d['Nn']+np.diag(1e-7*np.diag(d['Nn'])); return np.linalg.inv(Nn)
