"""Full-frame images with our own neighbour removal (tesspix.py): sectors 31 and 109, a check on the depths. (In sector 5 the star lies about 4 pixels off the edge of the detector.) Run after audit.py."""
import numpy as np,json,requests,os
from astropy.table import Table
import tesspix as tp
P0,T0=3.580669,2148.09235;ra,de=54.790301,3.093655;tic='374827241';R=json.load(open('results.json'));O={}
o=tp.CACHE+f'gaia_{tic}.csv'
if not os.path.exists(o):
    t=requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c={ra}{de:+}&-c.rs=180&-out.max=5000&-out=Source,RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag,BP-RP,Plx',timeout=120).text
    L=[l.split('\t') for l in t.splitlines() if l and l[0]!='#'];h=L[0];K=[r for r in L[3:] if len(r)==len(h)];f=lambda k:[float(r[h.index(k)]) if r[h.index(k)].strip() else np.nan for r in K]
    T=Table([[r[0] for r in K],f('RA_ICRS'),f('DE_ICRS'),f('pmRA'),f('pmDE'),f('Plx'),f('Gmag'),f('BP-RP')],names=('source_id','ra','dec','pmra','pmdec','parallax','g','bp_rp'));T=T[np.isfinite(T['g'])&(T['g']<19.5)];T.write(o)
G=tp.gaia(tic,ra,de);s=np.hypot((G['ra']-ra)*np.cos(np.radians(de)),G['dec']-de)*3600
print([(round(float(s[j]),1),float(G['g'][j]),round(float(G['bp_rp'][j]),2),round(float((G['ra'][j]-ra)*3600)),round(float((G['dec'][j]-de)*3600))) for j in np.argsort(s)[:7]])
from audit import model
b=R['fit']['best'];cad={31:10/1440,109:200/86400}
for sec in(31,109):
    t,F,bg,inf=tp.extract(tic,sec,ra,de);O[sec]={}
    for key in('ap1.6','ap2.3','psf'):
        f=F[key]
        for nm,ph in(('primary',0.),('second',.5)):
            v=[];tt=[]
            for e in range(int((t[0]-T0)/P0)-1,int((t[-1]-T0)/P0)+2):
                tc=T0+(e+ph)*P0;x=t-tc;w=abs(x)<.35;o=w&(abs(x)>.085+cad[sec]/2);i=w&~o;h=cad[sec]
                if min((o&(x<0)).sum(),(o&(x>0)).sum())<.6*.26/h or i.sum()<.7*.17/h:continue
                pt=lambda q:model(q,t[w],np.full(w.sum(),ph==0),exp=h,ss=15)
                X=np.stack([np.ones(w.sum()),x[w],x[w]**2],1)
                # depth as a multiple of the 2-minute model, with a free quadratic baseline and (primary) a free time
                best=None
                for dt in(np.arange(-15,15.1,.5) if ph==0 else [0.]):
                    q=list(b);q[0]+=dt;m=pt(q)-1;A=np.c_[X,m];c,_,_,_=np.linalg.lstsq(A,f[w],rcond=None);r=((f[w]-A@c)**2).sum()
                    if best is None or r<best[0]:best=(r,dt,c[3]/c[0],c)
                v.append(best[2]);tt.append((e+ph,best[1]))
            v=np.array(v)
            if len(v):O[sec][f'{key}_{nm}']=dict(n=len(v),scale=v.mean(),err=v.std(ddof=1)/len(v)**.5 if len(v)>1 else None,times=tt if ph==0 else None);print(sec,key,nm,len(v),np.round(v,3),[(a,round(float(c),1)) for a,c in tt] if ph==0 else '')
from audit import L
from astropy.timeseries import LombScargle
for s_,(t,f) in L.items():   # rotation: eclipses masked, 30-minute means, straight line per half sector removed
    ph=((t-T0)/P0+.25)%.5-.25;k=(abs(ph*P0)>.1)&(t>t[0]+.5)&(t<t[-1]-1);x=t[k];y=f[k].copy();u,i=np.unique(np.floor(x*48),return_inverse=True);n=np.bincount(i);x=np.bincount(i,x)/n;y=np.bincount(i,y)/n;g=np.linspace(1/8,2,4000);pw=LombScargle(x,y,nterms=1).power(g);O['rotation_'+s_]=dict(best_period=1/g[pw.argmax()],power=pw.max(),half_range_ppm=1e6*(np.percentile(y,97.5)-np.percentile(y,2.5))/2);print(s_,O['rotation_'+s_])
json.dump(O,open('ffi.json','w'),indent=1,default=float)
