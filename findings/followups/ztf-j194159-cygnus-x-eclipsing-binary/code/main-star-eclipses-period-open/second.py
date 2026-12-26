"""A faint dip half-way between the main ones? Depth of a dip with the shape of the main one placed at every phase of the 1.035-day cycle."""
import numpy as np,json
from period import d
E=json.load(open('period.json'));T0,P=E['eph'];P/=2;w=E['par']['wA']*2;n=E['par']['shape'];prof=lambda x:np.exp(-(abs(x)/w)**n);O={}
def scan(t,y,e,g,name):
    ph=((t-T0)/P)%1;out=[]
    base=[(g==u).astype(float) for u in np.unique(g)]
    for c in np.arange(0,1,.01):
        cols=base+[-prof((ph+.5)%1-.5)]+[np.cos(2*np.pi*ph),np.sin(2*np.pi*ph)]+([-prof((ph-c+.5)%1-.5)] if min(c,1-c)>.12 else [])
        M=np.stack(cols,1);W=1/e
        for _ in range(4):co=np.linalg.lstsq(M*W[:,None],y*W,rcond=None)[0];r=(y-M@co)/e;W=1/e/np.sqrt(1+(r/2.5)**2)
        C=np.linalg.inv((M*W[:,None]).T@(M*W[:,None]))*max(1,np.median(abs(r))**2*2.198)
        if min(c,1-c)>.12:out.append((c,co[-1],C[-1,-1]**.5,co[len(base)]))
    a=np.array(out);z=a[:,1]/a[:,2];i=np.argmin(abs(a[:,0]-.5));far=abs(a[:,0]-.5)>.1;print(name,'main dip %.4f'%a[i,3],'dip at .5: %.4f+-%.4f (%.1f sigma)'%(a[i,1],a[i,2],z[i]),'elsewhere rms %.4f'%a[far,1].std(),'max sigma elsewhere %.1f'%z[far].max(),'best phase %.2f %.1f'%(a[z.argmax(),0],z.max()));O[name]=dict(main=a[i,3],dip=a[i,1],err=a[i,2],rms=a[far,1].std(),max_else=z[far].max());return a
if __name__=='__main__':
    for b in('r','g','rg'):
        q=d[d.band.isin(list(b))];e=np.hypot(q.rerr,q.band.map(dict(r=.018,g=.022)));scan(q.t.values,q.rel.values,e.values,q.band.values,'ZTF '+b)
    import oddeven as o
    k=np.ones(len(o.t),bool);scan(o.t,o.y,o.e,o.S,'TESS')
    json.dump(O,open('second.json','w'),indent=1,default=float)
