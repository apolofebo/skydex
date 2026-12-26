"""Stress tests of the Pan-STARRS result. Run after audit.py"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from audit import *
R={}
c=Table.read('ps1_detection.csv',format='ascii.csv');s=np.hypot((c['ra']-97.298377)*c0,c['dec']+28.09939)*3600
for o_ in sorted(set(c['objID'])):
    k=c['objID']==o_;print('object',o_,'n',k.sum(),'sep %.2f'%np.median(s[k]),{f:round(float(np.median(-2.5*np.log10(np.array(c['psfFlux'])[k&(c['filterID']==i)&(c['psfFlux']>0)]))+8.9),2) for i,f in enumerate('grizy',1) if (k&(c['filterID']==i)&(c['psfFlux']>0)).any()},'dup times',len(set(np.round(np.array(c['obsTime'][k]),4))))
def table(i,flux='psfFlux',qf=.95):
    a=[(np.array(X['objID']) if X is D else np.zeros(len(X),int),np.array(X['obsTime'],float),np.array(X[flux],float),np.array(X['psfQfPerfect'],float),np.array(X['filterID'])) for X in (D,Q)]
    o,t,fx,q,fi=[np.concatenate(z) for z in zip(*a)];k=(fi==i)&(q>qf)&(fx>0);return calib(o[k],t[k],-2.5*np.log10(fx[k]),0)
for i,f in ((1,'g'),(2,'r')):
    for flux in ('psfFlux','apFlux'):
        T,C,tg,ids=table(i,flux);y,vc=visits(T,C);_,v=visits(T,tg);v=v[0]
        lev=np.array([np.nanmedian(-2.5*np.log10(np.array(D['psfFlux'])[(D['objID']==j)&(D['filterID']==i)&(D['psfFlux']>0)])) for j in ids])+8.9;fa=lev>16.8
        per=[(p,round(half(y,v,p),1)) for p in np.arange(1.718,1.7781,.01).round(3)];jk=[round(half(np.delete(y,j),np.delete(v,j)),1) for j in range(len(y))]
        cf=np.array([half(y,x) for x in vc]);inj=np.array([half(y,x-1.0857*.034*np.cos(2*np.pi*(y-T0)/P)) for x in vc]) if f=='g' else None
        dc=[half(y,v)];R[f+'_'+flux]=dict(half=half(y,v),control_sd=np.nanstd(cf),faint_n=int(fa.sum()),faint_sd=np.nanstd(cf[fa]),periods=per,leave_one_out=jk,injected=None if inj is None else dict(median=np.nanmedian(inj),min=np.nanmin(inj),n=len(inj)))
        print(f,flux,R[f+'_'+flux])
        # best clock-free fit: what phase shift is preferred and how good is no wave
        if f=='g' and flux=='psfFlux':
            sd=np.nanstd(vc-np.nanmean(vc,1)[:,None],0)*(len(y)/(len(y)-1))**.5;sd=np.sqrt(sd**2+.007**2);x=np.cos(2*np.pi*(y-T0)/P)
            def chi(m,free=True):
                z=v-m;w=sd**-2;z=z-(w*z).sum()/w.sum();return (w*z*z).sum()
            R['g_chi2']=dict(constant=chi(0),predicted=chi(-1.0857*.034*x),dof=len(y)-1,visit_err=sd.tolist());print('  chi2 constant %.1f, published wave %.1f (dof %d), visit errors'%(chi(0),chi(-1.0857*.034*x),len(y)-1),sd.round(3))
json.dump(R,open('robust.json','w'),indent=1,default=float)
