"""Depth of every single eclipse in sector 98 (1 = normal), for the figure."""
import csv
from occ2 import *
x,f=light(1.5,20)[0],0
X=bins(t[Q>=0],light(1.5,20)[0]);O=[]
for n in range(int((3990.5-T0)/P*2),int((4045-T0)/P*2)+1):
    c=T0+n*P/2+s;z=one(*X,c,n%2)
    if z and z[1]<.12:O.append((round(c,3),'PS'[n%2],round(z[0],3),round(z[1],3)))
csv.writer(open('eclipses.csv','w')).writerows([('btjd','kind','depth','error')]+O);v=np.array([[o[0],o[2]] for o in O]);l=v[v[:,0]>3996.5];print(len(O),'eclipses; after day 3996.5: n',len(l),'mean %.2f scatter %.2f smallest %.2f'%(l[:,1].mean(),l[:,1].std(),l[:,1].min()))
