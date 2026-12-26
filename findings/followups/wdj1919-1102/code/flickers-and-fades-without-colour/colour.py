"""Colour of the slow changes: green against red (and near-infrared) light in the same weeks, white dwarf and neighbour alike."""
import pandas as pd,numpy as np,json,sys
from scipy.optimize import minimize_scalar
d=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else 'phot.csv');d=d[(d.fwhm<3.4)&(d.field==385)];O={};rng=np.random.default_rng(1)
def binned(n,W):
    o=[]
    for b,q in d.groupby('band'):
        q=q[(q[n]>0)&(q['e'+n]<.4*q[n])];q=q.assign(k=np.floor((q.jd-2458000)/W))
        for k,r in q.groupby('k'):
            if len(r)<3:continue
            f=r[n].values;w=1/r['e'+n].values**2;m=(f*w).sum()/w.sum();m2=np.median(f);sd=max(1.4826*np.median(abs(f-m2)),w.mean()**-.5*.5)/np.sqrt(len(f))*1.2;o.append((b,k,r.jd.mean(),m2/1e-0,sd,len(r)))
    return pd.DataFrame(o,columns='band k jd f e n'.split())
def ratio(x,y,ex,ey):   # slope of y against x with errors in both; x = red flux, y = green flux, both relative to their mean
    def c(s,full=False):
        w=1/(ey**2+s*s*ex**2);a=(w*(y-s*x)).sum()/w.sum();return (w*(y-s*x-a)**2).sum()
    g=np.linspace(-1,4,501);v=np.array([c(s) for s in g]);i=v.argmin();ok=g[v<v[i]+max(1,v[i]/max(1,len(x)-2))];return g[i],(ok.max()-ok.min())/2,v[i]
for W in(30,60,120):
    B=binned('wd',W);C=binned('nb',W)
    for a,b in(('r','g'),('r','i')):
        for nm,T in(('wd',B),('nb',C)):
            u=T[T.band==a].merge(T[T.band==b],on='k');
            if len(u)<4:continue
            mx,my=np.average(u.f_x),np.average(u.f_y);s=ratio(u.f_x/mx,u.f_y/my,u.e_x/mx,u.e_y/my)
            print(W,nm,f'{b} vs {a}',len(u),'relative change ratio %.2f +- %.2f chi2 %.1f'%s,'span r',round((u.f_x/mx).max()-(u.f_x/mx).min(),2));O[f'{W} {nm} {b}/{a}']=[*s,len(u)]
B=binned('wd',60);B['yr']=(B.jd-2451544.5)/365.25+2000;B['mag']=-2.5*np.log10(B.f/1e9);B['em']=1.0857*B.e/B.f;C=binned('nb',60);C['yr']=(C.jd-2451544.5)/365.25+2000;C['mag']=-2.5*np.log10(C.f/1e9);C['em']=1.0857*C.e/C.f;B['star']='wd';C['star']='nb';A=pd.concat([B,C]);A[['star','band','yr','mag','em','n']].round(4).to_csv('slow.csv',index=False);print(B[B.yr>2025.2][['band','yr','mag','em','n']].round(3).to_string())
json.dump(O,open('colour.json','w'),indent=1)
# what the same weeks would show for fine dust between us and the star (green dims 1.38 times as much as red, in magnitudes) and for a cooling surface
B=binned('wd',60);u=B[B.band=='r'].merge(B[B.band=='g'],on='k',suffixes=('_x','_y'));u.columns=[c for c in u.columns];r0=u.f_x.max()*1.02;rng=np.random.default_rng(2)
for nm,p in(('grey',1.),('fine dust',1.38),('cooler surface',1.32)):
    v=[]
    for _ in range(20):
        x=u.f_x/r0;y=x**p;ex=u.e_x/r0;ey=(u.e_y/u.f_y)*y;xx=x+ex*rng.normal(size=len(x));yy=y+ey*rng.normal(size=len(x));v.append(ratio(xx/xx.mean(),yy/yy.mean(),ex/xx.mean(),ey/yy.mean())[0])
    print('injected',nm,np.mean(v).round(2),np.std(v).round(2));O['injected '+nm]=[float(np.mean(v)),float(np.std(v))]
json.dump(O,open('colour.json','w'),indent=1)
