"""recovered flux of fake moons put into the raw data, joint model with the same priors"""
import sys; sys.path.insert(0,'work/wD'); from csolve import *; from inj2 import batch
v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t=time.time(); N,h,T,sg,c2=assemble(js,[]); L,_=modes(); n=len(L); c,sn,m,om=cidx(L); z0=m==0; gs=gridsrc(); H=[];QG=GG=GD=GX=0; GDk=[0,0,0]
for k in range(3): H.append(np.zeros(2*n+6))
for j in js:
    d=np.load(WD+'q%02d.npz'%j); q=np.load(WD+'i%02d.npz'%j); C,S=phases(d['tg'],om); QG=QG+d['QG'].astype('f8'); GG=GG+d['GG']; GD=GD+d['GD']; GX=GX+d['GX']
    for k in range(3): b=q['b%d'%k]; bc=b[:,c]; bs=np.where(z0,0,b[:,sn]); H[k][:n]+=(C*bc+S*bs).sum(0); H[k][n:2*n]+=(-S*bc+C*bs).sum(0); H[k][2*n:]+=q['SD%d'%k]; GDk[k]=GDk[k]+q['GD%d'%k]
P=np.concatenate([1/sg**2,1/sg**2,np.zeros(6)]); i=np.arange(len(P)); N[i,i]+=P+1e-10*np.trace(N)/len(P); Lc=cholesky(N,lower=True,overwrite_a=True,check_finite=False); Q=np.concatenate([QG,GX],1); Y=solve_triangular(Lc,Q.T,lower=True,check_finite=False); De=GG-(Y**2).sum(0); y0=solve_triangular(Lc,h,lower=True,check_finite=False); f0=(GD-Y.T@y0)/De; e=1/np.sqrt(De); out=[]
for k in range(3):
    y=solve_triangular(Lc,H[k],lower=True,check_finite=False); f=(GDk[k]-Y.T@y)/De
    for i,fl in batch(k): out.append((gs[i][0],gs[i][1],fl,f[i],f0[i],e[i]))
out=np.array(out); np.save(WD+'injres_v%d.npy'%v,out); R=(out[:,3]-out[:,4])/out[:,2]; print('visit',v,'fakes',len(out),'recovered/true flux: median %.3f mean %.3f scatter %.3f'%(np.median(R),R.mean(),R.std()),'%.0f s'%(time.time()-t))
for lo,hi in ((41000,43200),(43200,44500),(44500,46200),(46200,47100),(47100,48500),(48500,49800),(49800,50600),(50600,52000),(52000,54600)):
    k=(out[:,0]>=lo)&(out[:,0]<hi)
    if k.any(): print('%d-%d n %d ratio %.3f+-%.3f  1-sigma %.2f DN'%(lo,hi,k.sum(),R[k].mean(),R[k].std()/np.sqrt(k.sum()),out[k,5].mean()))
for a in (44825.,45738.,47376.,47476.,47776.,47876.): k=out[:,0]==a; print('%d:'%a,' '.join('in %.0f out %.1f (sky there %.1f) S/N %.1f;'%(x[2],x[3],x[4],x[3]/x[5]) for x in out[k]))
