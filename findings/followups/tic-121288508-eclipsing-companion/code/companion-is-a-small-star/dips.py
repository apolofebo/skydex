"""TESS: every dip, first against second set at twice the period, and the search for any other dip."""
import numpy as np,json,pandas as pd
from tesspix import detrend
P,T=3.0270769,3581.9188;S=[7,34,61,88,99];E=[];A=[];O={}
box=lambda x:np.clip((1.135-abs(x))/.95,0,1)   # near-triangular dip, hours, 2.27 h long
for ap in('ap1.0','ap1.6','psf'):
    E=[];A=[]
    for s in S:
        z=np.load(f's{s}.npz');t=z['t'];ph=((t-T+P/2)%P-P/2)*24
        a,f,sd=detrend(t,z[ap],z['bg'],abs(ph)<1.6,win=1.0,clip=1e3);k=(abs(f-1)<4*sd)|(abs(((a-T+P/2)%P-P/2)*24)<1.4)&(abs(f-1)<8*sd);a,f=a[k],f[k];A.append(np.c_[a,f,np.full(len(a),sd),np.full(len(a),s)])
        for m in range(int(np.floor((t[0]-T)/P)),int(np.ceil((t[-1]-T)/P))+1):
            c=T+m*P;x=(a-c)*24;k=abs(x)<8;dt=np.median(np.diff(t))*24
            if (abs(x)<1).sum()*dt<1.3 or (k&(x>1.5)).sum()*dt<2 or (k&(x<-1.5)).sum()*dt<2:continue
            M=np.c_[np.ones(k.sum()),x[k]/8,-box(x[k])];y=f[k];co=np.linalg.lstsq(M,y,rcond=None)[0];r=y-M@co;cv=np.linalg.inv(M.T@M)*r.var();E.append((s,m,co[2]*1e3,cv[2,2]**.5*1e3))
    A=np.concatenate(A);E=pd.DataFrame(E,columns=['sector','cycle','depth','err']);w=1/E.err**2;mu=(E.depth*w).sum()/w.sum();c2=(((E.depth-mu)/E.err)**2).sum();sc=max(1,(c2/(len(E)-1))**.5);r={}
    for od in(0,1):q=E[E.cycle%2==od];w=1/q.err**2;r[od]=((q.depth*w).sum()/w.sum(),w.sum()**-.5*sc,len(q))
    print(ap,'mean',round(mu,2),'chi2',round(c2,1),len(E),'even/odd',np.round(r[0],2),np.round(r[1],2),'diff sigma',(r[0][0]-r[1][0])/np.hypot(r[0][1],r[1][1]));O[ap]=dict(mean=mu,chi2=c2,n=len(E),even=r[0],odd=r[1])
    for s in S:q=E[E.sector==s];w=1/q.err**2;print('  s',s,len(q),round((q.depth*w).sum()/w.sum(),2),round(w.sum()**-.5,2))
    if ap=='ap1.6':
        E.to_csv('dips.csv',index=False);np.savetxt('lc.csv',A,'%.6f',',',header='btjd,flux,scatter,sector',comments='')
        # timing of each set
        for od in(0,1):
            ph=((A[:,0]-T-od*P+P)%(2*P)-P)*24;k=abs(ph)<8;g=np.arange(-.5,.5,.01);c=[]
            for d in g:M=np.c_[np.ones(k.sum()),-box(ph[k]-d)]/A[k,2][:,None];y=A[k,1]/A[k,2];co=np.linalg.lstsq(M,y,rcond=None)[0];c.append(((y-M@co)**2).sum())
            c=np.array(c);i=c.argmin();ok=g[c<c.min()+1];print('set',od,'time offset min',g[i]*60,'+-',(ok[-1]-ok[0])*30);O[f'time{od}']=(g[i]*60,(ok[-1]-ok[0])*30)
        C=[];ph=((A[:,0]-T)/P)%1
        for c in np.arange(.04,.96,.0025):x=((ph-c+.5)%1-.5)*P*24;k=abs(x)<8;W=1/A[k,2];M=np.c_[np.ones(k.sum()),-box(x[k])]*W[:,None];co=np.linalg.lstsq(M,A[k,1]*W,rcond=None)[0];C.append((c,co[1]*1e3))
        C=np.array(C);j=abs(C[:,0]-.5).argmin();print('scan rms',C[:,1].std(),'at .5',C[j],'max',C[C[:,1].argmax()]);O['half']=C[j,1];O['scan_rms']=C[:,1].std();O['max']=C[C[:,1].argmax()].tolist()
json.dump(O,open('dips.json','w'),indent=1,default=float)
