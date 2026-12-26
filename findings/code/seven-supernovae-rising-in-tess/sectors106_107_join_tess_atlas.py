"""Joins TESS sectors 106 and 107 (level of sector 107 from ATLAS orange), half-day means, and the times of the peaks and the minimum.
Input: out/lc_NAME_S.csv, out/atlas_NAME_nights.csv"""
import numpy as np; from scipy.optimize import least_squares; from astropy.cosmology import FlatLambdaCDM
L=lambda f:np.genfromtxt(f,delimiter=',',names=True,dtype=None,encoding=None); K={106:1.08,107:.97}
def tess(nm,s,cut):
    d=L(f'out/lc_{nm}_{s}.csv'); t=d['btjd']; g=d['bg']<cut; f=(d['A']+d['C'])/2*K[s]; return t[g],f[g],d['bg'][g],d
for nm in ('vfv','ymf'):
    a=L(f'out/atlas_{nm}_nights.csv'); o=a[(a['filter']=='o')&(a['n']>=2)]; c=a[(a['filter']=='c')&(a['n']>=2)]
    t6,f6,_,_=tess(nm,106,170); t7,f7,_,_=tess(nm,107,170)
    q=(t6>4236.2)&(t6<4240) if nm=='vfv' else (t6>4255)&(t6<4259.3); z6=np.median(f6[q]); f6=f6-z6; sg=1.4826*np.median(abs(f6[q]-np.median(f6[q])))
    # zero of S107 from continuity and from ATLAS o: TESS = k*o, S107 = k*o - z
    B=lambda t,f,x,w=.5:(np.median(f[abs(t-x)<w]),1.25*f[abs(t-x)<w].std()/max(1,(abs(t-x)<w).sum()/4)**.5) if (abs(t-x)<w).sum()>6 else (np.nan,np.nan)
    rows=[]
    for r in o:
        if r['btjd']<4236 or r['btjd']>4291: continue
        for s,(t,f) in ((106,(t6,f6)),(107,(t7,f7))):
            v,e=B(t,f,r['btjd'])
            if np.isfinite(v): rows.append((s,r['btjd'],v,np.hypot(e,.4),r['flux25'],r['err']))
    R=np.array(rows); 
    def res(p): return np.concatenate([(R[:,2]-(p[0]*p[2:]-np.where(R[:,0]==107,p[1],0)))/R[:,3],(R[:,4]-p[2:])/R[:,5]])
    r=least_squares(res,np.r_[.015,1.,R[:,4]]); C=np.linalg.inv(np.dot(r.jac.T,r.jac)); print(nm,'S106 zero %.2f, 30-min noise %.2f; TESS/ATLAS-o k=%.4f+-%.4f, S107 zero to add %.2f+-%.2f, chi2 %.1f for %d points'%(z6,sg,r.x[0],C[0,0]**.5,r.x[1],C[1,1]**.5,2*r.cost,len(R)))
    e6=[B(t6,f6,x,.4)[0] for x in (4260.5,4261.4)]; e7=[B(t7,f7,x,.5)[0] for x in (4265.5,4266.5,4267.5,4268.5)]; print('  S106 end',np.round(e6,2),'S107 start (no zero added)',np.round(e7,2)); z7=max(r.x[1],0)
    t=np.r_[t6,t7]; f=np.r_[f6,f7+z7]; k=np.floor(t*2)/2; 
    with open(f'out/join_{nm}.csv','w') as g:
        print('btjd,flux_eps,err,tmag,sector',file=g)
        for x in np.unique(k):
            m=k==x
            if m.sum()>=8: v=np.median(f[m]); e=np.hypot(1.25*f[m].std()/(m.sum()/2)**.5,.0); print('%.3f,%.3f,%.3f,%s,%d'%(t[m].mean(),v,e,'%.2f'%(20.44-2.5*np.log10(v)) if v>3*e else '',106 if x<4262 else 107),file=g)
    J=np.genfromtxt(f'out/join_{nm}.csv',delimiter=',',names=True); print('  ',' '.join('%.1f:%.1f'%(a_,b_) for a_,b_ in zip(J['btjd'],J['flux_eps'])))
    np.savez(f'out/join_{nm}.npz',t=t,f=f,s=np.where(t<4262,106,107))
    if nm=='vfv':
        def quad(w,lab):
            m=(t>w[0])&(t<w[1]); P=[]; rng=np.random.default_rng(0); tt,ff=t[m],f[m]
            for _ in range(200):
                i=np.concatenate([np.arange(j,min(j+8,len(tt))) for j in rng.integers(0,len(tt)-7,len(tt)//8+1)]); p=np.polyfit(tt[i]-w[0],ff[i],2); x=-p[1]/2/p[0]; P.append((x+w[0],np.polyval(p,x)))
            P=np.array(P); print('  ',lab,'time %.2f (%.2f..%.2f) flux %.2f (%.2f..%.2f) T %.2f'%(np.median(P[:,0]),*np.percentile(P[:,0],[16,84]),np.median(P[:,1]),*np.percentile(P[:,1],[16,84]),20.44-2.5*np.log10(np.median(P[:,1]))))
        quad((4241.5,4244.2),'first peak'); quad((4243.5,4252.3),'minimum'); quad((4255,4275.5),'second peak')
    else:
        m=(t>4264)&(t<4276.3); p=np.polyfit(t[m]-4268,f[m],3); x=np.linspace(4264,4276,400); y=np.polyval(p,x-4268); i=y.argmax(); print('   ymf peak %.2f flux %.2f T %.2f; half flux down at %.2f'%(x[i],y[i],20.44-2.5*np.log10(y[i]),np.interp(-.5*y[i],-y[i:],x[i:])),'at 4275.5 %.2f'%np.interp(4275.5,x,y)); 
        u=(t>4259)&(t<4262); q=np.polyfit(t[u]-4261,f[u],2); xx=np.linspace(4260,4262,200); print('   half flux up at %.2f'%np.interp(.5*y[i],np.polyval(q,xx-4261),xx))
        for fl,A in (('o',o),('c',c)): print('  ',fl,[(round(float(v['btjd']),2),v['mag'],v['mag_err'],float(v['lim3'])) for v in A if 4259<v['btjd']<4300])
