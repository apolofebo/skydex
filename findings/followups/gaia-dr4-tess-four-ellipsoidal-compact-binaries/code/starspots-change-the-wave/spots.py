"""How large is the second harmonic (half-period wave) of starspots alone? Fast-rotating K dwarfs without a known companion (spot2.csv), up to two TESS sectors <=55 each,
same fit as the target: 3 harmonics of the rotation period + slow trend. python3 spots.py -> spots_out.csv"""
import numpy as np,pandas as pd,os
from concurrent.futures import ProcessPoolExecutor
from astroquery.mast import Tesscut
from astropy.table import Table
import tesspix as tp
def fit(x,y,P):
    h=2*np.pi*(x-x[0])/P;C=[f(n*h) for n in(1,2,3) for f in(np.cos,np.sin)];seg=np.cumsum(np.r_[0,np.diff(x)>.3])
    for u in np.unique(seg):
        w=seg==u;k=np.linspace(x[w].min(),x[w].max(),max(2,int(np.ptp(x[w])/max(2.2,2.5*P))+1))
        for i in range(len(k)):q=np.zeros(len(k));q[i]=1;C.append(np.where(w,np.interp(x,k,q),0))
    A=np.array(C).T;g=np.ones(len(x),bool)
    for _ in range(5):p=np.linalg.lstsq(A[g],y[g],rcond=None)[0];r=y-A@p;g=abs(r)<4*1.4826*np.median(abs(r[g]))
    return p[:6],np.std(r[g])
def one(r):
    out=[];ra,de,tic=r.ra,r.dec,'c'+r.source_id
    try:
        c=f'{tp.CACHE}gaia_{tic}.csv'
        if not os.path.exists(c):
            from gq import q
            q(f"select source_id,ra,dec,pmra,pmdec,parallax,phot_g_mean_mag as gmag,bp_rp from gaiadr3.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{ra},{de},0.05)) and phot_g_mean_mag<18",c);T=Table.read(c);T.rename_column('gmag','g');T.write(c,overwrite=True)
        G=tp.gaia(tic,ra,de);s=np.hypot((G['ra']-ra)*np.cos(np.radians(de)),G['dec']-de)*3600;nb=np.array((s>3)&(s<45));cont=float((10**(-.4*(G['g'][nb]-r.gmag))).sum())
        S=[int(a) for a in Tesscut.get_sectors(coordinates=f'{ra} {de}')['sector'] if a<=55]
        for sec in S[:1]+(S[-1:] if len(S)>1 else []):
            t,F,bg,_=tp.extract(tic,sec,ra,de);f=F['ap1.6'];k=np.isfinite(f)&(bg<np.quantile(bg,.93));seg=np.cumsum(np.r_[0,np.diff(t)>.3])
            for u in np.unique(seg):
                w=np.where(seg==u)[0];k[w]&=(t[w]>t[w[0]]+.25)&(t[w]<t[w[-1]]-.1)&(t[w[-1]]-t[w[0]]>2)
            x,y=t[k],f[k]/np.median(f[k]);P0=r.best_rotation_period;best=min(((fit(x,y,m*P0*(1+d))[1],m*P0*(1+d)) for m in(.5,1,2) for d in np.arange(-.03,.0301,.004)))
            P=best[1]
            # a period twice too long gives an almost empty first harmonic: go back to the shorter one
            p,sd=fit(x,y,P)
            if np.hypot(p[0],p[1])<.15*np.hypot(p[2],p[3]):P/=2;p,sd=fit(x,y,P)
            out.append((r.source_id,r.gmag,r.bp_rp,sec,P0,P,*[1e3*np.hypot(p[2*i],p[2*i+1]) for i in range(3)],1e3*sd,cont))
    except Exception as e:print(r.source_id,repr(e)[:120],flush=True)
    print(r.source_id,[(o[3],round(o[5],3),round(o[6],1),round(o[7],1)) for o in out],flush=True);return out
if __name__=='__main__':
    d=pd.read_csv('spot2.csv',dtype={'source_id':str})
    with ProcessPoolExecutor(4) as ex:R=[a for b in ex.map(one,[r for _,r in d.iterrows()]) for a in b]
    pd.DataFrame(R,columns='source_id g bp_rp sector P_gaia P A1 A2 A3 rms neighbour_light'.split()).round(4).to_csv('spots_out.csv',index=False)
