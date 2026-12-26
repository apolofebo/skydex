"""Fit of the TESS eclipses of 2026: size of the stars and tilt of the orbit in each sector."""
import numpy as np,pandas as pd,json,sys
from scipy.optimize import least_squares
from ecl import dim
t=pd.read_csv('../../../../code/ay-muscae-eclipses-are-back/tess_light_curve.csv',comment='#');T1,P=61050.0728,3.205606
def load(s):
    x=t[t.sector==s];m,y=x.mjd_bjdtdb.values,x.dimming_mag.values;o=[]
    for n in range(int((m[0]-T1)/P*2)-1,int((m[-1]-T1)/P*2)+2):
        c=T1+P*n/2-(.0036 if n%2 else 0)   # eclipse 2 at MJD 61051.6721
        g=abs(m-c)<.32;g&=~((m>61072.69)&(m<61072.88)|(m>61092.62)&(m<61093.07)|(m>61093.54)&(m<61093.61))
        i=g&(abs(m-c)<.13)
        if i.sum()<12 or (g&(m<c-.13)).sum()<8 or (g&(m>c+.13)).sum()<8:continue
        o.append((n,m[g],m[g]-c,1-10**(-.4*y[g])))
    return o
D={s:load(s) for s in(99,100)}
def model(p,s,o,st=3):
    rho,k,sb,b99,b100,g99,g100=p[:7];b,g,m0=(b99,g99,61055) if s==99 else (b100,g100,61082)
    out=[]
    for n,m,x,y in o:
        ci=rho-(b+g*(m.mean()-m0)/365.25);ex=np.linspace(-.5,.5,st)*600/86400*(st>1);e=np.mean([dim((x+q)/P+(n%2)/2,ci,rho,k,sb) for q in ex],0);out.append(e)
    return out
def res(p,full=False):
    r=[]
    for s in D:
        for (n,m,x,y),e in zip(D[s],model(p,s,D[s])):
            z=y-e;A=np.vander(x/.32,4);b=np.linalg.lstsq(A,z,rcond=None)[0];r.append(z-A@b)
    return r if full else np.concatenate(r)/sig
if __name__=='__main__':
    print({s:len(D[s]) for s in D},'eclipses');sig=5e-4;out={}
    for u in(.25,):
        for k in(.7,.85,1.,1.15,1.3):
            f=lambda q:res([q[0],k,*q[1:]]);b=None
            for rh in(.25,.32,.4):
                z=least_squares(f,[rh,.8,.03,.032,.01,.01],x_scale=[.05,.1,.01,.01,.01,.01],loss='soft_l1',f_scale=2)
                if b is None or z.cost<b.cost:b=z
            r=np.concatenate(res([b.x[0],k,*b.x[1:]],True));print('k',k,'cost %.1f rms %.5f'%(b.cost,np.std(r)),'rho,sb,overlap99,100,rates/yr',b.x.round(4),'cos i',round(b.x[0]-b.x[3],4),flush=True);out[k]=[b.cost,*b.x]
    json.dump(out,open('lc.json','w'))
