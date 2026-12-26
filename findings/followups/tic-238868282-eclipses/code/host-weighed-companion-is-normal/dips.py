"""Every predicted eclipse in all ten sectors, the search for the companion's own eclipse, and which star fades (pixel test)."""
import numpy as np,json,pandas as pd
from tesspix import detrend,scene,img
P,T=13.5663,2461183.249-2457000;S=[1,27,28,67,68,95,101,102,103,104];O={};E=[];A=[];rng=np.random.default_rng(1)
def binup(t,f,n=1/48):
    b=np.floor(t/n);u,i=np.unique(b,return_inverse=True);c=np.bincount(i);return np.bincount(i,t)/c,np.bincount(i,f)/c,c
box=lambda x:np.clip((3.6-abs(x))/.75,0,1)   # trapezium, hours
for s in S:
    z=np.load(f's{s}.npz');t=z['t'];ph=((t-T+P/2)%P-P/2)*24
    for n in('ap1.6',):
        a,f,sd=detrend(t,z[n],z['bg'],abs(ph)<4.6,win=1.6,clip=1e3)
    k=(abs(f-1)<4*sd)|(abs(((a-T+P/2)%P-P/2)*24)<4.6)&(f>.98)&(f<1.01);a,f=a[k],f[k]
    A.append(np.c_[a,f,np.full(len(a),sd),np.full(len(a),s)])
    for m in range(int(np.floor((t[0]-T)/P)),int(np.ceil((t[-1]-T)/P))+1):
        c=T+m*P;x=(a-c)*24;k=abs(x)<12
        if (abs(x)<3).sum()*np.median(np.diff(t))*24<1.5 or (k&(abs(x)>4)).sum()*np.median(np.diff(t))*24<3:
            if t[0]-.1<c<t[-1]+.1:E.append(dict(sector=s,cycle=m,mid=c,depth=np.nan,err=np.nan,n=int((abs(x)<3).sum())))
            continue
        M=np.c_[np.ones(k.sum()),x[k]/12,-box(x[k])];y=f[k];co=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@co;cv=np.linalg.inv(M.T@M)*r.var()
        w=max(1,round(1/24/np.median(np.diff(t))));rb=np.std([r[i:i+w].mean() for i in range(0,len(r)-w+1,w)])/(r.std()/w**.5);E.append(dict(sector=s,cycle=m,mid=c,depth=co[2]*1e3,err=cv[2,2]**.5*max(1,rb)*1e3,n=int((abs(x)<3).sum())))
A=np.concatenate(A);np.save('lc.npy',A);E=pd.DataFrame(E);E.to_csv('dips.csv',index=False);print(E.round(2).to_string());g=E.dropna();w=1/g.err**2;mu=(g.depth*w).sum()/w.sum();print('mean depth',mu,w.sum()**-.5,'chi2',(((g.depth-mu)/g.err)**2).sum(),len(g))
for od in(0,1):
    q=g[g.cycle%2==od];w=1/q.err**2;print('parity',od,(q.depth*w).sum()/w.sum(),w.sum()**-.5)
# companion's own eclipse at any phase
ph=((A[:,0]-T)/P)%1;C=[]
for c in np.arange(.07,.93,.002):
    x=((ph-c+.5)%1-.5)*P*24;k=abs(x)<14;M=np.c_[np.ones(k.sum()),-box(x[k])];W=1/A[k,2];co=np.linalg.lstsq(M*W[:,None],A[k,1]*W,rcond=None)[0];C.append((c,co[1]*1e3,np.linalg.inv((M*W[:,None]).T@(M*W[:,None]))[1,1]**.5*1e3))
C=np.array(C);z=C[:,1]/C[:,2];sc=1.4826*np.median(abs(z-np.median(z)));i=z.argmax();print('second eclipse: scatter of depths ppt',C[:,1].std(),'best',C[i],z[i]/sc,'lowest',z.min()/sc);O['second']=dict(rms=C[:,1].std(),best_phase=C[i,0],best_depth=C[i,1],best_sigma=z[i]/sc,lowest_sigma=z.min()/sc)
# pixel test: brightness drop fitted at the bright star's place, at each neighbour's place, and freely
G0=None;res=[]
for s in S:
    if s==67:continue
    t,F,X,Y,R,i0,G=scene('t',s,343.15036,-68.49275);p=json.loads(str(np.load(f's{s}.npz')['p']));ph=((t-T+P/2)%P-P/2)*24;yy,xx=np.mgrid[:15,:15];bg=np.median(F,(1,2));D=0;W=0;nn=0
    for m in E[(E.sector==s)&(E.err<1.5)].cycle:
        x=(t-T-m*P)*24;i=(abs(x)<2.7)&(bg<np.quantile(bg,.97));o=(abs(x)>4)&(abs(x)<11)&(bg<np.quantile(bg,.97))
        if i.sum()<3 or o.sum()<3:continue
        B=np.stack([np.ones(o.sum()),x[o]/10],1);co=np.linalg.lstsq(B,F[o].reshape(o.sum(),-1),rcond=None)[0];rs=F[o].reshape(o.sum(),-1)-B@co;d=(np.stack([np.ones(i.sum()),x[i]/10],1)@co-F[i].reshape(i.sum(),-1)).mean(0);v=rs.var(0)*(1/i.sum()+1/o.sum());D=D+d;W=W+v;nn+=1
    if np.isscalar(D):continue
    res.append((s,D.reshape(15,15)/nn,W.reshape(15,15)/nn**2,X+p['dx'],Y+p['dy'],p['sg'],p['A'],i0,G))
G=res[0][8];cand=[j for j in range(len(G)) if np.hypot((G['ra'][j]-343.15036)*np.cos(np.radians(-68.49275)),G['dec'][j]+68.49275)*3600<75];tab=[]
i0=res[0][7]
for j in cand:
    ch=0;a=[]
    for s,D,V,X,Y,sg,Aa,_,_ in res:
        yy,xx=np.mgrid[:15,:15];w=np.hypot(xx-X[i0],yy-Y[i0])<4;gy,gx=np.gradient(sum(10**(-.4*(G['g'][k]-G['g'][i0]))*img(X[k],Y[k],sg) for k in range(len(G)) if -3<X[k]<18 and -3<Y[k]<18));M=np.stack([img(X[j],Y[j],sg),np.ones((15,15)),gx,gy],-1)[w];W=1/np.sqrt(V[w]);co=np.linalg.lstsq(M*W[:,None],D[w]*W,rcond=None)[0];ch+=(((D[w]-M@co)*W)**2).sum();a.append(co[0]/Aa)
    tab.append((str(G['source_id'][j]),float(G['g'][j]),float(np.hypot((G['ra'][j]-343.15036)*np.cos(np.radians(-68.49275)),G['dec'][j]+68.49275)*3600),ch,float(np.mean(a))*1e3))
for q in sorted(tab,key=lambda q:q[3]):print(q)
O['pixels']=tab;O['n_pixels']=int(sum((np.hypot(np.mgrid[:15,:15][1]-r[3][i0],np.mgrid[:15,:15][0]-r[4][i0])<4).sum() for r in res));print(O['n_pixels']);json.dump(O,open('dips.json','w'),indent=1,default=float)
k=(C[:,0]>.50)&(C[:,0]<.645);print('depth in the predicted window ppt: max',C[k,1].max(),'at',C[k][C[k,1].argmax(),0],'mean',C[k,1].mean());O['window_max']=C[k,1].max();O['scan_rms']=C[:,1].std();json.dump(O,open('dips.json','w'),indent=1,default=float)
