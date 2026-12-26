from photometry import *
L=load();print(len(L),sorted({q[0] for q in L}),sum(len(q[1]) for q in L))
np.savez(C+'l375.npz',s=np.concatenate([[q[0]]*len(q[1]) for q in L]),t=np.concatenate([q[1] for q in L]),y=np.concatenate([q[2] for q in L]))
for kw in (dict(),dict(nh=6),dict(win=.7,nh=3),dict(win=1.5,nh=6,poly=3)):
    R=tests(L,**kw);n='_'.join(f'{k}{v}' for k,v in kw.items()) or 'base';np.save(f'R_{n}.npy',R);print(n,len(R),'err med',np.median(R[:,3]),'scatter',1.4826*np.median(abs(R[:,2]-np.median(R[:,2]))),flush=True)
