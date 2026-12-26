"""Extra checks on the best fit: misfit by part, mass scale, blind fit with no Gaia orbit at all, timing with and without the third star, plotted curves."""
from nbody import *
import tilt as W
R=json.load(open('solutions.json'));c0,f0,x0=R[0];x0=np.array(x0);O={}
r=res(x0,f0);n=len(te);O['parts']=dict(times=float((r[:n]**2).sum()),tilts=float((r[n:n+15]**2).sum()),other=float((r[n+15:]**2).sum()),n_times=n)
def blind(a):
    P,sh,mu=a;x=x0.copy();x[7]=P;x[11]=TP+sh*P;x[6]=mu
    try:c,y,_=fit(x,f0,False,(),60)
    except Exception:return 1e9,a,x.tolist()
    return c,a,y.tolist()
def mass(M):
    import nbody as N;N.M12=M;f=lambda p:res2(p,M)
    r=least_squares(f,x0,x_scale=XS,bounds=(LO,HI),loss='soft_l1',f_scale=3,max_nfev=40,diff_step=1e-6);return M,2*r.cost,r.x[6],float(mutual(r.x))
def res2(p,M):
    o,inc=model(p,f0,M=M);x=np.minimum(inc,180-inc);return np.r_[(o-te)/ee,LT@(x-ti),(p[3]+.1024)/.008,[(p[i]-a)/b for i,a,b in GP]]
if __name__=='__main__':
    J_=[(P,s,mu) for P in(240,280,310,340,370,410,460) for s in(0,.17,.33,.5,.67,.83) for mu in(.16,)]
    with Pool(14) as q:B=sorted(q.map(blind,J_,chunksize=1));O['mass']=q.map(mass,[3.,4.,6.,7.])
    O['blind']=[dict(misfit=c,start=a,P3=y[7],e3=y[8],mu=y[6],i3=y[9],clock=((y[11]-TP)/y[7]+.5)%1-.5,mutual=float(mutual(np.array(y)))) for c,a,y in B[:12]]
    # curves: tilt against time 2014-2036, every 20 days
    tq=np.arange(1100,6100,20.);_,inc=model(x0,f0,ts=tq);O['curve']=[[round(float(W.year(t)),2),round(float(min(i,180-i)),3)] for t,i in zip(tq,inc)]
    M=x0[6]*M12;a3=((M12+M)*(x0[7]/365.25)**2)**(1/3);O['photocentre_mas']=a3*M/(M12+M)*.5516
    # timing of sector 75 against a steady clock
    A=np.c_[ev.cycle.values,se==0,se==1].astype(float);w=1/ee;co=np.linalg.lstsq(A*w[:,None],te*w,rcond=None)[0];o,_=model(x0,f0)
    O['oc']=[(int(s),int(h),float(np.average((te-A@co)[k],weights=w[k]**2)*1440),float(np.average((o-A@co)[k],weights=w[k]**2)*1440),float((w[k]**2).sum()**-.5*1440)) for s in np.unique(ev.sector) for h in(0,1) for k in[(ev.sector.values==s)&(se==h)] if k.any()]
    json.dump(O,open('checks.json','w'),indent=1)
    for k in('parts','mass','photocentre_mas'):print(k,O[k])
    for b in O['blind']:print({k:(round(v,3) if isinstance(v,float) else v) for k,v in b.items()})
    for o in O['oc']:print(np.round(o,2))
    print(O['curve'][::25])
