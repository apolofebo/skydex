from klib import *
v=int(sys.argv[1]); t=time.time(); N,h=normal(JS[v]); H=[np.load(KD+'h_%02d.npz'%j) for j in JS[v]]; h0=sum(x['h0'] for x in H); h1=sum(x['h1'] for x in H); print('check rhs',np.abs(h-h0).max()/np.abs(h).max()); Lc=factor(N); 
u=[solve_triangular(Lc.T,tsol(Lc,x),lower=False,check_finite=False) for x in (h0,h1)]; np.savez(KD+'u_v%d.npz'%v,u0=u[0],u1=u[1],y0=tsol(Lc,h0),y1=tsol(Lc,h1),h0=h0,h1=h1); np.save(KD+'Lc_v%d.npy'%v,Lc.astype('f4')); print(v,'done %.0f s'%(time.time()-t))
