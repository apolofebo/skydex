"""Date of first light of AT 2026vfv with seven shapes of the rise, three end dates and two methods, and without a model.
Input: out/lc_vfv_106.csv (sectors106_107_tess_photometry.py)"""
import numpy as np; from scipy.optimize import least_squares
L=lambda nm,s:np.genfromtxt(f'out/lc_{nm}_{s}.csv',delimiter=',',names=True)
S={'pow n free':(lambda t,p:p[2]*np.clip(t-p[0],0,None)**p[3],[(1,),(2,),(.5,)]),'pow n=1':(lambda t,p:p[2]*np.clip(t-p[0],0,None),None),'pow n=2':(lambda t,p:p[2]*np.clip(t-p[0],0,None)**2,None),'pow n=0.5':(lambda t,p:p[2]*np.clip(t-p[0],0,None)**.5,None),
'1-exp':(lambda t,p:p[2]*(1-np.exp(-np.clip(t-p[0],0,None)/p[3])),[(.7,),(.3,)]),'broken line':(lambda t,p:p[2]*np.clip(t-p[0],0,None)+p[3]*np.clip(t-p[0]-abs(p[4]),0,None),[(3.,.4),(-2.,.6)]),'exponential':(lambda t,p:p[2]*np.exp((t-p[0])/p[3]),[(.4,)])}
def run(nm,q,ends,t00,disc):
    d=L(nm,106); print('=====',nm,'discovery BTJD',disc)
    for col in 'AC':
        for end in ends:
            m=(d['btjd']>q[0])&(d['btjd']<end)&(d['bg']<np.percentile(d['bg'],70)+20); t,f=d['btjd'][m],d[col][m]; qm=t<q[1]; sg=f[qm].std(ddof=1); w=np.full(len(t),sg)
            for nme,(fn,ex) in S.items():
                b=None
                for e in (ex or [()]):
                    for t0 in t00:
                        p0=[t0,np.median(f[qm]),3. if nme!='exponential' else .5]+list(e)
                        lo=[q[0]+1,-3,-50]+([.2] if nme in('pow n free',) else [.03] if nme in ('1-exp','exponential') else [-50,.02] if nme=='broken line' else []); hi=[end,3,80]+([6] if nme=='pow n free' else [5] if nme in('1-exp','exponential') else [80,1.5] if nme=='broken line' else [])
                        try: r=least_squares(lambda p:(fn(t,p)+p[1]-f)/w,np.clip(p0,np.array(lo)+1e-3,np.array(hi)-1e-3),bounds=(lo,hi))
                        except Exception as x: continue
                        if b is None or r.cost<b.cost: b=r
                # block bootstrap of the residuals (3 h)
                rng=np.random.default_rng(0); T=[]; res=(f-fn(t,b.x)-b.x[1])
                for _ in range(80):
                    k=np.concatenate([np.arange(j,j+6) for j in rng.integers(0,len(t)-6,len(t)//6+1)])[:len(t)]
                    try: T.append(least_squares(lambda p:(fn(t,p)+p[1]-(fn(t,b.x)+b.x[1]+res[k]))/w,b.x,bounds=(lo,hi)).x[0])
                    except Exception: pass
                T=np.array(T); x=b.x; ex3=''
                if nme=='exponential': ex3=' 3-sigma(30 min) level reached %.2f'%(x[0]+x[3]*np.log(3*sg/x[2])); 
                print('%s to %.1f %-12s chi2/n %.2f  t0 %.2f (%.2f..%.2f) lead %.2f  extra %s%s'%(col,end,nme,2*b.cost/len(t),x[0],*np.percentile(T,[16,84]),disc-x[0],np.round(x[2:],2),ex3))
    # model-free: 2-h running mean above 3 and 5 sigma of quiet 2-h means
    for col in 'ABC':
        m=(d['btjd']>q[0])&(d['btjd']<q[2]); t,f=d['btjd'][m],d[col][m]-np.median(d[col][(d['btjd']>q[0])&(d['btjd']<q[1])]); k=4; M=np.convolve(f,np.ones(k)/k,'valid'); Tm=np.convolve(t,np.ones(k)/k,'valid'); qq=Tm<q[1]; s=M[qq].std(); o=[]
        for lv in (3,5,10):
            i=next((i for i in range(len(M)-2) if (M[i:i+3]>lv*s).all() and Tm[i]>q[1]-.3),None); o.append('%d sig %.3f (%.2f e/s)'%(lv,Tm[i],lv*s) if i is not None else '-')
        print(col,'2-h mean, quiet scatter %.2f:'%s,'; '.join(o))
run('vfv',(4236.2,4240.,4244),(4241.7,4242.1,4242.5),(4240.2,4240.7,4241.),4241.3256)
