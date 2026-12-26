"""Repeated nonlinear fits after perturbing astrometry by measured injection errors."""
import numpy as np
import pandas as pd
from evaluate import table,vectors
from dynamics import ROOT,Orbit,MAS,AU,DELAY,EPOCH,EVENT,ROT,SOLAR

def draw_errors(v,n):
    rng=np.random.default_rng(532037)
    inj=table('injections')
    out=[]
    for r in v.itertuples():
        g=inj[(inj.visit==r.visit)&(inj.broad==r.broad)]
        g=g.groupby('angle').median(numeric_only=True)
        errors=g[['E','N']].values-g[['truth_E','truth_N']].values
        out.append(errors[rng.integers(len(errors),size=n)]+rng.normal(0.,3.,(n,2)))
    return np.stack(out,axis=1)

def batch(parameters,dt):
    period,axis,a,c,phase=parameters.T
    U=np.column_stack([np.cos(a),np.sin(a),np.zeros_like(a)])
    V=np.column_stack([-np.sin(a)*c,np.cos(a)*c,np.sqrt(1.-c*c)])
    arg=phase[:,None]+2*np.pi*dt[None,:]/period[:,None]
    cp=axis[:,None,None]*np.cos(arg)[:,:,None]
    sp=axis[:,None,None]*np.sin(arg)[:,:,None]
    xyz=cp*U[:,None,:]+sp*V[:,None,:]
    return xyz,(U,V,cp,sp)

def refit(m,base,errors):
    trials=np.tile(base,(len(errors),1))
    target=m.pos[None,:,:]+errors
    def ang(p):
        return np.einsum('ijk,nik->nij',m.rot,p)*m.scale[None,:,:]
    for _ in range(10):
        pos,(U,V,cp,sp)=batch(trials,m.dt)
        model=ang(pos)
        residual=((target-model)/m.err[None,:,:]).reshape(len(errors),-1)
        deriv=ang(-sp*U[:,None,:]+cp*V[:,None,:])
        dr_angle=ang(np.cross([0.,0.,1.],pos))
        dc=np.column_stack([-U[:,1],U[:,0],-trials[:,3]/V[:,2]])
        jac=np.stack([deriv*(-2*np.pi*m.dt[None,:,None]/trials[:,0,None,None]**2),
                      model/trials[:,1,None,None],dr_angle,ang(sp*dc[:,None,:]),deriv],axis=-1)
        J=(jac/m.err[None,:,:,None]).reshape(len(errors),-1,5)
        update=np.linalg.pinv(J)@residual[:,:,None]
        trials+=update[:,:,0]
    model=ang(batch(trials,m.dt)[0])
    costs=(((model-target)/m.err[None,:,:])**2).sum((1,2))
    return trials,costs

def run(n=2000):
    v=table('visits').query('n20>=16').copy()
    m=Orbit(v)
    noise=draw_errors(v,n)
    trial=np.concatenate([np.zeros((1,len(v),2)),noise],axis=0)
    rows=[];scores=[];params=[]
    base=table('circular').iloc[:4]
    for branch,w in enumerate(vectors(base)):
        fits,score=refit(m,w,trial)
        np.testing.assert_allclose(score[0],base.iloc[branch].score,rtol=1e-6)
        # Verify selected perturbations against an independent scalar optimizer.
        for i in (1,2,17,83):
            other=v.copy()
            other[['E','N']]=m.pos+trial[i]
            f=Orbit(other).fit(w)
            np.testing.assert_allclose(2*f.cost,score[i],atol=.0002)
        f=fits[1:]
        pos=batch(f,np.r_[EVENT-DELAY[7]-EPOCH])[0][:,0]
        dist=np.linalg.norm(pos@ROT[7,:2].T,axis=1)
        sun=np.linalg.norm(pos@SOLAR[7,:2].T,axis=1)
        mass=4*np.pi**2*(f[:,1]*1.e3)**3/6.67430e-11/(f[:,0]*86400)**2/1.e20
        scores.append(score[1:]);params.append(f)
        rows.append([branch,n,*np.percentile(dist,[16,50,84]),(dist<465).mean(),
                     (sun<465).mean(),*np.percentile(mass,[16,50,84]),*np.percentile(f[:,0],[16,50,84])])
    out=pd.DataFrame(rows,columns='branch draws dec16 dec50 dec84 below465 sun_below465 mass16 mass50 mass84 period16 period50 period84'.split())
    winner=np.argmin(np.stack(scores),axis=0)
    out['wins']=[int(np.sum(winner==i)) for i in range(len(base))]
    return out,params

if __name__=='__main__':
    result,_=run()
    print(result.round(5).to_string(index=False))
    result.to_csv(ROOT/'perturbations.csv',index=False,float_format='%.10g')
