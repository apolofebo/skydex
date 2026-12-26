# where along the line do the CO clouds' dust sit? A_V(d,l,b)=a(d)+sum_c x_c(d) W_c(l,b), counts of stars used (missing reddened stars modelled)
import os,sys; os.environ['XLA_FLAGS']='--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1'
sys.path.insert(0,'work/absorption_map/scripts')
BF=float(os.environ.get('BF','1.2'))
import jax,jax.numpy as jnp,numpyro,numpyro.distributions as dist,numpy as np; jax.config.update('jax_enable_x64',False)
from numpyro.infer import MCMC,NUTS; from stars import *; from co_maps import maps,at; from astropy.coordinates import SkyCoord; from astropy.wcs import WCS
which,zp,cnt,tag=sys.argv[1],float(sys.argv[2]),sys.argv[3]=='count',sys.argv[4]; snr=float(sys.argv[5]) if len(sys.argv)>5 else 6
s=get(which,zp=zp,snr=snr); x0,y0=tan(263.01421,-34.75461); k=np.hypot(s['x']-x0,s['y']-y0)<20; s={a:b[k] for a,b in s.items()}
m,H,_,_=maps('12co'); nm=['W0','Wn1','Wn2']; sm=1.0
gal=SkyCoord(s['ra'],s['dec'],unit='deg').galactic; Ws=np.array([np.maximum(at(m[n],H,gal.l.deg,gal.b.deg,sm),0) for n in nm]).T/10
g_=np.arange(-20,20,1.6); X,Y=np.meshgrid(g_+x0,g_+y0); q=np.hypot(X-x0,Y-y0)<20; X,Y=X[q],Y[q]; w=WCS(naxis=2); w.wcs.ctype=['RA---TAN','DEC--TAN']; w.wcs.crval=[263.,-34.75]; w.wcs.cdelt=[1/60,1/60]; w.wcs.crpix=[1,1]; gg=SkyCoord(*w.wcs_pix2world(np.c_[X,Y],0).T,unit='deg').galactic
Wp=np.array([np.maximum(at(m[n],H,gg.l.deg,gg.b.deg,sm),0) for n in nm]).T/10; z=np.load(N+'data/co_regions.npz'); Wr=np.array([np.maximum(z['12co'+n],0) for n in nm]).T/10
nodes=np.array([0,.5,.9,1.15,1.3,1.45,1.6,1.75,1.9,2.05,2.2,2.4,2.7,3.1,3.6,5.]); J=len(nodes)-1
g=np.concatenate([np.arange(.15,.9,.1),np.arange(.9,2.75,.05),np.arange(2.75,5.01,.2)]); wg=np.gradient(g); T=np.array([np.interp(g,nodes,np.eye(J+1)[j]) for j in range(J+1)])
s['ep']=np.hypot(s['ep'],s['p']**2*np.where(s['p']>1.1,.05,.02)); LP0=np.exp(-.5*((s['p'][:,None]-1/g[None])/s['ep'][:,None])**2)/s['ep'][:,None]*wg[None]; 
cs=np.cumsum(LP0,1)/LP0.sum(1,keepdims=True); NW=30; st=np.clip((cs<.002).sum(1),0,len(g)-NW); IX=st[:,None]+np.arange(NW); LP=np.take_along_axis(LP0,IX,1); print('grid',len(g),'lost',1-np.median(LP.sum(1)/LP0.sum(1)),(LP.sum(1)/LP0.sum(1)).min()); LP=LP/LP.max(1,keepdims=True)
A,eA=s['A'],s['eA']; rn=np.array([.1,.7,1.1,1.5,2,2.5,3.2,5.]); RW=np.array([np.interp(g,rn,np.eye(len(rn))[j]) for j in range(len(rn))])
def model():
    ia=numpyro.sample('ia',dist.Exponential(2.).expand([J])); ic=numpyro.sample('ic',dist.Exponential(8.).expand([3,J]))
    a=jnp.concatenate([jnp.zeros(1),jnp.cumsum(ia)]); c=jnp.concatenate([jnp.zeros((3,1)),jnp.cumsum(ic,1)],1); numpyro.deterministic('a',a); numpyro.deterministic('c',c)
    sc=numpyro.sample('sc',dist.Uniform(.05,.25)); f=numpyro.sample('f',dist.Uniform(.001,.3)); lr=numpyro.sample('lr',dist.Normal(0,3).expand([len(rn)])); rho=jnp.exp(lr@RW)*g**2; b=BF if cnt else 0.
    ag=a@T; cg=c@T; Cs=ag[IX]+(Ws[:,:,None]*cg[:,IX].transpose(1,0,2)).sum(1); v=(sc*Cs)**2+.05**2+eA[:,None]**2; lk=(1-f)*jnp.exp(-.5*(A[:,None]-Cs)**2/v)/jnp.sqrt(2*jnp.pi*v)+f/12
    if cnt:
        L=(lk*LP*rho[IX]).sum(1)*jnp.exp(-b*A); Cp=ag+Wp@cg; vp=(sc*Cp)**2+.05**2; ex=((1-f)*jnp.exp(-b*Cp+.5*b*b*vp)+f*jnp.exp(-b*4))@(rho*wg); numpyro.factor('ll',jnp.log(L+1e-30).sum()-2.56*ex.sum())
    else:
        pr=g**2*jnp.exp(-g/.6); numpyro.factor('ll',jnp.log((lk*LP*pr[IX]).sum(1)/(LP*pr[IX]).sum(1)+1e-30).sum())
from numpyro.infer.util import initialize_model
from scipy.optimize import minimize; import time
def fast(seed,warm=100,num=300,ch=2):
    I=initialize_model(jax.random.PRNGKey(seed),model); from jax.flatten_util import ravel_pytree
    x0,un=ravel_pytree(I.param_info.z); pot=lambda x:I.potential_fn(un(x)); vg=jax.jit(jax.value_and_grad(pot)); t=time.time()
    fg=lambda x:[np.asarray(q,float) for q in vg(jnp.asarray(x,jnp.float32))]; zz={k:np.zeros_like(v) for k,v in I.param_info.z.items()}
    for kk,vv in dict(lr=3.,ia=-1.5,ic=-3.,b=0.,mu=-1.,sg=-1.).items():
        if kk in zz: zz[kk]=zz[kk]+vv
    x=np.asarray(ravel_pytree({k:jnp.asarray(v,jnp.float32) for k,v in zz.items()})[0],float); print('start',fg(x)[0])
    b=minimize(lambda x:(lambda r:(float(r[0]),r[1]))(fg(x)),x,jac=True,method='L-BFGS-B',options=dict(maxiter=1500,maxcor=30)); print('MAP',b.fun,b.nit,'s',round(time.time()-t,1),flush=True)
    n=len(x); h=.02; Hs=np.array([(fg(b.x+h*np.eye(n)[i])[1]-fg(b.x-h*np.eye(n)[i])[1])/(2*h) for i in range(n)]); Hs=(Hs+Hs.T)/2; w,V=np.linalg.eigh(Hs); w=np.clip(w,.3,None); cov=(V/w)@V.T; print('Hess s',round(time.time()-t,1),flush=True)
    rng=np.random.default_rng(seed); iL=(V/np.sqrt(w)); init=np.array([b.x+.3*iL@rng.normal(size=n) for _ in range(ch)])
    K=NUTS(potential_fn=lambda q:pot(q),dense_mass=True,inverse_mass_matrix=jnp.asarray(cov,jnp.float32),adapt_mass_matrix=False,max_tree_depth=6,target_accept_prob=.8)
    mc=MCMC(K,num_warmup=warm,num_samples=num,num_chains=ch,chain_method='sequential',progress_bar=False); mc.run(jax.random.PRNGKey(seed+1),init_params=jnp.asarray(init,jnp.float32),extra_fields=('num_steps','diverging')); xs=mc.get_samples(); print('NUTS s',round(time.time()-t,1),'steps',float(mc.get_extra_fields()['num_steps'].mean()),'div',int(mc.get_extra_fields()['diverging'].sum()),flush=True)
    post=jax.vmap(lambda q:I.postprocess_fn(un(q)))(xs); G={k:np.asarray(v).reshape((ch,num)+v.shape[1:]) for k,v in post.items()}; return {k:np.asarray(v) for k,v in post.items()},G
S,GR=fast(1)
C=S['a'][:,None,:]+np.einsum('rc,scj->srj',Wr,S['c']); np.savez(N+f'data/cl_{tag}.npz',nodes=nodes,C=C,a=S['a'],c=S['c'],b=BF,Wr=Wr)
from numpyro.diagnostics import summary; Q=summary(GR); print(which,zp,cnt,snr,'n',len(A),'rhat',np.nanmax(Q['c']['r_hat'][:,1:]).round(3),'sc',S['sc'].mean().round(3),'f',S['f'].mean().round(3),'b',BF)
print('d      ',nodes[1:]); print('smooth ',np.median(S['a'],0)[1:].round(2))
for i,n in enumerate(nm): print(n,'mag per 10 K km/s: med',np.median(S['c'][:,i],0)[1:].round(2),'sd',S['c'][:,i].std(0)[1:].round(2))
c=S['c'][:,2]; tot=c[:,nodes==3.1]; print('Wn2: distance where half of the dust (to 3.1 kpc) is passed',np.percentile([np.interp(.5*t,q,nodes) for t,q in zip(tot[:,0],c)],[2.5,16,50,84,97.5]).round(2), 'share within 1.75,1.9,2.05,2.2,2.4:',[np.percentile(c[:,j]/tot[:,0],[2.5,50,97.5]).round(2).tolist() for j in range(7,12)])
