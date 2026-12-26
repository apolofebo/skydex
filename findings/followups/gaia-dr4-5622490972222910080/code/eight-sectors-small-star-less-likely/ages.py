"""A cool body of the measured size at each age (BHAC15 models): its mass, pull and eclipse, against the Gaia velocities and TESS."""
import numpy as np,json,re,contextlib,io,glob
with contextlib.redirect_stdout(io.StringIO()):
    import rv
    from mdwarf import B
A={};cur=None
for l in open('bhac_tess.dat'):
    m=re.search(r't \(Gyr\) =\s+([\d.]+)',l)
    if m:cur=float(m[1]);A[cur]=[]
    elif cur and l.strip() and not l.strip().startswith('!'):A[cur].append([float(x) for x in l.split()[:5]])
k=rv.k;ar=rv.ar;R=k*1.582;H={f[7:-5]:(lambda s:(s['half'][0],s['ctrl_sd']))(json.load(open(f))) for f in sorted(glob.glob('second_*.json'))};O=[]
print(H)
for a in(.05,.08,.1,.2,.3,.5,.8,1.):
    x=np.array(A[a]);m=float(np.interp(R,x[:,4],x[:,0]));T=float(np.interp(m,x[:,0],x[:,1]));K=rv.kms(m);pk=np.interp(0.1,rv.K,rv.p)/np.interp(K,rv.K,rv.p);D=[1e6*k*k*B(T)/B(Ts) for Ts in(8180,7650)];lo=[np.exp(.5*((D[0]-h)/s)**2-.5*(h/s)**2) for h,s in H.values()];r=dict(age=a,mass=m,teff=T,K=K,depth=D,rv_odds=pk,light_odds=[min(lo),lo[list(H).index('psf_1.2')],max(lo)],both=[pk*min(lo),pk*lo[list(H).index('psf_1.2')],pk*max(lo)],r_at_0p07=float(np.interp(.07,x[:,0],x[:,4])));O.append(r);print({i:np.round(v,3).tolist() for i,v in r.items()})
json.dump(O,open('ages.json','w'),indent=1)
