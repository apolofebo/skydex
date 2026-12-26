"""Both eclipses fitted together in ZTF g, r, i, Gaia G, BP, RP and TESS: star sizes relative to the orbit, tilt, shape, each star's share of the light."""
import numpy as np,pandas as pd,json
from scipy.optimize import least_squares
P0,TT,N0=19.34890,2458740.881,50;REF=TT+N0*P0
mu,wg=np.polynomial.legendre.leggauss(40);rr=(mu+1)/2;wg=wg/2
def loss(z,k,u1,u2):
    z=np.abs(z)[:,None];r=rr[None];c=(r*r+z*z-k*k)/(2*r*np.maximum(z,1e-9));a=np.where(z>=r+k,0,np.where(k>=z+r,np.pi,np.where((r>=z+k)|(z<1e-9),0,np.arccos(np.clip(c,-1,1)))));m=np.sqrt(1-r*r);I=1-u1*(1-m)-u2*(1-m)**2
    return (a*2*r*I*wg).sum(1)/(np.pi*(1-u1/3-u2/6))
def sep(t,P,h,k,inc,tc):   # tc: star 1 (hotter) eclipsed
    e=np.hypot(h,k);w=np.arctan2(k,h);C=lambda f:(lambda Q:Q-e*np.sin(Q))(2*np.arctan2((1-e)**.5*np.sin(f/2),(1+e)**.5*np.cos(f/2)))
    M=2*np.pi*(t-tc)/P+C(np.pi/2-w);M=(M+np.pi)%(2*np.pi)-np.pi;Q=M+e*np.sin(M)
    for _ in range(8):Q=Q-(Q-e*np.sin(Q)-M)/(1-e*np.cos(Q))
    f=2*np.arctan2((1+e)**.5*np.sin(Q/2),(1-e)**.5*np.cos(Q/2));return (1-e*np.cos(Q))*np.sqrt(1-np.sin(inc)**2*np.sin(w+f)**2),np.sin(w+f)>0
B=['zg','zr','zi','g','bp','rp','ts'];U1=dict(zg=.65,zr=.5,zi=.4,g=.5,bp=.6,rp=.4,ts=.4);U2=dict(zg=.8,zr=.65,zi=.5,g=.6,bp=.75,rp=.5,ts=.5);SEC=[17,18,24,58,85]
def ph_(t):return ((t-TT)/P0+.25)%1-.25
def load():
    z=pd.read_csv('a_ztf.csv');z=z[z.catflags==0].copy();z['f']=10**(-.4*(z.mag-z.groupby('oid').mag.transform('median')));z['s']=z.magerr*z.f*.921;D={}
    ph=ph_(z.hjd);out=(abs(ph)>.04)&(abs(ph-.5)>.05);z['f']/=z.oid.map(z[out].groupby('oid').f.median())
    for b in B[:3]:q=z[z.filtercode==b];D[b]=[q.hjd.values-REF,q.f.values,q.s.values]
    g=pd.read_csv('a_gaia.csv')
    for b in B[3:6]:
        q=g[np.isfinite(g[b+'_flux'])&(g[b+'_flux']>0)];t=q.g_obs_time.values+2455197.5;ph=ph_(t);o=(abs(ph)>.04)&(abs(ph-.5)>.05);m=np.median(q[b+'_flux'].values[o]);D[b]=[t-REF,q[b+'_flux'].values/m,q[b+'_flux_error'].values/m]
    for b in B[:6]:
        t,f,s=D[b];ph=ph_(t+REF);o=(abs(ph)>.04)&(abs(ph-.5)>.05);sc=1.4826*np.median(abs(f[o]-1));j=np.sqrt(max(sc**2-np.median(s[o])**2,1e-6));ok=(abs(f-1)<.8)&((abs(ph)<.09)|(abs(ph-.5)<.09));D[b]=[t[ok],f[ok],np.hypot(s,j)[ok]]
    d=pd.read_csv('tess.csv');D['ts']=[];
    for (c,h),q in d.groupby(['cycle','second']):
        w=abs(q.btjd-(TT-2457000+(c+.5116*h)*P0))<1.5;q=q[w];D['ts'].append([q.btjd.values+2457000-REF,q.change.values,q.noise.values*1.6,SEC.index(int(q.sector.iloc[0]))])   # 1.6: neighbouring points are correlated
    return D
N=['dP_1e3','dT','s','k','cosi','h','kk']+['L_'+b for b in B]+['n_'+b for b in B[:6]]+['amp_%d'%s for s in SEC];ND=len(N)
def curve(p,b,t):
    s,k=p[2],p[3];r1=s/(1+k);r2=s-r1;L=p[7+B.index(b)];z,back=sep(t,P0+p[0]*1e-3,p[5],p[6],np.arccos(p[4]),p[1])
    return np.where(back,L*loss(z/r1,k,U1[b],.15),(1-L)*loss(z/r2,1/k,U2[b],.1))   # k = R2/R1
def resid(p,D):
    o=[(D[b][1]-p[14+i]*(1-curve(p,b,D[b][0])))/D[b][2] for i,b in enumerate(B[:6])]
    for t,y,s,j in D['ts']:
        m=-p[20+j]*curve(p,'ts',t);x=t-t.mean();q=np.polyfit(x,y-m,1);o.append((y-m-np.polyval(q,x))/s)
    return np.concatenate(o)
p0=np.r_[0,0,.13,1.,.03,.018,0.,np.full(7,.65),np.ones(6),np.ones(5)];sc=np.r_[.05,.005,.005,.1,.01,.001,.03,np.full(7,.03),np.full(6,.003),np.full(5,.03)]
lo=np.r_[-3,-.3,.05,.3,0,-.1,-.4,np.zeros(7),np.full(6,.9),np.full(5,.5)];hi=np.r_[3,.3,.3,3.5,.2,.1,.4,np.ones(7),np.full(6,1.1),np.full(5,1.5)]
prior=lambda p:(p[20:]-1)/.1
def fit(D,ks=(.6,.8,1.,1.3,1.7),extra=None,verbose=False):
    best=None
    for k in ks:
        for ci in(.01,.04):
            q=p0.copy();q[3]=k;q[4]=ci;q[7:14]=.65 if k<1.2 else .5
            r=least_squares(lambda y:np.r_[resid(q+y*sc,D),prior(q+y*sc)],np.zeros(ND),loss='soft_l1',f_scale=2.,bounds=((lo-q)/sc,(hi-q)/sc));x=q+r.x*sc
            if verbose:print(k,ci,round(2*r.cost,1),x[:14].round(4))
            if best is None or r.cost<best[0]:best=(r.cost,x)
    return best
if __name__=='__main__':
    D=load();n=sum(len(D[b][0]) for b in B[:6])+sum(len(x[0]) for x in D['ts']);c,p=fit(D,verbose=True);print('cost',2*c,'n',n);print(dict(zip(N,p.round(4))))
    r=resid(p,D);i=0
    for l,m in[(b,len(D[b][0])) for b in B[:6]]+[('ts%d'%SEC[x[3]],len(x[0])) for x in D['ts']]:print(l,'chi',np.sqrt((r[i:i+m]**2).mean()).round(2),end=' ');i+=m
    json.dump(dict(names=N,best=p.tolist(),misfit=2*c,n=n),open('orbit.json','w'),indent=1)
