"""Step 5. As cls.py, plus the rule added after the first look: n marks nuclei with hydrogen too faint in blue light, using the largest H-beta that H-alpha allows. Lists the close groups."""
import numpy as np,pandas as pd,itertools
from cls import classify,kew01n
from groups import DA
def cl2(D):
    c=classify(D);t=c['t'].copy()
    g=lambda k:D[k].astype(float)
    sn=lambda k:g(k+'_FLUX')*np.sqrt(np.maximum(g(k+'_FLUX_IVAR'),0))
    with np.errstate(all='ignore'):
        ha=np.maximum(g('HALPHA_FLUX'),0)+1.0/np.sqrt(g('HALPHA_FLUX_IVAR'))     # 1-sigma up
        n2=np.log10(g('NII_6584_FLUX')/ha);o3=np.log10(g('OIII_5007_FLUX')/(ha/2.86))
        ew=g('HALPHA_EW');n=(sn('NII_6584')>=5)&(sn('OIII_5007')>=5)&(n2>-0.3)&((o3>kew01n(n2))|(n2>=0.3))&(np.maximum(g('NII_6584_FLUX')/ha*ew,ew)>=3)
        hz=(D['Z']>0.45)&((sn('NEV_3426')>=5))
        bl=(D['Z']>0.45)&(D['OPT_UV_TYPE']&(1<<20)>0)&(D['OPT_UV_TYPE']&(1<<30)>0)&(sn('OIII_5007')>=5)   # blue + kex AGN
    weakB=(t=='B')&(D['SPECTYPE']==b'QSO')&~((np.nan_to_num(c['habsn'])>5))&(D['Z']<0.45)
    t[weakB]='q'
    t[np.isin(t,['-','H','C','l','r','q'])&n]='n'; t[np.isin(t,['-','q','H','C'])&hz]='v'; t[np.isin(t,['-','q'])&bl]='k'
    return t
if __name__=='__main__':
    P=pd.read_pickle('P.pkl');T=np.load('T.npy')
    r=[cl2(np.load(f'd{j}.npy')) for j in range(12)];T[:sum(map(len,r))]=np.concatenate(r);np.save('T2.npy',T)
    print(pd.Series(T).value_counts())
    rank={'B':6,'S':5,'n':5,'v':5,'k':4,'s':4,'l':3,'q':3,'C':2,'r':1,'H':1,'-':0}
    G=pd.read_pickle('groups.pkl');G['t']=T[G.index];G['rk']=G.t.map(rank);G.to_pickle('G2.pkl')
    H=G[G.rk>=2];nn=H.groupby('g')['obj'].nunique();H=H[H.g.isin(nn[nn>=3].index)];out=[]
    for g,x in H.groupby('g'):
        o=x.sort_values(['src','rk'],ascending=[True,False]).groupby('obj').first();zz=o.z.mean();k=DA(zz)/206265
        dx=((o.ra-o.ra.mean())*np.cos(np.radians(o.dec.mean()))*3600).values;dy=((o.dec-o.dec.mean())*3600).values;best=None
        if len(o)>12: o=o.nlargest(12,'rk')
        dx=((o.ra-o.ra.mean())*np.cos(np.radians(o.dec.mean()))*3600).values;dy=((o.dec-o.dec.mean())*3600).values
        for c in itertools.combinations(range(len(o)),3):
            s=[np.hypot(dx[a]-dx[b],dy[a]-dy[b]) for a,b in itertools.combinations(c,2)]
            if min(s)<2.0 or max(s)*k>100 or min(s)*k<2.5: continue
            rk=o.rk.iloc[list(c)];st=(rk>=4).sum();key=(st,(rk>=3).sum(),-max(s))
            if best is None or key>best[0]: best=(key,c,s)
        if best is None: continue
        r=o.iloc[list(best[1])];out.append(dict(g=g,ra=r.ra.mean(),dec=r.dec.mean(),z=zz,st=best[0][0],md=best[0][1],types=''.join(r.t),minas=min(best[2]),maxkpc=max(best[2])*k,src=''.join(map(str,r.src))))
    O=pd.DataFrame(out).sort_values(['st','md','maxkpc'],ascending=[False,False,True]);O.to_pickle('tier.pkl')
    print(pd.crosstab(O.st,O.md));print(O[(O.st>=2)|(O.md>=3)].round(4).to_string())
