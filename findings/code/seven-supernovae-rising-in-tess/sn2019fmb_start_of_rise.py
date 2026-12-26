"""SN 2019fmb: when the rise steepens, with eight shapes, with and without the days of stray light, and with the level of the first half of the sector used, free or left out.
Input: s15_sn_variants.npz (light curve) and s15_controls.npz, s15_controls.json (101 comparison places), both made with sn2019fmb_tess_photometry.py"""
import numpy as np,json,sys
from scipy.optimize import least_squares
from scipy.stats import chi2 as X2
Z=np.load('s15_controls.npz'); V=np.load('s15_sn_variants.npz'); O={o['name']:o for o in json.load(open('s15_controls.json'))}
ZP=20.514
def binit(t,f):
    e=np.arange(1711.,1738.,.5); k=np.digitize(t,e)-1; out=np.full(len(e),np.nan); tt=out.copy(); se=out.copy(); n=np.zeros(len(e),int)
    for i in range(len(e)):
        m=k==i
        if m.sum()>=5: out[i]=np.median(f[m]); tt[i]=t[m].mean(); se[i]=1.2533*np.std(f[m])/np.sqrt(m.sum()); n[i]=m.sum()
    return tt,out,se,n
t0a,y,se,n=binit(V['t'],V['p4']); _,sky,_,_=binit(V['t'],V['sky']); ok=np.isfinite(y)
C=[]
for k in Z.files:
    o=O[k]
    if o['kind'] not in('galaxy','blank') or k in('blank_cE_10',) or k.startswith('gal006') : continue
    L=Z[k]; f=binit(L[:,0],L[:,1])[1]
    if o['kind']=='galaxy': f=np.where(t0a>1724.5,f+(np.nanmedian(f[(t0a>1724.5)&(t0a<1734)]))*(min(65/max(o['src'],1),2.)-1),f)
    C.append(f)
C=np.array(C)[:,ok]; T=t0a[ok]; Y=y[ok]; SK=sky[ok]; SE=se[ok]; orb=(T>1724.5).astype(int)
print('controls',C.shape); med=np.median(C,0); sc=1.4826*np.median(np.abs(C-med),0); print('robust scatter of controls per bin:',' '.join('%.1f:%.1f'%z for z in zip(T,sc)))
C=np.clip(C-med,-4*sc,4*sc); U,S_,Vt=np.linalg.svd(C/np.sqrt(len(C)),full_matrices=False); K=5; Cov=(Vt[:K].T*S_[:K]**2)@Vt[:K]; res=C-(C@Vt[:K].T)@Vt[:K]; Cov+=np.diag(np.var(res,0)+SE**2+.15**2)
print('median of controls max |.|',np.abs(med).max())
def models(n=None):
    pl=lambda p,t:p[0]*np.clip((t-p[1])/10,0,None)**(n if n is not None else p[2]); return pl
def gls(fun,p0,bd,mask,zero,slope=False):
    """zero: used | floated | left out. Linear nuisance: orbit-1 level (always), step (floated), orbit-1 slope before the start (slope)"""
    m=mask.copy(); 
    if zero=='left out': m&=orb==1
    t,yy,cv=T[m],Y[m],Cov[np.ix_(m,m)]; L=np.linalg.inv(np.linalg.cholesky(cv)); B=[np.ones(m.sum())]
    if zero=='floated': B.append((orb[m]==1).astype(float))
    if slope: B.append((t-1715)/10)
    B=np.column_stack(B); LB=L@B; Q,_=np.linalg.qr(LB); pr=lambda v:v-Q@(Q.T@v)
    r=lambda p:pr(L@(yy-fun(p,t))); best=None
    for q in p0:
        o=least_squares(r,q,bounds=bd,x_scale=np.maximum(np.abs(q),.1)); 
        if best is None or o.cost<best.cost: best=o
    lin=np.linalg.lstsq(LB,L@(yy-fun(best.x,t)),rcond=None)[0]; return 2*best.cost,best.x,lin,m.sum()-B.shape[1]-len(best.x)
FAM={}
def pl(n): return (lambda p,t:p[0]*np.clip((t-p[1])/10,0,None)**n)
grid=np.arange(1690,1731,.5)
def run(name,make,free0,bfree,mask,zero,slope=False):
    """profile over the start time"""
    out=[]
    for g in grid:
        f=make(g); c,p,l,d=gls(f,free0,bfree,mask,zero,slope); out.append((g,c,d-1,*p))
    a=[o[1] for o in out]; i=int(np.argmin(a)); return out,i
def show(tag,out,i,cmin=None):
    a=np.array([o[1] for o in out]); d=out[i][2]; inside=grid[a<a[i]+9]; i1=grid[a<a[i]+1]; print('%-44s best start %.1f (1s %.1f..%.1f, 3s %.1f..%.1f) chi2 %.1f / %d p %.3f  %s'%(tag,grid[i],i1[0],i1[-1],inside[0],inside[-1],a[i],d,X2.sf(a[i],d),np.round(out[i][3:],2))); return inside[0],inside[-1],a[i],d
R=[]
noSL=(SK<430)|(T>1737.0); alls=np.ones(len(T),bool); noSL1=~((T>1720)&(T<1723.4))
if __name__=='__main__':
    print('T,Y,sky'); print(' '.join('%.2f:%.1f(%d)'%z for z in zip(T,Y,SK)))
    for mn,mask in [('all days',alls),('without 1720.0-1723.4 and 1734.0-1736.9',noSL&~((T>1720)&(T<1723.4))&~((T>1734)&(T<1736.95)))]:
        for zero in ['used','floated','left out']:
            print('=====',mn,'| zero of orbit 1:',zero,'| bins',(mask&((orb==1)|(zero!='left out'))).sum())
            for nm,make,p0,bd in [('power n=1',lambda g:(lambda p,t:p[0]*np.clip((t-g)/10,0,None)),[[10.]],([0],[500])),('power n=1.5',lambda g:(lambda p,t:p[0]*np.clip((t-g)/10,0,None)**1.5),[[10.]],([0],[500])),('power n=2',lambda g:(lambda p,t:p[0]*np.clip((t-g)/10,0,None)**2),[[10.]],([0],[500])),('power n free',lambda g:(lambda p,t:p[0]*np.clip((t-g)/10,1e-9,None)**p[1]*(t>g)),[[10.,.7],[10,1.5]],([0,.15],[500,5])),
              ('broken power (n1 free, n2 free, break)',lambda g:(lambda p,t:p[0]*np.where(t<g+p[3],np.clip((t-g)/p[3],1e-9,None)**p[1],np.clip((t-g)/p[3],1e-9,None)**p[2])*(t>g)),[[8.,1.5,.5,6.],[12,2,.5,8.],[5,1,.5,4]],([0,.3,.0,1.],[60,6,3,20])),('curved power (Vallely a1,a2)',lambda g:(lambda p,t:p[0]*np.clip((t-g),1e-9,None)**(p[1]*(1-p[2]*np.clip(t-g,0,None)))*(t>g)),[[1.,1.,.01],[2,.7,.005]],([0,.1,0],[60,4,.06]))]:
                out,i=run(nm,make,p0,bd,mask,zero); e,l,c,d=show(nm,out,i); R.append((mn,zero,nm,grid[i],e,l,c,d))
            f=lambda p,t:p[0]*np.exp((t-1725)/p[1]); c,p,lin,d=gls(f,[[5.,5.],[5.,20.]],([0,.5],[1000,300]),mask,zero); print('%-44s e-fold %.1f d  chi2 %.1f / %d p %.4f'%('exponential (no start)',p[1],c,d,X2.sf(c,d))); R.append((mn,zero,'exponential',np.nan,np.nan,np.nan,c,d))
            f=lambda p,t:p[0]*(1-np.exp(-np.clip(t-p[1],0,None)/p[2])); c,p,lin,d=gls(f,[[20.,1722.,8.],[20,1718.,10]],([0,1690,.5],[1000,1730,300]),mask,zero); print('%-44s start %.1f tau %.1f chi2 %.1f / %d p %.4f'%('saturating exponential',p[1],p[2],c,d,X2.sf(c,d))); R.append((mn,zero,'saturating exp',p[1],np.nan,np.nan,c,d))
    json.dump(R,open('fits.json','w'),default=float)
