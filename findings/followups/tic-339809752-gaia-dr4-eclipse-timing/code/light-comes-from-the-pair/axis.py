"""All clocks on one time axis: eclipse time offsets against BTJD = T0 + 1.30493999 n, using the ASAS-SN eclipse shape for ASAS-3, ASAS-SN and Gaia; TESS from cutouts with its own template."""
import os,sys
from clock import *
def blocks():
    k=K();x=k.run(1,0)[0];P=P0+x[0]*1e-6;D=x[1]*shp(k.t);q=k.fit(x[0],D)[2];a=np.linspace(0,1,2001);A=2*np.pi*np.outer(a,np.arange(1,H+1));v=np.hstack([np.cos(A),np.sin(A)])@q;c=v.argmax();hv=(v.max()+np.median(v))/2;i=c
    while v[i%2000]>hv:i-=1
    j=c
    while v[j%2000]>hv:j+=1
    tm=(a[i%2000]+(i<0)*-1+a[j%2000]+(j>=2000)*0)/2;tm=((i+j)/2/2000);open('tm.txt','w').write(str(tm));print('shape: main dip %.3f at phase %.4f; second dip near +.5: %.3f'%(v.max()-np.median(v),tm,v[(c+1000)%2000-60:(c+1000)%2000+60].max()-np.median(v) if 60<(c+1000)%2000<1940 else np.nan))
    O=[]
    def add(s,t,m,z,e,w=60):
        if len(t)<12:return
        n=z.max()+1;lin=t.mean()*(P/P0-1)*1440;G=np.arange(lin-w,lin+w,1.);C=[];SS=x[1]*shp(t);SS=SS-SS.mean()
        def f(d):
            a=2*np.pi*np.outer((t-(d+SS)/1440)/P0,np.arange(1,H+1));v=np.hstack([np.cos(a),np.sin(a)])@q;W=1/e**2*np.ones(len(t))
            for _ in range(6):
                c=np.bincount(z,W,n)+1e-12;V=v-(np.bincount(z,W*v,n)/c)[z];y=m-(np.bincount(z,W*m,n)/c)[z];b=np.clip((W*V*y).sum()/(W*V*V).sum(),.5,1.8);r=(y-b*V)/e;W=1/np.maximum(1,abs(r)/2)/e**2
            return np.minimum(r**2,16).sum()
        C=np.array([f(d) for d in G]);j=C.argmin();l=slice(max(0,j-4),j+5);p=np.polyfit(G[l]-G[j],C[l],2);O.append((s,t.mean(),G[j]-p[1]/2/p[0],(max(C.min()/len(t),1)/max(p[0],1e-4))**.5,len(t)))
    b=np.floor(k.t/200)
    for y in np.unique(b):
        i=(b==y)&(k.w>0)
        if i.sum()>100:add('ASAS-SN',k.t[i],k.m[i],pd.factorize(k.z[i])[0],k.s[i])
    d=pd.read_csv('gphot.csv');d=d[d.m.notna()];gt=d.t.values+2455197.5-2457000
    e=np.r_[gt.min()-1,200,600,1000,1400,1e5]
    for a_,b_ in zip(e[:-1],e[1:]):i=(gt>=a_)&(gt<b_);add('Gaia',gt[i],d.m.values[i],np.zeros(i.sum(),int),np.full(i.sum(),.008))
    y=[l.split() for l in open('asas.txt') if l[0]!='#' and l.strip()];y=np.array([(float(a[0])-7000,float(a[2])) for a in y if a[11] in'AB' and float(a[2])<20]);y=y[abs(y[:,1]-np.median(y[:,1]))<.7]
    c=np.linspace(y[:,0].min(),y[:,0].max()+1,4)
    for a_,b_ in zip(c[:-1],c[1:]):i=(y[:,0]>=a_)&(y[:,0]<b_);add('ASAS-3',y[i,0],y[i,1],np.zeros(i.sum(),int),np.full(i.sum(),.07),150)
    T=pd.read_csv('entry/tess_eclipse_times.csv');T=T[T.tic==339809752];T0=(tm*P0)
    g=np.floor(T.time_btjd/13)
    for y in np.unique(g):
        z=T[g==y];oc=((z.time_btjd-T0+P0/2)%P0-P0/2)*1440;w=1/z.error_min**2;O.append(('TESS(entry)',z.time_btjd.mean(),(oc*w).sum()/w.sum(),max(w.sum()**-.5,oc.std()/len(z)**.5),len(z)))
    return pd.DataFrame(O,columns=['src','t','oc','e','n'])
if __name__=='__main__':
    B=blocks();B.to_csv('clock.csv',index=False)
    def fit(k,cols,s=1.):
        t=B.t.values[k];T=(B.src=='TESS(entry)').values[k]*1.;X=np.column_stack([np.ones(len(t)),t/1000]+([T] if T.any() and not T.all() else [])+cols(t));W=1/np.hypot(B.e.values[k],s);y=B.oc.values[k];q=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0];return (((y-X@q)*W)**2).sum(),q,y-X@q,np.linalg.pinv((X*W[:,None]).T@(X*W[:,None]))
    al=np.ones(len(B),bool);C=lambda t:[shp(t)];C2=lambda t:[shp(t),(t/1000-2)**2]
    for nm,k in(('all',al),('no ASAS-3',B.src!='ASAS-3'),('TESS+Gaia',B.src.isin(['TESS(entry)','Gaia'])),('ASAS-SN',B.src=='ASAS-SN')):
        k=np.asarray(k);a,b,c=fit(k,lambda t:[]),fit(k,C),fit(k,C2);print(nm,k.sum(),'steady %.0f curve %.0f size %.1f+-%.1f | +bend %.0f size %.1f bend %.2f+-%.2f'%(a[0],b[0],b[1][-1],b[3][-1,-1]**.5,c[0],c[1][-2],c[1][-1],c[3][-1,-1]**.5))
    r=fit(al,C)[2];print(B.assign(res=r).round(1).to_string())
