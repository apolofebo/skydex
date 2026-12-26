"""Same fit for lighter and heavier pairs, and with the other possible times for the two single Gaia points."""
import tri,numpy as np,json
from multiprocessing import Pool
tri.DUR=True;O={}
for M in(1.2,1.6):
    tri.M12=M;tri.sim.__defaults__=(0,M)
    with Pool(8) as p:R=tri.run(p,tri.GP,np.random.default_rng(6),14)
    r=R[0];O[f'M{M}']=[r[0],r[2][6]*M,tri.mutual(r[2])];print(M,'chi2 %.1f m3 %.2f mutual %.0f'%tuple(O[f'M{M}']),flush=True)
tri.M12=1.4;tri.sim.__defaults__=(0,1.4)
for nm,a,b in(('2015 mirrored',1,0),('2019 second mirrored',0,1)):
    A=[(x,f,np.array(tri.data(tri.A26[a],tri.A13[b])),tri.GP) for f in(0,1) for x in tri.starts(14,np.random.default_rng(6),tri.GP)]
    with Pool(8) as p:R=sorted(p.map(tri.job,A,chunksize=1),key=lambda v:v[0])
    O[nm]=R[0][0];print(nm,'chi2 %.1f'%R[0][0],flush=True)
json.dump(O,open('mass.json','w'))
