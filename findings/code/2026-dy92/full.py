import pandas as pd,numpy as np,gzip,hashlib
from pathlib import Path
from jplephem.spk import SPK
from astropy.time import Time
eph=SPK.open('de440s.bsp');au=149597870.7
gm=np.array([.00029591220828559115,4.9125001948893e-11,7.2434523326441e-10,8.9970113901999e-10,9.5495486955508e-11,2.8253458408339e-7,8.459706073245e-8,1.292024825783e-8,1.524357347885e-8])
def catalog():
 rows=[]
 for f,idx in [('num.gz',25),('unnum.gz',14)]:
  with gzip.open(f,'rt',errors='ignore') as fh:
   next(fh);next(fh)
   for l in fh:
    vals=l[idx:].split()
    if len(vals)<7 or float(vals[1])<12:continue
    rows.append(['JPL',l[:idx].strip(),*map(float,vals[:7])])
 with gzip.open('mpc.gz','rt',errors='ignore') as fh:
  for l in fh:
   try:
    if float(l[92:103])<12:continue
    M,w,O,i,e,n,a=map(float,l[26:103].split())
    k=l[20:25]
    from datetime import datetime
    ep=(datetime((ord(k[0])-55)*100+int(k[1:3]),int(k[3],36),int(k[4],36))-datetime(1858,11,17)).days
   except:continue
   rows.append(['MPC',l[166:194].strip(),ep,a,e,i,w,O,M])
 d=pd.DataFrame(rows,columns='cat name epoch a e inc w Om M'.split())
 d=d[(d.e<1)&(d.epoch>35000)&(d.epoch<61700)].reset_index(drop=True)
 d.to_csv('initial.csv',index=False);return d
def norm(x):return np.linalg.norm(x,axis=-1)
def start(d):
 t=d.epoch.values
 M,w,O,i=np.deg2rad(d[['M','w','Om','inc']].to_numpy().T)
 a,e=d.a.values,d.e.values
 M=(M+np.pi)%(2*np.pi)-np.pi
 E=np.where(M>0,np.pi,-np.pi)
 for _ in range(24):E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
 c,s=np.cos,np.sin
 ob=np.deg2rad(84381.448/3600)
 rot=np.array([[1,0,0],[0,c(ob),s(ob)],[0,-s(ob),c(ob)]])
 P=np.column_stack([c(w)*c(O)-s(w)*s(O)*c(i),c(w)*s(O)+s(w)*c(O)*c(i),s(w)*s(i)])@rot
 Q=np.column_stack([-s(w)*c(O)-c(w)*s(O)*c(i),-s(w)*s(O)+c(w)*c(O)*c(i),c(w)*s(i)])@rot
 x0,v0=eph[0,10].compute_and_differentiate(t+2400000.5)
 x=(a*(c(E)-e))[:,None]*P+(a*np.sqrt(1-e*e)*s(E))[:,None]*Q+x0.T/au
 v=np.sqrt(gm[0]/a)[:,None]*(-s(E)[:,None]*P+(np.sqrt(1-e*e)*c(E))[:,None]*Q)/(1-e*c(E))[:,None]+v0.T/au
 return x,v
