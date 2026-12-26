"""Plotted points: both eclipses folded, medians in 0.1-day steps."""
import csv,json,numpy as np,orbit as o
D=o.load();p=np.array(json.load(open('orbit.json'))['best']);P=o.P0+p[0]*1e-3;tc=o.TT+38*o.P0+p[1];rows=[]
for b in o.B:
    t,f,s=D[b];x=((t+o.REF-tc)/P+.25)%1-.25;i=p[13+o.B.index(b)]
    for h,c in((0,0),(1,.5)):
        u=(x-c)*P
        for q in np.arange(-1.8,1.8,.1):
            m=(u>=q)&(u<q+.1)
            if m.any():rows.append((b,h,round(q+.05,3),round(float(np.median(f[m])/i),4),int(m.sum())))
csv.writer(open('folded.csv','w')).writerows([('band','second','days','light','n')]+rows)
