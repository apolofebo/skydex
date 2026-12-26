"""QLP minus SPOC time for every sector with both products: normal is +1.9 to +2.0 s (or 0)."""
import numpy as np,csv,sys
from cmp import pair
S=[l.strip().split(',') for l in open('stars.csv')];O=[]
for s in sorted({int(z[0]) for z in S}):
    M=[]
    for z in S:
        if int(z[0])!=s:continue
        try:c,q,t,k,o=pair(int(z[1]),s)
        except Exception as e:print(s,z[1],repr(e)[:60]);continue
        if len(c)<100:continue
        d=(q-t)*86400;M.append(np.median(d));O.append((s,z[1],z[2],z[3],len(c),'%.2f'%np.median(d),'%.2f'%d.min(),'%.2f'%d.max()))
    if M:print(s,len(M),'median error %.2f..%.2f'%(min(M),max(M)),'<<<<' if max(map(abs,M))>3 else '')
csv.writer(open('sectors.csv','w')).writerows([('sector','tic','ra','dec','cadences','median_s','min_s','max_s')]+O)
