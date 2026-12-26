"""Plotted points: TESS brightness around both eclipses, five sectors, 0.06-day medians."""
import csv,json,numpy as np,pandas as pd,orbit as o
p=np.array(json.load(open('orbit.json'))['best']);D=o.load();R={0:[],1:[]};P=o.P0+p[0]*1e-3
for t,y,s,j in D['ts']:
    m=-p[20+j]*o.curve(p,'ts',t);q=np.polyfit(t-t.mean(),y-m,1);f=1+(y-np.polyval(q,t-t.mean()))/p[20+j];x=((t-p[1])/P+.25)%1-.25;h=int(x.mean()>.25);R[h]+=list(zip((x-.512*h)*P,f))
O=[]
for h in R:
    a=np.array(R[h])
    for q in np.arange(-1.32,1.32,.06):
        w=(a[:,0]>=q)&(a[:,0]<q+.06)
        if w.any():O.append((h,round(q+.03,3),round(float(np.median(a[w,1])),4)))
csv.writer(open('folded.csv','w')).writerows([('second','days','light')]+O);print(len(O),min(x[2] for x in O if x[0]==0),min(x[2] for x in O if x[0]==1))
