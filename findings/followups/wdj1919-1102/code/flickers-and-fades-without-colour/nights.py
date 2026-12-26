"""Three nights in a row with about 90 ZTF red images each (22 to 24 June 2018, UT), and pairs of close nights in all years. Errors scaled so that the neighbour's scatter within a night is as expected."""
import pandas as pd,numpy as np,json
d=pd.read_csv('phot.csv');d=d[(d.field==385)&(d.fwhm<2.8)].copy();d['n']=np.floor(d.jd);O={};r=d[d.band=='r']
c=0;k=0
for _,x in r.groupby('n'):
    if len(x)>5:m=np.average(x.nb,weights=x.enb**-2.);c+=(((x.nb-m)/x.enb)**2).sum();k+=len(x)-1
sc=(c/k)**.5;print('error scale',sc,k);O['scale']=sc;ref={n:d[(d.band=='r')][n].quantile(.98 if n=='wd' else .5) for n in('wd','nb')}
for n in(2458291.,2458292.,2458293.):
    x=r[r.n==n];h=np.floor((x.jd-n)*24);L=[]
    for a in np.unique(h):
        y=x[h==a]
        if len(y)>5:L.append([round((y.jd.mean()-n)*24,2),len(y),*[round(float(v),2) for s in('wd','nb') for v in(np.average(y[s],weights=y['e'+s]**-2.),sc*(y['e'+s]**-2.).sum()**-.5)]])
    m=[[float(np.average(x[s],weights=x['e'+s]**-2.)),float(sc*(x['e'+s]**-2.).sum()**-.5)] for s in('wd','nb')];c2=[float((((x[s]-m[i][0])/x['e'+s]/sc)**2).sum()) for i,s in enumerate(('wd','nb'))];t=(x.jd-x.jd.mean())*24;sl=[]
    for s in('wd','nb'):w=(x['e'+s]*sc)**-2.;vv=1/(w*t*t).sum();sl.append((float((w*t*x[s]).sum()*vv),float(vv**.5)))
    print(int(n),len(x),'wd',np.round(m[0],2),'nb',np.round(m[1],2),'chi2',np.round(c2,1),'trend per hour',np.round(sl,2).tolist(),L);O[str(int(n))]=dict(n=len(x),wd=m[0],nb=m[1],chi2=c2,trend=sl,hours=L)
a=[O[str(q)] for q in(2458291,2458293)];print('mag change',2.5*np.log10(a[0]['wd'][0]/a[1]['wd'][0]),'neighbour',2.5*np.log10(a[0]['nb'][0]/a[1]['nb'][0]),'sigma',(a[0]['wd'][0]-a[1]['wd'][0])/np.hypot(a[0]['wd'][1],a[1]['wd'][1]))
for b in 'gr':
    q=d[d.band==b];R={}
    for s in('wd','nb'):
        g=q.groupby('n').apply(lambda x:pd.Series(dict(t=x.jd.mean(),f=np.average(x[s],weights=x['e'+s]**-2.),e=sc*(x['e'+s]**-2.).sum()**-.5)));f,e,t=g.f.values,g.e.values,g.t.values;i=np.where(np.diff(t)<4)[0];z=(f[i+1]-f[i])/np.hypot(e[i],e[i+1]);dl=(f[i+1]-f[i])/f.mean();v=np.hypot(e[i],e[i+1])/f.mean();w=1/v**2;ex=(np.average(dl**2-v**2,weights=w**2)/2);er=np.sqrt(2/(w**2).sum())/2;R[s]=(len(i),float(np.sqrt((z**2).mean())),float(abs(z).max()),float(ex),float(er))
    print(b,{k:np.round(v,4).tolist() for k,v in R.items()},'extra scatter',{k:round(float(np.sign(v[3])*abs(v[3])**.5),3) for k,v in R.items()});O['pairs_'+b]=R
json.dump(O,open('nights.json','w'),indent=1)
