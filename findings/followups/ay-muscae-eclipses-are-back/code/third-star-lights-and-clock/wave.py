"""Wave of the pair (once and twice per orbit) in every TESS sector, eclipses left out; the same at wrong periods as control."""
import numpy as np,pandas as pd,json
t=pd.read_csv('../../../../code/ay-muscae-eclipses-are-back/tess_light_curve.csv',comment='#');T1,P=61050.0728,3.205606
def fit(s,p,deg=None,cut=.045):
    x=t[t.sector==s];m,y=x.mjd_bjdtdb.values,x.dimming_mag.values;ph=(m-T1)/P;h=abs((ph*2+.5)%1-.5)/2;g=h>cut;m,y=m[g],y[g]
    A=[];gap=np.where(np.diff(m)>1)[0];ed=np.r_[m[0]-1,(m[gap]+m[gap+1])/2,m[-1]+1]
    for a,b in zip(ed[:-1],ed[1:]):
        q=(m>a)&(m<b)
        if q.sum()<60:continue
        z=np.zeros(len(m));zz=(m-m[q].mean())/max(np.ptp(m[q])/2,.1);n=max(2,int(np.ptp(m[q])/(3 if deg is None else deg)));
        for k in range(n+1):A.append(np.where(q,np.polynomial.legendre.Legendre.basis(k)(np.clip(zz,-1,1)),0))
    w=2*np.pi*(m-T1)/p;B=np.array(A+[np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w)]).T;ok=B[:,:-4].any(1);
    for _ in range(6):
        b=np.linalg.lstsq(B[ok],y[ok],rcond=None)[0];r=y-B@b;sd=1.4826*np.median(abs(r[ok]));ok&=abs(r)<4*sd
    return b[-4:]*1e3,sd*1e3,ok.sum()
if __name__=='__main__':
    o={}
    for s in sorted(t.sector.unique()):
        c=[fit(s,P,d) for d in(None,5,2.5)];ctl=np.array([fit(s,p)[0] for p in np.r_[np.linspace(2.3,2.9,13),np.linspace(3.6,4.4,13)]]);print(s,'cos1,sin1,cos2,sin2 (mmag dimming)',*[x[0].round(2) for x in c],'noise %.2f n %d'%c[0][1:],'control rms',np.sqrt((ctl**2).mean(0)).round(2));o[int(s)]=[list(c[0][0]),list(np.sqrt((ctl**2).mean(0)))]
    json.dump(o,open('wave.json','w'))
