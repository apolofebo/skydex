"""Fake dates get the same freedom as the real one: all mirror choices for the two single Gaia points."""
import tri,numpy as np,json
from multiprocessing import Pool
tri.DUR=True;rng=np.random.default_rng(4);F=json.load(open('tri_dur.json'))['fake'][:20];O=[]
with Pool(10) as p:
    for f,c0 in F:
        g=tri.GP[:4]+[(11,tri.TP+f*1256.11,39.19)];b=[c0]
        for a in(0,1):
            for s in(0,1):
                if a+s==0:continue
                A=[(x,fl,np.array(tri.data(tri.A26[a],tri.A13[s])),g) for fl in(0,1) for x in tri.starts(6,rng,g)];b.append(min(r[0] for r in p.map(tri.job,A,chunksize=1)))
        O.append([f]+b);print(np.round(O[-1],1),flush=True);json.dump(O,open('fake2.json','w'))
