from klib import *
for j in [int(a) for a in sys.argv[1:]]:
    t=time.time(); e=Exp(j); sp,spn=specials(e); h0,_=hvec(e,e.d['Z'],sp,spn); h1,_=hvec(e,cleanZ(e),sp,spn); np.savez(KD+'h_%02d.npz'%j,h0=h0,h1=h1); print(j,'%.0f s'%(time.time()-t),flush=True)
