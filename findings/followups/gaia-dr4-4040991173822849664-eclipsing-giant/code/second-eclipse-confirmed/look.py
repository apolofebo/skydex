import numpy as np,pandas as pd
R=[];ds=-1
for l in open('asas.txt'):
    if l.startswith('#dataset'):ds+=1
    if l[0]=='#' or not l.strip():continue
    x=l.split();R.append((float(x[0])+2450000-2400000.5,*map(float,x[1:6]),x[11],ds))
D=pd.DataFrame(R,columns=['mjd','m3','m0','m1','m2','m4','gr','ds'])
print(D.groupby(['ds','gr']).agg(n=('m0','size'),a=('mjd','min'),b=('mjd','max'),med=('m0','median'),sd=('m0',lambda v:1.4826*np.median(abs(v-v.median())))))
D=D[D.gr.isin(['A','B'])&(D.m0<20)].copy();D['dm']=D.m0-D.groupby('ds').m0.transform('median');D.to_csv('asas_clean.csv',index=False)
N=D.assign(n=np.floor(D.mjd+.2)).groupby('n').agg(t=('mjd','mean'),dm=('dm','median'),k=('dm','size'));print(len(N),'nights; faint nights');f=N[N.dm>.15];f=f.assign(cyc=(f.t-58769.7)/457.7);print(f.to_string())
