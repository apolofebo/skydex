"""Does the entry's rule hold in real life? For stars with a known full orbit, hide part of it and ask how much worse the true mass fits than the best fit (the entry allows 9 or 16)."""
import numpy as np,pandas as pd,json,os,bayes as B
from red import read
from scipy.optimize import least_squares
from multiprocessing import Pool
o=pd.read_csv('orb_used.csv',dtype={'source_id':str}).set_index('source_id')
def res(s,p):   # p: lnP,e,tp,plx,A,B,F,G
    P=np.exp(p[0]);e=p[1];E=B.kep(2*np.pi*(s.t-p[2])/P,e);X,Y=(np.cos(E)-e)*s.w,np.sqrt(1-e*e)*np.sin(E)*s.w;return s.y-s.pr(p[3]*s.pf+p[4]*X*s.C+p[5]*X*s.S+p[6]*Y*s.C+p[7]*Y*s.S)
def lk(p):a,_=B.geo(p[4:]);return 3*np.log(a/max(p[3],1e-3))-2*p[0]
def loc(s,p,k=None):
    lo=np.r_[np.log(.4),0,-300,.005,[-900]*4];hi=np.r_[np.log(150),.97,300,80,[900]*4];f=(lambda q:res(s,q)) if k is None else (lambda q:np.r_[res(s,q),(lk(q)-k)*300]);r=least_squares(f,np.clip(p,lo+1e-6,hi-1e-6),bounds=(lo,hi),x_scale='jac',max_nfev=300);return float((res(s,r.x)**2).sum()),r.x
def best(s,rng,n=16000,m=10):
    U=np.c_[rng.uniform(np.log(.5),np.log(60),n),rng.uniform(0,.93,n),rng.random(n)];P=np.exp(U[:,0]);tp=(U[:,2]-.5)*P;Z=[s.solve(P[i:i+4000],U[i:i+4000,1],tp[i:i+4000]) for i in range(0,n,4000)];c=np.concatenate([z[0] for z in Z]);x=np.concatenate([z[1]/z[3] for z in Z]);i=c.argsort()[np.r_[0:m//2,np.linspace(m,400,m-m//2).astype(int)]];L=[loc(s,np.r_[U[j,0],U[j,1],tp[j],max(x[j,0],.01),x[j,1:]]) for j in i];return min(L,key=lambda a:a[0])
def one(i):
    try:
        r=o.loc[i];d=read(f'ast/{i}.csv');d[:,3]-=r.tentative_parallax_bias*d[:,2];rng=np.random.default_rng(int(i)%2**31);F=B.Star(d);c,x=best(F,rng,24000,14);red=c/(len(d)-12)
        if red>1.6 or not .8<np.exp(x[0])/(r.period/365.25)<1.25:return []
        d[:,4]*=max(1,red)**.5;P=np.exp(x[0]);k=lk(x);out=[]
        for f in(.3,.4,.5,.6,.7,.8,.9):
            for _ in range(2):
                L=f*P;t0=rng.uniform(d[0,0],d[-1,0]-L);z=d[(d[:,0]>=t0)&(d[:,0]<=t0+L)]
                if len(z)<18:continue
                s=B.Star(z);
                if s.chi5-len(z)<150:continue
                b,xb=best(s,rng);t,xt=loc(s,x,k);
                if t<b:b2,xb2=loc(s,xt);b,xb=min((b2,xb2),(t,xt),key=lambda a:a[0])
                t2,_=loc(s,xb,k);t=min(t,t2);out.append((i,f,float(P),len(z),s.chi5,b,t-b,float(np.exp(k)),float(np.exp(lk(xb)))))
        return out
    except Exception as e:return [(i,'fail',repr(e)[:90])]
if __name__=='__main__':
    I=[i for i in o.index if os.path.exists(f'ast/{i}.csv')];h=[]
    with Pool(8) as p:
        for r in p.imap_unordered(one,I):h+=r;json.dump(h,open('limit.json','w'))
    g=[x for x in h if x[1]!='fail'];print(len(I),'stars',len({x[0] for x in g}),'used',len(g),'cuts',len(h)-len(g),'failed',[x for x in h if x[1]=='fail'][:1]);D=np.array([x[6] for x in g]);hv=np.array([x[8]>x[7] for x in g]);F=np.array([x[1] for x in g]);S=np.array([x[4] for x in g])
    for a,b in((.25,.55),(.55,.95),(0,1)):q=(F>a)&(F<b);print(a,b,q.sum(),'share of true masses worse by >4: %.3f >9: %.3f >16: %.3f; max %.1f'%((D[q]>4).mean(),(D[q]>9).mean(),(D[q]>16).mean(),D[q].max()),'| best fit too heavy',hv[q].mean().round(2),'and true mass excluded at 9',int((hv&(D>9)&q).sum()),'at 16',int((hv&(D>16)&q).sum()))
    q=S>1000;print('strong signals',q.sum(),(D[q]>9).mean(),(D[q]>16).mean())
