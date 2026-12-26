"""Repair of the QLP times in sectors 14, 15 and 80, from the star's position alone, checked against SPOC."""
import sys,numpy as np,csv
from cause import E,n,toecl,C
from cmp import pair
def wrong(p,s):
    """vector QLP used (s): p = true position of the Earth (s of light, equatorial)"""
    e=p@toecl.T
    return e if s==80 else np.c_[e[:,1],e[:,2],0*e[:,0]+2.9]      # 80: ecliptic axes; 14, 15: columns moved by one
def repair(tq,ra,de,s):
    k=n(ra,de);sc=np.array(tq,float)
    for _ in range(3):p=E(sc)[0]/C;sc=tq-(wrong(p,s)@k+1.9)/86400     # spacecraft time
    return sc+E(sc)[0]@k/C/86400
if __name__=='__main__':
    O=[]
    for s in(14,15,80):
        B,A=[],[]
        for z in open('stars.csv'):
            z=z.strip().split(',')
            if int(z[0])!=s:continue
            c,q,t,k,o=pair(int(z[1]),s);r=repair(q,float(z[2]),float(z[3]),s);b=(q-t)*86400;a=(r-t)*86400;B.append(abs(b).max());A.append(abs(a).max());O.append((s,z[1],z[2],z[3],round(b.min(),2),round(b.max(),2),round(a.min(),2),round(a.max(),2)))
            if abs(a).max()>3:print('  odd star',s,z[1:],'before %.1f..%.1f after %.1f..%.1f'%(b.min(),b.max(),a.min(),a.max()),'orbits',[(int(x),round(float(np.median(a[o==x])),1)) for x in np.unique(o)])
        A=np.array(A);print('S%d stars %d: largest error before %.0f s, after repair: %d stars within %.1f s'%(s,len(A),max(B),(A<3).sum(),A[A<3].max()))
    csv.writer(open('repair.csv','w')).writerows([('sector','tic','ra','dec','before_min_s','before_max_s','after_min_s','after_max_s')]+O)
