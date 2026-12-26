"""Are Gaia's first and last months less reliable here? Steady stars on the same scans: leftover errors by date, and false curvature."""
import numpy as np,pandas as pd,json,os
from red import read
n=pd.read_csv('near_used.csv',dtype={'source_id':str});R=[];C=[];bins=[0,2015.3,2016,2017,2018,2019,2019.6,2021]
for i in n.source_id:
    if not os.path.exists(f'ast/{i}.csv'):continue
    d=read(f'ast/{i}.csv')
    if len(d)<60:continue
    t=d[:,0]-2017.5;S,Co=np.sin(d[:,1]),np.cos(d[:,1]);w=1/d[:,4];M5=np.stack([S,Co,t*S,t*Co,d[:,2]],1);y=d[:,3]*w
    def f(M):
        A=M*w[:,None];c,*_=np.linalg.lstsq(A,y,rcond=None);r=y-A@c;H=np.einsum('ij,ji->i',A,np.linalg.pinv(A));return r,(r@r),H
    r,c5,H=f(M5);r9,c9,_=f(np.c_[M5,t*t*S,t*t*Co,t**3*S,t**3*Co]);C.append((i,len(d),c5/(len(d)-5),c5-c9))
    for k in range(len(d)):R.append((i,d[k,0],d[k,1],r[k]/np.sqrt(max(1-H[k],.05)),r[k]*d[k,4],d[k,4],c5/(len(d)-5)))
R=pd.DataFrame(R,columns='sid t th z res err red'.split());C=pd.DataFrame(C,columns='sid n red curve'.split());g=C[C.red<2].sid;print(len(C),'stars; kept',len(g),'median red',C.red.median().round(3));R=R[R.sid.isin(g)];C=C[C.sid.isin(g)]
R['b']=pd.cut(R.t,bins,labels=False);T=[]
for b,q in R.groupby('b'):
    s=1.4826*np.median(abs(q.z));rm=np.sqrt(np.mean(np.clip(q.z,-5,5)**2));ex=np.sqrt(max(0,(np.median(q.res**2)/.4549-np.median(q.err**2))));T.append((bins[b],bins[b+1],len(q),s,rm,ex,float((abs(q.z)>4).mean())));print(bins[b],bins[b+1],'n',len(q),'spread/err %.2f rms %.2f extra %.3f mas, share>4 sigma %.4f'%tuple(T[-1][3:]))
# error shared by neighbours on the same scan: mean residual per scan (same hour)
R['scan']=np.round(R.t*365.25*4);m=R.groupby('scan').agg(t=('t','mean'),n=('res','size'),mean=('res',lambda x:np.median(x)),sd=('res',lambda x:1.4826*np.median(abs(x-np.median(x))))).query('n>=12');m['e']=1.25*m.sd/np.sqrt(m.n);print(len(m),'scans; shared error, first',np.std(m[m.t<2015.3]['mean']).round(3),'middle',np.std(m[(m.t>2015.3)&(m.t<2019.6)]['mean']).round(3),'last',np.std(m[m.t>2019.6]['mean']).round(3),'expected',m.e.median().round(3))
print('false curvature chi2 drop (4 terms): median %.1f, 90%% %.1f, max %.1f'%(C.curve.median(),C.curve.quantile(.9),C.curve.max()));m.reset_index()[['t','n','mean','e']].round(5).to_csv('shared.csv',index=False)
json.dump(dict(stars=len(g),table=T,shared={k:float(np.std(m[c]['mean'])) for k,c in(('first',m.t<2015.3),('middle',(m.t>2015.3)&(m.t<2019.6)),('last',m.t>2019.6))},expected=float(m.e.median()),scans=len(m),curve=[float(C.curve.median()),float(C.curve.quantile(.9)),float(C.curve.max())]),open('neigh.json','w'),indent=1)
