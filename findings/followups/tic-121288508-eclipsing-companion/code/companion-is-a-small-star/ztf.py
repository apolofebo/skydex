"""ZTF light curves: depth of the dip in each colour, on the TESS clock, with shifted clocks as control."""
import pandas as pd,numpy as np,glob,json
P,T=3.0270769,3581.9188;D=pd.concat(pd.read_csv(f) for f in glob.glob('z_*.csv'));O={};out=[];box=lambda x:np.clip((1.135-abs(x))/.95,0,1)
def dep(x,y,s):
    M=np.c_[np.ones(len(x)),box(x)]/s[:,None];C=np.linalg.inv(M.T@M);co=C@(M.T@(y/s));return co[1]/1.0857*1e3,C[1,1]**.5/1.0857*1e3
R={}
for b in('zg','zr'):
    d=D[(D.filtercode==b)&(D.catflags==0)].copy();r=[]
    for o,q in d.groupby('oid'):
        q=q.sort_values('hjd');t=q.hjd.values-2457000;x=((t-T+P/2)%P-P/2)*24;m=q.mag.values;f=abs(x)>1.3;sm=np.array([np.median(m[f&(abs(t-c)<45)]) if (f&(abs(t-c)<45)).sum()>5 else np.median(m[f]) for c in t]);r.append(np.c_[t,m-sm])
    r=np.concatenate(r);x=((r[:,0]-T+P/2)%P-P/2)*24;sd=1.4826*np.median(abs(r[:,1]-np.median(r[:,1])));k=abs(r[:,1])<5*sd;r,x=r[k],x[k];R[b]=r;s=np.full(len(r),sd);a=dep(x,r[:,1],s)
    n=[dep((((r[:,0]-T-u*P+P/2)%P)-P/2)*24,r[:,1],s)[0] for u in np.linspace(.04,.96,185)];h=dep((((r[:,0]-T-.5*P+P/2)%P)-P/2)*24,r[:,1],s)
    par=[dep(x[i],r[i,1],s[i]) for i in(np.round((r[:,0]-T)/P)%2==0,np.round((r[:,0]-T)/P)%2==1)]
    print(b,len(r),'scatter',round(sd,4),'in dip',(abs(x)<1.1).sum(),'depth ppt',np.round(a,2),'control rms',np.std(n).round(2),'max',max(n).round(1),'half-way',np.round(h,2),'even/odd',np.round(par,1).tolist());O[b]=dict(n=len(r),scatter=sd,n_in=int((abs(x)<1.1).sum()),depth=a,ctrl_rms=np.std(n),ctrl_max=max(n),half=h,sets=par);out.append(pd.DataFrame(dict(band=b,btjd=r[:,0].round(5),dmag=r[:,1].round(4))))
pd.concat(out).to_csv('ztf_points.csv',index=False);json.dump(O,open('ztf.json','w'),indent=1,default=float)
