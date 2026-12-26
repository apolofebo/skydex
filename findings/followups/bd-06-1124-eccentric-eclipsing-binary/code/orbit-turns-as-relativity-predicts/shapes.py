"""How much do the sizes depend on choices? Stray light free or zero, edge darkening rule, aperture, velocities off."""
import numpy as np,json,fit,joint
from multiprocessing import Pool
def one(a):
    nm,col,U,fx,novel=a;fit.U2=U;D=fit.load(col);sd={int(k):b for k,b in json.load(open('fit_ap2.3.json'))['noise'].items()};V=joint.v.copy()
    if novel:V['e']=V.e*1e3
    if nm.startswith('sector'):D=[d for d in D if d['s']!=int(nm.split()[-1])]
    x,er,c=joint.solve(D,sd,V,joint.X0,fx,n=25);return nm,c,x.tolist(),er.tolist()
Z={k:0 for k in('L3','sl5','sl32','sl98','sl110')}
L=[('standard','ap2.3',.2,{},0),('no stray light','ap2.3',.2,Z,0),('no stray light, u2 0.3','ap2.3',.3,Z,0),('no stray light, u2 0.1','ap2.3',.1,Z,0),('no stray light, ap1.6','ap1.6',.2,Z,0),('light only','ap2.3',.2,{'K':60.84,'gamma':63.02},1)]+[(f'sector left out {s}','ap2.3',.2,{},0) for s in fit.S]
if __name__=='__main__':
    O=[]
    with Pool(10) as p:
        for r in p.imap(one,L):
            x=r[2];e=np.hypot(x[3],x[4]);print('%-26s chi2 %.0f r1 %.5f r2 %.5f J %.3f L3 %.3f e %.4f w %.2f wdot %.5f +- %.5f'%(r[0],r[1],x[0],x[1],x[5],x[8],e,np.degrees(np.arctan2(x[4],x[3]))%360,x[11],r[3][11]),flush=True);O.append(r)
    json.dump(O,open('shapes.json','w'))
