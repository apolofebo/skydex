"""The correction QLP applied is V(t).star: solve for the vector V from many stars, and compare it with the real position of the Earth."""
import sys,numpy as np
from cause import E,n,toecl,C;from cmp import pair
S=[l.split(',') for l in open('stars.csv')]
for s in map(int,sys.argv[1].split(',')):
    A=[];R=[]
    for z in S:
        if int(z[0])!=s:continue
        tic,ra,de=int(z[1]),float(z[2]),float(z[3]);c,q,t,k,o=pair(tic,s);A.append((ra,de));R.append(dict(zip(c,((q-t)*86400+k,t-k/86400))) if 0 else (c,(q-t)*86400+k,t-k/86400,(q-t)*86400))
    N=np.array([n(*a) for a in A]);cc=R[0][0]
    for r in R[1:]:cc=np.intersect1d(cc,r[0])
    print('S',s,'stars',len(R),'RA %.0f..%.0f'%(min(a[0] for a in A),max(a[0] for a in A)),'shared cadences',len(cc));med=np.array([np.median(r[3]) for r in R]);print('   median error per star',np.sort(med).round(0))
    for c in cc[np.linspace(0,len(cc)-1,7).astype(int)]:
        i=[np.searchsorted(r[0],c) for r in R];y=np.array([r[1][j] for r,j in zip(R,i)]);t=np.median([r[2][j] for r,j in zip(R,i)]);X=np.c_[N,np.ones(len(N))]
        V=np.linalg.lstsq(N,y,rcond=None)[0];V4=np.linalg.lstsq(X,y,rcond=None)[0];p=E(np.array([t]))[0][0]/C
        print('   t %.2f V'%t,V.round(1),'rms %.2f'%(y-N@V).std(),'| with const',V4.round(1),'rms %.2f'%(y-X@V4).std(),'| Earth',p.round(1),'ecl',(toecl@p).round(1))
